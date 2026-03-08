import streamlit as st
 
from chatbot_backend import ask_question

import os


# Page config
st.set_page_config(page_title="YouTube Chatbot", page_icon="🎥")

st.title("🎥 YouTube Chatbot")
st.write("Ask questions about any YouTube video")

# Session state for chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Input for YouTube URL
youtube_url = st.text_input("Enter YouTube Video URL")

# Button to process video
if st.button("Process Video"):
    if youtube_url:
        with st.spinner("Processing video..."):
            # Here you will call your backend function
            # Example:
            # vector_store = process_video(youtube_url)

            st.success("Video processed successfully!")
            st.session_state.video_processed = True
    else:
        st.warning("Please enter a YouTube URL")

# Display chat history
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Chat input
if prompt := st.chat_input("Ask something about the video..."):

    # User message
    st.session_state.messages.append({"role": "user", "content": prompt})

    with st.chat_message("user"):
        st.markdown(prompt)

    # Bot response
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            
            # Call your RAG function here
            # Example:
            response = ask_question(prompt,youtube_url)

            # response = "This is where your LLM response will appear."

            st.markdown(response)

    st.session_state.messages.append({"role": "assistant", "content": response})