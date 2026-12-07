
import streamlit as st
import joblib
import pandas as pd

st.set_page_config(
    page_title="Heart Disease Prediction",
    page_icon="❤️",
    layout="wide"
)

# Navigation Sidebar

st.sidebar.title("❤️ Heart Health")

page = st.sidebar.radio(
    "Navigation",
    ["Home", "Prediction"]
)

if page == "Home":

    st.title("❤️ Heart Disease Prediction System")

    st.write(
        "Welcome to the Heart Disease Prediction System. "
        "This application uses Machine Learning to predict "
        "whether a person may have heart disease based on "
        "medical parameters."
    )

# HOME PAGE
if page == "Home":

    st.title("❤️ Heart Disease Prediction System")

    col1, col2, col3 = st.columns(3)

    col1.metric("Input Parameters", "13")
    col2.metric("ML Algorithm", "Logistic Regression")
    col3.metric("Test Accuracy", "81.97%")


    st.title("Heart Disease Prediction")


    st.divider()

    st.subheader("📊 Project Overview")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            label="Total Input Parameters",
            value="13"
        )

    with col2:
        st.metric(
            label="ML Algorithm",
            value="Logistic Regression"
        )

    with col3:
        st.metric(
            label="Model Test Accuracy",
            value="81.97%"
        )

    st.divider()

    st.subheader("🎯 About This Project")

    st.write("""
    This project is designed to predict the possibility
    of heart disease using patient medical information.

    The model is trained using a dataset and uses
    Logistic Regression for classification.

    Users can enter medical details and get a model prediction.
    """)

    st.info(
        "This project is developed for educational purposes "
        "and is not a substitute for professional medical advice."
    )


# Load ML model
model = joblib.load("heart_disease_model.pkl")

# Page title
st.title("❤️ Heart Disease Prediction System")

# Description
st.write("Welcome to our Heart Disease Prediction Project")
st.text("This project aims to predict the likelihood of heart disease based on various health parameters. Please enter the required details below to get a prediction.")
st.divider()

# Input fields
st.subheader("Enter Patient Details: ")

age = st.number_input("Enter Age", min_value=1, max_value=120)

sex = st.selectbox("Select Sex", ["Male", "Female"], help="Select the patient's gender.")

cp = st.selectbox("Chest Pain Type", [0, 1, 2, 3], help="0 = Typical angina, 1 = Atypical angina, 2 = Non-anginal pain, 3 = Asymptomatic.")

trestbps = st.number_input("Resting Blood Pressure", help="Resting blood pressure in mm Hg.")

chol = st.number_input("Cholesterol")

fbs = st.selectbox("Fasting Blood Sugar", [0, 1], help="1 = Greater than 120 mg/dl, 0 = Less than or equal to 120 mg/dl.")

restecg = st.selectbox("Resting ECG", [0, 1, 2], help="Select the encoded resting ECG result: 0, 1 or 2.")

thalach = st.number_input("Maximum Heart Rate")

exang = st.selectbox("Exercise Induced Angina", [0, 1], help="1 = Yes, 0 = No." )

oldpeak = st.number_input("Oldpeak", min_value=0.0)

slope = st.selectbox("Slope", [0, 1, 2], help="0 = Downward, 1 = Flat, 2 = Upward.")

ca = st.selectbox("Number of Major Vessels", [0, 1, 2, 3, 4])

thal = st.selectbox("Thal", [0, 1, 2, 3], help="Select the thalassemia category encoded in your dataset.")

st.divider()

# Prediction button
if st.button("Predict"):

    input_data = pd.DataFrame([{
        "age": age,
        "sex": 1 if sex == "Male" else 0,
        "cp": cp,
        "trestbps": trestbps,
        "chol": chol,
        "fbs": fbs,
        "restecg": restecg,
        "thalach": thalach,
        "exang": exang,
        "oldpeak": oldpeak,
        "slope": slope,
        "ca": ca,
        "thal": thal
    }])

    prediction = model.predict(input_data)

    if prediction[0] == 1:
        st.error("Heart Disease Indicated")
    else:
        st.success("No Heart Disease Indicated")
