import os
from dotenv import load_dotenv
import streamlit as st

load_dotenv()

if not os.getenv("ANTHROPIC_API_KEY"):
    st.error("ANTHROPIC_API_KEY not found. Add it to your .env file.")
    st.stop()

from agents.coordinator import coordinator

st.set_page_config(page_title="Upwork Job Finder", page_icon="💼", layout="centered")
st.title("Upwork Job Finder")

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

if prompt := st.chat_input("Ask me to find jobs, write a cover letter, or help with your application..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        def stream_chunks():
            for chunk in coordinator.run(prompt, stream=True):
                if chunk.content:
                    yield chunk.content

        full_response = st.write_stream(stream_chunks())

    st.session_state.messages.append({"role": "assistant", "content": full_response})
