"""Documentation controller"""
from fastapi import HTTPException
from sqlalchemy.orm import Session
from app.models.analysis import Documentation
from app.models.project import Project


class DocumentationController:
    @staticmethod
    def get(db: Session, user_id: int, project_id: int) -> Documentation:
        project = db.query(Project).filter(Project.id == project_id, Project.user_id == user_id).first()
        if not project:
            raise HTTPException(status_code=404, detail="Project not found")
        doc = db.query(Documentation).filter(Documentation.project_id == project_id).first()
        if not doc:
            raise HTTPException(status_code=404, detail="Documentation not yet generated")
        return doc
