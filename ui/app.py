import streamlit as st
import pandas as pd
import joblib

# Load the model
model = joblib.load("models/final_model.pkl")
 # path from ui/

st.title("Heart Disease Prediction App ❤️")

st.write("Enter your health data to predict heart disease risk")

# User input interface
age = st.number_input("Age", min_value=1, max_value=120, value=30)
sex = st.selectbox("Sex", ["Male", "Female"])
cp = st.selectbox("Chest Pain Type (0-3)", [0,1,2,3])
trestbps = st.number_input("Resting Blood Pressure", value=120)
chol = st.number_input("Cholesterol", value=200)
fbs = st.selectbox("Fasting Blood Sugar > 120 mg/dl", [0,1])
restecg = st.selectbox("Resting ECG results (0-2)", [0,1,2])
thalach = st.number_input("Max Heart Rate Achieved", value=150)
exang = st.selectbox("Exercise Induced Angina", [0,1])
oldpeak = st.number_input("ST depression induced by exercise", value=1.0)
slope = st.selectbox("Slope of peak exercise ST segment (0-2)", [0,1,2])
ca = st.selectbox("Number of major vessels (0-3)", [0,1,2,3])
thal = st.selectbox("Thalassemia (1 = normal; 2 = fixed defect; 3 = reversable defect)", [1,2,3])

# Convert input to dataframe in same order as model features
input_data = pd.DataFrame([[age, 1 if sex=="Male" else 0, cp, trestbps, chol, fbs, restecg,
                            thalach, exang, oldpeak, slope, ca, thal]],
                          columns=["age","sex","cp","trestbps","chol","fbs","restecg",
                                   "thalach","exang","oldpeak","slope","ca","thal"])

# Predict button
if st.button("Predict"):
    prediction = model.predict(input_data)
    if prediction[0] == 1:
        st.error("⚠️ High risk of heart disease")
    else:
        st.success("✅ Low risk of heart disease")
