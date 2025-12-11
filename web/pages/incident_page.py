import streamlit as st
from app.data.db import connect_database
from app.data.incidents import insert_incident, get_all_incidents, update_incident_status, delete_incident
import pandas as pd

def app():
    if not st.session_state.get("username"):
        st.warning("⚠️ Please log in first!")
        return

    st.header("📝 Manage Incidents")
    conn = connect_database()

    # ---------- CREATE ----------
    st.subheader("Create New Incident")
    with st.form("create_incident_form"):
        date = st.date_input("Date")
        incident_type = st.text_input("Type")
        severity = st.selectbox("Severity", ["Critical", "High", "Medium", "Low"])
        status = st.selectbox("Status", ["Open", "Investigating", "Resolved", "Closed"])
        description = st.text_area("Description")
        submitted = st.form_submit_button("Create Incident")
        if submitted:
            incident_id = insert_incident(
                conn,
                date.strftime("%Y-%m-%d"),
                incident_type,
                severity,
                status,
                description,
                st.session_state["username"]
            )
            st.success(f"✅ Incident #{incident_id} created")

    # ---------- READ ----------
    st.subheader("All Incidents")
    df = get_all_incidents(conn)
    st.dataframe(df)

    # ---------- UPDATE ----------
    st.subheader("Update Incident Status")
    if not df.empty:
        incident_ids = df["id"].tolist()
        selected_id = st.selectbox("Select Incident ID", incident_ids)
        new_status = st.selectbox("New Status", ["Open", "Investigating", "Resolved", "Closed"])
        if st.button("Update Status"):
            rows = update_incident_status(conn, selected_id, new_status)
            if rows:
                st.success(f"✅ Incident #{selected_id} updated to '{new_status}'")
            else:
                st.error("❌ Update failed")

    # ---------- DELETE ----------
    st.subheader("Delete Incident")
    if not df.empty:
        delete_id = st.selectbox("Select Incident ID to Delete", df["id"].tolist(), key="delete_select")
        if st.button("Delete Incident"):
            rows = delete_incident(conn, delete_id)
            if rows:
                st.success(f"🗑️ Incident #{delete_id} deleted")
            else:
                st.error("❌ Delete failed")

    conn.close()
