"""Build one-click export bundle (ZIP) for simulation results."""

from __future__ import annotations

import io
import json
import zipfile
from dataclasses import asdict, is_dataclass
from datetime import datetime, timezone
from typing import Any

import pandas as pd

from simulation.config import EconomyConfig, WheelReward
from simulation.metrics import AggregatedResults


def _json_default(obj: Any) -> Any:
    if is_dataclass(obj):
        return asdict(obj)
    if isinstance(obj, WheelReward):
        return {"name": obj.name, "probability": obj.probability, "internal_value": obj.internal_value}
    raise TypeError(f"Not serializable: {type(obj)}")


def config_to_dict(config: EconomyConfig) -> dict:
    return json.loads(json.dumps(config, default=_json_default))


def build_summary_rows(agg: AggregatedResults, config: EconomyConfig) -> list[dict]:
    m = agg.mean
    period_factor = 30.0 / max(agg.sim_days, 1)
    warnings = [k for k, v in m.flags.items() if v]
    healthy = len(warnings) == 0

    return [
        {"section": "meta", "metric": "exported_at_utc", "value": datetime.now(timezone.utc).isoformat()},
        {"section": "meta", "metric": "sim_days", "value": agg.sim_days},
        {"section": "meta", "metric": "monte_carlo_runs", "value": agg.n_runs},
        {"section": "meta", "metric": "dau", "value": config.dau},
        {"section": "meta", "metric": "economy_status", "value": "healthy" if healthy else "needs_attention"},
        {"section": "meta", "metric": "active_warnings", "value": ", ".join(warnings) if warnings else "none"},
        {"section": "revenue", "metric": "macro_monthly_gross_toman", "value": agg.macro_monthly_gross_toman},
        {"section": "revenue", "metric": "macro_monthly_net_toman", "value": agg.macro_monthly_net_toman},
        {"section": "revenue", "metric": "sim_period_gross_toman", "value": m.gross_revenue_toman * period_factor},
        {"section": "revenue", "metric": "sim_period_net_toman", "value": m.net_revenue_toman * period_factor},
        {"section": "revenue", "metric": "developer_payout_toman", "value": m.developer_payout_toman},
        {"section": "revenue", "metric": "prize_budget_total_toman", "value": m.prize_budget_total_toman},
        {"section": "revenue", "metric": "cash_liability_toman", "value": m.cash_liability_toman},
        {"section": "coins", "metric": "coin_inflation_ratio", "value": m.coin_inflation_ratio},
        {"section": "coins", "metric": "coins_minted", "value": m.coins_minted},
        {"section": "coins", "metric": "coins_burned", "value": m.coins_burned},
        {"section": "coins", "metric": "wheel_sink_ratio", "value": m.wheel_sink_ratio},
        {"section": "energy", "metric": "energy_issued", "value": m.energy_issued},
        {"section": "energy", "metric": "energy_consumed", "value": m.energy_consumed},
        {"section": "energy", "metric": "free_blocked_rate", "value": m.free_blocked_rate},
        {"section": "fairness", "metric": "league_paid_share", "value": m.league_points_paid_share},
        {"section": "fairness", "metric": "farmer_coin_minted", "value": m.farmer_coin_minted},
    ]


def build_autotune_rows(recommendations: list) -> list[dict]:
    rows = []
    for r in recommendations:
        rows.append({
            "field": r.field_path,
            "label": r.label_en,
            "current": r.current_value,
            "suggested": r.suggested_value,
            "reason": r.reason_en,
        })
    return rows


def build_flags_rows(agg: AggregatedResults) -> list[dict]:
    rows = []
    for key, active in agg.mean.flags.items():
        rows.append({
            "flag_id": key,
            "triggered": active,
            "pct_of_runs": agg.all_flags_rate.get(key, 0.0),
            "message": agg.mean.flag_messages.get(key, ""),
        })
    return rows


def build_daily_df(agg: AggregatedResults) -> pd.DataFrame:
    if not agg.daily_mean:
        return pd.DataFrame()
    return pd.DataFrame(
        [
            {
                "day": s.day,
                "energy_issued": s.energy_issued,
                "energy_consumed": s.energy_consumed,
                "coins_minted": s.coins_minted,
                "coins_burned": s.coins_burned,
                "net_revenue_toman": s.net_revenue_toman,
                "prize_budget_toman": s.prize_budget_toman,
                "developer_payout_toman": s.developer_payout_toman,
                "cash_liability_toman": s.cash_liability_toman,
            }
            for s in agg.daily_mean
        ]
    )


def build_export_zip(
    config: EconomyConfig,
    agg: AggregatedResults,
    tune_recommendations: list | None = None,
) -> bytes:
    """Single ZIP: summary, daily, flags, config, autotune, readme."""
    summary_df = pd.DataFrame(build_summary_rows(agg, config))
    flags_df = pd.DataFrame(build_flags_rows(agg))
    daily_df = build_daily_df(agg)
    config_json = json.dumps(config_to_dict(config), indent=2, default=_json_default)

    readme = """Neuroland Economy Simulation Export
=====================================
summary.csv     — Key metrics and overall status
daily.csv       — Day-by-day averages across Monte Carlo runs
flags.csv       — Sustainability warnings
autotune.csv    — Auto-tune suggestions (if any)
config.json     — Parameters used for this run

Note: Decision-support model only — not a production forecast.
"""

    buf = io.BytesIO()
    with zipfile.ZipFile(buf, mode="w", compression=zipfile.ZIP_DEFLATED) as zf:
        zf.writestr("README.txt", readme)
        zf.writestr("summary.csv", summary_df.to_csv(index=False))
        zf.writestr("flags.csv", flags_df.to_csv(index=False))
        zf.writestr("config.json", config_json)
        if not daily_df.empty:
            zf.writestr("daily.csv", daily_df.to_csv(index=False))
        if tune_recommendations:
            zf.writestr(
                "autotune.csv",
                pd.DataFrame(build_autotune_rows(tune_recommendations)).to_csv(index=False),
            )
    return buf.getvalue()
