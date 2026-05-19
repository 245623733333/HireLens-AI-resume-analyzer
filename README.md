# HireLens AI

HireLens AI is a full-stack resume and interview preparation platform that analyzes a resume against a job description, generates an ATS-style match score, detects missing skills, suggests project improvements, and creates interview questions.

## Live Demo

- Frontend: [https://hire-lens-ai-resume-analyzer.vercel.app](https://hire-lens-ai-resume-analyzer.vercel.app)
- Backend API: [https://hirelens-ai-resume-analyzer.onrender.com/docs](https://hirelens-ai-resume-analyzer.onrender.com/docs)

## Project Demo

https://github.com/245623733333/HireLens-AI-resume-analyzer/assets/hirelens-demo.mp4

If the video does not preview on GitHub, open the file directly from the repository:

[assets/hirelens-demo.mp4](assets/hirelens-demo.mp4)

## Features

- JWT-based signup and login
- Resume upload as PDF
- Resume text extraction using PyMuPDF
- Job description input and matching
- ATS-style resume score
- Matched skills and missing skills detection
- Personalized project improvement suggestions
- Interview question generation
- Dashboard with previous analyses
- Downloadable Markdown report
- Docker-based local setup
- GitHub Actions CI workflow
- Public deployment with Vercel, Render, and Supabase PostgreSQL

## Tech Stack

**Frontend:** React, TypeScript, Tailwind CSS, Vite

**Backend:** FastAPI, SQLAlchemy, JWT Authentication, PyMuPDF, Pydantic

**Database:** SQLite for local development, PostgreSQL for production

**DevOps:** Docker, Docker Compose, GitHub Actions, Vercel, Render

## Architecture

```text
React Frontend
    |
    v
FastAPI Backend
    |
    |-- JWT Authentication
    |-- PDF Resume Parser
    |-- Resume and Job Matching Engine
    |-- Report Generator
    |
    v
PostgreSQL Database
```

## Project Structure

```text
HireLens-AI/
|-- api/                  # FastAPI backend
|-- frontend/             # React frontend
|-- docs/                 # Architecture and deployment notes
|-- assets/               # Demo video and media assets
|-- docker-compose.yml
|-- render.yaml
|-- vercel.json
`-- README.md
```

## Local Setup

### Backend

```bash
cd api
python -m venv .venv
```

Windows:

```bash
.venv\Scripts\activate
```

macOS/Linux:

```bash
source .venv/bin/activate
```

Install dependencies and run:

```bash
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

Backend API docs:

```text
http://localhost:8000/docs
```

### Frontend

```bash
cd frontend
npm install
npm run dev
```

Frontend URL:

```text
http://localhost:5173
```

## Docker Setup

```bash
docker compose up --build
```

Services:

| Service | URL |
|---|---|
| Frontend | http://localhost:5173 |
| Backend API | http://localhost:8000/docs |

## Deployment

The project is deployed using:

- Vercel for the React frontend
- Render for the FastAPI backend
- Supabase PostgreSQL for the production database

Deployment notes are available in:

[docs/DEPLOYMENT.md](docs/DEPLOYMENT.md)

## Portfolio Highlight

Built a full-stack AI resume analysis platform using FastAPI, React, TypeScript, Tailwind CSS, SQLAlchemy, PostgreSQL, Docker, JWT authentication, Render, and Vercel. The platform extracts resume text from PDFs, compares it against job descriptions, generates ATS-style scores, identifies skill gaps, suggests project improvements, creates interview questions, stores analysis history, and provides downloadable reports.

## Future Improvements

- OpenAI or Hugging Face LLM integration
- Embeddings and vector search for RAG-based answer evaluation
- Mock interview mode
- Background task queue for long-running analysis jobs
- Redis-backed rate limiting
- Admin analytics dashboard
- More advanced scoring with resume section detection

## CI/CD

GitHub Actions automatically:

- Runs backend tests
- Builds the frontend
- Validates the project on every push or pull request

Workflow location:

[.github/workflows/ci.yml](.github/workflows/ci.yml)

## License

This project is licensed under the MIT License.
