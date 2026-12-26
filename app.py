import streamlit as st
import pandas as pd

# Page configuration
st.set_page_config(
    page_title="Student Management Portal",
    page_icon="🏫",
    layout="wide"
)

# Application heading
st.title("🏫 Student Management Portal")
st.subheader("Vedant International School")
st.write("Welcome to the Student Information System")

# Hardcoded student data
students = [
    {
        "ID": 101,
        "Name": "Rahul",
        "Class": "8",
        "Duration": "2 Years",
        "School Name": "Public School"
    },
    {
        "ID": 102,
        "Name": "Priya",
        "Class": "9",
        "Duration": "3 Years",
        "School Name": "Public School"
    },
    {
        "ID": 103,
        "Name": "Amit",
        "Class": "7",
        "Duration": "1 Year",
        "School Name": "ABC Public School"
    },
    {
        "ID": 104,
        "Name": "Sneha",
        "Class": "10",
        "Duration": "4 Years",
        "School Name": "ABC Public School"
    },
    {
        "ID": 105,
        "Name": "Rohan",
        "Class": "8",
        "Duration": "2 Years",
        "School Name": "ABC Public School"
    }
]

# Convert list into DataFrame
df = pd.DataFrame(students)

# Display total student count
st.metric("Total Students", len(students))

# Display student records
st.header("Student Details")
st.dataframe(df, use_container_width=True, hide_index=True)

# Search student
st.header("Search Student")

student_id = st.number_input(
    "Enter Student ID",
    min_value=0,
    step=1
)

if st.button("Search"):
    result = df[df["ID"] == student_id]

    if not result.empty:
        st.success("Student Found!")
        st.dataframe(result, hide_index=True)
    else:
        st.error("Student not found!")

# Footer
st.divider()
st.caption("ABC Public School | Student Management System")