import streamlit as st
import pandas as pd

st.title("Job Auto Apply Dashboard")

jobs_df = pd.read_csv("data/jobs.csv")
applied_df = pd.read_csv("data/applied_jobs.csv")

col1, col2 = st.columns(2)

with col1:
    st.metric("Jobs Extracted", len(jobs_df))

with col2:
    st.metric("Applications Logged", len(applied_df))

st.subheader("Application Status")

status_counts = applied_df["status"].value_counts()

st.bar_chart(status_counts)

st.subheader("Recent Applications")

st.dataframe(applied_df.tail(10))