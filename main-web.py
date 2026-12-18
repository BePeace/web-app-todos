# uv run streamlit run task-manager/main-web.py
import streamlit as st

# PYTHONPATH=. streamlit run task-manager/main-web.py
#set the above command for streamlit to find the module folder
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import functions as mf

FILEPATH = "todos.txt"

def add_todo():
    new_todo = st.session_state['new_todo'] + "\n"
    st.session_state['new_todo'] = ""
    todos = mf.get_todos(FILEPATH)
    todos.append(new_todo)
    mf.write_todos(todos, filepath=FILEPATH)


st.title("My ToDo App")
st.subheader("This is my todo app")
st.write("This app improves productivity")

todos = mf.get_todos(FILEPATH)
for index,todo in enumerate(todos):
    checkbox = st.checkbox(todo, key=index)
    if checkbox:
        x = todos.pop(index)
        mf.write_todos(todos, filepath=FILEPATH)
        # delete the todo from session state dictionary as well
        del st.session_state[str(index)]
        # this is needed for checkboxes
        st.rerun()

st.text_input(label="Enter a todo", placeholder="Enter a todo",
              label_visibility="collapsed",
              on_change=add_todo, key="new_todo")

