import streamlit as st
import requests

st.set_page_config(page_title="AI Chatbox", page_icon="🤍")
st.title("AI Chatbox 🤍")

if "history" not in st.session_state:
    st.session_state.history = []

user_input = st.text_input("You:")

if user_input:
    res = requests.post(
        "http://127.0.0.1:8000/chat",
        json={"message": user_input}
    )
    reply = res.json()["reply"]
    st.session_state.history.append(("You", user_input))
    st.session_state.history.append(("AI", reply))

for role, msg in st.session_state.history:
    st.write(f"**{role}:** {msg}")
