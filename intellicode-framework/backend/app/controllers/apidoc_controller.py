"""API Documentation controller"""
from fastapi import HTTPException
from sqlalchemy.orm import Session
from app.models.analysis import APIDoc
from app.models.project import Project


class APIDocController:
    @staticmethod
    def get_all(db: Session, user_id: int, project_id: int):
        project = db.query(Project).filter(Project.id == project_id, Project.user_id == user_id).first()
        if not project:
            raise HTTPException(status_code=404, detail="Project not found")
        return db.query(APIDoc).filter(APIDoc.project_id == project_id).all()
