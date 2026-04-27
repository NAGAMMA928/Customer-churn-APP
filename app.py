import streamlit as st
import numpy as np
import pickle

# --- Load model ---
model = pickle.load(open("gb_churn_model.pkl", "rb"))

st.set_page_config(page_title="Customer Churn Prediction", layout="centered")

st.title("📊 Customer Churn Prediction App")
st.write("Enter customer details to predict churn")

# --- INPUTS ---
credit_score = st.number_input("Credit Score", 300, 900)
age = st.number_input("Age", 18, 100)
tenure = st.number_input("Tenure (years)", 0, 10)
balance = st.number_input("Balance", 0.0)
products = st.number_input("Number of Products", 1, 4)
salary = st.number_input("Estimated Salary", 0.0)

# --- Additional features (IMPORTANT) ---
has_card = st.selectbox("Has Credit Card", [0, 1])
is_active = st.selectbox("Is Active Member", [0, 1])

# --- Categorical inputs ---
gender = st.selectbox("Gender", ["Male", "Female"])
geography = st.selectbox("Geography", ["France", "Spain", "Germany"])

# --- Encoding ---
gender = 1 if gender == "Male" else 0

geo_france = 1 if geography == "France" else 0
geo_spain = 1 if geography == "Spain" else 0
geo_germany = 1 if geography == "Germany" else 0

# --- FINAL INPUT (match training structure) ---
# Example structure (you MUST match your training dataset)
input_data = np.array([[
    credit_score,
    age,
    tenure,
    balance,
    products,
    salary,
    has_card,
    is_active,
    gender,
    geo_france,
    geo_spain,
    geo_germany,
    0,0,0,0,0,0,0,0   # padding to reach 20 features
]])

# --- Prediction ---
if st.button("Predict"):
    prediction = model.predict(input_data)

    if prediction[0] == 1:
        st.error("⚠️ Customer is likely to CHURN")
    else:
        st.success("✅ Customer is NOT likely to churn")