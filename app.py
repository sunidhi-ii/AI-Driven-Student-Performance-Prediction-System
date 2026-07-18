import streamlit as st
import pandas as pd
import joblib

model = joblib.load("student_prediction_model.pkl")

st.title("AI-Driven Student Performance Prediction System")

st.write("Enter the student's details below to predict whether they are likely to Pass or Fail.")

study_hours = st.number_input(
    "Weekly Self Study Hours",
    min_value=0.0,
    max_value=60.0,
    value=10.0
)

attendance = st.slider(
    "Attendance Percentage",
    min_value=0,
    max_value=100,
    value=75
)

participation = st.slider(
    "Class Participation",
    min_value=0,
    max_value=10,
    value=5
)


if st.button("Predict"):

    student = pd.DataFrame({
        "weekly_self_study_hours": [study_hours],
        "attendance_percentage": [attendance],
        "class_participation": [participation]
    })

    prediction = model.predict(student)

    if prediction[0] == "Pass":
        st.success("Prediction: PASS")
    else:
        st.error("Prediction: FAIL")
