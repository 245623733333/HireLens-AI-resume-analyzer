# HireLens AI Architecture

## System Overview

HireLens AI is a full-stack resume analyzer. The React frontend collects a resume PDF and job description, then calls the FastAPI backend. The backend extracts PDF text, computes a match report, persists the result, and exposes dashboard/report endpoints.

```mermaid
flowchart LR
  User[User] --> React[React + Tailwind]
  React --> API[FastAPI]
  API --> PDF[PyMuPDF extraction]
  API --> Analyzer[Resume matcher]
  API --> DB[(PostgreSQL or SQLite)]
  API --> Redis[(Redis-ready cache)]
```

## Backend Modules

- `app/main.py`: FastAPI app, CORS, startup database initialization
- `app/routers/auth.py`: signup, login, current user
- `app/routers/analyses.py`: create analysis, history, detail, report download
- `app/services/pdf.py`: PDF text extraction
- `app/services/analyzer.py`: ATS scoring, skill gap detection, suggestions, interview questions
- `app/models.py`: SQLAlchemy user and analysis models

## Upgrade Path

1. Add OpenAI or Hugging Face generation inside `app/services/analyzer.py`.
2. Add embeddings with pgvector or a vector database for resume/JD retrieval.
3. Move analysis jobs to Celery/RQ with Redis.
4. Add Alembic migrations before production PostgreSQL deployment.
5. Add admin dashboards, rate limiting, and usage analytics.
