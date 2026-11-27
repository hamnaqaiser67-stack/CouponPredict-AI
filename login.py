
import streamlit as st
from auth import login

def show_login():

    st.title("Login to Your Account")

    email = st.text_input("Email").strip().lower()

    password = st.text_input("Password", type="password")

    if st.button("Login"):

        if email == "" or password == "":
            st.error("Please fill all fields")

        elif len(password.encode()) > 72:
            st.error("Password is too long")

        else:

            user = login(email, password)

            if user:

                st.session_state.logged_in = True

                st.session_state.name = user

                st.rerun()

            else:
                st.error("Invalid Email or Password")
