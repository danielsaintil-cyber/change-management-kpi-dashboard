"""Change Management KPI dashboard (demo). All data is synthetic."""
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

DATA = Path(__file__).parent / "data" / "change_requests.csv"

st.set_page_config(page_title="Change Management KPIs", layout="wide")


@st.cache_data
def load() -> pd.DataFrame:
    df = pd.read_csv(DATA, parse_dates=["requested_date", "approved_date", "planned_date", "implemented_date"])
    df["approval_days"] = (df["approved_date"] - df["requested_date"]).dt.days
    df["on_time"] = df["implemented_date"] <= df["planned_date"]
    df["month"] = df["requested_date"].dt.to_period("M").astype(str)
    return df


df = load()

st.title("Change Management KPIs")
st.caption("Demo data only. Every change, team, and name is invented for this portfolio project.")

with st.sidebar:
    st.header("Filters")
    teams = st.multiselect("Team", sorted(df["team"].unique()), default=sorted(df["team"].unique()))
    types = st.multiselect("Change type", sorted(df["change_type"].unique()), default=sorted(df["change_type"].unique()))

view = df[df["team"].isin(teams) & df["change_type"].isin(types)]
implemented = view[view["status"].isin(["Implemented", "Rolled Back"])]

if view.empty:
    st.warning("No changes match these filters.")
    st.stop()

total = len(view)
success_rate = (implemented["outcome"] == "Successful").mean() if len(implemented) else 0
rollback_rate = (implemented["outcome"] == "Rolled Back").mean() if len(implemented) else 0
on_time_rate = implemented["on_time"].mean() if len(implemented) else 0
emergency_rate = (view["change_type"] == "Emergency").mean()
avg_approval = view.loc[view["change_type"] != "Emergency", "approval_days"].mean()
incident_rate = (view["caused_incident"] == "Yes").mean()

c1, c2, c3, c4 = st.columns(4)
c1.metric("Changes in view", f"{total}")
c2.metric("Success rate", f"{success_rate:.0%}", help="Implemented changes with outcome Successful / all implemented or rolled back.")
c3.metric("On-time implementation", f"{on_time_rate:.0%}", help="Implemented on or before planned date.")
c4.metric("Rollback rate", f"{rollback_rate:.0%}")

c5, c6, c7 = st.columns(3)
c5.metric("Emergency change share", f"{emergency_rate:.0%}", help="Target: keep low. High share signals poor planning.")
c6.metric("Avg approval lead time (days)", f"{avg_approval:.1f}", help="Requested to approved, excluding emergency changes.")
c7.metric("Changes that caused incidents", f"{incident_rate:.0%}")

left, right = st.columns(2)
with left:
    st.subheader("Changes per month")
    monthly = view.groupby("month").size().reset_index(name="changes")
    st.plotly_chart(px.bar(monthly, x="month", y="changes"), use_container_width=True)
with right:
    st.subheader("Outcomes by team")
    outcomes = implemented.groupby(["team", "outcome"]).size().reset_index(name="count")
    st.plotly_chart(px.bar(outcomes, x="team", y="count", color="outcome", barmode="stack"), use_container_width=True)

left, right = st.columns(2)
with left:
    st.subheader("Risk mix")
    st.plotly_chart(px.pie(view, names="risk", hole=0.4), use_container_width=True)
with right:
    st.subheader("Approval lead time by risk")
    st.plotly_chart(px.box(view[view["change_type"] != "Emergency"], x="risk", y="approval_days"), use_container_width=True)

st.subheader("Change register")
st.dataframe(
    view[["change_id", "title", "team", "owner", "change_type", "risk", "status", "outcome", "planned_date", "implemented_date", "caused_incident"]],
    use_container_width=True,
    hide_index=True,
)
