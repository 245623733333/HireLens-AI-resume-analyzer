HireLens AI — AI-Powered Resume & Interview Analyzer

🚀 HireLens AI is a full-stack AI-powered platform that analyzes resumes against job descriptions to generate ATS-style scores, identify skill gaps, suggest personalized projects, and generate interview questions.

Built using FastAPI, React, SQLAlchemy, JWT Authentication, Docker, and Redis-ready infrastructure.

✨ Features
🔐 User authentication with JWT
📄 Resume upload with PDF parsing using PyMuPDF
🎯 ATS-style resume matching against job descriptions
🧠 Skill gap detection and matched skill extraction
💡 Personalized project suggestions
🎤 AI-generated interview questions
📊 Dashboard with analysis history
📥 Downloadable Markdown reports
🐳 Docker Compose support
⚡ PostgreSQL + Redis-ready infrastructure
✅ GitHub Actions CI setup
🛠️ Tech Stack
Frontend
React
TypeScript
Tailwind CSS
Vite
Backend
FastAPI
SQLAlchemy
JWT Authentication
PyMuPDF
Database & Infrastructure
SQLite (local development)
PostgreSQL (production-ready)
Redis (caching & future rate-limiting support)
DevOps
Docker & Docker Compose
GitHub Actions CI/CD
📂 Project Structure
HireLens-AI/
│
├── api/                  # FastAPI backend
├── frontend/             # React frontend
├── docs/                 # Deployment guides
├── docker-compose.yml
├── .github/workflows/    # CI pipelines
└── README.md
⚙️ Local Setup
1️⃣ Backend Setup
cd api

python -m venv .venv
Activate Virtual Environment
Windows
.venv\Scripts\activate
macOS/Linux
source .venv/bin/activate
Install Dependencies
pip install -r requirements.txt
Environment Setup
copy .env.example .env
Run Backend
uvicorn app.main:app --reload --port 8000

Backend API Docs:

http://localhost:8000/docs
2️⃣ Frontend Setup
cd frontend

npm install
npm run dev

Frontend URL:

http://localhost:5173
🐳 Docker Setup

Run the complete application using Docker Compose:

docker compose up --build
Services
Service	URL
Frontend	http://localhost:5173

Backend API	http://localhost:8000/docs
🌍 Deployment

Production deployment instructions are available in:

docs/DEPLOYMENT.md

Recommended Platforms:

Frontend: Vercel
Backend: Render / Railway
Database: Hosted PostgreSQL
Cache: Redis Cloud
📈 Portfolio Highlight

Built a production-ready AI resume analysis platform using FastAPI, React, SQLAlchemy/PostgreSQL, Redis-ready infrastructure, Docker, and JWT authentication.

Core Functionalities
Resume PDF parsing
ATS-style resume scoring
Skill gap analysis
Personalized project recommendations
AI interview question generation
Dashboard history tracking
Downloadable reports
🚀 Future Improvements
🤖 OpenAI / Hugging Face LLM integration
🔎 Embeddings + Vector Search (RAG)
🧵 Async background workers
📊 Admin analytics dashboard
🛡️ Redis-backed rate limiting
🎥 AI-powered mock interview evaluation
🧪 CI/CD

GitHub Actions automatically:

Runs backend tests
Builds frontend
Validates project integrity

Located in:

.github/workflows/
🤝 Contributing

Contributions are welcome!

Fork → Create Branch → Commit → Push → Pull Request
📄 License

This project is licensed under the MIT License.
