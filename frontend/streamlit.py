import streamlit as st
import requests
import json


st.markdown(
    "<h2 style='text-align:center;'>Heart Disease Prediction</h2><br>",
    unsafe_allow_html=True
)

with st.container():

    col1, col2 = st.columns(2)

    with col1:
        sex = st.selectbox("Sex", ["M", "F"])
        cp = st.selectbox("ChestPainType", ["ATA", "NAP", "ASY", "TA"])
        restbp = st.number_input("RestingBP", min_value=0)
        chol = st.number_input("Cholesterol", min_value=0)
        fbs = st.selectbox("FastingBS", [0, 1])

    with col2:
        ecg = st.selectbox("RestingECG", ["Normal", "ST", "LVH"])
        maxhr = st.number_input("MaxHR", min_value=0)
        angina = st.selectbox("ExerciseAngina", ["Y", "N"])
        oldpeak = st.number_input("Oldpeak", format="%.1f")
        slope = st.selectbox("ST_Slope", ["Flat", "Up", "Down"])

st.markdown("---")

if st.button("Predict"):
    payload = {
        "Sex": sex,
        "ChestPainType": cp,
        "RestingBP": restbp,
        "Cholesterol": chol,
        "FastingBS": fbs,
        "RestingECG": ecg,
        "MaxHR": maxhr,
        "ExerciseAngina": angina,
        "Oldpeak": oldpeak,
        "ST_Slope": slope
    }

    response = requests.post(
        "http://127.0.0.1:5000/predict",
        data=json.dumps(payload),
        headers={"Content-Type": "application/json"}
    )

    st.markdown("<h2>API Response</h2>",unsafe_allow_html=True)
    st.json(response.json())
