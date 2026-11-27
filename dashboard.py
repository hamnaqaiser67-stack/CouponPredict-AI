
import streamlit as st
import csv

def show_dashboard():

    st.title("🎟️ CouponPredict AI")

    st.write("Customer Coupon Acceptance Prediction System")

    st.divider()

    st.header("Customer Information")

    col1, col2 = st.columns(2)

    with col1:

        weather = st.selectbox(
            "Select Weather",
            ["Sunny", "Rainy", "Snowy"]
        )

        coupon = st.selectbox(
            "Select Coupon Type",
            ["Coffee House", "Restaurant(<20)",
             "Carry out & Take away"]
        )

    with col2:

        expiration = st.selectbox(
            "Coupon Expiration",
            ["2h", "1d"]
        )

        passenger = st.selectbox(
            "Passenger",
            ["Alone", "Friend(s)", "Partner", "Kid(s)"]
        )

    if st.button("Predict"):

        if weather == "Sunny" and expiration == "1d":
            st.success("Coupon Accepted")

        else:
            st.error("Coupon Rejected")

        st.info("This is a demo prediction, not a trained AI model.")

    st.divider()

    st.header("Dataset Overview")

    with open("in-vehicle-coupon-recommendation.csv",
              "r", encoding="utf-8-sig") as file:

        reader = csv.DictReader(file)

        data = list(reader)

    accepted = 0
    rejected = 0

    for row in data:

        if row["Y"] == "1":
            accepted = accepted + 1

        elif row["Y"] == "0":
            rejected = rejected + 1

    a, b, c = st.columns(3)

    a.metric("Total Records", len(data))
    b.metric("Accepted Coupons", accepted)
    c.metric("Rejected Coupons", rejected)

    st.subheader("Coupon Acceptance Graph")

    chart_data = {
        "Result": ["Accepted", "Rejected"],
        "Customers": [accepted, rejected]
    }

    st.bar_chart(
        chart_data,
        x="Result",
        y="Customers"
    )

    st.divider()

    st.subheader("Dataset Preview")

    st.dataframe(data[:10])

    st.caption("CouponPredict AI | Programming for AI Project")

