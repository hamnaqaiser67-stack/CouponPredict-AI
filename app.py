
import streamlit as st

from database import create_database
from signup import show_signup
from login import show_login
from dashboard import show_dashboard

st.set_page_config(
    page_title="CouponPredict AI",
    page_icon="🎟️",
    layout="wide"
)
create_database()

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if st.session_state.logged_in:

    st.sidebar.write("Welcome", st.session_state.name)

    if st.sidebar.button("Logout"):

        st.session_state.logged_in = False

        st.session_state.pop("name", None)

        st.rerun()

    show_dashboard()

else:

    st.sidebar.title("CouponPredict AI")

    page = st.sidebar.radio(
        "Menu",
        ["Login", "Signup"]
    )

    if page == "Login":
        show_login()

    else:
        show_signup()
