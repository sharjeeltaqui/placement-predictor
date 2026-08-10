import streamlit as st
import pandas as pd
import pickle
import os

# load files
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
model = pickle.load(open(os.path.join(BASE_DIR, "model.pkl"), "rb"))
columns = pickle.load(open(os.path.join(BASE_DIR, "columns.pkl"), "rb"))

st.title("Student Placement Predictor")

# inputs
ssc_p = st.slider("10th %", 40, 100, 60)
hsc_p = st.slider("12th %", 40, 100, 60)
degree_p = st.slider("Degree %", 40, 100, 60)
etest_p = st.slider("Test %", 0, 100, 50)
mba_p = st.slider("MBA %", 40, 100, 60)
gender = st.selectbox("Gender", ["M", "F"])
workex = st.selectbox("Workex", ["Yes", "No"])
specialisation = st.selectbox("Specialisation", ["Mkt&HR", "Mkt&Fin"])

# create full input with all columns = 0
input_data = pd.DataFrame(columns=columns)
input_data.loc[0] = 0

# fill values
input_data['ssc_p'] = ssc_p
input_data['hsc_p'] = hsc_p
input_data['degree_p'] = degree_p
input_data['etest_p'] = etest_p
input_data['mba_p'] = mba_p

# engineered feature - must match notebook's feature engineering
input_data['avg_academic_score'] = (ssc_p + hsc_p + degree_p + mba_p) / 4

# categorical encoding
if gender == "M":
    input_data['gender_M'] = 1
if workex == "Yes":
    input_data['workex_Yes'] = 1
if specialisation == "Mkt&HR":
    input_data['specialisation_Mkt&HR'] = 1

# predict
if st.button("Predict"):
    prediction = model.predict(input_data)
    if prediction[0] == 1:
        st.success("High Chances of Placement ✅")
    else:
        st.error("Low Chances of Placement ❌")
