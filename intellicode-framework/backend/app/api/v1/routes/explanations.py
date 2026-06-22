"""Code Explanation routes"""
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from app.db.database import get_db
from app.core.security import get_current_user
from app.schemas.schemas import CodeExplanationOut
from app.controllers.explanation_controller import ExplanationController

router = APIRouter()


@router.get("/{project_id}", response_model=List[CodeExplanationOut])
def get_explanations(project_id: int, db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    return ExplanationController.get_all(db, current_user.id, project_id)
