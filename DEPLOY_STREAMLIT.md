# Deploy on Streamlit Community Cloud

[share.streamlit.io](https://share.streamlit.io)

## Repository layout (required)

```text
Neuroland_economy_desing/
├── streamlit_app.py      ← Main entry (Cloud default)
├── requirements.txt      ← Python deps (repo root)
├── simulation/           ← Economy engine
├── app/
│   └── streamlit_app.py  ← UI implementation
├── .streamlit/
│   └── config.toml       ← Theme (optional)
└── .gitignore
```

## Steps

1. Push this repo to **GitHub** (public repo, or private with Streamlit access).
2. Go to [share.streamlit.io](https://share.streamlit.io) → **Create app**.
3. Connect your GitHub account and select the repository.
4. Set deployment options:
   - **Branch:** `main` (or your default branch)
   - **Main file path:** `streamlit_app.py`
   - **App URL:** choose a subdomain (e.g. `neuroland-economy`)
5. Click **Deploy**. Cloud installs `requirements.txt` automatically.

## Local run (same entry as Cloud)

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
streamlit run streamlit_app.py
```

## Notes

- Do **not** commit `.venv/` or `.streamlit/secrets.toml` (see `.gitignore`).
- No API keys are required for this app.
- If deploy fails on import, confirm `simulation/` and `app/` are in the repo.
- Monte Carlo runs use CPU; on free tier keep **Monte Carlo runs ≤ 100** for reasonable load times.

## Troubleshooting

| Issue | Fix |
|-------|-----|
| `ModuleNotFoundError: simulation` | Ensure repo root contains `simulation/` package |
| Slow cold start | Reduce default MC runs in UI or use smaller DAU for demos |
| Wrong app file | Main file must be `streamlit_app.py` at root, not only `app/streamlit_app.py` |
