import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000/chat"

st.set_page_config(page_title="OpenGemini")
st.title("🧠 OpenGemini")

if "chat" not in st.session_state:
    st.session_state.chat = []

query = st.text_input("Ask OpenGemini")

if st.button("Send") and query:
    res = requests.post(API_URL, json={"query": query}).json()
    st.session_state.chat.append(("You", query))
    st.session_state.chat.append(("OpenGemini", res["response"]))

for role, msg in st.session_state.chat:
    st.markdown(f"**{role}:** {msg}")
