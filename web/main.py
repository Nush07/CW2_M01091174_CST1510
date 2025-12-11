import streamlit as st
from CW2_M01091174_CST1510.web.pages.login_page import login_page, dashboard_page, incidents_page

def main():
    st.set_page_config(page_title="Intelligence Platform", layout="wide")
    st.title("✮ Multi-Domain Intelligence Platform ✮")

    # --- Session Management ---
    if "username" not in st.session_state:
        st.session_state["username"] = None

    # --- Sidebar Navigation ---
    st.sidebar.title("Navigation")

    if st.session_state["username"]:
        st.sidebar.write(f"👋 Welcome, {st.session_state['username']}!")
        page = st.sidebar.radio(
            "Go to",
            ("Dashboard", "Incidents", "Logout")
        )
    else:
        page = "Login"

    # --- Page Routing ---
    if page == "Login":
        login_page.app()  # login_page should handle login and update session_state
    elif page == "Dashboard":
        if st.session_state["username"]:
            dashboard_page.app()
        else:
            st.warning("⚠️ Please log in first!")
    elif page == "Incidents":
        if st.session_state["username"]:
            incidents_page.app()
        else:
            st.warning("⚠️ Please log in first!")
    elif page == "Logout":
        st.session_state["username"] = None
        st.experimental_rerun()  # refresh the app

if __name__ == "__main__":
    main()
