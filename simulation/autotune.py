"""
Rule-based auto-tune: suggest parameter changes after a simulation run.

Decision-support only — does not guarantee real-world outcomes.
"""

from __future__ import annotations

from copy import deepcopy
from dataclasses import dataclass
from typing import Any, List, Literal

from simulation.config import EconomyConfig
from simulation.metrics import AggregatedResults

TuneGoal = Literal["balanced", "revenue", "user_appeal", "sustainability"]


@dataclass
class TuneRecommendation:
    """Single parameter adjustment suggestion."""
    field_path: str  # e.g. energy.daily_free_energy
    label_en: str
    label_fa: str
    current_value: Any
    suggested_value: Any
    reason_en: str
    reason_fa: str
    priority: int  # lower = more important


def _rec(
    path: str,
    label_en: str,
    label_fa: str,
    current: Any,
    suggested: Any,
    reason_en: str,
    reason_fa: str,
    priority: int = 10,
) -> TuneRecommendation:
    return TuneRecommendation(
        field_path=path,
        label_en=label_en,
        label_fa=label_fa,
        current_value=current,
        suggested_value=suggested,
        reason_en=reason_en,
        reason_fa=reason_fa,
        priority=priority,
    )


def _clamp(v: float, lo: float, hi: float) -> float:
    return max(lo, min(hi, v))


def _get_path(obj: Any, path: str) -> Any:
    for part in path.split("."):
        obj = getattr(obj, part)
    return obj


def set_config_value(config: EconomyConfig, path: str, value: Any) -> None:
    parts = path.split(".")
    obj: Any = config
    for part in parts[:-1]:
        obj = getattr(obj, part)
    setattr(obj, parts[-1], value)


def apply_recommendations(
    config: EconomyConfig,
    recommendations: List[TuneRecommendation],
) -> EconomyConfig:
    """Return a new config with suggested values applied."""
    return apply_recommendations_full(config, recommendations)


def generate_recommendations(
    config: EconomyConfig,
    agg: AggregatedResults,
    goal: TuneGoal = "balanced",
) -> List[TuneRecommendation]:
    """Analyze simulation results and propose parameter tweaks."""
    m = agg.mean
    recs: List[TuneRecommendation] = []
    e, c, w, lg, r, p = config.energy, config.coin, config.wheel, config.league, config.revenue, config.prize

    def add(rec: TuneRecommendation) -> None:
        if rec.current_value != rec.suggested_value:
            recs.append(rec)

    # --- Fix active sustainability flags (all goals, high priority) ---
    if m.flags.get("energy_shortage_warning"):
        new_free = min(12, e.daily_free_energy + 2)
        add(_rec(
            "energy.daily_free_energy",
            "Daily free energy",
            "انرژی رایگان روزانه",
            e.daily_free_energy, new_free,
            "Many free users run out of energy — give more daily free energy.",
            "کاربران رایگان انرژی کم می‌آورند — انرژی رایگان را زیاد کنید.",
            priority=1,
        ))
        if e.energy_cost_normal > 1.0:
            new_cost = max(1.0, e.energy_cost_normal - 0.25)
            add(_rec(
                "energy.energy_cost_normal",
                "Normal attempt energy cost",
                "هزینه انرژی تلاش عادی",
                e.energy_cost_normal, new_cost,
                "Lower attempt cost so more sessions complete.",
                "هزینه تلاش را کم کنید تا جلسات بیشتری کامل شود.",
                priority=2,
            ))

    if m.flags.get("coin_inflation_warning"):
        new_cap = max(15, c.daily_coin_cap - 5)
        add(_rec(
            "coin.daily_coin_cap",
            "Daily NeuroCoin cap",
            "سقف روزانه نوروکوین",
            c.daily_coin_cap, new_cap,
            "Coin supply exceeds spending — tighten daily cap.",
            "عرضه کوین از خرج بیشتر است — سقف روزانه را کم کنید.",
            priority=1,
        ))
        new_rate = min(400, c.star_rate + 50)
        add(_rec(
            "coin.star_rate",
            "Stars per 1 coin",
            "ستاره برای هر کوین",
            c.star_rate, new_rate,
            "Require more stars per coin to slow minting.",
            "ستاره بیشتر برای هر کوین تا صدور کمتر شود.",
            priority=2,
        ))
        if w.spin_cost_neurocoin < 25:
            add(_rec(
                "wheel.spin_cost_neurocoin",
                "Wheel spin cost",
                "هزینه چرخش گردونه",
                w.spin_cost_neurocoin, w.spin_cost_neurocoin + 3,
                "Burn more coins via wheel (stronger sink).",
                "سوزاندن بیشتر کوین از طریق گردونه.",
                priority=3,
            ))

    elif m.coin_inflation_ratio < 0.8 and goal in ("user_appeal", "balanced"):
        add(_rec(
            "coin.daily_coin_cap",
            "Daily NeuroCoin cap",
            "سقف روزانه نوروکوین",
            c.daily_coin_cap, min(50, c.daily_coin_cap + 3),
            "Economy is very tight — slightly more daily coins for engagement.",
            "اقتصاد خیلی سخت است — کمی کوین روزانه بیشتر برای جذابیت.",
            priority=5,
        ))

    if m.flags.get("wheel_sink_warning"):
        sr = m.wheel_sink_ratio
        if sr > w.sink_ratio_target_max:
            add(_rec(
                "wheel.spin_cost_neurocoin",
                "Wheel spin cost",
                "هزینه چرخش گردونه",
                w.spin_cost_neurocoin, w.spin_cost_neurocoin + 2,
                f"Wheel sink {sr:.0%} is above safe range — increase spin cost.",
                f"sink گردونه {sr:.0%} بالاست — هزینه چرخش را زیاد کنید.",
                priority=2,
            ))
        elif sr < w.sink_ratio_target_min:
            new_cost = max(5.0, w.spin_cost_neurocoin - 2)
            add(_rec(
                "wheel.spin_cost_neurocoin",
                "Wheel spin cost",
                "هزینه چرخش گردونه",
                w.spin_cost_neurocoin, new_cost,
                f"Wheel sink {sr:.0%} is low — cheaper spins feel more rewarding.",
                f"sink پایین — چرخش ارزان‌تر جذاب‌تر است.",
                priority=4,
            ))

    if m.flags.get("developer_payout_warning"):
        new_share = _clamp(r.developer_share - 0.05, 0.15, r.developer_share_limit)
        add(_rec(
            "revenue.developer_share",
            "Developer revenue share",
            "سهم درآمد توسعه‌دهنده",
            r.developer_share, new_share,
            "Developer payout exceeds safe share of paid-energy revenue.",
            "پرداخت توسعه‌دهنده از حد امن بیشتر است.",
            priority=2,
        ))

    if m.flags.get("pay_to_win_warning") and not lg.paid_league_cap_equals_free:
        add(_rec(
            "league.paid_league_cap_equals_free",
            "Equal league cap (anti-whale)",
            "سقف یکسان لیگ",
            lg.paid_league_cap_equals_free, True,
            "Enforce same daily league cap for free and paid users.",
            "سقف روزانه لیگ برای رایگان و پرداختی یکسان شود.",
            priority=1,
        ))

    if m.flags.get("cash_budget_warning"):
        new_ratio = _clamp(p.prize_ratio - 0.01, 0.03, p.prize_ratio)
        add(_rec(
            "prize.prize_ratio",
            "Prize budget % of net revenue",
            "درصد بودجه جایزه از درآمد خالص",
            p.prize_ratio, new_ratio,
            "Cash liability exceeds prize budget — lower prize ratio.",
            "بدهی نقدی از بودجه بیشتر — درصد جایزه را کم کنید.",
            priority=1,
        ))

    if m.flags.get("farming_warning"):
        add(_rec(
            "coin.daily_coin_cap",
            "Daily NeuroCoin cap",
            "سقف روزانه نوروکوین",
            c.daily_coin_cap, max(15, c.daily_coin_cap - 3),
            "Farmer cohort extracts too many coins — lower cap.",
            "گروه سوءاستفاده‌گر کوین زیاد می‌گیرد — سقف را کم کنید.",
            priority=2,
        ))

    # --- Goal-specific tweaks (when healthy or as secondary) ---
    if goal == "revenue":
        if not m.flags.get("energy_shortage_warning") and e.daily_free_energy > 6:
            add(_rec(
                "energy.daily_free_energy",
                "Daily free energy",
                "انرژی رایگان روزانه",
                e.daily_free_energy, max(5, e.daily_free_energy - 1),
                "Slightly less free energy can nudge energy pack purchases (if users are not blocked).",
                "کمی کمتر انرژی رایگان — خرید پک انرژی (اگر کاربران بلاک نشوند).",
                priority=6,
            ))
        if p.prize_ratio > 0.05:
            add(_rec(
                "prize.prize_ratio",
                "Prize budget %",
                "درصد بودجه جایزه",
                p.prize_ratio, _clamp(p.prize_ratio - 0.01, 0.03, 0.12),
                "Lower prize spend leaves more net revenue on platform.",
                "جایزه کمتر — درآمد خالص بیشتر برای پلتفرم.",
                priority=6,
            ))
        if e.pro_extra_daily_energy < 5:
            add(_rec(
                "energy.pro_extra_daily_energy",
                "Pro bonus daily energy",
                "انرژی اضافه Pro",
                e.pro_extra_daily_energy, min(5, e.pro_extra_daily_energy + 1),
                "Stronger Pro perk supports subscription revenue.",
                "مزیت Pro قوی‌تر — درآمد اشتراک.",
                priority=7,
            ))

    elif goal == "user_appeal":
        if e.daily_free_energy < 10:
            add(_rec(
                "energy.daily_free_energy",
                "Daily free energy",
                "انرژی رایگان روزانه",
                e.daily_free_energy, min(10, e.daily_free_energy + 1),
                "More free energy improves retention and session count.",
                "انرژی رایگان بیشتر — نگهداری و بازی بیشتر.",
                priority=5,
            ))
        if c.star_rate > 150:
            add(_rec(
                "coin.star_rate",
                "Stars per 1 coin",
                "ستاره برای هر کوین",
                c.star_rate, max(100, c.star_rate - 25),
                "Easier coin earn rate feels more rewarding.",
                "کوین راحت‌تر — حس پاداش بیشتر.",
                priority=6,
            ))
        if w.daily_spin_cap < 6:
            add(_rec(
                "wheel.daily_spin_cap",
                "Daily wheel spins",
                "چرخش گردونه روزانه",
                w.daily_spin_cap, min(6, w.daily_spin_cap + 1),
                "One extra daily spin increases engagement.",
                "یک چرخش روزانه بیشتر — درگیر شدن بیشتر.",
                priority=7,
            ))
        for seg in config.segments:
            if seg.id == "free_casual" and seg.daily_login_prob < 0.5:
                add(_rec(
                    f"segments.{seg.id}.daily_login_prob",
                    "Free casual login chance",
                    "احتمال ورود رایگان معمولی",
                    seg.daily_login_prob, min(0.5, seg.daily_login_prob + 0.05),
                    "Model slightly higher return rate for casual free users.",
                    "مدل‌سازی بازگشت بیشتر کاربران رایگان.",
                    priority=8,
                ))
                break

    elif goal == "sustainability":
        if not m.flags.get("coin_inflation_warning") and c.daily_coin_cap > 25:
            add(_rec(
                "coin.daily_coin_cap",
                "Daily NeuroCoin cap",
                "سقف روزانه نوروکوین",
                c.daily_coin_cap, max(20, c.daily_coin_cap - 2),
                "Proactive lower cap keeps long-term coin economy stable.",
                "سقف کمتر — پایداری بلندمدت کوین.",
                priority=5,
            ))
        if not lg.paid_league_cap_equals_free:
            add(_rec(
                "league.paid_league_cap_equals_free",
                "Equal league cap",
                "سقف یکسان لیگ",
                False, True,
                "Anti-whale rule protects competitive fairness.",
                "قانون ضد نهنگ — عدالت رقابتی.",
                priority=4,
            ))

    # Deduplicate by field_path — keep lowest priority number
    by_path: dict[str, TuneRecommendation] = {}
    for rec in sorted(recs, key=lambda x: x.priority):
        if rec.field_path not in by_path:
            by_path[rec.field_path] = rec
        elif rec.priority < by_path[rec.field_path].priority:
            by_path[rec.field_path] = rec

    return sorted(by_path.values(), key=lambda x: x.priority)


def apply_segment_path(config: EconomyConfig, path: str, value: Any) -> None:
    """segments.free_casual.daily_login_prob"""
    if not path.startswith("segments."):
        set_config_value(config, path, value)
        return
    _, seg_id, attr = path.split(".", 2)
    for seg in config.segments:
        if seg.id == seg_id:
            setattr(seg, attr, value)
            return


def apply_recommendations_full(
    config: EconomyConfig,
    recommendations: List[TuneRecommendation],
) -> EconomyConfig:
    cfg = deepcopy(config)
    seen: set[str] = set()
    for r in sorted(recommendations, key=lambda x: x.priority):
        if r.field_path in seen:
            continue
        apply_segment_path(cfg, r.field_path, r.suggested_value)
        seen.add(r.field_path)
    return cfg
