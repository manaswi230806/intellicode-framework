"""Pydantic schemas for request/response validation"""
from pydantic import BaseModel, EmailStr, field_validator
from typing import Optional, List, Dict, Any
from datetime import datetime
from app.models.project import ProjectStatus
from app.models.analysis import UploadType, DiagramType, TestType, ExplanationType


# ─── Auth ───────────────────────────────────────────────────────────────────

class UserRegister(BaseModel):
    email: EmailStr
    username: str
    password: str

    @field_validator("password")
    @classmethod
    def password_strength(cls, v):
        if len(v) < 8:
            raise ValueError("Password must be at least 8 characters")
        return v


class UserLogin(BaseModel):
    email: EmailStr
    password: str


class UserOut(BaseModel):
    id: int
    email: str
    username: str
    is_active: bool
    created_at: datetime

    model_config = {"from_attributes": True}


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user: UserOut


# ─── Projects ────────────────────────────────────────────────────────────────

class ProjectCreate(BaseModel):
    name: str
    description: Optional[str] = None


class ProjectOut(BaseModel):
    id: int
    name: str
    description: Optional[str]
    status: ProjectStatus
    created_at: datetime
    updated_at: Optional[datetime]

    model_config = {"from_attributes": True}


# ─── Repository Upload ───────────────────────────────────────────────────────

class GithubURLRequest(BaseModel):
    url: str
    project_id: int


class RepositoryUploadOut(BaseModel):
    id: int
    project_id: int
    upload_type: UploadType
    source_url: Optional[str]
    created_at: datetime

    model_config = {"from_attributes": True}


# ─── Analysis ────────────────────────────────────────────────────────────────

class AnalysisResultOut(BaseModel):
    id: int
    project_id: int
    folder_structure: Optional[Dict]
    dependencies: Optional[Dict]
    file_count: int
    language_breakdown: Optional[Dict]
    detected_frameworks: Optional[List]
    code_knowledge_graph: Optional[Dict]
    created_at: datetime

    model_config = {"from_attributes": True}


# ─── Documentation ───────────────────────────────────────────────────────────

class DocumentationOut(BaseModel):
    id: int
    project_id: int
    project_overview: Optional[str]
    architecture_summary: Optional[str]
    module_explanations: Optional[Dict]
    onboarding_guide: Optional[str]
    created_at: datetime

    model_config = {"from_attributes": True}


# ─── UML Diagrams ────────────────────────────────────────────────────────────

class UMLDiagramOut(BaseModel):
    id: int
    project_id: int
    diagram_type: DiagramType
    diagram_name: str
    mermaid_code: str
    created_at: datetime

    model_config = {"from_attributes": True}


# ─── API Docs ─────────────────────────────────────────────────────────────────

class APIDocOut(BaseModel):
    id: int
    project_id: int
    endpoint_path: str
    method: str
    description: Optional[str]
    request_schema: Optional[Dict]
    response_schema: Optional[Dict]
    created_at: datetime

    model_config = {"from_attributes": True}


# ─── Test Cases ───────────────────────────────────────────────────────────────

class TestCaseOut(BaseModel):
    id: int
    project_id: int
    test_type: TestType
    target_file: str
    target_function: Optional[str]
    test_code: str
    created_at: datetime

    model_config = {"from_attributes": True}


# ─── Code Explanations ────────────────────────────────────────────────────────

class CodeExplanationOut(BaseModel):
    id: int
    project_id: int
    file_path: str
    explanation_type: ExplanationType
    target_name: Optional[str]
    explanation: str
    created_at: datetime

    model_config = {"from_attributes": True}


# ─── Export ───────────────────────────────────────────────────────────────────

class ExportRequest(BaseModel):
    project_id: int
    format: str  # "pdf" or "markdown"


# ─── Generic ──────────────────────────────────────────────────────────────────

class MessageResponse(BaseModel):
    message: str


class AnalysisTriggerResponse(BaseModel):
    message: str
    project_id: int
    status: str
