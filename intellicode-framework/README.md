# IntelliCode Framework

> **AI-powered Developer Copilot for Existing Codebases**  
> Final Year B.Tech Computer Science Project

[![FastAPI](https://img.shields.io/badge/FastAPI-0.111-009688?logo=fastapi)](https://fastapi.tiangolo.com)
[![React](https://img.shields.io/badge/React-18.3-61DAFB?logo=react)](https://react.dev)
[![Gemini](https://img.shields.io/badge/Gemini-AI-4285F4?logo=google)](https://ai.google.dev)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-15-336791?logo=postgresql)](https://postgresql.org)
[![ChromaDB](https://img.shields.io/badge/ChromaDB-Vector_Store-FF6B6B)](https://www.trychroma.com)
[![Docker](https://img.shields.io/badge/Docker-Compose-2496ED?logo=docker)](https://docker.com)

---

## Overview

IntelliCode Framework automatically analyzes any software project (GitHub URL or ZIP upload) and generates:

| Output | Description |
|--------|-------------|
| **Project Overview** | What the project does, its purpose, and key technologies |
| **Architecture Summary** | Architectural patterns, layers, and data flow |
| **UML Diagrams** | Class, Sequence, and Component diagrams (Mermaid.js) |
| **API Documentation** | Discovered endpoints with request/response schemas |
| **Onboarding Guide** | Step-by-step setup guide for new developers |
| **Test Cases** | Unit, integration, and edge case test suggestions |
| **Code Explanations** | Plain-English explanations of files, classes, functions |

---

## Architecture

```
┌─────────────────────────────────────────────────────────┐
│              React Frontend (Vite + Tailwind)            │
│         Vercel / Docker — Port 3000 / 5173              │
└────────────────────┬────────────────────────────────────┘
                     │ REST API (HTTPS)
┌────────────────────▼────────────────────────────────────┐
│              FastAPI Backend (Python 3.11)               │
│              Docker / Render — Port 8000                 │
│                                                          │
│  Routes → Controllers → Services → AI Layer             │
└───────────┬──────────────────────┬──────────────────────┘
            │                      │
    ┌───────▼──────┐    ┌──────────▼──────────────────┐
    │  PostgreSQL  │    │      AI Processing Engine    │
    │  (Primary)   │    │  ChromaDB  │  Gemini API     │
    └──────────────┘    └─────────────────────────────┘
```

---

## Technology Stack

### Backend
- **FastAPI** — async REST API framework
- **SQLAlchemy** — ORM + PostgreSQL
- **Alembic** — database migrations
- **ChromaDB** — vector store for code embeddings
- **Google Gemini API** — text generation (gemini-1.5-flash)
- **GitPython** — GitHub repository cloning
- **fpdf2** — PDF export

### Frontend
- **React 18** + **Vite** — component framework + build tool
- **Tailwind CSS** — utility-first styling
- **React Router v6** — client-side routing
- **Mermaid.js** — UML diagram rendering
- **Axios** — HTTP client with interceptors
- **Lucide React** — icon library

### Infrastructure
- **Docker + Docker Compose** — containerized deployment
- **Vercel** (frontend) + **Render** (backend) — production hosting

---

## Quick Start (Docker)

### Prerequisites
- Docker + Docker Compose
- Gemini API key ([get one free](https://aistudio.google.com))

### 1. Clone and configure

```bash
git clone https://github.com/yourusername/intellicode-framework.git
cd intellicode-framework

# Copy and fill in environment variables
cp .env.example .env
# Edit .env and add your GEMINI_API_KEY and SECRET_KEY
```

### 2. Start all services

```bash
docker-compose up --build
```

### 3. Access the app

| Service | URL |
|---------|-----|
| Frontend | http://localhost:3000 |
| Backend API | http://localhost:8000 |
| API Docs (Swagger) | http://localhost:8000/api/docs |

---

## Local Development (Without Docker)

### Backend

```bash
cd backend

# Create virtual environment
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Configure environment
cp .env.example .env
# Edit .env — add DATABASE_URL, GEMINI_API_KEY, SECRET_KEY

# Create PostgreSQL database
createdb intellicode_db

# Run migrations (tables auto-created on startup)
# OR use alembic:
alembic upgrade head

# Start development server
uvicorn app.main:app --reload --port 8000
```

### Frontend

```bash
cd frontend

npm install

# Configure environment
cp .env.example .env
# VITE_API_URL=http://localhost:8000/api/v1

npm run dev
# → http://localhost:5173
```

---

## Environment Variables

### Backend (`backend/.env`)

| Variable | Required | Description |
|----------|----------|-------------|
| `DATABASE_URL` | ✅ | PostgreSQL connection string |
| `SECRET_KEY` | ✅ | JWT signing key (min 32 chars) |
| `GEMINI_API_KEY` | ✅ | Google AI Studio API key |
| `GEMINI_MODEL` | — | Defaults to `gemini-1.5-flash` |
| `CHROMA_PERSIST_DIR` | — | ChromaDB storage path |
| `UPLOAD_DIR` | — | File upload directory |
| `GITHUB_TOKEN` | — | For private GitHub repos |
| `ALLOWED_ORIGINS` | — | Comma-separated CORS origins |

### Frontend (`frontend/.env`)

| Variable | Required | Description |
|----------|----------|-------------|
| `VITE_API_URL` | ✅ | Backend API base URL |

---

## Project Structure

```
intellicode-framework/
├── backend/
│   ├── app/
│   │   ├── api/v1/routes/       ← HTTP endpoints
│   │   ├── controllers/         ← Request/response logic
│   │   ├── services/            ← Business logic
│   │   ├── models/              ← SQLAlchemy ORM
│   │   ├── schemas/             ← Pydantic validation
│   │   ├── db/                  ← Database session
│   │   ├── core/                ← Config + JWT security
│   │   ├── ai/
│   │   │   ├── analyzers/       ← Code scanner + chunker
│   │   │   └── generators/      ← Doc/diagram/test generators
│   │   ├── repository/          ← GitHub + ZIP ingestion
│   │   └── utils/               ← Logger, helpers
│   ├── tests/                   ← pytest test suite
│   ├── alembic/                 ← DB migrations
│   ├── Dockerfile
│   └── requirements.txt
│
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   │   ├── common/          ← Button, Badge, Card, etc.
│   │   │   ├── layout/          ← Sidebar, PageWrapper
│   │   │   ├── analysis/        ← AnalysisProgress
│   │   │   └── diagrams/        ← MermaidRenderer
│   │   ├── pages/               ← All 15 route pages
│   │   ├── services/            ← API service modules
│   │   ├── hooks/               ← useFetch, usePolling
│   │   ├── context/             ← AuthContext
│   │   └── utils/               ← Formatters, helpers
│   ├── Dockerfile
│   ├── nginx.conf
│   └── package.json
│
├── docs/
│   └── ARCHITECTURE.md
├── docker-compose.yml
└── README.md
```

---

## API Reference

Base URL: `http://localhost:8000/api/v1`

### Authentication
| Method | Path | Description |
|--------|------|-------------|
| POST | `/auth/register` | Create new account |
| POST | `/auth/login` | Login, get JWT |
| GET | `/auth/me` | Current user info |
| POST | `/auth/logout` | Logout |

### Projects
| Method | Path | Description |
|--------|------|-------------|
| GET | `/projects/` | List all projects |
| POST | `/projects/` | Create project |
| GET | `/projects/{id}` | Get project |
| DELETE | `/projects/{id}` | Delete project |

### Repository
| Method | Path | Description |
|--------|------|-------------|
| POST | `/repositories/github` | Register GitHub URL |
| POST | `/repositories/zip` | Upload ZIP file |

### Analysis & Results
| Method | Path | Description |
|--------|------|-------------|
| POST | `/analysis/{id}/run` | Trigger full AI pipeline |
| GET | `/analysis/{id}` | Get analysis result |
| GET | `/documentation/{id}` | Get generated docs |
| GET | `/diagrams/{id}` | Get UML diagrams |
| GET | `/apidocs/{id}` | Get API documentation |
| GET | `/testcases/{id}` | Get test cases |
| GET | `/explanations/{id}` | Get code explanations |

### Export
| Method | Path | Description |
|--------|------|-------------|
| GET | `/export/{id}/pdf` | Download PDF report |
| GET | `/export/{id}/markdown` | Download Markdown report |

---

## Running Tests

```bash
cd backend
pytest tests/ -v --tb=short
```

---

## Deployment

### Render (Backend)
1. Create a new **Web Service** on [render.com](https://render.com)
2. Connect your GitHub repo
3. Set **Root Directory** to `backend`
4. Set **Build Command**: `pip install -r requirements.txt`
5. Set **Start Command**: `uvicorn app.main:app --host 0.0.0.0 --port $PORT`
6. Add all environment variables from `backend/.env.example`

### Vercel (Frontend)
1. Import your repo on [vercel.com](https://vercel.com)
2. Set **Root Directory** to `frontend`
3. Add `VITE_API_URL` pointing to your Render backend URL
4. Deploy

---

## Research Contribution

**Problem Statement:** Developers spend 20-40% of onboarding time reading unfamiliar codebases. Existing AI tools (GitHub Copilot, Amazon CodeWhisperer) assist with code completion but do not holistically explain existing projects.

**Novel Contribution:** IntelliCode Framework introduces a **unified Code Knowledge Graph** that maintains a single source of truth across all AI-generated artifacts — ensuring that documentation, diagrams, API docs, test cases, and code explanations remain internally consistent.

**Key Innovation:** Cross-artifact consistency via shared vector embeddings (ChromaDB) and a language-agnostic static analysis pipeline that works across Python, JavaScript, TypeScript, Java, Go, Ruby, and more.

---

## Team Responsibilities

| Role | Responsibility |
|------|---------------|
| System Architect | Clean Architecture design, API schema |
| Backend Developer | FastAPI, SQLAlchemy, services, controllers |
| AI Engineer | Gemini integration, ChromaDB, code analysis |
| Frontend Developer | React, Tailwind, dashboard pages |
| DevOps Engineer | Docker, deployment, CI/CD |
| Technical Writer | Documentation, README, research paper |

---

## License

MIT License — Final Year B.Tech Project, 2024
