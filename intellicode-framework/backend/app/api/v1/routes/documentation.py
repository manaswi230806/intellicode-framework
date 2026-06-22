"""Documentation routes"""
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db.database import get_db
from app.core.security import get_current_user
from app.schemas.schemas import DocumentationOut
from app.controllers.documentation_controller import DocumentationController

router = APIRouter()


@router.get("/{project_id}", response_model=DocumentationOut)
def get_documentation(project_id: int, db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    return DocumentationController.get(db, current_user.id, project_id)
