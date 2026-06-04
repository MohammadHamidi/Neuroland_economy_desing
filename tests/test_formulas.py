"""Unit tests for economy formulas."""

import unittest

from simulation.autotune import apply_recommendations_full, generate_recommendations
from simulation.defaults import default_wheel_rewards, load_scenario
from simulation.formulas import (
    coin_reward_from_stars,
    gross_revenue_monthly,
    wheel_expected_value,
    wheel_sink_ratio,
)
from simulation.simulator import EconomySimulator


class TestFormulas(unittest.TestCase):
    def test_wheel_sink_ratio_doc_example(self):
        rewards = default_wheel_rewards()
        ev = wheel_expected_value(rewards)
        sr = wheel_sink_ratio(ev, 15.0)
        self.assertAlmostEqual(ev, 7.65, places=2)
        self.assertAlmostEqual(sr, 0.51, places=2)

    def test_coin_reward_cap(self):
        c = coin_reward_from_stars(850, 200, 25, 0.7, 1.0)
        self.assertLessEqual(c, 25)

    def test_base_scenario_macro_revenue(self):
        cfg = load_scenario("base")
        gross = gross_revenue_monthly(cfg.mau, cfg.revenue.paying_rate, cfg.revenue.arppu_toman)
        # doc §14.3: ~525M Toman monthly
        self.assertGreater(gross, 400_000_000)
        self.assertLess(gross, 650_000_000)


class TestAutotune(unittest.TestCase):
    def test_generates_recommendations_on_shortage(self):
        cfg = load_scenario("base")
        cfg.energy.daily_free_energy = 2
        cfg.monte_carlo_runs = 10
        cfg.sim_days = 14
        agg = EconomySimulator(cfg).run()
        recs = generate_recommendations(cfg, agg, "user_appeal")
        self.assertGreater(len(recs), 0)
        paths = {r.field_path for r in recs}
        self.assertTrue(
            "energy.daily_free_energy" in paths or "energy.energy_cost_normal" in paths
        )

    def test_apply_changes_config(self):
        cfg = load_scenario("base")
        cfg.energy.daily_free_energy = 5
        recs = generate_recommendations(
            cfg,
            EconomySimulator(cfg).run(),
            "user_appeal",
        )
        if recs:
            tuned = apply_recommendations_full(cfg, recs)
            self.assertNotEqual(tuned.energy.daily_free_energy, cfg.energy.daily_free_energy)


class TestSimulator(unittest.TestCase):
    def test_simulator_runs(self):
        cfg = load_scenario("conservative")
        cfg.monte_carlo_runs = 5
        cfg.sim_days = 7
        agg = EconomySimulator(cfg).run()
        self.assertEqual(agg.n_runs, 5)
        self.assertGreater(agg.mean.energy_consumed, 0)

    def test_zero_paying_developer_low(self):
        cfg = load_scenario("base")
        cfg.revenue.paying_rate = 0.0
        cfg.monte_carlo_runs = 3
        cfg.sim_days = 5
        agg = EconomySimulator(cfg).run()
        self.assertLessEqual(agg.mean.paid_energy_consumed, agg.mean.energy_consumed)


if __name__ == "__main__":
    unittest.main()
