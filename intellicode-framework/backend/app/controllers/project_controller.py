"""Project management controller"""
from fastapi import HTTPException
from sqlalchemy.orm import Session
from app.models.project import Project
from app.models.analysis import ProjectHistory
from app.schemas.schemas import ProjectCreate


class ProjectController:

    @staticmethod
    def create(db: Session, user_id: int, payload: ProjectCreate) -> Project:
        project = Project(user_id=user_id, name=payload.name, description=payload.description)
        db.add(project)
        db.commit()
        db.refresh(project)
        history = ProjectHistory(project_id=project.id, action="project_created", event_metadata={"name": project.name})
        db.add(history)
        db.commit()
        return project

    @staticmethod
    def list_all(db: Session, user_id: int):
        return db.query(Project).filter(Project.user_id == user_id).order_by(Project.created_at.desc()).all()

    @staticmethod
    def get(db: Session, user_id: int, project_id: int) -> Project:
        project = db.query(Project).filter(Project.id == project_id, Project.user_id == user_id).first()
        if not project:
            raise HTTPException(status_code=404, detail="Project not found")
        return project

    @staticmethod
    def delete(db: Session, user_id: int, project_id: int):
        project = ProjectController.get(db, user_id, project_id)
        db.delete(project)
        db.commit()
        return {"message": f"Project '{project.name}' deleted successfully"}
