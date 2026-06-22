"""Repository upload routes"""
from fastapi import APIRouter, Depends, UploadFile, File, Form
from sqlalchemy.orm import Session
from app.db.database import get_db
from app.core.security import get_current_user
from app.schemas.schemas import GithubURLRequest, RepositoryUploadOut
from app.controllers.repository_controller import RepositoryController

router = APIRouter()


@router.post("/github", response_model=RepositoryUploadOut)
def upload_github(payload: GithubURLRequest, db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    return RepositoryController.upload_github(db, current_user.id, payload)


@router.post("/zip", response_model=RepositoryUploadOut)
async def upload_zip(
    project_id: int = Form(...),
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    return await RepositoryController.upload_zip(db, current_user.id, project_id, file)
