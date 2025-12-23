# 📚 DocuChat - AI-Powered Document Q&A

<div align="center">

![DocuChat Banner](https://img.shields.io/badge/AI-Powered-blue?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.11+-green?style=for-the-badge&logo=python)
![React](https://img.shields.io/badge/React-18+-61DAFB?style=for-the-badge&logo=react)
![FastAPI](https://img.shields.io/badge/FastAPI-0.121+-009688?style=for-the-badge&logo=fastapi)

**Your intelligent document assistant powered by RAG (Retrieval-Augmented Generation)**

[Features](#-features) • [Demo](#-demo) • [Tech Stack](#-tech-stack) • [Installation](#-installation) • [Usage](#-usage)

</div>

---

## 🎯 Quick Overview

**What**: AI-powered document Q&A system using RAG (Retrieval-Augmented Generation)  
**Why**: Enables users to upload documents and ask natural language questions about their content  
**How**: Combines vector search (ChromaDB) with LLM reasoning (Llama 3.3) for accurate, cited answers

### Use Cases

- 📚 **Research**: Query academic papers and research documents
- 📄 **Legal**: Search through contracts and legal documents
- 📊 **Business**: Analyze reports and presentations
- 📖 **Education**: Study from textbooks and lecture notes

---

## ✨ What Makes This Different

✅ **Multi-User Support** - Complete user isolation with Google OAuth  
✅ **Source Citations** - Every answer includes exact document references  
✅ **Production-Ready** - FastAPI backend + React frontend  
✅ **Semantic Search** - Vector embeddings for intelligent retrieval  
✅ **Multiple Formats** - Supports PDF, DOCX, and TXT files

---

## 🎯 What is DocuChat?

DocuChat is a production-ready AI application that allows users to upload documents (PDF, DOCX, TXT) and have intelligent conversations about their content. Using advanced RAG technology, it provides accurate, context-aware answers with source citations.

### 🌟 Key Highlights

- **🔐 Secure Authentication** - Google OAuth 2.0 integration
- **📄 Multi-Format Support** - PDF, DOCX, and TXT files
- **🧠 Intelligent Q&A** - Powered by Llama 3.3 70B via Groq
- **🎯 Source Citations** - Every answer backed by document references
- **⚡ Fast & Efficient** - Vector similarity search with ChromaDB
- **👥 Multi-User** - Complete user isolation and data privacy
- **🎨 Beautiful UI** - Modern, responsive React interface

---

## ✨ Features

### Core Functionality

- ✅ **Document Upload & Management**

  - Drag-and-drop multiple files
  - Support for PDF, DOCX, and TXT formats
  - Automatic text extraction and processing
  - Delete documents with complete cleanup

- ✅ **Smart Document Processing**

  - Intelligent chunking with overlap preservation
  - Semantic embeddings (384-dimensional vectors)
  - Vector storage for lightning-fast retrieval
  - Automatic chunk optimization

- ✅ **AI-Powered Chat**

  - Context-aware responses
  - Source citations with chunk references
  - Real-time streaming (future enhancement)
  - Conversation persistence

- ✅ **User Management**
  - Google OAuth authentication
  - JWT token-based sessions
  - Complete data isolation per user
  - Secure document access control

---

## 🎬 Demo

### Login with Google OAuth

![Login Screen](images/image1.png)

### Upload Documents

![Upload Documents](images/image2.png)

### Chat Interface with Citations

![Chat Interface](images/image3.png)

---

## 🛠️ Tech Stack

### Backend

- **[FastAPI](https://fastapi.tiangolo.com/)** - Modern, high-performance Python web framework
- **[PostgreSQL](https://www.postgresql.org/)** - Relational database for user and document metadata
- **[ChromaDB](https://www.trychroma.com/)** - Vector database for semantic search
- **[SQLAlchemy](https://www.sqlalchemy.org/)** - SQL toolkit and ORM
- **[Groq API](https://groq.com/)** - Ultra-fast LLM inference (Llama 3.3 70B)
- **[HuggingFace Transformers](https://huggingface.co/)** - Embedding models (all-MiniLM-L6-v2)

### Frontend

- **[React 18](https://react.dev/)** - UI library
- **[Vite](https://vitejs.dev/)** - Next-generation frontend tooling
- **[Tailwind CSS](https://tailwindcss.com/)** - Utility-first CSS framework
- **[Axios](https://axios-http.com/)** - HTTP client
- **[React Router](https://reactrouter.com/)** - Client-side routing
- **[@react-oauth/google](https://www.npmjs.com/package/@react-oauth/google)** - Google OAuth integration

### AI/ML

- **RAG Pipeline** - Retrieval-Augmented Generation
- **Sentence Transformers** - Text embeddings
- **LangChain** - Document processing utilities
- **PyPDF, python-docx** - Document parsing

---

## 📋 Prerequisites

- Python 3.11+
- Node.js 18+
- PostgreSQL 14+
- Google Cloud Console account (for OAuth)
- Groq API key

---

## 🚀 Installation

### 1. Clone the Repository

```bash
git clone https://github.com/its-me-koustubhya/docuchat.git
cd docuchat
```

### 2. Backend Setup

```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Set up PostgreSQL database
psql postgres
CREATE DATABASE docuchat;
\q

# Create .env file
cp .env.example .env
```

**Configure `.env`:**

```bash
# Database
DATABASE_URL=postgresql://username:password@localhost/docuchat

# JWT
SECRET_KEY=your-secret-key-here  # Generate: python -c "import secrets; print(secrets.token_urlsafe(32))"
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=1440

# Google OAuth
GOOGLE_CLIENT_ID=your-google-client-id.apps.googleusercontent.com
GOOGLE_CLIENT_SECRET=your-google-client-secret

# Groq API
GROQ_API_KEY=your-groq-api-key
MODEL_NAME=llama-3.3-70b-versatile

# Embeddings
EMB_MODEL_NAME=all-MiniLM-L6-v2
```

**Initialize database:**

```bash
python -m backend.app.init_db
```

**Start backend server:**

```bash
uvicorn backend.app.main:app --reload
```

Backend will run on `http://localhost:8000`

### 3. Frontend Setup

```bash
cd frontend

# Install dependencies
npm install

# Create .env file
echo "VITE_GOOGLE_CLIENT_ID=your-google-client-id.apps.googleusercontent.com" > .env

# Start development server
npm run dev
```

Frontend will run on `http://localhost:5173`

---

## 🎮 Usage

### 1. **Authentication**

- Open `http://localhost:5173`
- Click "Sign in with Google"
- Authenticate with your Google account

### 2. **Upload Documents**

- Click "Upload Document(s)" button
- Select one or multiple files (PDF, DOCX, TXT)
- Wait for processing to complete

### 3. **Ask Questions**

- Type your question in the chat input
- Press Send or hit Enter
- Receive AI-generated answers with source citations

### 4. **Manage Documents**

- View all uploaded documents in the sidebar
- Click to select specific documents
- Delete documents using the trash icon

---

## 📁 Project Structure

```
docuchat/
├── backend/
│   ├── app/
│   │   ├── auth/
│   │   │   ├── dependencies.py      # Auth middleware
│   │   │   ├── jwt_handler.py       # JWT token management
│   │   │   ├── google_oauth.py      # Google OAuth verification
│   │   │   ├── routes.py            # Auth endpoints
│   │   │   └── schemas.py           # Auth data models
│   │   ├── documents/
│   │   │   ├── chat_schemas.py      # Chat data models
│   │   │   ├── doc_schemas.py       # Document data models
│   │   │   ├── file_handler.py      # File storage
│   │   │   ├── routes.py            # Document/chat endpoints
│   │   │   └── text_processor.py    # Document processing pipeline
│   │   ├── rag/
│   │   │   ├── embeddings.py        # Vector operations
│   │   │   └── rag.py               # RAG logic
│   │   ├── config.py                # Configuration management
│   │   ├── database.py              # Database connection
│   │   ├── init_db.py               # Database initialization
│   │   ├── main.py                  # FastAPI application
│   │   └── models.py                # SQLAlchemy models
│   ├── chroma_db/                   # Vector database storage
│   ├── uploads/                     # Document storage
│   ├── requirements.txt
│   └── .env
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   │   ├── ChatInterface.jsx
│   │   │   ├── MessageBubble.jsx
│   │   │   ├── Sidebar.jsx
│   │   │   └── UploadButton.jsx
│   │   ├── pages/
│   │   │   ├── Dashboard.jsx
│   │   │   └── Login.jsx
│   │   ├── services/
│   │   │   └── api.js               # API client
│   │   ├── utils/
│   │   │   └── auth.js              # Auth utilities
│   │   ├── App.jsx
│   │   ├── main.jsx
│   │   └── index.css
│   ├── package.json
│   └── .env
├── images/
├── .gitignore
└── README.md
```

---

## 🔧 Configuration

### Google OAuth Setup

1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project
3. Enable Google+ API
4. Create OAuth 2.0 credentials
5. Add authorized redirect URI: `http://localhost:5173/auth/callback`
6. Copy Client ID and Client Secret to `.env` files

### Groq API Setup

1. Sign up at [Groq Console](https://console.groq.com/)
2. Generate an API key
3. Add to backend `.env` file

---

## 🧪 API Documentation

Once the backend is running, visit:

- **Swagger UI:** `http://localhost:8000/docs`
- **ReDoc:** `http://localhost:8000/redoc`

### Key Endpoints

```
Authentication:
POST   /auth/google          - Google OAuth login
GET    /auth/me              - Get current user
POST   /auth/logout          - Logout

Documents:
POST   /documents/upload     - Upload document(s)
GET    /documents            - List user's documents
DELETE /documents/{id}       - Delete document

Chat:
POST   /documents/chat       - Ask question about documents
```

---

## 🧠 How It Works

### RAG Pipeline

1. **Document Upload**

```
   User uploads PDF → Extract text → Clean text → Split into chunks
```

2. **Embedding Generation**

```
   Chunks → HuggingFace model → 384D vectors → Store in ChromaDB
```

3. **Query Processing**

```
   User question → Generate embedding → Search ChromaDB → Retrieve top 5 chunks
```

4. **Answer Generation**

```
   Context + Question → Groq/Llama 3.3 → Generate answer → Return with sources
```

### Key Features

- **Intelligent Chunking:** 500-token chunks with 50-token overlap
- **Semantic Search:** Cosine similarity in vector space
- **User Isolation:** All queries filtered by user_id
- **Source Attribution:** Every answer includes document references

---

## 🚧 Roadmap

- [ ] **Conversation Memory** - Remember chat history across sessions
- [ ] **Multi-document Queries** - Ask questions across all documents
- [ ] **Document Sharing** - Share documents with other users
- [ ] **Advanced RAG** - Query expansion, re-ranking, hybrid search
- [ ] **Export Conversations** - Download chat as PDF/Markdown
- [ ] **File Preview** - View documents in-app
- [ ] **Mobile App** - React Native version
- [ ] **Voice Input** - Speech-to-text for questions
- [ ] **Analytics Dashboard** - Usage statistics and insights

---

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 🙏 Acknowledgments

- **FastAPI** for the amazing web framework
- **Groq** for ultra-fast LLM inference
- **ChromaDB** for vector database simplicity
- **HuggingFace** for open-source embeddings
- **Google** for OAuth infrastructure
- **Tailwind CSS** for beautiful styling

---

## 📧 Contact

---

## 👤 Author

**Koustubhya Singh**  
Python Developer | Data Analyst

- 🌐 Website: [databyks.online](https://databyks.online)
- 💼 LinkedIn: [koustubhya-singh](https://linkedin.com/in/koustubhya-singh)
- 📧 Email: singh10api@gmail.com
- 🐙 GitHub: [@its-me-koustubhya](https://github.com/its-me-koustubhya)

---

## 📊 Stats

![Python](https://img.shields.io/badge/Language-Python-56.7%25-blue)
![JavaScript](https://img.shields.io/badge/Language-JavaScript-41.1%25-yellow)

**Project Complexity**: Advanced  
**Tech Stack**: 8+ technologies  
**Lines of Code**: 5000+

---

⭐ **If this helped you, please star the repository!**
