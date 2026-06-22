"""Analysis trigger and status routes"""
from fastapi import APIRouter, Depends, BackgroundTasks
from sqlalchemy.orm import Session
from app.db.database import get_db
from app.core.security import get_current_user
from app.schemas.schemas import AnalysisTriggerResponse, AnalysisResultOut
from app.controllers.analysis_controller import AnalysisController

router = APIRouter()


@router.post("/{project_id}/run", response_model=AnalysisTriggerResponse)
def run_analysis(project_id: int, background_tasks: BackgroundTasks, db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    return AnalysisController.trigger_analysis(db, current_user.id, project_id, background_tasks)


@router.get("/{project_id}", response_model=AnalysisResultOut)
def get_analysis(project_id: int, db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    return AnalysisController.get_result(db, current_user.id, project_id)
