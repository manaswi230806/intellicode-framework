"""Export controller — generates PDF and Markdown reports"""
from fastapi import HTTPException
from sqlalchemy.orm import Session
import os
from app.models.project import Project
from app.models.analysis import Documentation, UMLDiagram, APIDoc, TestCase
from app.services.export_service import ExportService


class ExportController:

    @staticmethod
    def _get_project(db: Session, user_id: int, project_id: int) -> Project:
        project = db.query(Project).filter(Project.id == project_id, Project.user_id == user_id).first()
        if not project:
            raise HTTPException(status_code=404, detail="Project not found")
        return project

    @staticmethod
    def export_pdf(db: Session, user_id: int, project_id: int) -> str:
        project = ExportController._get_project(db, user_id, project_id)
        doc = db.query(Documentation).filter(Documentation.project_id == project_id).first()
        diagrams = db.query(UMLDiagram).filter(UMLDiagram.project_id == project_id).all()
        apis = db.query(APIDoc).filter(APIDoc.project_id == project_id).all()
        tests = db.query(TestCase).filter(TestCase.project_id == project_id).all()
        return ExportService.generate_pdf(project, doc, diagrams, apis, tests)

    @staticmethod
    def export_markdown(db: Session, user_id: int, project_id: int) -> str:
        project = ExportController._get_project(db, user_id, project_id)
        doc = db.query(Documentation).filter(Documentation.project_id == project_id).first()
        diagrams = db.query(UMLDiagram).filter(UMLDiagram.project_id == project_id).all()
        apis = db.query(APIDoc).filter(APIDoc.project_id == project_id).all()
        tests = db.query(TestCase).filter(TestCase.project_id == project_id).all()
        return ExportService.generate_markdown(project, doc, diagrams, apis, tests)
