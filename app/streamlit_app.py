"""
Neuroland Economy Simulator — simplified UI.
Run: streamlit run app/streamlit_app.py
"""

from __future__ import annotations

import sys
from datetime import datetime
from pathlib import Path

import pandas as pd
import plotly.graph_objects as go
import streamlit as st

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from simulation.autotune import (
    TuneGoal,
    apply_recommendations_full,
    generate_recommendations,
)
from simulation.config import EconomyConfig, WheelReward
from simulation.defaults import default_wheel_rewards, load_scenario
from simulation.export import build_export_zip
from simulation.formulas import validate_wheel_probabilities, wheel_expected_value, wheel_sink_ratio
from simulation.i18n import FLAG_LABELS, TUNING_HINTS, label, t
from simulation.segments import default_segments_for_dau
from simulation.simulator import EconomySimulator

SCENARIO_LABELS = {
    "conservative": "conservative",
    "base": "base",
    "aggressive": "aggressive",
}


def init_session():
    defaults = {
        "config": load_scenario("base"),
        "lang": "both",
        "results": None,
        "last_config": None,
        "scenario_name": "base",
        "autotune_goal": "balanced",
        "tune_recommendations": [],
    }
    for k, v in defaults.items():
        if k not in st.session_state:
            st.session_state[k] = v


def bl(key: str) -> str:
    return label(key, st.session_state.lang)


def flag_label(flag_id: str) -> str:
    lang = st.session_state.lang
    entry = FLAG_LABELS.get(flag_id, {"en": flag_id, "fa": flag_id})
    if lang == "fa":
        return entry["fa"]
    if lang == "en":
        return entry["en"]
    return f"{entry['en']} / {entry['fa']}"


def hint_text(flag_id: str) -> str:
    lang = st.session_state.lang
    h = TUNING_HINTS.get(flag_id, {"en": "", "fa": ""})
    if lang == "fa":
        return h["fa"]
    if lang == "en":
        return h["en"]
    return f"{h['en']} / {h['fa']}"


def validate_config(c: EconomyConfig) -> str | None:
    ok, total = validate_wheel_probabilities(c.wheel.rewards)
    if not ok:
        return f"Wheel probabilities must add to 100% (now {total * 100:.1f}%)."
    if c.dau < 1:
        return "DAU must be at least 1."
    return None


def render_sidebar() -> bool:
    """Returns True if Run was clicked."""
    with st.sidebar:
        st.markdown(f"### {t('app_title', st.session_state.lang)}")
        st.caption(t("app_subtitle", st.session_state.lang))

        lang_opts = {"en": "English", "fa": "فارسی", "both": "Both / هر دو"}
        st.session_state.lang = st.selectbox(
            bl("language"),
            ["en", "fa", "both"],
            format_func=lambda x: lang_opts[x],
            index=["en", "fa", "both"].index(st.session_state.lang),
        )

        st.divider()
        scenario = st.selectbox(
            bl("scenario"),
            ["conservative", "base", "aggressive"],
            format_func=lambda x: bl(SCENARIO_LABELS[x]),
            index=["conservative", "base", "aggressive"].index(st.session_state.scenario_name),
        )
        if scenario != st.session_state.scenario_name:
            st.session_state.scenario_name = scenario
            st.session_state.config = load_scenario(scenario)
            st.session_state.results = None

        c: EconomyConfig = st.session_state.config
        c.sim_days = st.selectbox(bl("sim_days"), [7, 14, 30, 60, 90], index=[7, 14, 30, 60, 90].index(c.sim_days) if c.sim_days in [7, 14, 30, 60, 90] else 2)
        c.monte_carlo_runs = st.selectbox(bl("mc_runs"), [20, 50, 100, 200], index=[20, 50, 100, 200].index(c.monte_carlo_runs) if c.monte_carlo_runs in [20, 50, 100, 200] else 2)

        st.divider()
        run = st.button(f"▶ {bl('run_sim')}", type="primary", width="stretch")

        if st.session_state.results is not None and st.session_state.last_config is not None:
            st.divider()
            ts = datetime.now().strftime("%Y%m%d_%H%M")
            zip_bytes = build_export_zip(
                st.session_state.last_config,
                st.session_state.results,
                st.session_state.get("tune_recommendations"),
            )
            st.download_button(
                f"📥 {bl('export_all')}",
                data=zip_bytes,
                file_name=f"neuroland_report_{ts}.zip",
                mime="application/zip",
                type="primary",
                width="stretch",
                help="ZIP includes summary.csv, daily.csv, flags.csv, config.json",
            )

        st.caption(t("disclaimer", st.session_state.lang))

    return run


def render_quick_setup():
    """Essential inputs only."""
    st.subheader(bl("step1"))
    c: EconomyConfig = st.session_state.config

    c1, c2, c3 = st.columns(3)
    with c1:
        c.dau = st.number_input(bl("dau"), min_value=100, max_value=500_000, value=c.dau, step=500)
    with c2:
        c.revenue.paying_rate = st.number_input(
            bl("paying_pct"),
            min_value=0.0,
            max_value=20.0,
            value=c.revenue.paying_rate * 100,
            step=0.5,
        ) / 100.0
    with c3:
        c.revenue.arppu_toman = st.number_input(
            bl("arppu"),
            min_value=10_000,
            max_value=2_000_000,
            value=int(c.revenue.arppu_toman),
            step=10_000,
        )

    # Keep cohort sizes in sync with DAU
    total_seg = sum(s.user_count for s in c.segments)
    if total_seg != c.dau:
        c.segments = default_segments_for_dau(c.dau)

    mau = int(c.mau)
    est_rev = mau * c.revenue.paying_rate * c.revenue.arppu_toman
    st.info(
        f"**{bl('monthly_revenue')}:** ~{est_rev:,.0f} Toman  "
        f"(MAU ≈ {mau:,} = DAU {c.dau:,} × {c.stickiness_multiplier:.0f})"
        if st.session_state.lang != "fa"
        else f"**{bl('monthly_revenue')}:** ~{est_rev:,.0f} تومان  (MAU ≈ {mau:,})"
    )


def render_advanced_settings():
    with st.expander(bl("step2"), expanded=False):
        c: EconomyConfig = st.session_state.config

        tab_e, tab_c, tab_r, tab_l, tab_u = st.tabs(
            ["⚡ Energy", "🪙 Coins & wheel", "💰 Revenue & fees", "🏆 League & prizes", "👥 User groups"]
        )

        with tab_e:
            e = c.energy
            e.daily_free_energy = st.slider("Daily free energy", 1, 20, e.daily_free_energy)
            e.pro_extra_daily_energy = st.slider("Pro bonus energy", 0, 10, e.pro_extra_daily_energy)
            e.energy_cost_normal = st.number_input("Cost: normal attempt", 0.5, 10.0, e.energy_cost_normal, 0.5)
            e.gross_price_per_energy_toman = st.number_input(
                "Price per energy (Toman) — placeholder",
                1000, 200_000, int(e.gross_price_per_energy_toman), 1000,
            )

        with tab_c:
            coin = c.coin
            coin.star_rate = st.slider("Stars needed for 1 coin", 50, 500, coin.star_rate, 10)
            coin.daily_coin_cap = st.slider("Max coins earned per day", 5, 80, coin.daily_coin_cap)
            w = c.wheel
            w.spin_cost_neurocoin = st.number_input("Wheel spin cost (coins)", 1.0, 50.0, w.spin_cost_neurocoin)
            w.daily_spin_cap = st.slider("Max spins per day", 1, 15, w.daily_spin_cap)
            if st.checkbox("Edit wheel table", False):
                df = pd.DataFrame([{"reward": r.name, "chance_%": r.probability * 100, "value": r.internal_value} for r in w.rewards])
                edited = st.data_editor(df, width="stretch")
                w.rewards = [
                    WheelReward(str(row["reward"]), float(row["chance_%"]) / 100, float(row["value"]))
                    for _, row in edited.iterrows()
                ]
            ev = wheel_expected_value(w.rewards)
            st.caption(f"Wheel sink ratio: **{wheel_sink_ratio(ev, w.spin_cost_neurocoin):.0%}** (target 45–70%)")

        with tab_r:
            r = c.revenue
            r.payment_fee_rate = st.slider("Payment fee %", 0.0, 15.0, r.payment_fee_rate * 100, 0.5) / 100
            r.developer_share = st.slider("Developer share %", 0.0, 50.0, r.developer_share * 100, 1.0) / 100
            c.prize.prize_ratio = st.slider("Prize budget % of net revenue", 0.0, 20.0, c.prize.prize_ratio * 100, 0.5) / 100

        with tab_l:
            c.league.daily_league_cap = st.slider("Daily league point cap", 100, 500, c.league.daily_league_cap)
            c.league.paid_league_cap_equals_free = st.checkbox("Same cap for free & paid users", c.league.paid_league_cap_equals_free)
            c.prize.cash_prize_enabled = st.checkbox("Cash prizes on", c.prize.cash_prize_enabled)
            c.flags.cash_prize_enabled = c.prize.cash_prize_enabled

        with tab_u:
            if st.button("Reset groups to default split"):
                c.segments = default_segments_for_dau(c.dau)
            for i, seg in enumerate(c.segments):
                col_a, col_b = st.columns([2, 1])
                with col_a:
                    st.markdown(f"**{seg.name_en}** — {seg.name_fa}")
                with col_b:
                    seg.user_count = st.number_input("Users", 0, c.dau, seg.user_count, key=f"u_{i}", label_visibility="collapsed")
                seg.daily_login_prob = st.slider("Login chance", 0.0, 1.0, seg.daily_login_prob, 0.05, key=f"l_{i}")
                seg.attempts_mean = st.slider("Attempts per day", 0.0, 15.0, seg.attempts_mean, 0.5, key=f"a_{i}")


def _refresh_tune_recommendations(agg) -> None:
    goal: TuneGoal = st.session_state.autotune_goal
    cfg = st.session_state.last_config or st.session_state.config
    st.session_state.tune_recommendations = generate_recommendations(cfg, agg, goal)


def render_autotune(agg) -> None:
    """Auto-tune block shown after each simulation."""
    lang = st.session_state.lang
    st.markdown(f"#### 🔧 {bl('autotune_title')}")
    st.caption(bl("autotune_help"))

    goal_options: list[TuneGoal] = ["balanced", "revenue", "user_appeal", "sustainability"]
    goal_labels = {
        "balanced": bl("goal_balanced"),
        "revenue": bl("goal_revenue"),
        "user_appeal": bl("goal_appeal"),
        "sustainability": bl("goal_sustainability"),
    }
    def _on_goal_change():
        if st.session_state.results is not None:
            _refresh_tune_recommendations(st.session_state.results)

    if st.session_state.autotune_goal not in goal_options:
        st.session_state.autotune_goal = "balanced"

    st.radio(
        bl("autotune_goal"),
        goal_options,
        format_func=lambda g: goal_labels[g],
        horizontal=True,
        key="autotune_goal",
        on_change=_on_goal_change,
    )

    recs = st.session_state.tune_recommendations
    if not recs:
        st.success(bl("autotune_none"))
        return

    rows = []
    for r in recs:
        reason = r.reason_en if lang == "en" else r.reason_fa if lang == "fa" else f"{r.reason_en} / {r.reason_fa}"
        label_txt = r.label_en if lang == "en" else r.label_fa if lang == "fa" else f"{r.label_en} / {r.label_fa}"
        rows.append({
            "Setting": label_txt,
            "Now": r.current_value,
            "Suggested": r.suggested_value,
            "Why": reason,
        })
    st.dataframe(pd.DataFrame(rows), width="stretch", hide_index=True)

    c_apply, c_rerun = st.columns(2)
    with c_apply:
        if st.button(bl("autotune_apply_only"), width="stretch"):
            tuned = apply_recommendations_full(
                st.session_state.config,
                recs,
            )
            st.session_state.config = tuned
            st.success("Settings updated. Run simulation again to see new results.")
            st.rerun()
    with c_rerun:
        if st.button(bl("autotune_apply"), type="primary", width="stretch"):
            tuned = apply_recommendations_full(st.session_state.config, recs)
            st.session_state.config = tuned
            err = validate_config(tuned)
            if err:
                st.error(err)
                return
            with st.spinner("Re-running with tuned settings…"):
                new_agg = EconomySimulator(tuned).run()
                st.session_state.results = new_agg
                st.session_state.last_config = tuned
                st.session_state.tune_recommendations = generate_recommendations(
                    tuned, new_agg, st.session_state.autotune_goal
                )
            st.rerun()


def render_results():
    agg = st.session_state.results
    if agg is None:
        st.subheader(bl("step3"))
        st.info(bl("no_results"))
        return

    m = agg.mean
    warnings = [k for k, v in m.flags.items() if v]
    healthy = len(warnings) == 0

    st.subheader(bl("step3"))

    # Status banner
    if healthy:
        st.success(f"✅ {bl('status_healthy')}")
    else:
        st.warning(f"⚠️ {bl('status_warning')} — {len(warnings)} {bl('warnings_count').lower() if st.session_state.lang == 'en' else ''}")

    # Top KPIs — plain language
    pf = 30.0 / max(agg.sim_days, 1)
    k1, k2, k3, k4 = st.columns(4)
    k1.metric(bl("monthly_revenue"), f"{agg.macro_monthly_gross_toman:,.0f}", help="MAU × payers × ARPPU")
    k2.metric(bl("coin_health"), f"{m.coin_inflation_ratio:.2f}", help="<1.2 is healthy")
    k3.metric(bl("wheel_health"), f"{m.wheel_sink_ratio:.0%}")
    k4.metric(bl("warnings_count"), str(len(warnings)))

    # One-click export (main area — visible without scrolling sidebar)
    if st.session_state.last_config:
        ts = datetime.now().strftime("%Y%m%d_%H%M")
        zip_bytes = build_export_zip(
            st.session_state.last_config,
            agg,
            st.session_state.get("tune_recommendations"),
        )
        st.download_button(
            f"📥 {bl('export_all')}",
            data=zip_bytes,
            file_name=f"neuroland_report_{ts}.zip",
            mime="application/zip",
            type="primary",
            help="summary.csv + daily.csv + flags.csv + config.json",
        )

    render_autotune(agg)

    # Health checks — simple list
    st.markdown("#### Health checks / بررسی سلامت")
    for flag_id in sorted(m.flags.keys()):
        active = m.flags[flag_id]
        rate = agg.all_flags_rate.get(flag_id, 0.0)
        icon = "🔴" if active else "🟢"
        title = flag_label(flag_id)
        if active:
            st.markdown(f"{icon} **{title}** — {hint_text(flag_id)}")
        else:
            st.markdown(f"{icon} {title}")

    with st.expander(bl("show_charts"), expanded=False):
        if agg.daily_mean:
            days = [s.day for s in agg.daily_mean]
            fig = go.Figure()
            fig.add_trace(go.Scatter(x=days, y=[s.coins_minted for s in agg.daily_mean], name="Coins in"))
            fig.add_trace(go.Scatter(x=days, y=[s.coins_burned for s in agg.daily_mean], name="Coins out"))
            fig.update_layout(title="NeuroCoin per day", height=300, margin=dict(t=40))
            st.plotly_chart(fig, width="stretch")

            fig2 = go.Figure()
            fig2.add_trace(go.Scatter(x=days, y=[s.net_revenue_toman for s in agg.daily_mean], name="Net revenue"))
            fig2.add_trace(go.Scatter(x=days, y=[s.prize_budget_toman for s in agg.daily_mean], name="Prize budget"))
            fig2.update_layout(title="Revenue vs prize budget per day", height=300, margin=dict(t=40))
            st.plotly_chart(fig2, width="stretch")

    with st.expander(bl("show_details"), expanded=False):
        period_net = m.net_revenue_toman * pf
        details = pd.DataFrame(
            {
                "Item": [
                    "Monthly revenue (model)",
                    "Net revenue (simulated period)",
                    "Developer payouts",
                    "Prize budget used",
                    "Energy used",
                    "Coins created",
                    "Coins destroyed",
                    "Free users blocked (no energy)",
                ],
                "Value": [
                    f"{agg.macro_monthly_gross_toman:,.0f} Toman",
                    f"{period_net:,.0f} Toman",
                    f"{m.developer_payout_toman:,.0f} Toman",
                    f"{m.prize_budget_total_toman:,.0f} Toman",
                    f"{m.energy_consumed:,.0f}",
                    f"{m.coins_minted:,.0f}",
                    f"{m.coins_burned:,.0f}",
                    f"{m.free_blocked_rate:.0%}",
                ],
            },
            dtype="string",
        )
        st.dataframe(details, width="stretch", hide_index=True)


def main():
    st.set_page_config(page_title="Neuroland Economy", layout="wide", initial_sidebar_state="expanded")
    init_session()

    run_clicked = render_sidebar()

    render_quick_setup()
    render_advanced_settings()
    st.divider()
    render_results()

    if run_clicked:
        c: EconomyConfig = st.session_state.config
        err = validate_config(c)
        if err:
            st.error(err)
            return
        with st.spinner("Running…"):
            progress = st.progress(0.0)

            def on_prog(p):
                progress.progress(min(1.0, p))

            agg = EconomySimulator(c).run(progress_callback=on_prog)
            st.session_state.results = agg
            st.session_state.last_config = c
            st.session_state.tune_recommendations = generate_recommendations(
                c, agg, st.session_state.autotune_goal
            )
        st.rerun()


if __name__ == "__main__":
    main()
