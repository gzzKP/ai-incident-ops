"""Streamlit dashboard displaying the results of the incident pipeline.

The app reads from the SQLite database created by ``run_pipeline.py`` and
renders a handful of simple charts and tables.
"""

import streamlit as st
import sqlite3
import pandas as pd

from ai_incident_ops.config import DB_FILE


st.set_page_config(page_title="AI Incident Ops Dashboard", layout="wide")

st.title("AI Incident Analysis Dashboard")

# Connect to database
conn = sqlite3.connect(str(DB_FILE))

try:
    df = pd.read_sql_query("SELECT * FROM results", conn)
except Exception:
    st.error(f"Unable to query database at {DB_FILE}. Does it exist?")
    st.stop()

if df.empty:
    st.warning("No results yet. Run the pipeline first.")
    st.stop()

# Metrics
total = len(df)
hallucinations = df["hallucination"].sum()
json_errors = df["json_error"].sum()

col1, col2, col3 = st.columns(3)

col1.metric("Incidents Processed", total)
col2.metric("Hallucinations", hallucinations)
col3.metric("JSON Errors", json_errors)

st.divider()

# Incident classification distribution
st.subheader("Incident Classification Distribution")

classification_counts = df["classification"].value_counts()

st.bar_chart(classification_counts)

st.divider()

# Root cause distribution
st.subheader("Root Cause Distribution")

root_counts = df["root_cause"].value_counts()

st.bar_chart(root_counts)

st.divider()

# Results table
st.subheader("Incident Analysis Results")

st.dataframe(df, use_container_width=True)