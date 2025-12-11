import streamlit as st
from app.services.user_service import login_user

def app():
    st.header("Login 🔐")

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        if not username or not password:
            st.warning("Please enter both your username and password.")
            return

        success, msg = login_user(username, password)
        if success:
            st.session_state["username"] = username
            st.success(msg)
            st.experimental_rerun()  # refresh app to redirect to dashboard
        else:
            st.error(msg)
