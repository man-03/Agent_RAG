import streamlit as st
from agent_runner import query_agent
from langchain_community.document_loaders import PyPDFLoader
from langchain_community.vectorstores import Chroma
from langchain.embeddings import HuggingFaceEmbeddings
from langchain.chains import RetrievalQA
from langchain_groq import ChatGroq
import os

st.set_page_config(page_title="Chat with AI Agent", layout="centered")
st.title("💬 Chat with AI Agent")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Sidebar
st.sidebar.title("⚙️ About")
st.sidebar.markdown("Built with **Groq LLM**, **LangChain**, and **Tavily**.")

# Upload section
st.sidebar.subheader("📎 Upload Document")
uploaded_file = st.sidebar.file_uploader("Upload a PDF", type="pdf")

retriever = None

# If file uploaded, load and embed
if uploaded_file:
    with open("temp.pdf", "wb") as f:
        f.write(uploaded_file.read())

    loader = PyPDFLoader("temp.pdf")
    pages = loader.load_and_split()

    embeddings = HuggingFaceEmbeddings()
    vectordb = Chroma.from_documents(pages, embeddings)
    retriever = vectordb.as_retriever()
    st.sidebar.success("✅ PDF loaded and ready!")

# Chat history preview
st.sidebar.subheader("🕘 Chat History")
for msg in st.session_state.messages:
    if msg["role"] == "user":
        preview = msg["content"][:50] + ("..." if len(msg["content"]) > 50 else "")
        st.sidebar.markdown(f"**You:** {preview}")

# Clear chat button
if st.sidebar.button("🗑️ Clear Chat"):
    st.session_state.messages = []
    st.rerun()

# Display previous messages
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Input
if prompt := st.chat_input("Ask me anything..."):
    # Show user input
    with st.chat_message("user"):
        st.markdown(prompt)
    st.session_state.messages.append({"role": "user", "content": prompt})

    # Respond using file-based agent or fallback
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                if retriever:
                    llm = ChatGroq(model_name="llama3-70b-8192")
                    qa_chain = RetrievalQA.from_chain_type(llm=llm, retriever=retriever)
                    response = qa_chain.run(prompt)
                else:
                    response = query_agent(prompt)
            except Exception as e:
                response = f"❌ Error: {e}"
        st.markdown(response)

    st.session_state.messages.append({"role": "assistant", "content": response})
