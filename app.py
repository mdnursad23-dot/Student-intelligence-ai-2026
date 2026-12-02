
import streamlit as st
import pandas as pd
import joblib
from database import save_student

# Page Configuration
st.set_page_config(
    page_title="Student Intelligence AI",
    page_icon="🎓",
    layout="wide"
)

# Load Machine Learning Model
model = joblib.load("student_result_model.joblib")

# Main Heading
st.title("🎓 Student Intelligence AI")
st.write("AI Powered Student Result Prediction System")

st.divider()

# Student Information
st.header("Student Information")

col1, col2 = st.columns(2)

with col1:
    student_name = st.text_input("Student Name")
    roll_number = st.text_input("Roll Number")

    study_hours = st.number_input(
        "Daily Study Hours",
        min_value=0.0,
        max_value=24.0,
        value=5.0
    )

with col2:
    attendance = st.number_input(
        "Attendance (%)",
        min_value=0.0,
        max_value=100.0,
        value=75.0
    )

    assignment_score = st.number_input(
        "Assignment Score",
        min_value=0.0,
        max_value=100.0,
        value=70.0
    )

    cgpa = st.number_input(
        "Previous CGPA",
        min_value=0.0,
        max_value=10.0,
        value=7.0
    )

st.divider()

# Prediction Button
if st.button("🚀 Predict Student Result", use_container_width=True):

    if not student_name.strip() or not roll_number.strip():

        st.warning("Please enter Student Name and Roll Number.")

    else:

        # Prepare Student Data
        input_data = pd.DataFrame([{
            "Study_Hours": study_hours,
            "Attendance": attendance,
            "Assignment_Score": assignment_score,
            "CGPA_3": cgpa
        }])

        # AI Prediction
        prediction = model.predict(input_data)[0]

        # Save Student Record
        saved = save_student(
            student_name,
            roll_number,
            study_hours,
            attendance,
            assignment_score,
            cgpa,
            prediction
        )

        # Prediction Report
        st.subheader("📊 Prediction Report")

        st.write("Student Name:", student_name)
        st.write("Roll Number:", roll_number)

        if prediction == "Pass":
            st.success("🎉 Predicted Result: PASS")
        else:
            st.error("⚠️ Predicted Result: FAIL")

        # Database Status
        if saved:
            st.success("Student Record Saved Successfully!")
        else:
            st.warning("This Roll Number already exists!")

        st.info(
            "This is an educational prediction based on a small demo dataset, "
            "not an official academic result."
        )
