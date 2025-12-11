import streamlit as st
import pandas as pd
from app.data.db import connect_database
from app.data.incidents import get_all_incidents

# -------------------------------
# Simple login check for demo
# -------------------------------
def check_login():
    if "username" not in st.session_state or not st.session_state["username"]:
        st.warning("⚠️ Please log in first!")
        return False
    return True

# -------------------------------
# Dashboard
# -------------------------------
def show_dashboard():
    st.header("📊 Cyber Incident Dashboard")
    st.write(f"Welcome, {st.session_state['username']}!")

    # Connect to database
    conn = connect_database()
    df = get_all_incidents(conn)
    conn.close()

    # Show all incidents
    st.subheader("All Incidents")
    if df.empty:
        st.info("No incidents yet!")
    else:
        st.dataframe(df)

    # Simple stats
    st.subheader("Incident Counts by Type")
    if not df.empty:
        counts = df['incident_type'].value_counts()
        st.bar_chart(counts)

# -------------------------------
# Main App
# -------------------------------
def app():
    st.title("💻 Cyber Intelligence Platform")

    if not check_login():
        return

    show_dashboard()
