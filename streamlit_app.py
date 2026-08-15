import os
import streamlit as st
import requests

st.title("Student pass/fail prediction")

marks = st.number_input(
    "Enter marks",
    min_value=0.0,
    max_value=100.0,
    value=50.0
)

API_URL = os.getenv("API_URL", "http://fastapi:8000")

if st.button("Predict"):

    response = requests.post(
        f"{API_URL}/predict",
        json={"marks": marks}
    )

    result = response.json()

    st.success(
        f"Prediction: {result['prediction']}"
    )