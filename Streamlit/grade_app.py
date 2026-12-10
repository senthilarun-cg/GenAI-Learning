# grade_app.py
import streamlit as st
import pandas as pd

st.set_page_config(page_title="Student Grade Manager", page_icon="📊")

st.title("Student Grade Manager")

# Initialize session state
if "students" not in st.session_state:
    st.session_state.students = []


# Same grading scale as Day 2
def get_grade(mark):
    if mark >= 90:
        return "A"
    elif mark >= 80:
        return "B"
    elif mark >= 70:
        return "C"
    elif mark >= 60:
        return "D"
    else:
        return "F"


# Student entry form
with st.form("student_form"):
    st.subheader("Add Student")

    name = st.text_input("Student Name")
    mark = st.number_input(
        "Mark",
        min_value=0,
        max_value=100,
        value=0,
        step=1,
    )

    submitted = st.form_submit_button("Add Student")

    if submitted:
        if name.strip():
            st.session_state.students.append(
                {
                    "Name": name.strip(),
                    "Mark": mark,
                }
            )
            st.success("Student added successfully.")
        else:
            st.error("Please enter a student name.")


st.divider()

# Display data
if st.session_state.students:
    df = pd.DataFrame(st.session_state.students)
    df["Grade"] = df["Mark"].apply(get_grade)

    st.subheader("Student Records")
    st.table(df)

    average_mark = df["Mark"].mean()
    highest_mark = df["Mark"].max()
    lowest_mark = df["Mark"].min()

    col1, col2, col3 = st.columns(3)

    col1.metric("Class Average", f"{average_mark:.2f}")
    col2.metric("Highest Mark", f"{highest_mark}")
    col3.metric("Lowest Mark", f"{lowest_mark}")
else:
    st.info("No students added yet.")