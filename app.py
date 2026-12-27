
import streamlit as st

st.set_page_config(page_title="LifeTrack", page_icon="📋")

st.title("LifeTrack")
st.subheader("Track Today, Improve Tomorrow")

# Initialize task list
if "tasks" not in st.session_state:
    st.session_state.tasks = []
    st.session_state.next_id = 0

# Function to add a task
def add_task():
    name = st.session_state.task_input.strip()

    if name:
        st.session_state.tasks.append({
            "id": st.session_state.next_id,
            "name": name,
            "completed": False
        })
        st.session_state.next_id += 1
        st.session_state.task_input = ""

# Add new tasks
st.header("Add a New Task")

st.text_input("Enter your task", key="task_input")
st.button("Add Task", on_click=add_task)

st.divider()

# Display tasks
st.header("My Daily Tasks")

for task in st.session_state.tasks:
    col1, col2 = st.columns([5, 1])

    with col1:
        task["completed"] = st.checkbox(
            task["name"],
            value=task["completed"],
            key=f"task_{task['id']}"
        )

    with col2:
        if st.button("Delete", key=f"delete_{task['id']}"):
            st.session_state.tasks.remove(task)
            st.rerun()

st.divider()

# Calculate progress
total = len(st.session_state.tasks)

completed = sum(
    task["completed"] for task in st.session_state.tasks
)

pending = total - completed

# Dashboard
st.header("Daily Progress")

col1, col2, col3 = st.columns(3)

col1.metric("Total Tasks", total)
col2.metric("Completed", completed)
col3.metric("Pending", pending)

# Progress bar
progress = completed / total if total > 0 else 0

st.progress(progress)
st.write(f"Daily Progress: {progress * 100:.0f}%")

if total > 0 and completed == total:
    st.success("Congratulations! All tasks completed!")
    st.balloons()
