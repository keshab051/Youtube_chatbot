# YouTube Chatbot

A chatbot that answers questions about any YouTube video using its transcript.

## What it does
- Takes a YouTube video URL as input
- Fetches the video transcript
- Lets you ask questions about the video content
- Answers are based only on what was said in the video

## Files
- `chatbot.py` — Streamlit frontend (chat interface)
- `chatbot_backend.py` — Backend logic (transcript fetching, embeddings, RAG chain)

## How to run

1. Clone the repo
2. Install dependencies
```bash
pip install -r requirements.txt
```
3. Add your HuggingFace API token to a `.env` file
```
HUGGINGFACEHUB_API_TOKEN=hf_your_token_here
```
4. Run the app
```bash
streamlit run chatbot_with_streamlit/chatbot.py
```

## Tech used
- Streamlit
- LangChain
- FAISS
- HuggingFace (Mistral-7B + MiniLM embeddings)
- youtube-transcript-api
