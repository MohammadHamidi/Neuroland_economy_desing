# Neuroland Economy Simulator

Decision-support Monte Carlo model based on [document.md](document.md). **Not** production backend code or a guaranteed financial forecast.

## Install

```bash
cd /Users/macbook_1/Desktop/Neuroland_economy_desing
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Run Streamlit

```bash
streamlit run streamlit_app.py
```

**Streamlit Cloud:** see [DEPLOY_STREAMLIT.md](DEPLOY_STREAMLIT.md) — main file `streamlit_app.py` at repo root.

### Simple workflow

1. **Sidebar** — Pick scenario (Conservative / Base / Aggressive), days, and Monte Carlo runs.
2. **Quick setup** — Set DAU, paying %, and ARPPU; estimated monthly revenue updates live.
3. **Run simulation** — Green button in the sidebar.
4. **Results** — Status banner, 4 key numbers, health checks in plain language.
5. **Auto-tune** — After each run, review suggestions by goal (balanced / revenue / appeal / sustainability), then **Apply & re-run**.
6. **One-click export** — **Download full report (ZIP)** (includes `autotune.csv` when suggestions exist).

Advanced knobs (energy, wheel, cohorts) are under **Advanced settings (optional)**.

## Run tests

```bash
python -m unittest tests/test_formulas.py -v
```

## Quick script (no UI)

```python
from simulation.defaults import load_scenario
from simulation.simulator import EconomySimulator

cfg = load_scenario("base")
cfg.monte_carlo_runs = 50
agg = EconomySimulator(cfg).run()
print("Macro monthly gross (Toman):", agg.macro_monthly_gross_toman)
print("Coin inflation ratio:", agg.mean.coin_inflation_ratio)
print("Flags:", agg.mean.flags)
```

## What it tests

| Area | Metrics |
|------|---------|
| Energy | Issued, consumed, free vs paid |
| NeuroCoin | Minted, burned, inflation ratio |
| Wheel | EV, sink ratio (target 45–70%) |
| Revenue | Cohort purchases + macro MAU×ARPPU |
| Prizes | Budget vs cash liability |
| Fairness | Paid league share, free energy shortage |
| Abuse | Farmer coin share |

## Scenarios

- **Conservative**: DAU 1k, 1% paying, 250k ARPPU  
- **Base**: DAU 10k, 3% paying, 350k ARPPU (~525M Toman/mo gross per doc §14.3)  
- **Aggressive**: DAU 50k, 5% paying, 500k ARPPU  

## Placeholders (replace with product data)

- `gross_price_per_energy_toman`
- `pro_subscription_price_toman`
- Cohort behavioral probabilities
- Daily churn (default 0)

## Interpretation

| Coin inflation ratio | Meaning (doc §15.1) |
|---------------------|---------------------|
| &lt; 0.8 | Too tight |
| 0.8 – 1.2 | Healthy |
| 1.2 – 1.5 | Moderate inflation |
| &gt; 1.5 | Dangerous |

Red sustainability flags in the app include tuning hints (EN/FA).

## Project layout

```
simulation/     Core config, formulas, simulator, metrics, i18n
app/            Streamlit UI
tests/          Formula and smoke tests
```
