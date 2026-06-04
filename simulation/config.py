"""Configurable economy parameters — all critical values exposed."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import List, Optional


@dataclass
class WheelReward:
    """Single wheel outcome (doc §9.3)."""
    name: str
    probability: float
    internal_value: float  # NeuroCoin-equivalent value for EV


@dataclass
class EnergyConfig:
    daily_free_energy: int = 8
    pro_extra_daily_energy: int = 4
    energy_cost_normal: float = 1.0
    energy_cost_prize: float = 1.5
    energy_cost_event: float = 3.0
    free_energy_expires_daily: bool = True
    # Placeholder — replace with real product data (doc §1377)
    gross_price_per_energy_toman: float = 35_000.0
    payment_fee_per_energy_rate: float = 0.03
    bonus_energy_daily_grant: float = 0.0


@dataclass
class CoinConfig:
    star_rate: int = 200  # stars per 1 NeuroCoin (doc §8.4 Base)
    daily_coin_cap: int = 30
    weekly_coin_cap: int = 200
    trust_verified: float = 1.0
    trust_new_user: float = 0.7
    trust_suspicious: float = 0.0
    mode_multiplier: float = 1.0
    base_stars_per_attempt: int = 96  # illustrative from doc §6.3


@dataclass
class WheelConfig:
    spin_cost_neurocoin: float = 15.0
    daily_spin_cap: int = 5
    pro_extra_spins: int = 1
    rewards: List[WheelReward] = field(default_factory=list)
    sink_ratio_target_min: float = 0.45
    sink_ratio_target_max: float = 0.70


@dataclass
class LeagueConfig:
    daily_league_cap: int = 300
    weekly_league_cap: int = 1800
    best_attempts_per_game_per_day: int = 3
    paid_league_cap_equals_free: bool = True
    max_prize_eligible_attempts_per_day: int = 8


@dataclass
class RevenueConfig:
    paying_rate: float = 0.03
    arppu_toman: float = 350_000.0
    payment_fee_rate: float = 0.03
    refund_reserve_rate: float = 0.02
    infra_support_rate: float = 0.10
    fraud_reserve_rate: float = 0.03
    developer_share: float = 0.30
    developer_share_limit: float = 0.35
    pro_subscription_price_toman: float = 199_000.0  # placeholder
    pro_subscription_rate: float = 0.005  # fraction of DAU on Pro


@dataclass
class PrizeConfig:
    prize_ratio: float = 0.08  # of net revenue (doc §10.3 Base)
    fixed_prize_budget_toman: Optional[float] = None
    cash_prize_enabled: bool = False
    wheel_cash_disabled_minors: bool = True
    league_cash_share: float = 0.0  # MVP: league without cash for minors


@dataclass
class EconomyFlags:
    minor_mode_enabled: bool = True
    cash_prize_enabled: bool = False
    wheel_enabled: bool = True
    developer_revenue_enabled: bool = True


@dataclass
class UserSegmentConfig:
    """Cohort behavioral profile for Monte Carlo."""
    id: str
    name_en: str
    name_fa: str
    user_count: int
    daily_login_prob: float
    attempts_mean: float
    attempts_std: float = 1.0
    purchase_prob: float = 0.0
    avg_spend_toman: float = 0.0
    paid_energy_share: float = 0.0  # share of attempts using paid energy
    pro_subscriber: bool = False
    expected_percentile: str = "valid_completion"  # league table key
    trust_tier: str = "verified"  # verified | new_user | suspicious
    fraud_rejection_rate: float = 0.02
    wheel_spin_prob: float = 0.5  # P(spin | active day)
    coin_spend_prob: float = 0.3
    mode_normal_share: float = 0.85
    mode_prize_share: float = 0.10
    mode_event_share: float = 0.05


@dataclass
class EconomyConfig:
    """Top-level simulation configuration."""
    dau: int = 10_000
    stickiness_multiplier: float = 5.0
    sim_days: int = 30
    monte_carlo_runs: int = 100
    random_seed: Optional[int] = 42

    segments: List[UserSegmentConfig] = field(default_factory=list)
    energy: EnergyConfig = field(default_factory=EnergyConfig)
    coin: CoinConfig = field(default_factory=CoinConfig)
    wheel: WheelConfig = field(default_factory=WheelConfig)
    league: LeagueConfig = field(default_factory=LeagueConfig)
    revenue: RevenueConfig = field(default_factory=RevenueConfig)
    prize: PrizeConfig = field(default_factory=PrizeConfig)
    flags: EconomyFlags = field(default_factory=EconomyFlags)

    # Sustainability thresholds
    coin_inflation_warning_threshold: float = 1.25
    pay_to_win_share_threshold: float = 0.65
    free_blocked_rate_threshold: float = 0.25
    daily_churn_rate: float = 0.0  # placeholder

    @property
    def mau(self) -> float:
        return self.dau * self.stickiness_multiplier

    def fee_stack_rate(self) -> float:
        r = self.revenue
        return (
            r.payment_fee_rate
            + r.refund_reserve_rate
            + r.infra_support_rate
            + r.fraud_reserve_rate
        )

    def trust_multiplier(self, tier: str) -> float:
        c = self.coin
        if tier == "new_user":
            return c.trust_new_user
        if tier == "suspicious":
            return c.trust_suspicious
        return c.trust_verified
