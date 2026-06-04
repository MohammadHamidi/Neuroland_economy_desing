"""Scenario presets from document.md tables."""

from __future__ import annotations

from copy import deepcopy
from typing import Literal

from simulation.config import (
    CoinConfig,
    EconomyConfig,
    EconomyFlags,
    EnergyConfig,
    LeagueConfig,
    PrizeConfig,
    RevenueConfig,
    WheelConfig,
    WheelReward,
)
from simulation.segments import default_segments_for_dau

ScenarioName = Literal["conservative", "base", "aggressive"]


def default_wheel_rewards() -> list[WheelReward]:
    """Doc §9.3 MVP wheel table."""
    return [
        WheelReward("+1 Energy", 0.25, 10.0),
        WheelReward("+5 NeuroCoin", 0.25, 5.0),
        WheelReward("+10 NeuroCoin", 0.15, 10.0),
        WheelReward("Cosmetic Fragment", 0.15, 8.0),
        WheelReward("Badge / Avatar", 0.10, 12.0),
        WheelReward("Nothing", 0.10, 0.0),
    ]


def _base_config() -> EconomyConfig:
    wheel = WheelConfig(rewards=default_wheel_rewards())
    return EconomyConfig(
        dau=10_000,
        stickiness_multiplier=5.0,
        sim_days=30,
        monte_carlo_runs=100,
        segments=default_segments_for_dau(10_000),
        energy=EnergyConfig(),
        coin=CoinConfig(),
        wheel=wheel,
        league=LeagueConfig(),
        revenue=RevenueConfig(),
        prize=PrizeConfig(cash_prize_enabled=False),
        flags=EconomyFlags(),
    )


SCENARIO_PARAMS: dict[ScenarioName, dict] = {
    "conservative": {
        "dau": 1_000,
        "stickiness_multiplier": 5.0,
        "revenue": RevenueConfig(
            paying_rate=0.01,
            arppu_toman=250_000.0,
        ),
        "coin": CoinConfig(star_rate=300, daily_coin_cap=20, weekly_coin_cap=150),
        "prize": PrizeConfig(prize_ratio=0.05),
        "league": LeagueConfig(daily_league_cap=250),
    },
    "base": {
        "dau": 10_000,
        "stickiness_multiplier": 5.0,
        "revenue": RevenueConfig(
            paying_rate=0.03,
            arppu_toman=350_000.0,
        ),
        "coin": CoinConfig(star_rate=200, daily_coin_cap=30, weekly_coin_cap=200),
        "prize": PrizeConfig(prize_ratio=0.08),
        "league": LeagueConfig(daily_league_cap=300),
    },
    "aggressive": {
        "dau": 50_000,
        "stickiness_multiplier": 5.0,
        "revenue": RevenueConfig(
            paying_rate=0.05,
            arppu_toman=500_000.0,
        ),
        "coin": CoinConfig(star_rate=100, daily_coin_cap=50, weekly_coin_cap=300),
        "prize": PrizeConfig(prize_ratio=0.10),
        "league": LeagueConfig(daily_league_cap=350),
    },
}


def load_scenario(name: ScenarioName) -> EconomyConfig:
    cfg = _base_config()
    params = SCENARIO_PARAMS[name]
    cfg.dau = params["dau"]
    cfg.stickiness_multiplier = params["stickiness_multiplier"]
    cfg.revenue = params["revenue"]
    cfg.coin = params["coin"]
    cfg.prize = params["prize"]
    cfg.league = params["league"]
    cfg.segments = default_segments_for_dau(cfg.dau)
    return cfg


def clone_config(cfg: EconomyConfig) -> EconomyConfig:
    return deepcopy(cfg)
