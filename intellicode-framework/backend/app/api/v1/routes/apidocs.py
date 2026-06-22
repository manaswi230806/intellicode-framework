"""API Documentation routes"""
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from app.db.database import get_db
from app.core.security import get_current_user
from app.schemas.schemas import APIDocOut
from app.controllers.apidoc_controller import APIDocController

router = APIRouter()


@router.get("/{project_id}", response_model=List[APIDocOut])
def get_api_docs(project_id: int, db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    return APIDocController.get_all(db, current_user.id, project_id)
