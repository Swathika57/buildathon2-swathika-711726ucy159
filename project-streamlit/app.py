"""
My Buildathon 2 project (Streamlit)
TODO: change this line to your project name

Run (terminal inside the project-streamlit folder):
    streamlit run app.py

This boilerplate already works: you type something, click Add, and it shows a list.
Keep the 7-part structure, and replace the example parts with YOUR idea.
"""
import streamlit as st
import pandas as pd
from datetime import date

# ---------- 1. Page setup ----------
st.set_page_config(
    page_title="Student Study Planner",
    page_icon="📚",
    layout="wide"
)

# ---------- 2. Memory (session_state) ----------
if "tasks" not in st.session_state:
    st.session_state.tasks = []

if "next_id" not in st.session_state:
    st.session_state.next_id = 1

# ---------- 3. Sidebar ----------
with st.sidebar:
    st.title("📚 Study Planner")
    st.write("Organize your studies easily!")
    st.divider()
    st.info("Stay organized. Study better. Achieve more!")
    st.write("**Project:** Student Study Planner")
    st.write("**Developed using:** Python & Streamlit")

# ---------- 4. Title ----------
st.title("📚 Student Study Planner")
st.caption("Plan your studies, manage assignments and track your progress.")

st.divider()

# ---------- 5. Inputs ----------
st.subheader("➕ Add a New Study Task")

with st.form("task_form"):
    subject = st.selectbox(
        "Select Subject",
        ["Python", "Mathematics", "Computer Science",
         "English", "Database Management", "Other"]
    )

    task_name = st.text_input("Enter your study task")

    deadline = st.date_input(
        "Select Deadline",
        value=date.today()
    )

    priority = st.selectbox(
        "Select Priority",
        ["High", "Medium", "Low"]
    )

    submitted = st.form_submit_button("Add Task")

# ---------- 6. Action + Logic ----------
if submitted:
    if task_name.strip():
        st.session_state.tasks.append({
            "id": st.session_state.next_id,
            "subject": subject,
            "task": task_name.strip(),
            "deadline": deadline,
            "priority": priority,
            "completed": False
        })

        st.session_state.next_id += 1

        st.success("Your study task was added successfully!")
    else:
        st.warning("Please enter a task name.")

# ---------- 7. Output ----------
st.divider()
st.header("📊 Your Study Dashboard")

tasks = st.session_state.tasks

total = len(tasks)
completed = sum(task["completed"] for task in tasks)
pending = total - completed

progress = completed / total if total > 0 else 0

col1, col2, col3 = st.columns(3)

col1.metric("Total Tasks", total)
col2.metric("Completed", completed)
col3.metric("Pending", pending)

st.subheader("📈 Study Progress")
st.progress(progress)
st.write(f"You have completed {progress * 100:.1f}% of your tasks.")
# Task Completion Overview
st.subheader("📊 Task Completion Overview")

chart_data = pd.DataFrame({
    "Status": ["Completed", "Pending"],
    "Tasks": [completed, pending]
})

st.bar_chart(chart_data.set_index("Status"))
st.divider()

st.subheader("📝 My Study Tasks")

if tasks:
    for task in tasks:
        with st.container(border=True):
            col1, col2 = st.columns([4, 1])

            with col1:
                st.write(f"**{task['subject']}**")
                st.write(task["task"])
                st.caption(
                    f"Deadline: {task['deadline']} | "
                    f"Priority: {task['priority']}"
                )

                if task["priority"] == "High":
                    st.error("High Priority")
                elif task["priority"] == "Medium":
                    st.warning("Medium Priority")
                else:
                    st.info("Low Priority")

            with col2:
                done = st.checkbox(
                    "Completed",
                    value=task["completed"],
                    key=f"done_{task['id']}"
                )

                if done != task["completed"]:
                    task["completed"] = done
                    st.rerun()

                if st.button(
                    "🗑️ Delete",
                    key=f"delete_{task['id']}"
                ):
                    st.session_state.tasks.remove(task)
                    st.rerun()

else:
    st.info("No study tasks added yet. Add your first task above!")

st.divider()

st.caption("Student Study Planner | Built with Python and Streamlit")