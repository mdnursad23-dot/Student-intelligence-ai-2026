import streamlit as st
import pandas as pd
from database import get_all_students

# Page Configuration
st.set_page_config(
    page_title="All Students",
    page_icon="👨‍🎓",
    layout="wide"
)

# Page Heading
st.title("👨‍🎓 All Students Records")
st.write("View all registered student records.")
st.divider()

# Fetch Student Records
students = get_all_students()

if students:

    # Convert Records into DataFrame
    df = pd.DataFrame(
        students,
        columns=[
            "ID",
            "Student Name",
            "Roll Number",
            "Study Hours",
            "Attendance",
            "Assignment Score",
            "CGPA",
            "Prediction",
            "Created At"
        ]
    )

    # Dashboard Statistics
    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Total Students", len(df))

    with col2:
        st.metric(
            "Predicted Pass",
            len(df[df["Prediction"] == "Pass"])
        )

    with col3:
        st.metric(
            "Predicted Fail",
            len(df[df["Prediction"] == "Fail"])
        )

    st.divider()

    # Search Student
    st.subheader("🔍 Search Student")

    search = st.text_input("Enter Student Name or Roll Number")

    if search:
        filtered_df = df[
            df["Student Name"].str.contains(search, case=False, na=False)
            |
            df["Roll Number"].astype(str).str.contains(search, na=False)
        ]
    else:
        filtered_df = df

    # Display Records
    st.subheader("📋 Student Records")

    st.dataframe(
        filtered_df,
        use_container_width=True,
        hide_index=True
    )

    # Download Records
    csv = filtered_df.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="📥 Download Student Records",
        data=csv,
        file_name="student_records.csv",
        mime="text/csv"
    )

else:
    st.info("No student records found. Please add a student first.")