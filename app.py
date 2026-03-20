import streamlit as st
import pickle
import numpy as np

# Load model
model = pickle.load(open("model.pkl", "rb"))

# Page settings
st.set_page_config(page_title="Cyber Sirens", layout="centered")

# Title
st.title("CYBER SIRENS")
st.subheader("AI Powered Parametric Insurance for Gig Workers")

# Sidebar
st.sidebar.title("Navigation")
page = st.sidebar.radio("Go to", ["Home", "Register", "AI Prediction", "Claim Result"])

# HOME PAGE
if page == "Home":
    st.write("### Protect your weekly income using AI")
    st.write("This platform predicts income loss caused by weather and environmental disruptions.")

# REGISTER PAGE
elif page == "Register":
    st.write("### Delivery Partner Registration")

    name = st.text_input("Enter your Name")
    city = st.text_input("Enter your City")

    if st.button("Register"):
        st.success("Registration Successful!")
        st.write("Welcome", name)

# AI PREDICTION PAGE
elif page == "AI Prediction":
    st.write("### Income Loss Prediction using AI")

    temp = st.number_input("Temperature (°C)", 20, 50)
    rain = st.number_input("Rainfall (mm)", 0, 20)
    pollution = st.number_input("Pollution Index", 10, 300)
    hours = st.number_input("Working Hours", 1, 10)

    if st.button("Predict Income Loss"):
        prediction = model.predict([[temp, rain, pollution, hours]])
        loss = round(prediction[0], 2)

        st.session_state.loss = loss
        st.success("Prediction Completed")

# CLAIM RESULT PAGE
elif page == "Claim Result":
    st.write("### Claim Status")

    if "loss" in st.session_state:
        loss = st.session_state.loss
        st.write("Estimated Income Loss: ₹", loss)

        if loss > 100:
            st.success("Insurance Claim Approved Automatically")
        else:
            st.warning("No Claim Required")

    else:
        st.error("Please run prediction first!")