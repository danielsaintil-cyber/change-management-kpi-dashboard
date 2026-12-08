# Change Management KPI Dashboard (Demo)

A Streamlit dashboard that tracks IT change requests and shows change-management KPIs:
success rate, on-time implementation, rollback rate, emergency change share, approval lead time, and changes that caused incidents.

**All data is synthetic.** Change IDs, owners, teams, and outcomes were generated with a seeded script (`generate_data.py`). Nothing comes from a real employer.

## Run it

```bash
python3 -m venv .venv
.venv/bin/pip install streamlit pandas plotly
.venv/bin/python generate_data.py      # optional: regenerate sample data
.venv/bin/streamlit run app.py
```

Then open http://localhost:8501.

## Files

- `app.py`: dashboard with filters, KPI tiles, charts, and a change register.
- `generate_data.py`: builds 60 sample change requests into `data/change_requests.csv`.
- `data/titles.txt`: sample change titles.

## KPI definitions

| KPI | Definition |
|---|---|
| Success rate | Successful changes / (implemented + rolled back) |
| On-time implementation | Implemented on or before planned date / implemented |
| Rollback rate | Rolled back / (implemented + rolled back) |
| Emergency change share | Emergency changes / all changes |
| Avg approval lead time | Days from request to approval, excluding emergency changes |
| Incident rate | Changes flagged as causing an incident / all changes |
