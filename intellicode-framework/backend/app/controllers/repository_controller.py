"""Repository upload controller"""
from fastapi import HTTPException, UploadFile
from sqlalchemy.orm import Session
import os, shutil, uuid
from app.models.analysis import RepositoryUpload, UploadType
from app.models.project import Project
from app.schemas.schemas import GithubURLRequest
from app.core.config import settings
from app.utils.logger import logger


class RepositoryController:

    @staticmethod
    def _get_project(db: Session, user_id: int, project_id: int) -> Project:
        project = db.query(Project).filter(Project.id == project_id, Project.user_id == user_id).first()
        if not project:
            raise HTTPException(status_code=404, detail="Project not found")
        return project

    @staticmethod
    def upload_github(db: Session, user_id: int, payload: GithubURLRequest) -> RepositoryUpload:
        project = RepositoryController._get_project(db, user_id, payload.project_id)

        # Validate GitHub URL
        if "github.com" not in payload.url:
            raise HTTPException(status_code=400, detail="URL must be a valid GitHub repository URL")

        # Remove existing upload if any
        existing = db.query(RepositoryUpload).filter(RepositoryUpload.project_id == project.id).first()
        if existing:
            db.delete(existing)
            db.commit()

        upload = RepositoryUpload(
            project_id=project.id,
            upload_type=UploadType.github_url,
            source_url=payload.url,
        )
        db.add(upload)
        db.commit()
        db.refresh(upload)
        logger.info(f"GitHub URL registered for project {project.id}: {payload.url}")
        return upload

    @staticmethod
    async def upload_zip(db: Session, user_id: int, project_id: int, file: UploadFile) -> RepositoryUpload:
        project = RepositoryController._get_project(db, user_id, project_id)

        if not file.filename.endswith(".zip"):
            raise HTTPException(status_code=400, detail="Only .zip files are accepted")

        os.makedirs(settings.UPLOAD_DIR, exist_ok=True)
        unique_name = f"{uuid.uuid4().hex}_{file.filename}"
        save_path = os.path.join(settings.UPLOAD_DIR, unique_name)

        contents = await file.read()
        if len(contents) > settings.MAX_UPLOAD_SIZE_MB * 1024 * 1024:
            raise HTTPException(status_code=413, detail=f"File exceeds {settings.MAX_UPLOAD_SIZE_MB}MB limit")

        with open(save_path, "wb") as f:
            f.write(contents)

        # Remove existing upload
        existing = db.query(RepositoryUpload).filter(RepositoryUpload.project_id == project.id).first()
        if existing:
            db.delete(existing)
            db.commit()

        upload = RepositoryUpload(
            project_id=project.id,
            upload_type=UploadType.zip_file,
            file_path=save_path,
        )
        db.add(upload)
        db.commit()
        db.refresh(upload)
        logger.info(f"ZIP uploaded for project {project.id}: {save_path}")
        return upload
