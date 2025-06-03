# Agent_RAG
# 🤖 AI Chat Agent with PDF Upload (LangChain + Groq + Streamlit)

This project is a ChatGPT-style AI assistant built using **LangChain**, **Groq's LLMs**, and **Streamlit**.  
It supports **real-time conversation**, **context awareness**, and **document-based answering** via PDF uploads.

---

## 🚀 Features

- 💬 Chat interface (ChatGPT-style) with session memory  
- 📎 Upload PDF files and get instant AI-generated summaries  
- 🔍 Ask follow-up questions based on uploaded documents  
- 🧠 Powered by Groq's fast `llama3-70b-8192` model  
- ⚡ Lightweight local embeddings using `all-MiniLM-L6-v2`  
- 📂 Sidebar with chat history and file upload  
- 🌙 Dark mode UI for modern appearance

---

## 🛠️ Tech Stack

| Layer       | Tool/Library                        |
|-------------|-------------------------------------|
| UI          | Streamlit                           |
| LLM         | Groq (`llama3-70b-8192`)            |
| Framework   | LangChain                           |
| Embeddings  | SentenceTransformer (`MiniLM`)      |
| Vector DB   | ChromaDB (in-memory)                |
| Doc Loader  | LangChain PyPDFLoader               |

---

## 📥 Setup Instructions

### 1. Clone the Repo

```bash
git clone https://github.com/your-username/ai-chat-agent.git
cd ai-chat-agent
2. Create Virtual Environment
bash
Copy
Edit
python -m venv venv
venv\Scripts\activate       # Windows
# or
source venv/bin/activate    # macOS/Linux
3. Install Requirements
bash
Copy
Edit
pip install -r requirements.txt
Or install manually:

bash
Copy
Edit
pip install streamlit langchain langchain-community langchain-groq chromadb pypdf sentence-transformers
4. Set Up API Keys
Create a .env file in the root directory with:

ini
Copy
Edit
GROQ_API_KEY=your_groq_api_key
TAVILY_API_KEY=your_tavily_key  # optional
▶️ Run the App
bash
Copy
Edit
streamlit run app.py
Visit: http://localhost:8501

📎 Example Usage
Upload a PDF (e.g., project report, policy doc)

Get an instant summary from the AI

Ask follow-up questions like:

"What are the key challenges mentioned?"

"Who are the stakeholders?"

Or chat freely even without uploading a file

🧠 How It Works
Uploaded PDFs are parsed and embedded using MiniLM

Stored in Chroma vector DB

User queries are passed to RetrievalQA chain with Groq's LLM

If no file is uploaded, it uses standard Groq agent logic
