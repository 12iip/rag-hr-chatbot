import streamlit as st
import requests
import os

# Configure page
st.set_page_config(page_title="HR Chatbot", page_icon="💼")

# Title
st.title("💼 HR Policy Chatbot")
st.write("Ask me anything about company HR policies!")

# API endpoint
API_URL = os.getenv("API_URL", "http://localhost:8000")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
        if "sources" in message:
            with st.expander("View sources"):
                for i, source in enumerate(message["sources"]):
                    st.text_area(f"Source {i+1}", source, height=100)

# Chat input
if prompt := st.chat_input("Ask a question about HR policies..."):
    # Add user message
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)
    
    # Get response from API
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                response = requests.post(
                    f"{API_URL}/query",
                    json={"question": prompt}
                )
                result = response.json()
                
                # Display answer
                st.markdown(result["answer"])
                
                # Display sources
                with st.expander("View sources"):
                    for i, source in enumerate(result["sources"]):
                        st.text_area(f"Source {i+1}", source, height=100, key=f"source_{i}")
                
                # Add to history
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": result["answer"],
                    "sources": result["sources"]
                })
            except Exception as e:
                st.error(f"Error: {str(e)}")

# Sidebar
with st.sidebar:
    st.header("About")
    st.write("This chatbot uses RAG (Retrieval-Augmented Generation) to answer questions about HR policies.")
    st.write("**Features:**")
    st.write("- FAISS vector search")
    st.write("- BM25 re-ranking")
    st.write("- Query caching")
    st.write("- Source attribution")
