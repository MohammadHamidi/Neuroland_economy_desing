"""Simulation results and sustainability flags."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional

import numpy as np


@dataclass
class DailySnapshot:
    day: int
    energy_issued: float = 0.0
    energy_consumed: float = 0.0
    energy_expired: float = 0.0
    coins_minted: float = 0.0
    coins_burned: float = 0.0
    wheel_spins: float = 0.0
    gross_revenue_toman: float = 0.0
    net_revenue_toman: float = 0.0
    cash_liability_toman: float = 0.0
    prize_budget_toman: float = 0.0
    developer_payout_toman: float = 0.0
    league_points_total: float = 0.0
    league_points_paid_share: float = 0.0
    free_blocked_attempts: float = 0.0
    free_attempt_desired: float = 0.0


@dataclass
class SimulationResult:
    """Single Monte Carlo run totals."""
    run_id: int
    days: List[DailySnapshot] = field(default_factory=list)

    # Cumulative ledger totals
    energy_issued: float = 0.0
    energy_consumed: float = 0.0
    energy_expired: float = 0.0
    free_energy_consumed: float = 0.0
    paid_energy_consumed: float = 0.0

    coins_minted: float = 0.0
    coins_burned: float = 0.0
    wheel_spins: int = 0
    wheel_coin_sink: float = 0.0
    wheel_rewards_value: float = 0.0

    gross_revenue_toman: float = 0.0
    net_revenue_toman: float = 0.0
    developer_payout_toman: float = 0.0
    paid_energy_net_revenue_toman: float = 0.0
    cash_liability_toman: float = 0.0
    prize_budget_total_toman: float = 0.0

    league_points_by_segment: Dict[str, float] = field(default_factory=dict)
    league_points_paid_share: float = 0.0
    free_blocked_attempts: float = 0.0
    free_attempt_desired: float = 0.0
    free_blocked_rate: float = 0.0
    farmer_coin_minted: float = 0.0

    coin_inflation_ratio: float = 1.0
    wheel_sink_ratio: float = 0.0
    sink_ratio_healthy: bool = True

    flags: Dict[str, bool] = field(default_factory=dict)
    flag_messages: Dict[str, str] = field(default_factory=dict)


@dataclass
class AggregatedResults:
    """Mean / percentiles across Monte Carlo runs."""
    n_runs: int
    sim_days: int
    mean: SimulationResult
    p10: Dict[str, float]
    p90: Dict[str, float]
    daily_mean: List[DailySnapshot]
    all_flags_rate: Dict[str, float]  # fraction of runs where flag was True
    macro_monthly_gross_toman: float = 0.0
    macro_monthly_net_toman: float = 0.0


def _percentile(vals: List[float], q: float) -> float:
    if not vals:
        return 0.0
    return float(np.percentile(vals, q))


def aggregate_results(results: List[SimulationResult], config: Any) -> AggregatedResults:
    """Combine multiple MC runs into summary statistics."""
    n = len(results)
    if n == 0:
        empty = SimulationResult(run_id=0)
        return AggregatedResults(0, config.sim_days, empty, {}, {}, [], {})

    def collect(attr: str) -> List[float]:
        return [getattr(r, attr) for r in results]

    mean = SimulationResult(run_id=-1)
    numeric_attrs = [
        "energy_issued", "energy_consumed", "energy_expired",
        "free_energy_consumed", "paid_energy_consumed",
        "coins_minted", "coins_burned", "wheel_spins", "wheel_coin_sink",
        "gross_revenue_toman", "net_revenue_toman", "developer_payout_toman",
        "paid_energy_net_revenue_toman", "cash_liability_toman",
        "prize_budget_total_toman", "league_points_paid_share",
        "free_blocked_rate", "farmer_coin_minted", "coin_inflation_ratio",
        "wheel_sink_ratio",
    ]
    for a in numeric_attrs:
        setattr(mean, a, float(np.mean(collect(a))))

    p10 = {a: _percentile(collect(a), 10) for a in numeric_attrs}
    p90 = {a: _percentile(collect(a), 90) for a in numeric_attrs}

    # Daily time series (mean across runs)
    days = config.sim_days
    daily_mean: List[DailySnapshot] = []
    for d in range(days):
        snaps = [r.days[d] for r in results if d < len(r.days)]
        if not snaps:
            continue
        daily_mean.append(
            DailySnapshot(
                day=d,
                energy_issued=float(np.mean([s.energy_issued for s in snaps])),
                energy_consumed=float(np.mean([s.energy_consumed for s in snaps])),
                coins_minted=float(np.mean([s.coins_minted for s in snaps])),
                coins_burned=float(np.mean([s.coins_burned for s in snaps])),
                gross_revenue_toman=float(np.mean([s.gross_revenue_toman for s in snaps])),
                net_revenue_toman=float(np.mean([s.net_revenue_toman for s in snaps])),
                cash_liability_toman=float(np.mean([s.cash_liability_toman for s in snaps])),
                prize_budget_toman=float(np.mean([s.prize_budget_toman for s in snaps])),
                developer_payout_toman=float(np.mean([s.developer_payout_toman for s in snaps])),
            )
        )

    flag_keys = set()
    for r in results:
        flag_keys.update(r.flags.keys())
    all_flags_rate = {
        k: sum(1 for r in results if r.flags.get(k, False)) / n
        for k in flag_keys
    }

    # Mean flags (majority vote)
    mean.flags = {k: all_flags_rate.get(k, 0) > 0.5 for k in flag_keys}
    if results:
        mean.flag_messages = results[0].flag_messages.copy()

    mean.sink_ratio_healthy = (
        config.wheel.sink_ratio_target_min
        <= mean.wheel_sink_ratio
        <= config.wheel.sink_ratio_target_max
    )

    from simulation import formulas as F

    macro_gross = F.gross_revenue_monthly(
        config.mau,
        config.revenue.paying_rate,
        config.revenue.arppu_toman,
    )
    macro_net = F.net_revenue_from_gross(macro_gross, config.fee_stack_rate())

    return AggregatedResults(
        n_runs=n,
        sim_days=days,
        mean=mean,
        p10=p10,
        p90=p90,
        daily_mean=daily_mean,
        all_flags_rate=all_flags_rate,
        macro_monthly_gross_toman=macro_gross,
        macro_monthly_net_toman=macro_net,
    )


def compute_sustainability_flags(result: SimulationResult, config: Any) -> None:
    """Set warning flags on a single run result."""
    flags: Dict[str, bool] = {}
    msgs: Dict[str, str] = {}

    flags["coin_inflation_warning"] = (
        result.coin_inflation_ratio > config.coin_inflation_warning_threshold
    )
    msgs["coin_inflation_warning"] = (
        "NeuroCoin minted exceeds burned beyond safe ratio (doc §15.1)."
    )

    flags["cash_budget_warning"] = (
        result.cash_liability_toman > result.prize_budget_total_toman * 1.01
        and config.prize.cash_prize_enabled
    )
    msgs["cash_budget_warning"] = (
        "Cash liability exceeds prize budget (doc §10.4)."
    )

    dev_limit = config.revenue.developer_share_limit
    flags["developer_payout_warning"] = (
        result.developer_payout_toman
        > result.paid_energy_net_revenue_toman * dev_limit + 1e-6
        and result.paid_energy_net_revenue_toman > 0
    )
    msgs["developer_payout_warning"] = (
        "Developer payout exceeds paid-energy net revenue share limit."
    )

    flags["pay_to_win_warning"] = (
        result.league_points_paid_share > config.pay_to_win_share_threshold
    )
    msgs["pay_to_win_warning"] = (
        "Paid cohorts dominate league point share — check anti-whale caps (doc §7.5)."
    )

    flags["energy_shortage_warning"] = (
        result.free_blocked_rate > config.free_blocked_rate_threshold
    )
    msgs["energy_shortage_warning"] = (
        "Many free users cannot attempt due to energy shortage."
    )

    flags["wheel_sink_warning"] = not (
        config.wheel.sink_ratio_target_min
        <= result.wheel_sink_ratio
        <= config.wheel.sink_ratio_target_max
    )
    msgs["wheel_sink_warning"] = (
        f"Wheel sink ratio outside {config.wheel.sink_ratio_target_min:.0%}–"
        f"{config.wheel.sink_ratio_target_max:.0%} (doc §9.2)."
    )

    farmer_share = (
        result.farmer_coin_minted / result.coins_minted
        if result.coins_minted > 0
        else 0.0
    )
    flags["farming_warning"] = farmer_share > 0.15
    msgs["farming_warning"] = (
        "Abusive farmer cohort mints disproportionate NeuroCoin."
    )

    result.flags = flags
    result.flag_messages = msgs
