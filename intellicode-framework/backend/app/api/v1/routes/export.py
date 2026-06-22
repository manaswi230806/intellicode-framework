"""Export routes"""
from fastapi import APIRouter, Depends
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session
from app.db.database import get_db
from app.core.security import get_current_user
from app.controllers.export_controller import ExportController

router = APIRouter()


@router.get("/{project_id}/pdf")
def export_pdf(project_id: int, db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    path = ExportController.export_pdf(db, current_user.id, project_id)
    return FileResponse(path, media_type="application/pdf", filename=f"project_{project_id}_report.pdf")


@router.get("/{project_id}/markdown")
def export_markdown(project_id: int, db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    path = ExportController.export_markdown(db, current_user.id, project_id)
    return FileResponse(path, media_type="text/markdown", filename=f"project_{project_id}_report.md")
