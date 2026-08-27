import streamlit as st


# ---------------------------------------------------------
# PAGE CONFIGURATION
# ---------------------------------------------------------

st.set_page_config(
    page_title="School Grade Management",
    page_icon="🎓",
    layout="wide"
)


# ---------------------------------------------------------
# SESSION STATE
# ---------------------------------------------------------

if "students" not in st.session_state:
    st.session_state.students = []


# ---------------------------------------------------------
# FUNCTIONS
# ---------------------------------------------------------

def calculate_grade(mark):

    if mark >= 90:
        return "A"
    elif mark >= 80:
        return "B"
    elif mark >= 70:
        return "C"
    elif mark >= 60:
        return "D"
    else:
        return "E"


# ---------------------------------------------------------
# TITLE
# ---------------------------------------------------------

st.title("🎓 School Grade Management System")

st.write("Enter student details and maintain the class grade list.")


# ---------------------------------------------------------
# ADD STUDENT
# ---------------------------------------------------------

st.subheader("➕ Add Student")

col1, col2, col3 = st.columns(3)


with col1:

    student_name = st.text_input(
        "Student Name",
        placeholder="Enter student name"
    )


with col2:

    student_mark = st.number_input(
        "Mark",
        min_value=0,
        max_value=100,
        value=None,
        step=1,
        placeholder="Enter mark"
    )


with col3:

    st.write("Grade")

    if student_mark is None:
        st.info("Grade will appear automatically")

    else:
        grade = calculate_grade(student_mark)

        if grade == "A":
            st.success("Grade: A")
        elif grade == "B":
            st.success("Grade: B")
        elif grade == "C":
            st.info("Grade: C")
        elif grade == "D":
            st.warning("Grade: D")
        else:
            st.error("Grade: E")


# ---------------------------------------------------------
# ADD BUTTON
# ---------------------------------------------------------

if st.button("➕ Add Student", type="primary"):

    if not student_name.strip():

        st.warning("Please enter the student name.")

    elif student_mark is None:

        st.warning("Please enter the student's mark.")

    else:

        grade = calculate_grade(student_mark)

        student = {
            "Name": student_name,
            "Mark": int(student_mark),
            "Grade": grade
        }

        st.session_state.students.append(student)

        st.success(f"{student_name} added successfully!")


# ---------------------------------------------------------
# STUDENT LIST
# ---------------------------------------------------------

st.divider()

st.subheader("📋 Student List")


if len(st.session_state.students) == 0:

    st.info("No students added yet.")

else:

    st.dataframe(
        st.session_state.students,
        use_container_width=True,
        hide_index=True
    )


# ---------------------------------------------------------
# SUMMARY
# ---------------------------------------------------------

if len(st.session_state.students) > 0:

    st.divider()

    st.subheader("📊 Class Summary")

    total_students = len(st.session_state.students)

    average_mark = sum(
        student["Mark"]
        for student in st.session_state.students
    ) / total_students

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Total Students",
            total_students
        )

    with col2:
        st.metric(
            "Average Mark",
            f"{average_mark:.1f}"
        )

    with col3:
        passed_students = sum(
            1
            for student in st.session_state.students
            if student["Mark"] >= 60
        )

        st.metric(
            "Passed Students",
            passed_students
        )


# ---------------------------------------------------------
# CLEAR ALL STUDENTS
# ---------------------------------------------------------

if len(st.session_state.students) > 0:

    if st.button("🗑️ Clear All Students"):

        st.session_state.students = []

        st.rerun()