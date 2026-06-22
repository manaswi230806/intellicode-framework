"""Analysis, Documentation, Diagrams, API Docs, Test Cases, Explanations, History models"""
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Text, JSON, Enum as SAEnum
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
import enum
from app.db.database import Base


class UploadType(str, enum.Enum):
    github_url = "github_url"
    zip_file = "zip_file"


class RepositoryUpload(Base):
    __tablename__ = "repository_uploads"

    id = Column(Integer, primary_key=True, index=True)
    project_id = Column(Integer, ForeignKey("projects.id", ondelete="CASCADE"), unique=True)
    upload_type = Column(SAEnum(UploadType), nullable=False)
    source_url = Column(String(1000))
    file_path = Column(String(1000))
    extracted_path = Column(String(1000))
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    project = relationship("Project", back_populates="repository_upload")


class AnalysisResult(Base):
    __tablename__ = "analysis_results"

    id = Column(Integer, primary_key=True, index=True)
    project_id = Column(Integer, ForeignKey("projects.id", ondelete="CASCADE"), unique=True)
    folder_structure = Column(JSON)
    dependencies = Column(JSON)
    file_count = Column(Integer, default=0)
    language_breakdown = Column(JSON)
    detected_frameworks = Column(JSON)
    code_knowledge_graph = Column(JSON)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    project = relationship("Project", back_populates="analysis_result")


class Documentation(Base):
    __tablename__ = "documentation"

    id = Column(Integer, primary_key=True, index=True)
    project_id = Column(Integer, ForeignKey("projects.id", ondelete="CASCADE"), unique=True)
    project_overview = Column(Text)
    architecture_summary = Column(Text)
    module_explanations = Column(JSON)
    onboarding_guide = Column(Text)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    project = relationship("Project", back_populates="documentation")


class DiagramType(str, enum.Enum):
    class_diagram = "class"
    sequence = "sequence"
    component = "component"


class UMLDiagram(Base):
    __tablename__ = "uml_diagrams"

    id = Column(Integer, primary_key=True, index=True)
    project_id = Column(Integer, ForeignKey("projects.id", ondelete="CASCADE"))
    diagram_type = Column(SAEnum(DiagramType))
    diagram_name = Column(String(255))
    mermaid_code = Column(Text)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    project = relationship("Project", back_populates="uml_diagrams")


class APIDoc(Base):
    __tablename__ = "api_docs"

    id = Column(Integer, primary_key=True, index=True)
    project_id = Column(Integer, ForeignKey("projects.id", ondelete="CASCADE"))
    endpoint_path = Column(String(500))
    method = Column(String(10))
    description = Column(Text)
    request_schema = Column(JSON)
    response_schema = Column(JSON)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    project = relationship("Project", back_populates="api_docs")


class TestType(str, enum.Enum):
    unit = "unit"
    integration = "integration"
    edge = "edge"


class TestCase(Base):
    __tablename__ = "test_cases"

    id = Column(Integer, primary_key=True, index=True)
    project_id = Column(Integer, ForeignKey("projects.id", ondelete="CASCADE"))
    test_type = Column(SAEnum(TestType))
    target_file = Column(String(500))
    target_function = Column(String(255))
    test_code = Column(Text)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    project = relationship("Project", back_populates="test_cases")


class ExplanationType(str, enum.Enum):
    file = "file"
    class_level = "class"
    function = "function"


class CodeExplanation(Base):
    __tablename__ = "code_explanations"

    id = Column(Integer, primary_key=True, index=True)
    project_id = Column(Integer, ForeignKey("projects.id", ondelete="CASCADE"))
    file_path = Column(String(500))
    explanation_type = Column(SAEnum(ExplanationType))
    target_name = Column(String(255))
    explanation = Column(Text)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    project = relationship("Project", back_populates="code_explanations")


class ProjectHistory(Base):
    __tablename__ = "project_history"

    id = Column(Integer, primary_key=True, index=True)
    project_id = Column(Integer, ForeignKey("projects.id", ondelete="CASCADE"))
    action = Column(String(255))
    event_metadata = Column(JSON)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    project = relationship("Project", back_populates="history")