"""Monte Carlo cohort economy simulator."""

from __future__ import annotations

import math
from dataclasses import dataclass, field
from typing import Dict, List, Optional

import numpy as np

from simulation.config import EconomyConfig, UserSegmentConfig
from simulation import formulas as F
from simulation.metrics import (
    AggregatedResults,
    DailySnapshot,
    SimulationResult,
    aggregate_results,
    compute_sustainability_flags,
)


@dataclass
class PlatformState:
    """Ledger aggregates for one MC run."""
    cumulative_cash_liability: float = 0.0
    cumulative_prize_budget: float = 0.0


class EconomySimulator:
    def __init__(self, config: EconomyConfig):
        self.config = config

    def run(self, progress_callback=None) -> AggregatedResults:
        cfg = self.config
        results: List[SimulationResult] = []
        base_seed = cfg.random_seed if cfg.random_seed is not None else None

        for run_id in range(cfg.monte_carlo_runs):
            seed = None if base_seed is None else base_seed + run_id
            rng = np.random.default_rng(seed)
            result = self._run_single(run_id, rng)
            compute_sustainability_flags(result, cfg)
            results.append(result)
            if progress_callback:
                progress_callback((run_id + 1) / cfg.monte_carlo_runs)

        return aggregate_results(results, cfg)

    def _run_single(self, run_id: int, rng: np.random.Generator) -> SimulationResult:
        cfg = self.config
        result = SimulationResult(run_id=run_id)
        platform = PlatformState()

        ev_spin = F.wheel_expected_value(cfg.wheel.rewards)
        result.wheel_sink_ratio = F.wheel_sink_ratio(ev_spin, cfg.wheel.spin_cost_neurocoin)

        fee_stack = cfg.fee_stack_rate()
        net_price_e = F.net_price_per_energy(
            cfg.energy.gross_price_per_energy_toman,
            cfg.energy.payment_fee_per_energy_rate,
            refund_reserve_rate=cfg.revenue.refund_reserve_rate * 0.5,
        )

        for day in range(cfg.sim_days):
            snap = self._simulate_day(day, rng, result, platform, net_price_e, fee_stack)
            result.days.append(snap)

        # Final ratios
        result.coin_inflation_ratio = F.coin_inflation_ratio(
            result.coins_minted, max(result.coins_burned, 1e-9)
        )
        total_lp = sum(result.league_points_by_segment.values()) or 1.0
        paid_lp = sum(
            v for k, v in result.league_points_by_segment.items()
            if k in ("paid_light", "paid_heavy", "pro_subscriber")
        )
        result.league_points_paid_share = paid_lp / total_lp

        if result.free_attempt_desired > 0:
            result.free_blocked_rate = (
                result.free_blocked_attempts / result.free_attempt_desired
            )

        return result

    def _simulate_day(
        self,
        day: int,
        rng: np.random.Generator,
        result: SimulationResult,
        platform: PlatformState,
        net_price_e: float,
        fee_stack: float,
    ) -> DailySnapshot:
        cfg = self.config
        snap = DailySnapshot(day=day)
        day_coins_minted = 0.0
        day_coins_burned = 0.0
        day_energy_issued = 0.0
        day_energy_consumed = 0.0
        day_gross = 0.0
        day_dev = 0.0
        day_lp = 0.0
        day_lp_paid = 0.0

        for seg in cfg.segments:
            if seg.user_count <= 0:
                continue
            seg_out = self._simulate_segment_day(seg, rng, net_price_e)
            n = seg.user_count

            # Scale cohort draw to population
            for key, val in seg_out.items():
                scaled = val * n
                if key == "energy_issued":
                    day_energy_issued += scaled
                    result.energy_issued += scaled
                elif key == "energy_consumed":
                    day_energy_consumed += scaled
                    result.energy_consumed += scaled
                elif key == "energy_expired":
                    result.energy_expired += scaled
                elif key == "free_energy":
                    result.free_energy_consumed += scaled
                elif key == "paid_energy":
                    result.paid_energy_consumed += scaled
                elif key == "coins_minted":
                    day_coins_minted += scaled
                    result.coins_minted += scaled
                    if seg.id == "abusive_farmer":
                        result.farmer_coin_minted += scaled
                elif key == "coins_burned":
                    day_coins_burned += scaled
                    result.coins_burned += scaled
                elif key == "wheel_spins":
                    result.wheel_spins += int(scaled)
                    result.wheel_coin_sink += scaled * cfg.wheel.spin_cost_neurocoin
                elif key == "wheel_value":
                    result.wheel_rewards_value += scaled
                elif key == "gross_revenue":
                    day_gross += scaled
                    result.gross_revenue_toman += scaled
                elif key == "developer_payout":
                    day_dev += scaled
                    result.developer_payout_toman += scaled
                elif key == "paid_energy_revenue":
                    result.paid_energy_net_revenue_toman += scaled
                elif key == "league_points":
                    lp = scaled
                    day_lp += lp
                    result.league_points_by_segment[seg.id] = (
                        result.league_points_by_segment.get(seg.id, 0.0) + lp
                    )
                    if seg.id in ("paid_light", "paid_heavy", "pro_subscriber"):
                        day_lp_paid += lp
                elif key == "free_blocked":
                    result.free_blocked_attempts += scaled
                elif key == "free_desired":
                    result.free_attempt_desired += scaled
                elif key == "cash_liability":
                    result.cash_liability_toman += scaled

        snap.energy_issued = day_energy_issued
        snap.energy_consumed = day_energy_consumed
        snap.coins_minted = day_coins_minted
        snap.coins_burned = day_coins_burned
        snap.wheel_spins = result.wheel_spins  # cumulative placeholder
        snap.gross_revenue_toman = day_gross
        snap.developer_payout_toman = day_dev

        # Net revenue from simulated daily gross (cohort purchases)
        daily_net = F.net_revenue_from_gross(day_gross, fee_stack)
        snap.net_revenue_toman = daily_net
        result.net_revenue_toman += daily_net

        # Prize budget from net (doc §10.2, §14.5)
        prize_budget_day = F.prize_pool(
            daily_net,
            cfg.prize.prize_ratio,
            cfg.prize.fixed_prize_budget_toman,
        )
        if cfg.prize.fixed_prize_budget_toman:
            prize_budget_day = min(
                prize_budget_day,
                cfg.prize.fixed_prize_budget_toman / max(cfg.sim_days, 1),
            )
        result.prize_budget_total_toman += prize_budget_day
        snap.prize_budget_toman = prize_budget_day
        platform.cumulative_prize_budget += prize_budget_day

        if cfg.prize.cash_prize_enabled and cfg.flags.cash_prize_enabled:
            cash_grant = prize_budget_day * cfg.prize.league_cash_share
            result.cash_liability_toman += cash_grant
            snap.cash_liability_toman = cash_grant

        snap.league_points_total = day_lp
        snap.league_points_paid_share = day_lp_paid / day_lp if day_lp > 0 else 0.0

        return snap

    def _simulate_segment_day(
        self,
        seg: UserSegmentConfig,
        rng: np.random.Generator,
        net_price_e: float,
    ) -> Dict[str, float]:
        """Per-user expected outcomes for one day (then scaled by user_count)."""
        cfg = self.config
        out: Dict[str, float] = {
            "energy_issued": 0.0,
            "energy_consumed": 0.0,
            "energy_expired": 0.0,
            "free_energy": 0.0,
            "paid_energy": 0.0,
            "coins_minted": 0.0,
            "coins_burned": 0.0,
            "wheel_spins": 0.0,
            "wheel_value": 0.0,
            "gross_revenue": 0.0,
            "developer_payout": 0.0,
            "paid_energy_revenue": 0.0,
            "league_points": 0.0,
            "free_blocked": 0.0,
            "free_desired": 0.0,
            "cash_liability": 0.0,
        }

        if rng.random() > seg.daily_login_prob:
            return out

        # Attempts ~ truncated normal
        attempts = int(max(0, rng.normal(seg.attempts_mean, seg.attempts_std)))
        attempts = min(attempts, cfg.league.max_prize_eligible_attempts_per_day)

        free_grant = cfg.energy.daily_free_energy
        if seg.pro_subscriber:
            free_grant += cfg.energy.pro_extra_daily_energy

        energy_pool = float(free_grant)
        out["energy_issued"] = free_grant
        if cfg.energy.free_energy_expires_daily:
            out["energy_expired"] = max(0.0, free_grant * 0.1)  # unused expire proxy

        paid_purchases = 0.0
        if rng.random() < seg.purchase_prob:
            paid_purchases = max(1.0, rng.poisson(3))
            energy_pool += paid_purchases * 5  # placeholder pack size
            spend = seg.avg_spend_toman or cfg.revenue.arppu_toman * 0.3
            out["gross_revenue"] = spend
            if seg.pro_subscriber and rng.random() < 0.3:
                out["gross_revenue"] += cfg.revenue.pro_subscription_price_toman / 30.0

        attempt_points: List[float] = []
        stars_day = 0
        paid_energy_used = 0.0
        free_energy_used = 0.0

        for _ in range(attempts):
            mode_roll = rng.random()
            if mode_roll < seg.mode_event_share:
                cost = cfg.energy.energy_cost_event
            elif mode_roll < seg.mode_event_share + seg.mode_prize_share:
                cost = cfg.energy.energy_cost_prize
            else:
                cost = cfg.energy.energy_cost_normal

            if energy_pool < cost:
                if seg.paid_energy_share < 0.1:
                    out["free_blocked"] += 1.0
                out["free_desired"] += 1.0
                continue

            energy_pool -= cost
            out["energy_consumed"] += cost

            use_paid = rng.random() < seg.paid_energy_share and paid_purchases > 0
            if use_paid:
                paid_energy_used += cost
            else:
                free_energy_used += cost

            if rng.random() < seg.fraud_rejection_rate:
                continue

            stars = F.compute_stars(
                cfg.coin.base_stars_per_attempt,
                normalized_score_multiplier=0.7 + 0.3 * rng.random(),
            )
            stars_day += stars

            pt = F.league_points_for_attempt(
                completion_points=10.0,
                percentile_key=seg.expected_percentile,
            )
            attempt_points.append(pt)

        out["free_energy"] = free_energy_used
        out["paid_energy"] = paid_energy_used

        trust = cfg.trust_multiplier(seg.trust_tier)
        coins = F.coin_reward_from_stars(
            stars_day,
            cfg.coin.star_rate,
            cfg.coin.daily_coin_cap,
            trust,
            cfg.coin.mode_multiplier,
        )
        if seg.pro_subscriber:
            cap_boost = int(cfg.coin.daily_coin_cap * 1.25)
            coins = min(coins, cap_boost)
        out["coins_minted"] = float(coins)

        cap = cfg.league.daily_league_cap
        if cfg.league.paid_league_cap_equals_free:
            cap = cfg.league.daily_league_cap
        lp = F.daily_league_points(
            attempt_points,
            cap,
            cfg.league.best_attempts_per_game_per_day,
        )
        out["league_points"] = lp

        # Wheel
        if cfg.flags.wheel_enabled:
            max_spins = cfg.wheel.daily_spin_cap + (
                cfg.wheel.pro_extra_spins if seg.pro_subscriber else 0
            )
            if rng.random() < seg.wheel_spin_prob:
                spins = min(max_spins, rng.integers(1, max_spins + 1))
                out["wheel_spins"] = float(spins)
                out["coins_burned"] += spins * cfg.wheel.spin_cost_neurocoin
                ev = F.wheel_expected_value(cfg.wheel.rewards)
                out["wheel_value"] = spins * ev
                out["coins_minted"] += spins * ev * 0.3  # partial coin mint from wheel

        if rng.random() < seg.coin_spend_prob:
            out["coins_burned"] += rng.uniform(5, 25)

        # Developer revenue — paid energy only (doc §13)
        if cfg.flags.developer_revenue_enabled and paid_energy_used > 0:
            dev_rev = F.developer_revenue(
                paid_energy_used,
                net_price_e,
                cfg.revenue.developer_share,
            )
            out["developer_payout"] = dev_rev
            out["paid_energy_revenue"] = paid_energy_used * net_price_e

        return out
