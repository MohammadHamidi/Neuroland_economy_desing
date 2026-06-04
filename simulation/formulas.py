"""Pure economic formulas from document.md — no side effects."""

from __future__ import annotations

import math
from typing import List, Sequence, Tuple

from simulation.config import WheelReward

# League percentile points (doc §7.3)
PERCENTILE_POINTS = {
    "valid_completion": 10,
    "top_50": 20,
    "top_25": 35,
    "top_10": 50,
    "top_5": 75,
    "top_1": 100,
}


def energy_cost(
    base_cost: float,
    mode_multiplier: float = 1.0,
    prize_multiplier: float = 1.0,
    event_multiplier: float = 1.0,
    difficulty_multiplier: float = 1.0,
) -> float:
    """Doc §4.3: EnergyCost(g,m) = BaseCost × Mode × Prize × Event × Difficulty."""
    return (
        base_cost
        * mode_multiplier
        * prize_multiplier
        * event_multiplier
        * difficulty_multiplier
    )


def clamp(value: float, lo: float = 0.0, hi: float = 1.0) -> float:
    return max(lo, min(hi, value))


def normalized_score(
    score: float,
    min_expected: float,
    max_expected: float,
) -> float:
    """Doc §6.2."""
    if max_expected <= min_expected:
        return 0.0
    raw = (score - min_expected) / (max_expected - min_expected)
    return clamp(raw)


def compute_stars(
    base_stars: float,
    completion_multiplier: float = 1.0,
    normalized_score_multiplier: float = 0.8,
    difficulty_multiplier: float = 1.0,
) -> int:
    """Doc §6.3."""
    return int(
        math.floor(
            base_stars
            * completion_multiplier
            * normalized_score_multiplier
            * difficulty_multiplier
        )
    )


def league_points_for_attempt(
    completion_points: float,
    percentile_key: str,
    difficulty_bonus: float = 0.0,
    streak_bonus: float = 0.0,
    penalty_points: float = 0.0,
) -> float:
    """Doc §7.2 — simplified per attempt."""
    pct = PERCENTILE_POINTS.get(percentile_key, 10)
    return completion_points + pct + difficulty_bonus + streak_bonus - penalty_points


def daily_league_points(
    attempt_points: Sequence[float],
    daily_cap: int,
    best_n: int = 3,
) -> float:
    """Doc §7.4: min(sum(best N), cap)."""
    sorted_pts = sorted(attempt_points, reverse=True)
    total = sum(sorted_pts[:best_n])
    return min(total, daily_cap)


def coin_reward_from_stars(
    eligible_stars: int,
    star_rate: int,
    daily_cap: int,
    trust_multiplier: float,
    mode_multiplier: float = 1.0,
) -> int:
    """Doc §8.3 — floor at end."""
    if star_rate <= 0:
        return 0
    raw = math.floor(eligible_stars / star_rate) * trust_multiplier * mode_multiplier
    return int(min(daily_cap, math.floor(raw)))


def wheel_expected_value(rewards: Sequence[WheelReward]) -> float:
    """Doc §9.2: EV_spin = Σ(P_i × V_i)."""
    return sum(r.probability * r.internal_value for r in rewards)


def wheel_sink_ratio(ev_spin: float, spin_cost: float) -> float:
    """Doc §9.2: SinkRatio = EV / SpinCost."""
    if spin_cost <= 0:
        return 0.0
    return ev_spin / spin_cost


def prize_pool(
    net_revenue: float,
    prize_ratio: float,
    fixed_budget: float | None = None,
) -> float:
    """Doc §10.2."""
    dynamic = net_revenue * prize_ratio
    if fixed_budget is not None:
        return min(fixed_budget, dynamic)
    return dynamic


def net_price_per_energy(
    gross_price: float,
    payment_fee_rate: float,
    tax_gateway_rate: float = 0.0,
    refund_reserve_rate: float = 0.0,
) -> float:
    """Doc §13.3 simplified."""
    return gross_price * (1.0 - payment_fee_rate - tax_gateway_rate - refund_reserve_rate)


def developer_revenue(
    paid_energy_consumed: float,
    net_price_per_energy_unit: float,
    developer_share: float,
) -> float:
    """Doc §13.2 — paid energy only."""
    return paid_energy_consumed * net_price_per_energy_unit * developer_share


def gross_revenue_monthly(mau: float, paying_rate: float, arppu: float) -> float:
    """Doc §14.2."""
    return mau * paying_rate * arppu


def net_revenue_from_gross(gross: float, fee_stack_rate: float) -> float:
    """Doc §14.4."""
    return gross * (1.0 - fee_stack_rate)


def coin_inflation_ratio(coins_issued: float, coins_spent: float) -> float:
    """Doc §15.1."""
    if coins_spent <= 0:
        return float("inf") if coins_issued > 0 else 1.0
    return coins_issued / coins_spent


def interpret_inflation_ratio(ratio: float) -> str:
    if ratio < 0.8:
        return "too_tight"
    if ratio <= 1.2:
        return "healthy"
    if ratio <= 1.5:
        return "moderate_inflation"
    return "dangerous"


def total_cash_liability(
    pending: float,
    approved: float,
    withdrawal_requested: float,
    unpaid_developer: float = 0.0,
) -> float:
    """Doc §10.4."""
    return pending + approved + withdrawal_requested + unpaid_developer


def validate_wheel_probabilities(rewards: Sequence[WheelReward], tol: float = 1e-6) -> Tuple[bool, float]:
    total = sum(r.probability for r in rewards)
    return abs(total - 1.0) <= tol, total
