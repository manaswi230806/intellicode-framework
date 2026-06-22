# IntelliCode Framework — System Architecture

## Overview

IntelliCode Framework is an AI-powered Developer Copilot for existing codebases.
It analyzes GitHub repos or ZIP uploads and generates comprehensive documentation,
diagrams, API docs, test cases, and onboarding guides using Gemini AI.

---

## High-Level Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                        CLIENT LAYER                             │
│   React + Vite + Tailwind CSS (Vercel)                         │
│   Pages: Landing, Auth, Dashboard, Analysis, Diagrams, Export  │
└────────────────────────┬────────────────────────────────────────┘
                         │ HTTPS / REST API
┌────────────────────────▼────────────────────────────────────────┐
│                       API GATEWAY                               │
│            FastAPI (Python) — Render / Docker                   │
│   Routes → Controllers → Services → AI Layer                   │
└──────┬─────────────────┬────────────────────────────────────────┘
       │                 │
┌──────▼──────┐   ┌──────▼──────────────────────────────────────┐
│ PostgreSQL  │   │           AI Processing Engine              │
│  (Primary   │   │  ┌───────────────┐  ┌───────────────────┐  │
│  Database)  │   │  │  ChromaDB     │  │   Gemini API      │  │
│             │   │  │ (Embeddings & │  │ (Text Generation) │  │
│  - Users    │   │  │  Vector Store)│  │                   │  │
│  - Projects │   │  └───────────────┘  └───────────────────┘  │
│  - Analysis │   └─────────────────────────────────────────────┘
│  - Results  │
└─────────────┘

```

---

## Database Schema (ER Diagram)

```
users
  id (PK)
  email (UNIQUE)
  username
  hashed_password
  created_at
  updated_at

projects
  id (PK)
  user_id (FK → users.id)
  name
  description
  status (pending/processing/complete/failed)
  created_at
  updated_at

repository_uploads
  id (PK)
  project_id (FK → projects.id)
  upload_type (github_url / zip_file)
  source_url
  file_path
  extracted_path
  created_at

analysis_results
  id (PK)
  project_id (FK → projects.id)
  folder_structure (JSON)
  dependencies (JSON)
  file_count
  language_breakdown (JSON)
  detected_frameworks (JSON)
  code_knowledge_graph (JSON)
  created_at

documentation
  id (PK)
  project_id (FK → projects.id)
  project_overview (TEXT)
  architecture_summary (TEXT)
  module_explanations (JSON)
  onboarding_guide (TEXT)
  created_at

uml_diagrams
  id (PK)
  project_id (FK → projects.id)
  diagram_type (class/sequence/component)
  diagram_name
  mermaid_code (TEXT)
  created_at

api_docs
  id (PK)
  project_id (FK → projects.id)
  endpoint_path
  method
  description (TEXT)
  request_schema (JSON)
  response_schema (JSON)
  created_at

test_cases
  id (PK)
  project_id (FK → projects.id)
  test_type (unit/integration/edge)
  target_file
  target_function
  test_code (TEXT)
  created_at

code_explanations
  id (PK)
  project_id (FK → projects.id)
  file_path
  explanation_type (file/class/function)
  target_name
  explanation (TEXT)
  created_at

project_history
  id (PK)
  project_id (FK → projects.id)
  action
  metadata (JSON)
  created_at
```

---

## AI Workflow

```
1. Source Code Ingestion
   └── GitHub clone OR ZIP extract

2. Static Analysis
   ├── File tree traversal
   ├── AST parsing (Python/JS/Java/etc.)
   ├── Dependency graph construction
   ├── API endpoint detection
   └── DB model detection

3. Knowledge Graph Construction
   ├── Nodes: Files, Classes, Functions, APIs, Models
   └── Edges: Imports, Calls, Inherits, Uses

4. Embedding Generation
   ├── Chunk code by file/function
   ├── Generate embeddings via Gemini
   └── Store in ChromaDB

5. Context-Aware Generation (Gemini)
   ├── Query ChromaDB for relevant context
   ├── Build structured prompts
   └── Generate artifacts in parallel

6. Artifact Assembly
   ├── Markdown → structured docs
   ├── Mermaid → diagram code
   └── JSON → API docs / test cases
```

---

## Backend Layer Architecture (Clean Architecture)

```
app/
├── api/v1/routes/        ← HTTP route definitions
├── controllers/          ← Request/response orchestration
├── services/             ← Business logic
├── models/               ← SQLAlchemy ORM models
├── schemas/              ← Pydantic request/response schemas
├── db/                   ← Database session management
├── ai/                   ← Gemini + ChromaDB integration
│   ├── analyzers/        ← Code analysis engines
│   └── generators/       ← Content generation engines
├── repository/           ← Data access layer
│   ├── github/           ← GitHub clone logic
│   └── zip/              ← ZIP extraction logic
└── utils/                ← Shared utilities
```

---

## Frontend Layer Architecture

```
src/
├── components/
│   ├── common/           ← Button, Input, Modal, Card, Badge
│   ├── layout/           ← Sidebar, Navbar, PageWrapper
│   ├── auth/             ← LoginForm, RegisterForm
│   ├── dashboard/        ← ProjectCard, StatsPanel
│   ├── analysis/         ← FileTree, DependencyView, ProgressBar
│   ├── diagrams/         ← MermaidRenderer, DiagramPanel
│   └── export/           ← ExportModal, ExportButton
├── pages/                ← Route-level page components
├── services/             ← Axios API calls
├── hooks/                ← Custom React hooks
├── context/              ← Auth context, Theme context
└── utils/                ← Formatters, constants, helpers
```

---

## Sprint Plan (8 Weeks)

| Sprint | Week | Focus |
|--------|------|-------|
| 1 | 1-2 | Backend foundation: DB, Auth, Project CRUD |
| 2 | 2-3 | Repository ingestion: GitHub + ZIP |
| 3 | 3-4 | Static analysis engine + knowledge graph |
| 4 | 4-5 | AI generation: docs, diagrams, API docs |
| 5 | 5-6 | Test case + code explanation engines |
| 6 | 6-7 | Frontend: all pages + dashboard |
| 7 | 7 | Integration, export, polish |
| 8 | 8 | Docker, deployment, testing, docs |

---

## Research Contribution

**Problem:** Developers spend 20-40% of onboarding time reading unfamiliar code.
Existing tools (GitHub Copilot, CodeWhisperer) assist with writing new code
but do NOT help understand existing codebases holistically.

**Contribution:** IntelliCode Framework introduces a unified Code Knowledge Graph
that serves as a single source of truth for AI-generated documentation,
ensuring consistency across all generated artifacts (docs, diagrams, tests, APIs).

**Novel Elements:**
1. Cross-artifact consistency via shared Knowledge Graph
2. Language-agnostic static analysis pipeline
3. Context-aware chunking for vector retrieval
4. Onboarding path generation tailored to repo complexity
