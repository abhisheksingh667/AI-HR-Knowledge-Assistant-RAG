# 🤖 AI HR Knowledge Assistant using RAG

An AI-powered HR Knowledge Assistant built using **Retrieval-Augmented Generation (RAG)** that answers employee questions from HR policy documents and employee handbooks.
The application uses **LangChain**, **ChromaDB**, **Hugging Face Embeddings**, **Groq Llama 3**, and **Streamlit** to provide accurate, document-grounded responses.

---

## 🚀 Features

- 📄 Upload HR policy PDFs
- 🔍 Semantic search using ChromaDB
- 🤖 AI-powered question answering with Groq Llama 3
- 📚 Retrieval-Augmented Generation (RAG)
- 🧩 Automatic document chunking
- 🧠 Hugging Face BGE Embeddings
- 💬 Interactive Streamlit chat interface
- 📌 Source document and page citations
- ⚡ Fast document retrieval using vector embeddings

---

## 🏗️ Architecture

```
                User Question
                      │
                      ▼
             Streamlit Interface
                      │
                      ▼
              LangChain Retriever
                      │
                      ▼
                 Chroma Vector DB
                      │
                      ▼
          Relevant Document Chunks
                      │
                      ▼
              Prompt + Context
                      │
                      ▼
            Groq Llama 3.3 70B LLM
                      │
                      ▼
                 Final Response
```

---

## 📂 Project Structure

```
AI_HR_Knowledge_Assistant/
│
├── app.py
├── test.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── data/
│
├── src/
│   ├── __init__.py
│   ├── config.py
│   ├── loader.py
│   ├── splitter.py
│   ├── embeddings.py
│   ├── vectorstore.py
│   ├── retriever.py
│   ├── llm.py
│   ├── chain.py
│   └── utils.py
│
└── vectordb/
```

---

## 🛠️ Tech Stack

- Python
- LangChain
- ChromaDB
- Hugging Face Embeddings
- Groq API
- Llama 3.3 70B
- Streamlit
- PyPDF
- Sentence Transformers

---

## 💬 Sample Questions

```
How many privilege leaves are employees entitled to?

Can privilege leave be carried forward?

What is leave encashment?

What is the maternity leave policy?

Who approves leave requests?
```

---

## 🔍 How It Works

1. HR policy PDFs are loaded.
2. Documents are split into smaller chunks.
3. Chunks are converted into vector embeddings.
4. Embeddings are stored in ChromaDB.
5. User asks a question.
6. Retriever fetches the most relevant chunks.
7. Groq Llama 3 generates an answer using retrieved context.
8. Source document and page number are displayed.

---

## 📈 Future Improvements

- Conversation Memory
- Hybrid Search (BM25 + Vector Search)
- Multi-PDF Management
- Docker Deployment
- Authentication
- Admin Dashboard

---

## 👨‍💻 Author

**Abhishek Singh**

GitHub: https://github.com/yourusername

LinkedIn: https://linkedin.com/in/yourlinkedin

---

## ⭐ If you like this project

Give it a ⭐ on GitHub!
