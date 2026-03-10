import streamlit as st
import sqlite3
import pandas as pd

st.set_page_config(page_title="AI Incident Ops Dashboard", layout="wide")

st.title("AI Incident Analysis Dashboard")

# Connect to database
conn = sqlite3.connect("incidents.db")

df = pd.read_sql_query("SELECT * FROM results", conn)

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