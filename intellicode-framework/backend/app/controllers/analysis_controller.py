"""Analysis controller — triggers the full AI pipeline"""
from fastapi import HTTPException, BackgroundTasks
from sqlalchemy.orm import Session
from app.models.project import Project, ProjectStatus
from app.models.analysis import RepositoryUpload, AnalysisResult
from app.services.analysis_service import AnalysisService
from app.utils.logger import logger


class AnalysisController:

    @staticmethod
    def trigger_analysis(db: Session, user_id: int, project_id: int, background_tasks: BackgroundTasks):
        project = db.query(Project).filter(Project.id == project_id, Project.user_id == user_id).first()
        if not project:
            raise HTTPException(status_code=404, detail="Project not found")

        upload = db.query(RepositoryUpload).filter(RepositoryUpload.project_id == project_id).first()
        if not upload:
            raise HTTPException(status_code=400, detail="No repository uploaded for this project. Upload a GitHub URL or ZIP first.")

        if project.status == ProjectStatus.processing:
            raise HTTPException(status_code=409, detail="Analysis already running for this project")

        # Mark as processing
        project.status = ProjectStatus.processing
        db.commit()

        background_tasks.add_task(AnalysisService.run_full_pipeline, project_id)
        logger.info(f"Analysis pipeline triggered for project {project_id}")

        return {
            "message": "Analysis started successfully",
            "project_id": project_id,
            "status": "processing",
        }

    @staticmethod
    def get_result(db: Session, user_id: int, project_id: int) -> AnalysisResult:
        project = db.query(Project).filter(Project.id == project_id, Project.user_id == user_id).first()
        if not project:
            raise HTTPException(status_code=404, detail="Project not found")

        result = db.query(AnalysisResult).filter(AnalysisResult.project_id == project_id).first()
        if not result:
            raise HTTPException(status_code=404, detail="Analysis not yet complete")
        return result
