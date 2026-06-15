import streamlit as st
import requests

st.title("Student pass/fail prediction")

marks = st.number_input(
        "Enter marks",
         min_value = 0.0,
         max_value = 100.0,
         value = 50.0
        )
if st.button("Predict"):

    response = requests.post(
               "http://fastapi:8000/predict",
               json={"marks":marks}
    )

    result = response.json()

    st.success(
          f"Prediction:{result['prediction']}"
    )
   