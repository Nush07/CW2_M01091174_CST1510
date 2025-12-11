import streamlit as st
from app.data.users import validate_user

def app():
    st.title("🔑 Login")

    if st.session_state.get("username"):
        st.success(f"Already logged in as {st.session_state['username']}")
        return

    with st.form("login_form"):
        username = st.text_input("Username")
        password = st.text_input("Password", type="password")
        submitted = st.form_submit_button("Login")

        if submitted:
            if validate_user(username, password):
                st.session_state["username"] = username
                st.success(f"✅ Logged in as {username}")
                st.experimental_rerun()  # reload app to show sidebar
            else:
                st.error("❌ Invalid username or password")
