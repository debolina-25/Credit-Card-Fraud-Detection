
import streamlit as st
import pandas as pd
import joblib
import numpy as np

model = joblib.load("fraud_detection_model.pkl")
scaler = joblib.load("fraud_scaler.pkl")

st.title("Credit Card Fraud Detection")

st.write("AI-powered transaction risk prediction")

st.subheader("Enter Transaction Details")

time_hours = st.number_input(
    "Elapsed Time (Hours)",
    min_value=0.0,
    max_value=24.0,
    value=0.0,
    step=0.5,
    help="Time elapsed since the first transaction. Dataset covers approximately 48 hours."
)

time = time_hours * 3600
amount = st.number_input(
    "Transaction Amount (₹)",
    min_value=0.0,
    max_value=100000.0,
    value=100.0,
    step=100.0
)


values = []

for i in range(1, 29):
    values.append(
        st.number_input(
            f"V{i}",
            min_value=-100.0,
            max_value=100.0,
            value=0.0,
            step=0.01,
            key=f"v{i}"
        )
    )

if st.button("Check Transaction"):

    input_data = pd.DataFrame(
        [[time] + values + [amount]],
        columns=["Time"] +
        [f"V{i}" for i in range(1, 29)] +
        ["Amount"]
    )

    scaled_data = scaler.transform(input_data)

    prediction = model.predict(scaled_data)[0]
    probability = model.predict_proba(scaled_data)[0][1]

    if prediction == 1:
        st.error("FRAUD TRANSACTION DETECTED!")
    else:
        st.success("GENUINE TRANSACTION")

    st.metric("Fraud Probability", f"{probability * 100:.2f}%")
