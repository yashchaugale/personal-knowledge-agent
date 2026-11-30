
# Personal Knowledge Agent

An AI-powered personal knowledge management system that remembers, retrieves, and connects information across notes, bookmarks, and documents.

## Features

- FastAPI backend
- Modular API architecture
- Chat API with request validation
- Environment-based application configuration
- Automated API testing with Pytest

## Tech Stack

- Python 3.12
- FastAPI
- Pydantic
- Pydantic Settings
- Uvicorn
- Pytest
- HTTPX

## Project Structure

```text
backend/
├── app/
│   ├── api/
│   │   └── routes/
│   │       ├── health.py
│   │       └── chat.py
│   ├── core/
│   │   └── config.py
│   ├── models/
│   ├── schemas/
│   │   └── chat.py
│   ├── services/
│   └── main.py
└── tests/
    ├── test_health.py
    └── test_chat.py
```

## Setup

### 1. Clone the repository

```bash
git clone https://github.com/yashchaugale/personal-knowledge-agent.git
cd personal-knowledge-agent
```

### 2. Create a virtual environment

```bash
python3.12 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Configure environment variables

```bash
cp .env.example .env
```

### 5. Run the backend

```bash
python -m uvicorn backend.app.main:app --reload
```

### 6. Open API documentation

http://127.0.0.1:8000/docs

## Run Tests

```bash
python -m pytest -v
```

## Project Status

Day 1: Backend foundation, modular architecture, configuration, Pydantic schemas, chat API, and automated tests.

## Planned Features

- Multi-source knowledge ingestion
- Semantic and hybrid retrieval
- Citation-aware RAG
- Persistent user memory
- Agentic investigation
- Knowledge graph
- Evaluation framework
- Local LLM support
