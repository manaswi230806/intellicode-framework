# IntelliCode Framework — Deployment Guide

## 1. Docker (Recommended — Local & Self-Hosted)

### Prerequisites
- Docker Engine 24+
- Docker Compose v2+
- Gemini API Key (free at https://aistudio.google.com)

### Steps

```bash
# 1. Clone the repo
git clone https://github.com/yourusername/intellicode-framework.git
cd intellicode-framework

# 2. Set environment variables
cp .env.example .env
# Open .env and fill in:
#   SECRET_KEY=<random 32+ char string>
#   GEMINI_API_KEY=<your Gemini key>

# 3. Build and start all containers
docker-compose up --build -d

# 4. Verify services
docker-compose ps
docker-compose logs backend --tail=50
```

Services after startup:
| Container | Port | URL |
|-----------|------|-----|
| Frontend (nginx) | 3000 | http://localhost:3000 |
| Backend (FastAPI) | 8000 | http://localhost:8000 |
| PostgreSQL | 5432 | localhost:5432 |
| Swagger UI | — | http://localhost:8000/api/docs |

### Stopping
```bash
docker-compose down           # stop containers
docker-compose down -v        # stop + remove volumes (clears DB)
```

---

## 2. Render (Backend) + Vercel (Frontend)

### Backend → Render

1. Sign up at https://render.com
2. **New → Web Service** → connect your GitHub repo
3. Configure:
   - **Root Directory:** `backend`
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `uvicorn app.main:app --host 0.0.0.0 --port $PORT`
   - **Instance Type:** Starter (free) or Standard
4. Add Environment Variables:
   ```
   DATABASE_URL        = <Render PostgreSQL internal URL>
   SECRET_KEY          = <random 32+ char string>
   GEMINI_API_KEY      = <your key>
   GEMINI_MODEL        = gemini-1.5-flash
   CHROMA_PERSIST_DIR  = ./chroma_data
   UPLOAD_DIR          = ./uploads
   ALLOWED_ORIGINS     = https://your-app.vercel.app
   ```
5. Add a **PostgreSQL** database from Render dashboard → link to web service
6. Deploy

### Frontend → Vercel

1. Sign up at https://vercel.com
2. **Add New → Project** → import your GitHub repo
3. Configure:
   - **Root Directory:** `frontend`
   - **Framework Preset:** Vite
   - **Build Command:** `npm run build`
   - **Output Directory:** `dist`
4. Add Environment Variables:
   ```
   VITE_API_URL = https://your-backend.onrender.com/api/v1
   ```
5. Deploy

---

## 3. Local Development (No Docker)

### PostgreSQL Setup
```bash
# macOS
brew install postgresql@15
brew services start postgresql@15
createdb intellicode_db

# Ubuntu
sudo apt install postgresql-15
sudo -u postgres createuser intellicode --pwprompt
sudo -u postgres createdb intellicode_db --owner intellicode
```

### Backend
```bash
cd backend
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env            # fill in values
uvicorn app.main:app --reload --port 8000
```

### Frontend
```bash
cd frontend
npm install
cp .env.example .env            # set VITE_API_URL
npm run dev                      # → http://localhost:5173
```

---

## 4. Database Migrations

Tables are auto-created on startup via `Base.metadata.create_all()`.

For production, use Alembic migrations:
```bash
cd backend
alembic upgrade head             # apply all migrations
alembic revision --autogenerate -m "description"   # create new migration
alembic downgrade -1             # rollback one
```

---

## 5. Health Checks

```bash
# Backend health
curl http://localhost:8000/health
# → {"status":"healthy"}

# Swagger UI
open http://localhost:8000/api/docs

# PostgreSQL
psql postgresql://intellicode:intellicode@localhost:5432/intellicode_db -c "\dt"
```

---

## 6. Production Hardening Checklist

- [ ] Change `SECRET_KEY` to a cryptographically random 64-char string
- [ ] Set `DEBUG=false` in backend
- [ ] Restrict `ALLOWED_ORIGINS` to your exact frontend domain
- [ ] Enable HTTPS on both frontend and backend
- [ ] Set up PostgreSQL with a strong password and SSL
- [ ] Add rate limiting (e.g., slowapi) to backend routes
- [ ] Mount persistent volumes for `uploads/` and `chroma_data/`
- [ ] Set up log aggregation (e.g., Papertrail, Logtail)
- [ ] Configure GitHub Token for private repo access
- [ ] Set up automated backups for PostgreSQL

---

## 7. Scaling Considerations

| Component | Scale Strategy |
|-----------|---------------|
| FastAPI | Increase `--workers` in uvicorn, or use Gunicorn |
| PostgreSQL | Add read replicas, connection pooling (PgBouncer) |
| ChromaDB | Move to Chroma Cloud for multi-instance setups |
| Analysis Pipeline | Move to Celery + Redis for job queuing |
| File Storage | Replace local `uploads/` with S3/GCS |
