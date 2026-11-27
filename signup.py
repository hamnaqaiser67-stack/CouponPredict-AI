
import streamlit as st
from auth import signup

def show_signup():

    st.title("Create Your Account")

    name = st.text_input("Full Name")

    email = st.text_input("Email").strip().lower()

    password = st.text_input("Password", type="password")

    confirm = st.text_input("Confirm Password", type="password")

    if st.button("Signup"):

        if name.strip() == "" or email == "" or password == "":
            st.error("Please fill all fields")

        elif "@" not in email:
            st.error("Enter a valid email")

        elif len(password) < 8:
            st.error("Password must be at least 8 characters")

        elif len(password.encode()) > 72:
            st.error("Password is too long")

        elif password != confirm:
            st.error("Passwords do not match")

        elif signup(name.strip(), email, password):
            st.success("Account created! Please login.")

        else:
            st.error("Email already registered")
