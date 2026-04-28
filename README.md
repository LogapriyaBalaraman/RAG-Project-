# AI-Powered Exam Preparation Coach

A full-stack system that helps students prepare for exams through personalized study plans, concept tutoring, quiz generation, performance analysis, and progress tracking.

The backend is built with **FastAPI** (Python 3.11+) and combines:
- A **RAG pipeline** (LangChain + FAISS) for grounding answers in uploaded study materials.
- A **multi-agent architecture** coordinated via an internal MCP (Model Context Protocol) message router.
- **SQLite + SQLAlchemy** for zero-infrastructure persistence.
- The **OpenAI Chat Completions API** (or any compatible provider) for LLM calls.
- **OAuth2 Authentication** with JWT for secure user access.

---

## Prerequisites

- Python 3.11 or higher
- pip

---

## Setup

```bash
# 1. Clone the repository
git clone <repo-url>
cd ai-exam-prep-coach

# 2. Create and activate a virtual environment
python -m venv .venv
source .venv/bin/activate        # Linux / macOS
# .venv\Scripts\activate         # Windows

# 3. Install dependencies
pip install -r requirements.txt

# 4. Configure environment variables
cp .env.example .env
# Open .env and set OPENAI_API_KEY, SECRET_KEY, and other values

# 5. Start the server
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

The API will be available at `http://localhost:8000`.  
Interactive docs (Swagger UI) are at `http://localhost:8000/docs`.

---

## Authentication

This project uses OAuth2 with JWT for authentication. To test the authentication:

1. Register a new user:
   ```bash
   curl -X POST "http://localhost:8000/api/auth/register" \
   -H "Content-Type: application/json" \
   -d '{"username": "testuser", "full_name": "Test User", "email": "test@example.com", "hashed_password": "password"}'
   ```

2. Obtain a token:
   ```bash
   curl -X POST "http://localhost:8000/api/auth/token" \
   -H "Content-Type: application/x-www-form-urlencoded" \
   -d "username=testuser&password=password"
   ```

3. Access protected routes:
   ```bash
   curl -X GET "http://localhost:8000/api/auth/users/me" \
   -H "Authorization: Bearer <your_access_token>"
   ```

Replace `<your_access_token>` with the token obtained in step 2.

---

## Features

- **Personalized Study Plans**: Create tailored study plans based on your weak topics.
- **AI-Powered Tutoring**: Ask questions and get answers grounded in your study materials.
- **Quiz Generation**: Generate quizzes to test your knowledge.
- **Progress Tracking**: Monitor your learning progress and identify areas for improvement.
- **Authentication**: Secure user access with OAuth2 and JWT.

---

## Testing

Run the tests to ensure everything is working correctly:

```bash
python -m pytest -v
```
