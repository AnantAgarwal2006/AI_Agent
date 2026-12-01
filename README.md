# 🤖 AI Agent with Tool Calling & RAG

An AI-powered command-line assistant built with **Python** and **OpenAI-compatible APIs**.

The agent can understand user queries, decide when external tools are required, execute functions, search a custom knowledge base using **Retrieval Augmented Generation (RAG)**, and generate context-aware responses.

This project demonstrates the core components of modern AI Agents:
- LLM integration
- Function Calling
- Chained Tool Execution
- Streaming Responses
- Embedding-based Retrieval
- Knowledge Base Search

---

# ✨ Features

## 🧠 LLM Powered Assistant

- Conversational AI using OpenAI-compatible Chat Completion APIs
- Multi-turn conversation support
- Custom system instructions
- Context-aware responses

---

## 🔧 Tool Calling

The AI agent can automatically decide when to use external tools.

Implemented tools:

- ⏰ Get current date and time
- 🌤️ Fetch live weather information
- 📍 Get user city
- 📚 Search knowledge base

---

## 🔄 Chained Tool Calling

The agent supports multi-step tool execution.

Workflow:

```
User Query
     |
     ▼
LLM decides tool usage
     |
     ▼
Execute Tool
     |
     ▼
Return Tool Result
     |
     ▼
Generate Final Response
```

Features:

- Multiple tool calls
- Tool result handling
- Step limit safety mechanism

---

## ⚡ Streaming Responses

The assistant provides ChatGPT-like streaming responses.

Features:

- Token-by-token response generation
- Real-time output display
- Keyboard interruption handling

---

# 📚 Retrieval Augmented Generation (RAG)

The agent can answer questions using information from a custom knowledge base.

Implemented RAG pipeline:

```
Documents
     |
     ▼
Document Chunking
     |
     ▼
Embedding Generation
     |
     ▼
Vector Storage
     |
     ▼
Similarity Search
     |
     ▼
Relevant Context Retrieval
     |
     ▼
LLM Response
```

### RAG Features

- Load text documents
- Split documents into chunks
- Generate embeddings
- Store vectors locally
- Search using cosine similarity
- Retrieve relevant information
- Generate answers based on retrieved context

---

# 🛠️ Tech Stack

- Python 3.x
- OpenAI Python SDK
- OpenAI-compatible APIs
- NumPy
- Requests
- python-dotenv
- Embeddings
- Cosine Similarity
- wttr.in Weather API

---

# 📂 Project Structure

```
AI_Agent/
│
├── simple_ai_assistant.py     # Main AI agent loop
│
├── tools.py                   # Tool definitions and execution
│
├── rag.py                     # RAG pipeline and retrieval
│
├── Knowledge_Base/            # Knowledge base documents
│
├── vector_store.json          # Stored embeddings
│
├── Utilities/
│   └── utilities.py           # Logging utilities
│
├── requirements.txt
├── README.md
└── .env                       # Environment variables
```

---

# ⚙️ How It Works

### 1. User Input

The user enters a question.

Example:

```
User:
What is the leave policy?
```

---

### 2. LLM Decision

The model decides whether to:

- Answer directly
- Call an external tool
- Search the knowledge base

---

### 3. Tool Execution

If a tool is required:

```
LLM
 |
Tool Call
 |
Python Function
 |
Tool Result
 |
LLM
 |
Final Answer
```

---

### 4. Knowledge Retrieval

For document-related queries:

```
Question
    |
Embedding Generation
    |
Vector Similarity Search
    |
Relevant Chunks
    |
LLM Context
    |
Final Response
```

---

# 🔧 Available Tools

## 🕒 Current Time

Returns the current system date and time.

Example:

```
User:
What time is it?
```

---

## 🌤️ Weather

Fetches live weather information using the wttr.in API.

Example:

```
User:
What is the weather in Jaipur?
```

---

## 📍 User City

Returns the default user city when required.

---

## 📚 Knowledge Base Search

Searches company documents using embedding similarity.

Used for:

- HR policies
- Leave policies
- Medical benefits
- Hiring information
- Travel expenses
- Company documents

Example:

```
User:
What is the leave policy?
```

The agent retrieves relevant document chunks and answers using the retrieved information.

---

# 🚀 Installation

Clone the repository:

```bash
git clone https://github.com/AnantAgarwal2006/AI_Agent.git
```

Move into the project:

```bash
cd AI_Agent
```

Create virtual environment:

```bash
python -m venv .venv
```

Activate environment:

Windows:

```bash
.venv\Scripts\activate
```

Linux/macOS:

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

# 🔑 Environment Variables

Create a `.env` file:

```env
BASE_URL=your_openai_base_url
API_KEY=your_api_key
MODEL=your_model_name

EMBED_MODEL=your_embedding_model
KB_FOLDER=path_to_knowledge_base
VECTOR_STORE_FILE=vector_store.json
```

---

# ▶️ Run the Project

```bash
python simple_ai_assistant.py
```

---

# 💬 Example Conversation

### Weather Query

```
User:
What's the weather in Delhi?

Assistant:
Delhi: 🌤️ +29°C
```

---

### Knowledge Base Query

```
User:
What is the medical policy?

Assistant:
According to medical_policy.txt #2,
employees receive...
```

---

# 📦 Dependencies

```
openai
python-dotenv
requests
numpy
```

---

# 📚 Concepts Demonstrated

- Large Language Models (LLMs)
- AI Agent Architecture
- OpenAI Function Calling
- Tool Calling
- Chained Tool Execution
- Streaming Responses
- Prompt Engineering
- Embeddings
- Vector Search
- Cosine Similarity
- Retrieval Augmented Generation (RAG)
- Knowledge Base Retrieval
- API Integration
- JSON Handling
- Modular Python Architecture

---

# 🚧 Future Improvements

- Persistent conversation memory
- ChromaDB vector database
- MCP tool integration
- LangGraph agent workflow
- Multi-agent systems
- Web search integration
- File analysis agent
- Code execution tools
- FastAPI backend
- Docker deployment
- Cloud deployment

---

# 👨‍💻 Author

**Anant Agarwal**

GitHub:
https://github.com/AnantAgarwal2006

---

⭐ If you found this project useful, consider giving it a star!
