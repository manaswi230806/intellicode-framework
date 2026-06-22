"""Project management routes"""
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from app.db.database import get_db
from app.core.security import get_current_user
from app.schemas.schemas import ProjectCreate, ProjectOut, MessageResponse
from app.controllers.project_controller import ProjectController

router = APIRouter()


@router.post("/", response_model=ProjectOut, status_code=201)
def create_project(payload: ProjectCreate, db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    return ProjectController.create(db, current_user.id, payload)


@router.get("/", response_model=List[ProjectOut])
def list_projects(db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    return ProjectController.list_all(db, current_user.id)


@router.get("/{project_id}", response_model=ProjectOut)
def get_project(project_id: int, db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    return ProjectController.get(db, current_user.id, project_id)


@router.delete("/{project_id}", response_model=MessageResponse)
def delete_project(project_id: int, db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    return ProjectController.delete(db, current_user.id, project_id)
