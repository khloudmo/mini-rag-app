# Mini RAG Application #

A lightweight Retrieval-Augmented Generation (RAG) application built with FastAPI, Ollama, and Qdrant. The project allows users to upload PDF or text documents, process them into embeddings, store them in a vector database, and ask natural language questions answered using only the uploaded documents.




https://github.com/user-attachments/assets/f1d1d068-3291-495c-a9a7-652b562a3cd9




## Features ##

📄 Upload PDF and TXT documents

✂️ Automatic document chunking

🧠 Generate embeddings using Ollama

🗂️ Store embeddings in Qdrant Vector Database

🔍 Semantic similarity search

💬 Retrieval-Augmented Generation (RAG)

⚡ FastAPI REST API

🛢️ MongoDB for metadata storage

🔄 Collection reset support

📚 Multiple document processing

🎯 Context-aware question answering

## Tech Stack ##

Backend

FastAPI

Python 3.12

Uvicorn

AI & LLM

Ollama

## Embedding Models ## 

Large Language Models (LLMs)

Vector Database

Qdrant

Database

MongoDB

## Libraries ##

Pydantic

Requests

Motor

PyPDF

LangChain Text Splitters

# Project Structure #

src/
├── controllers/
├── helpers/
├── models/
├── routes/
├── stores/
│   ├── llm/
│   └── vectordb/
├── assets/
└── main.py

## Installation ##

Clone the repository:

git clone https://github.com/YOUR_USERNAME/mini-rag-app.git
cd mini-rag-app

Create a virtual environment:

python -m venv .venv

Activate it:

Windows

.venv\Scripts\activate

## Install dependencies: ##

pip install -r requirements.txt

```bash
python -m uvicorn src.main:app --reload
```

🔧 Configure Environment Variables

Create a .env file.

Example:

APP_NAME=mini-rag-app

GENERATION_BACKEND=OLLAMA
EMBEDDING_BACKEND=OLLAMA

OLLAMA_HOST=http://localhost:11434

GENERATION_MODEL_ID=llama3.2

EMBEDDING_MODEL_ID=nomic-embed-text
EMBEDDING_MODEL_SIZE=768

VECTORDB_BACKEND=QDRANT
QDRANT_PATH=./qdrant_data

MONGODB_URI=mongodb://localhost:27017
MONGODB_DATABASE=mini_rag

▶️ Run the Application

Start Ollama:

ollama serve

Download the required models:

ollama pull llama3.2
ollama pull nomic-embed-text

Run MongoDB.

Start the API:

python -m uvicorn src.main:app --reload

 API Documentation

Swagger UI:

http://127.0.0.1:8000/docs

 API Workflow

1️⃣ Upload a document

POST /api/v1/data/upload/{project_id}

Returns:

{
  "file_id": "..."
}

2️⃣ Process the document

POST /api/v1/data/process/{project_id}

Example:

{
  "file_id": "...",
  "chunk_size": 1000,
  "overlap_size": 20,
  "do_reset": true
}

3️⃣ Ask questions

POST /api/v1/query/{project_id}

Example:

{
  "question": "What are the benefits of AI?"
}

🔄 RAG Pipeline

User Upload
      │
      ▼
Document Loader
      │
      ▼
Text Chunking
      │
      ▼
Embedding Model
      │
      ▼
Qdrant Vector Database
      │
      ▼
Similarity Search
      │
      ▼
Relevant Context
      │
      ▼
LLM (Ollama)
      │
      ▼
Final Answer

📸 Screenshots

Add screenshots here:

Swagger API

Upload Endpoint

Process Endpoint

Query Endpoint

Successful Responses

🎥 Demo

Add your demo video or GIF here.

🔮 Future Improvements

Streaming responses

Chat history

Hybrid Search

Reranking

Source citation

Multi-document retrieval

Authentication

Web Interface (Next.js or Streamlit)

👩‍💻 Author

Kholoud Mohamed

AI Engineer | NLP | LLMs | RAG | FastAPI

GitHub:https://github.com/khloudmo
