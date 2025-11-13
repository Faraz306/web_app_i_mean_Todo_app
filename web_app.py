import streamlit as st
from get_write_todoos import get_todos, write_todos

if 'todos' not in st.session_state:
    st.session_state.todos = get_todos()

def add_todo():
    todo = st.session_state["new_todo"].strip()
    if todo:
        st.session_state.todos.append(todo)
        write_todos(st.session_state.todos)
        st.session_state["new_todo"] = ""

st.title("Yamaan_Faraz's To-Do App")
st.subheader("To-Do App Made By Yamaan_Faraz")
st.text("A successful To-Do App Made By Yamaan_Faraz")

for index, todo in enumerate(st.session_state.todos):
    checkbox = st.checkbox(todo, key=todo)
    if checkbox:
        st.session_state.todos.pop(index)
        write_todos(st.session_state.todos)
        del st.session_state[todo]
        st.rerun()


st.text_input(label="Enter your To-Do",
              placeholder="Add A To-Do",
              on_change=add_todo,
              key="new_todo")