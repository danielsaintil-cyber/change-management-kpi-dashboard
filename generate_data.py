"""Generate fake change-request sample data for the demo dashboard.

All names, teams, and outcomes are invented. Nothing here comes from a real employer.
"""
import csv
import random
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).parent
random.seed(42)

titles = [t.strip() for t in (ROOT / "data" / "titles.txt").read_text().splitlines() if t.strip()]
teams = ["Infrastructure", "Security", "Applications", "Data & Analytics", "Service Desk", "Network"]
owners = ["A. Carter", "J. Mendez", "S. Patel", "L. Nguyen", "R. Brooks", "M. Osei", "T. Lindqvist", "K. Adeyemi"]
change_types = ["Standard", "Normal", "Emergency"]
risk_weights = {"Low": 0.45, "Medium": 0.35, "High": 0.20}

rows = []
start = date(2026, 9, 1)
for i in range(1, 61):
    ctype = random.choices(change_types, weights=[0.25, 0.60, 0.15])[0]
    risk = random.choices(list(risk_weights), weights=list(risk_weights.values()))[0]
    if ctype == "Emergency":
        risk = "High" if random.random() < 0.7 else "Medium"
    requested = start + timedelta(days=random.randint(0, 90))
    approval_days = 0 if ctype == "Emergency" else random.randint(1, 10 if risk != "High" else 15)
    approved = requested + timedelta(days=approval_days)
    planned = approved + timedelta(days=random.randint(2, 14))
    on_time = random.random() < 0.82
    implemented = planned if on_time else planned + timedelta(days=random.randint(1, 5))
    roll = random.random()
    if roll < 0.08:
        outcome, status = "Rolled Back", "Rolled Back"
    elif roll < 0.12:
        outcome, status = "Failed", "Implemented"
    else:
        outcome, status = "Successful", "Implemented"
    incident = outcome != "Successful" or random.random() < 0.04
    if requested > date(2026, 12, 8):
        status, implemented, outcome = "Scheduled", None, ""
    rows.append({
        "change_id": f"CHG-{1000 + i}",
        "title": titles[(i - 1) % len(titles)],
        "team": random.choice(teams),
        "owner": random.choice(owners),
        "change_type": ctype,
        "risk": risk,
        "requested_date": requested.isoformat(),
        "approved_date": approved.isoformat(),
        "planned_date": planned.isoformat(),
        "implemented_date": implemented.isoformat() if implemented else "",
        "status": status,
        "outcome": outcome,
        "caused_incident": "Yes" if incident else "No",
    })

out = ROOT / "data" / "change_requests.csv"
with out.open("w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
    writer.writeheader()
    writer.writerows(rows)
print(f"Wrote {len(rows)} rows to {out}")
