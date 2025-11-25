import streamlit as st
import os
from rag_engine import ask_bot

# Page Config
st.set_page_config(page_title="School WhatsApp Chatbot", page_icon="🏫")

st.title("🏫 School WhatsApp Chatbot (Test UI)")
st.markdown("Use this interface to test the chatbot responses before connecting it to WhatsApp.")

# Sidebar for configuration
with st.sidebar:
    st.header("Configuration")
    
    # Check if API Key is in env
    env_key = os.getenv("GROQ_API_KEY")
    if not env_key:
        api_key = st.text_input("Enter Groq API Key", type="password")
        if api_key:
            os.environ["GROQ_API_KEY"] = api_key
            st.success("API Key set!")
    else:
        st.success("Groq API Key found in environment.")
    
    st.divider()
    st.markdown("### How to use")
    st.markdown("1. Enter a question in the chat box.")
    st.markdown("2. The bot will answer based on `school_faq.csv`.")
    st.markdown("3. If the answer is wrong, update the CSV file.")

# Chat Interface
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# User Input
if prompt := st.chat_input("Ask a question about the school..."):
    # Add user message to history
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Generate response
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            response = ask_bot(prompt)
            st.markdown(response)
            st.session_state.messages.append({"role": "assistant", "content": response})
