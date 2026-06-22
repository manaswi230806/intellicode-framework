"""Project ORM model"""
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Enum as SAEnum
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
import enum
from app.db.database import Base


class ProjectStatus(str, enum.Enum):
    pending = "pending"
    processing = "processing"
    complete = "complete"
    failed = "failed"


class Project(Base):
    __tablename__ = "projects"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    name = Column(String(255), nullable=False)
    description = Column(String(1000))
    status = Column(SAEnum(ProjectStatus), default=ProjectStatus.pending)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    owner = relationship("User", back_populates="projects")
    repository_upload = relationship("RepositoryUpload", back_populates="project", uselist=False, cascade="all, delete-orphan")
    analysis_result = relationship("AnalysisResult", back_populates="project", uselist=False, cascade="all, delete-orphan")
    documentation = relationship("Documentation", back_populates="project", uselist=False, cascade="all, delete-orphan")
    uml_diagrams = relationship("UMLDiagram", back_populates="project", cascade="all, delete-orphan")
    api_docs = relationship("APIDoc", back_populates="project", cascade="all, delete-orphan")
    test_cases = relationship("TestCase", back_populates="project", cascade="all, delete-orphan")
    code_explanations = relationship("CodeExplanation", back_populates="project", cascade="all, delete-orphan")
    history = relationship("ProjectHistory", back_populates="project", cascade="all, delete-orphan")
