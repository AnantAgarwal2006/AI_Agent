# 🤖 AI Agent with Tool Calling & RAG

An AI-powered command-line assistant built using **Python**, **OpenAI-compatible APIs**, and **Retrieval Augmented Generation (RAG)**.

The assistant can understand user queries, decide when external tools are required, execute functions, retrieve information from a custom knowledge base, and generate context-aware responses.

The project demonstrates core AI agent concepts including:

- LLM integration
- Function calling
- Chained tool execution
- Streaming responses
- Embedding-based retrieval
- Knowledge base search
- Conversation memory

---

# ✨ Features

## 🧠 LLM Powered Assistant

- Conversational AI using OpenAI-compatible Chat Completion APIs
- Multi-turn conversation support
- Custom system instructions
- Context-aware responses
- Streaming token generation

---

# 🔧 Tool Calling

The assistant can automatically decide when external tools are required.

Implemented tools:

- ⏰ Current time retrieval
- 🌤️ Weather information retrieval
- 📍 User city retrieval
- 📚 Knowledge base search using RAG

Workflow:

```
User Query
     |
     ▼
LLM decides whether tool is required
     |
     ▼
Function execution
     |
     ▼
Tool result returned to LLM
     |
     ▼
Final response generation
```

---

# 🔄 Chained Tool Execution

The agent supports multi-step reasoning with tools.

Example flow:

```
User Question

      |
      ▼

LLM requests tool

      |
      ▼

Python executes function

      |
      ▼

Tool result returned

      |
      ▼

LLM generates final answer
```

Implemented features:

- Multiple tool calls in one query
- Tool result handling
- Maximum step safety limit
- Dynamic tool execution

---

# ⚡ Streaming Responses

The assistant provides real-time responses similar to ChatGPT.

Features:

- Token-by-token response streaming
- Real-time terminal output
- Tool call streaming support
- Keyboard interruption handling

---

# 📚 Retrieval Augmented Generation (RAG)

The assistant can answer company/document-related questions using a custom knowledge base.

RAG Pipeline:

```
Knowledge Documents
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

---

## RAG Implementation

The project implements:

- Text document loading
- Document chunking
- Embedding generation
- Local vector storage
- Vector similarity search
- Cosine similarity ranking
- Context injection into LLM prompts

Knowledge base examples:

- HR policies
- Leave policies
- Benefits information
- Company processes
- Internal documents

---

# 💾 Conversation Memory

The assistant supports persistent conversations.

Features:

- Save conversations locally
- Resume previous chats
- Start new conversations
- View saved chat history

Available commands:

```
/new       → Start a new conversation

/chats     → View saved conversations

/resume    → Continue previous conversation
```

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
- JSON-based storage

---

# 📂 Project Structure

```
AI_Agent/
│
├── simple_ai_assistant.py     # Main AI agent loop
│
├── tools.py                   # Tool definitions and execution
│
├── rag.py                     # Retrieval Augmented Generation pipeline
│
├── memory.py                  # Conversation storage and retrieval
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

## 1. User Input

The user enters a query in the terminal.

Example:

```
User:
What is the leave policy?
```

---

## 2. LLM Decision Making

The LLM analyzes the query and decides whether to:

- Answer directly from its knowledge
- Call an external tool
- Search the knowledge base

---

## 3. Tool Execution

When a tool is required:

```
LLM
 |
Function Call
 |
Python Tool Execution
 |
Tool Result
 |
LLM
 |
Final Response
```

---

## 4. RAG Retrieval

For knowledge-base questions:

```
User Query

    |
    ▼

Generate Query Embedding

    |
    ▼

Compare with Stored Vectors

    |
    ▼

Retrieve Relevant Chunks

    |
    ▼

Provide Context to LLM

    |
    ▼

Generate Final Answer
```

---

# 🔧 Available Tools

## ⏰ Current Time

Returns current date and time information.

Example:

```
User:
What time is it?
```

---

## 🌤️ Weather

Retrieves weather information using an external weather API.

Example:

```
User:
Weather in Jaipur?
```

---

## 📍 User City

Provides the configured user city when required by the assistant.

---

## 📚 Knowledge Base Search

Searches documents using embedding similarity.

Used for:

- Company policies
- HR information
- Benefits
- Internal documentation

Example:

```
User:
Explain the leave policy.
```

The system retrieves relevant document chunks and generates an answer using the retrieved context.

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

KB_FOLDER=knowledge_base
VECTOR_STORE_FILE=vector_store.json
```

---

# ▶️ Running the Project

Start the assistant:

```bash
python simple_ai_assistant.py
```

---

# 💬 Example Conversation

## Normal Query

```
User:
Explain Python decorators in simple words.

Assistant:
A decorator is a function that modifies another function's behavior...
```

---

## Knowledge Base Query

```
User:
What is the leave policy?

Assistant:
According to leave_policy.txt #3,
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
- Conversation Memory
- API Integration
- JSON Data Handling
- Modular Python Design

---

# 👨‍💻 Author

**Anant Agarwal**

GitHub:

https://github.com/AnantAgarwal2006
