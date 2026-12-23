
import streamlit as st
from datetime import date

st.title("Student Task Tracker")
st.write("Manage your daily academic tasks!")

# Initialize task list
if "tasks" not in st.session_state:
    st.session_state.tasks = []

# Add New Task
st.subheader("Add New Task")

task = st.text_input("Enter task name")

priority = st.selectbox(
    "Select Priority",
    ["High", "Medium", "Low"]
)

due_date = st.date_input(
    "Select Due Date",
    min_value=date.today()
)

if st.button("Add Task"):
    if task.strip():
        st.session_state.tasks.append({
            "name": task,
            "priority": priority,
            "due_date": due_date,
            "completed": False
        })
        st.success("Task added successfully!")
    else:
        st.warning("Please enter a task.")

st.divider()

# Search Tasks
st.subheader("Search Tasks")

search = st.text_input("Search by task name")

# Display Tasks
st.subheader("My Tasks")

filtered_tasks = []

for i, t in enumerate(st.session_state.tasks):
    if search.lower() in t["name"].lower():
        filtered_tasks.append((i, t))

if len(filtered_tasks) == 0:
    st.info("No tasks found.")
else:
    for i, t in filtered_tasks:

        st.write("### " + t["name"])
        st.write("Priority:", t["priority"])
        st.write("Due Date:", t["due_date"])

        completed = st.checkbox(
            "Completed",
            value=t["completed"],
            key=f"task_{i}"
        )

        st.session_state.tasks[i]["completed"] = completed

        if st.button("Delete Task", key=f"delete_{i}"):
            st.session_state.tasks.pop(i)
            st.rerun()

        st.divider()

# Task Summary
total = len(st.session_state.tasks)

completed_count = sum(
    1 for t in st.session_state.tasks if t["completed"]
)

pending = total - completed_count

st.subheader("Task Summary")

col1, col2, col3 = st.columns(3)

col1.metric("Total Tasks", total)
col2.metric("Completed", completed_count)
col3.metric("Pending", pending)
