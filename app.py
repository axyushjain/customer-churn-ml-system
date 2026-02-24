import streamlit as st
import joblib
import numpy as np
import pandas as pd

feature_order = joblib.load("model/feature_order.pkl")
# Load trained model
model = joblib.load("model/churn_model.pkl")
scaler = joblib.load("model/scaler.pkl")
feature_order = joblib.load("model/feature_order.pkl")

st.title("Customer Churn Prediction App")

st.write("Enter customer details below:")

# Inputs
tenure = st.number_input("Tenure (months)", min_value=0)
monthly_charges = st.number_input("Monthly Charges")
total_charges = st.number_input("Total Charges")

gender = st.selectbox("Gender", ["Male", "Female"])
senior_citizen = st.selectbox("Senior Citizen", [0, 1])
contract = st.selectbox("Contract Type", ["Month-to-month", "One year", "Two year"])

# Convert categorical to match training
gender_male = 1 if gender == "Male" else 0
contract_one_year = 1 if contract == "One year" else 0
contract_two_year = 1 if contract == "Two year" else 0

if st.button("Predict"):

    input_data = pd.DataFrame([[
        senior_citizen,
        tenure,
        monthly_charges,
        total_charges,
        gender_male,
        contract_one_year,
        contract_two_year
    ]], columns=[
        'senior_citizen',
        'tenure',
        'monthly_charges',
        'total_charges',
        'gender_Male',
        'contract_One year',
        'contract_Two year'
    ])

    # Scale numeric columns
    input_data[['tenure', 'monthly_charges', 'total_charges']] = scaler.transform(
        input_data[['tenure', 'monthly_charges', 'total_charges']]
    )

    # Reorder columns exactly like training
    input_data = input_data[feature_order]

    prediction = model.predict(input_data)[0]

    if prediction == 1:
        st.error("Customer is likely to CHURN")
    else:
        st.success("Customer is likely to STAY")