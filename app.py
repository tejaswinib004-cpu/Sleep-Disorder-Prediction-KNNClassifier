import streamlit as st
import joblib
import numpy as np

# Load model and scaler

model = joblib.load("model.pkl")
scaler = joblib.load("scaler.pkl")

st.title("Sleep Disorder Prediction using KNN")

st.write(
"Predict whether a person has a sleep disorder"
)

# Inputs

gender = st.selectbox(
"Gender",
["Female","Male"]
)

age = st.number_input(
"Age",
18,
100
)

occupation = st.selectbox(
"Occupation",
[
"Doctor",
"Engineer",
"Lawyer",
"Teacher",
"Nurse",
"Accountant",
"Scientist",
"Salesperson"
]
)

sleep_duration = st.number_input(
"Sleep Duration",
4.0,
12.0
)

quality = st.slider(
"Quality of Sleep",
1,
10
)

activity = st.slider(
"Physical Activity Level",
1,
100
)

stress = st.slider(
"Stress Level",
1,
10
)

bmi = st.selectbox(
"BMI Category",
[
"Normal",
"Overweight",
"Obese"
]
)

heart = st.number_input(
"Heart Rate"
)

steps = st.number_input(
"Daily Steps"
)

# Encoding

gender = 1 if gender=="Male" else 0

occupation_map = {
"Doctor":0,
"Engineer":1,
"Lawyer":2,
"Teacher":3,
"Nurse":4,
"Accountant":5,
"Scientist":6,
"Salesperson":7
}

occupation=occupation_map[occupation]

bmi_map={
"Normal":0,
"Overweight":1,
"Obese":2
}

bmi=bmi_map[bmi]

if st.button("Predict"):

    data=np.array([[
        gender,
        age,
        occupation,
        sleep_duration,
        quality,
        activity,
        stress,
        bmi,
        heart,
        steps
    ]])

    data=scaler.transform(data)

    prediction=model.predict(data)

    result_map={
    0:"No Disorder",
    1:"Sleep Apnea",
    2:"Insomnia"
    }

    st.success(
    result_map[prediction[0]]
    )