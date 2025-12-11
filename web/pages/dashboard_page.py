import streamlit as st
from app.data.incidents import get_all_incidents
from app.data.db import connect_database
import pandas as pd

def app():
    if not st.session_state.get("username"):
        st.warning("⚠️ Please log in first!")
        return

    st.title("📊 Dashboard")
    conn = connect_database()

    st.subheader("Recent Incidents")
    df = get_all_incidents(conn)
    if df.empty:
        st.info("No incidents recorded yet.")
    else:
        # Show only last 5 incidents
        st.dataframe(df.head(5))

        # Count by severity
        severity_counts = df["severity"].value_counts()
        st.bar_chart(severity_counts)

        # Count by status
        status_counts = df["status"].value_counts()
        st.bar_chart(status_counts)

    conn.close()
