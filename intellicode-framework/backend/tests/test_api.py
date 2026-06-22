"""
Backend test suite.
Run with: pytest tests/ -v
"""
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

# Use in-memory SQLite for tests
TEST_DB_URL = "sqlite:///./test_intellicode.db"

from app.main import app
from app.db.database import Base, get_db

engine = create_engine(TEST_DB_URL, connect_args={"check_same_thread": False})
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base.metadata.create_all(bind=engine)


def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()


app.dependency_overrides[get_db] = override_get_db
client = TestClient(app)

# ─── Auth Tests ───────────────────────────────────────────────────────────────

def test_health():
    res = client.get("/health")
    assert res.status_code == 200
    assert res.json()["status"] == "healthy"


def test_register():
    res = client.post("/api/v1/auth/register", json={
        "email": "test@example.com",
        "username": "testuser",
        "password": "testpassword123",
    })
    assert res.status_code == 201
    data = res.json()
    assert "access_token" in data
    assert data["user"]["email"] == "test@example.com"


def test_register_duplicate_email():
    client.post("/api/v1/auth/register", json={
        "email": "dupe@example.com",
        "username": "dupeuser",
        "password": "password123",
    })
    res = client.post("/api/v1/auth/register", json={
        "email": "dupe@example.com",
        "username": "dupeuser2",
        "password": "password123",
    })
    assert res.status_code == 400


def test_login():
    client.post("/api/v1/auth/register", json={
        "email": "login@example.com",
        "username": "loginuser",
        "password": "loginpass123",
    })
    res = client.post("/api/v1/auth/login", json={
        "email": "login@example.com",
        "password": "loginpass123",
    })
    assert res.status_code == 200
    assert "access_token" in res.json()


def test_login_wrong_password():
    res = client.post("/api/v1/auth/login", json={
        "email": "login@example.com",
        "password": "wrongpassword",
    })
    assert res.status_code == 401


# ─── Project Tests ────────────────────────────────────────────────────────────

def get_token():
    client.post("/api/v1/auth/register", json={
        "email": "proj@example.com",
        "username": "projuser",
        "password": "projpass123",
    })
    res = client.post("/api/v1/auth/login", json={
        "email": "proj@example.com",
        "password": "projpass123",
    })
    return res.json()["access_token"]


def test_create_project():
    token = get_token()
    res = client.post(
        "/api/v1/projects/",
        json={"name": "Test Project", "description": "A test project"},
        headers={"Authorization": f"Bearer {token}"},
    )
    assert res.status_code == 201
    assert res.json()["name"] == "Test Project"


def test_list_projects():
    token = get_token()
    res = client.get("/api/v1/projects/", headers={"Authorization": f"Bearer {token}"})
    assert res.status_code == 200
    assert isinstance(res.json(), list)


def test_delete_project():
    token = get_token()
    create_res = client.post(
        "/api/v1/projects/",
        json={"name": "Delete Me"},
        headers={"Authorization": f"Bearer {token}"},
    )
    project_id = create_res.json()["id"]
    del_res = client.delete(
        f"/api/v1/projects/{project_id}",
        headers={"Authorization": f"Bearer {token}"},
    )
    assert del_res.status_code == 200


def test_unauthorized_access():
    res = client.get("/api/v1/projects/")
    assert res.status_code == 403
