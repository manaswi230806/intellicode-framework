# IntelliCode Framework — Testing Guide

## Backend Tests (pytest)

### Setup
```bash
cd backend
source .venv/bin/activate
pip install pytest pytest-asyncio httpx
```

### Run all tests
```bash
pytest tests/ -v --tb=short
```

### Run specific test
```bash
pytest tests/test_api.py::test_register -v
```

### Test with coverage
```bash
pip install pytest-cov
pytest tests/ --cov=app --cov-report=html
open htmlcov/index.html
```

### Test categories

| Test | What it covers |
|------|----------------|
| `test_health` | API is running |
| `test_register` | User registration, JWT returned |
| `test_register_duplicate_email` | 400 on duplicate |
| `test_login` | Login returns valid JWT |
| `test_login_wrong_password` | 401 on wrong creds |
| `test_create_project` | Project creation |
| `test_list_projects` | Projects list returned |
| `test_delete_project` | Project deletion |
| `test_unauthorized_access` | 403 without token |

---

## Manual API Testing (curl)

### Register
```bash
curl -X POST http://localhost:8000/api/v1/auth/register \
  -H "Content-Type: application/json" \
  -d '{"email":"dev@test.com","username":"devuser","password":"mypassword123"}'
```

### Login
```bash
curl -X POST http://localhost:8000/api/v1/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email":"dev@test.com","password":"mypassword123"}'
# Save the access_token from response
TOKEN="<paste token here>"
```

### Create Project
```bash
curl -X POST http://localhost:8000/api/v1/projects/ \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"name":"Django Blog","description":"A Django blogging platform"}'
# Save project id
PROJECT_ID=1
```

### Upload GitHub URL
```bash
curl -X POST http://localhost:8000/api/v1/repositories/github \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d "{\"project_id\":$PROJECT_ID,\"url\":\"https://github.com/django/django\"}"
```

### Trigger Analysis
```bash
curl -X POST http://localhost:8000/api/v1/analysis/$PROJECT_ID/run \
  -H "Authorization: Bearer $TOKEN"
# → {"message":"Analysis started","status":"processing"}
```

### Poll Status
```bash
curl http://localhost:8000/api/v1/projects/$PROJECT_ID \
  -H "Authorization: Bearer $TOKEN"
# status: pending → processing → complete
```

### Get Documentation
```bash
curl http://localhost:8000/api/v1/documentation/$PROJECT_ID \
  -H "Authorization: Bearer $TOKEN"
```

### Get Diagrams
```bash
curl http://localhost:8000/api/v1/diagrams/$PROJECT_ID \
  -H "Authorization: Bearer $TOKEN"
```

### Export PDF
```bash
curl http://localhost:8000/api/v1/export/$PROJECT_ID/pdf \
  -H "Authorization: Bearer $TOKEN" \
  --output report.pdf
```

---

## Frontend Testing Checklist

### Auth Flow
- [ ] Register with new email → redirected to dashboard
- [ ] Login with correct credentials → redirected to dashboard
- [ ] Login with wrong password → error shown
- [ ] Accessing protected route without login → redirected to /login
- [ ] Logout clears session and redirects to /login

### Upload Flow
- [ ] Create project with name and description → step 2 appears
- [ ] Enter valid GitHub URL → "Start Analysis" triggers
- [ ] Upload ZIP file → progress bar shows → analysis starts
- [ ] Invalid GitHub URL → error shown
- [ ] ZIP > 100MB → error shown

### Analysis Flow
- [ ] Progress page polls and shows step-by-step progress
- [ ] After complete → auto-redirect to /project/:id/overview
- [ ] Failed status → error state shown on progress page

### Dashboard Pages
- [ ] Overview: stats, language breakdown, framework badges, project overview text
- [ ] Architecture: architecture summary displayed
- [ ] Diagrams: Mermaid diagrams render correctly, tab switching works
- [ ] API Docs: endpoints listed, method badges correct, expand/collapse works
- [ ] Test Cases: filter by type works, code blocks display
- [ ] Explanations: filter by type works, all 3 types shown
- [ ] Onboarding: markdown rendered with headings and bullets

### Export
- [ ] Markdown export downloads `.md` file
- [ ] PDF export downloads `.pdf` file

---

## Recommended Test Repositories

For quick end-to-end testing use these small public repos:

| Repo | Type | Why |
|------|------|-----|
| `https://github.com/tiangolo/fastapi` | Python/FastAPI | Good API detection |
| `https://github.com/expressjs/express` | Node.js/Express | JS route detection |
| `https://github.com/pallets/flask` | Python/Flask | Small, clear structure |
| `https://github.com/django/django` | Python/Django | Large, complex (stress test) |
