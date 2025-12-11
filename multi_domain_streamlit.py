# multi_domain_streamlit.py
import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# App imports
from app.services.database_manager import DatabaseManager
from app.services.auth_manager import AuthManager
from app.services.ai_assistant import AIAssistant
from app.models.user import User
from app.models.security_incidents import SecurityIncident
from app.models.it_tickets import ITTicket
from app.models.datasets import Dataset

# Initialize DB and services
db = DatabaseManager("app/database/platform.db")
auth = AuthManager(db)
ai = AIAssistant(system_prompt="You are a helpful AI assistant for Multi-Domain Intelligence Platform.")

# ---------------------------
# Authentication Section
# ---------------------------
st.title("Multi-Domain Intelligence Platform")

action = st.selectbox("Choose action", ["Login", "Register"])

if action == "Register":
    new_user = st.text_input("New Username")
    new_pass = st.text_input("New Password", type="password")
    role = st.selectbox("Role", ["user", "admin"])

    if st.button("Register"):
        try:
            auth.register_user(new_user, new_pass, role)
            st.success(f"User {new_user} registered!")
        except Exception as e:
            st.error(f"Error: {e}")

elif action == "Login":
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        user = auth.login_user(username, password)
        if user is None:
            st.error("Login failed. Check credentials.")
        else:
            st.success(f"Login successful! Welcome, {user.get_username()} ({user.get_role()})")

            # ---------------------------
            # Domain Pages
            # ---------------------------

            domain = st.selectbox("Select domain", ["Cybersecurity", "IT Operations", "Data Science", "AI Assistant"])

            # ---------------------------
            # Cybersecurity Page
            # ---------------------------
            if domain == "Cybersecurity":
                st.subheader("Security Incidents Overview")
                rows = db.fetch_all("SELECT id, incident_type, severity, status, description FROM security_incidents")
                incidents = [SecurityIncident(*row) for row in rows]

                df = pd.DataFrame([{
                    "ID": inc.get_id(),
                    "Type": inc.get_severity(),
                    "Status": inc.get_status(),
                    "Severity Level": inc.get_severity_level()
                } for inc in incidents])

                st.dataframe(df)

                if not df.empty:
                    st.bar_chart(df["Severity Level"])

            # ---------------------------
            # IT Operations Page
            # ---------------------------
            elif domain == "IT Operations":
                st.subheader("IT Tickets Overview")
                rows = db.fetch_all("SELECT id, title, priority, status, assigned_to FROM it_tickets")
                tickets = [ITTicket(*row) for row in rows]

                df = pd.DataFrame([{
                    "ID": t.get_id(),
                    "Title": t.get_title(),
                    "Priority": t.get_priority(),
                    "Status": t.get_status(),
                    "Assigned To": t.get_assigned_to()
                } for t in tickets])

                st.dataframe(df)

                if not df.empty:
                    sns.countplot(x="Priority", data=df)
                    st.pyplot(plt.gcf())
                    plt.clf()

            # ---------------------------
            # Data Science Page
            # ---------------------------
            elif domain == "Data Science":
                st.subheader("Datasets Overview")
                rows = db.fetch_all("SELECT id, name, size_bytes, rows, source FROM datasets")
                datasets = [Dataset(*row) for row in rows]

                df = pd.DataFrame([{
                    "ID": ds.get_id(),
                    "Name": ds.get_name(),
                    "Size MB": ds.calculate_size_mb(),
                    "Rows": ds.get_rows(),
                    "Source": ds.get_source()
                } for ds in datasets])

                st.dataframe(df)
                if not df.empty:
                    st.bar_chart(df["Size MB"])

            # ---------------------------
            # AI Assistant Page
            # ---------------------------
            elif domain == "AI Assistant":
                st.subheader("Ask the AI")
                query = st.text_area("Enter your question")
                if st.button("Send"):
                    response = ai.send_message(query)
                    st.text_area("AI Response", value=response, height=200)
