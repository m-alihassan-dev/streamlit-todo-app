import streamlit as st

st.set_page_config(page_title="To-Do List App")

st.title("📝 To-Do List")
st.write("Add and Manage Your Daily Tasks")

if "tasks" not in st.session_state:
    st.session_state.tasks = []

new_task = st.text_input("Enter a New Task:")

if st.button("New Task"):
    if new_task.strip():
        st.session_state.tasks.append(new_task)
        st.success("Task Added!")
        st.rerun()

    else:
        st.error("Task cannot be Empty")

st.divider()

st.subheader("Your Tasks")

if not st.session_state.tasks:
    st.info("No Tasks Yet")
else:
    for i, task in enumerate(st.session_state.tasks):
        col1, col2 = st.columns([4, 1])

        col1.write(f"🔹 {task}")
        if col2.button("❌", key=i):
            st.session_state.tasks.pop(i)
            st.rerun()