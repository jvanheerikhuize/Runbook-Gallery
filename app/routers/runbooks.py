"""
Runbook API Router
"""

from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from app.models import Runbook
from app.schemas import RunbookCreate, RunbookUpdate, RunbookResponse, RunbookExecutionRequest, RunbookExecutionResponse
from app.services import runbook_service
from app.config import settings

router = APIRouter()


@router.get("/", tags=["Health"])
async def health():
    """Health check endpoint"""
    return {"status": "healthy"}


@router.get("/", tags=["Runbooks"])
async def list_runbooks(session: Session = Depends(get_db)):
    """List all runbooks"""
    runbooks = runbook_service.get_all_runbooks(session)
    return {"runbooks": runbooks}


@router.get("/{runbook_name}", tags=["Runbooks"])
async def get_runbook(runbook_name: str, session: Session = Depends(get_db)):
    """Get a specific runbook"""
    runbook = runbook_service.get_runbook(session, runbook_name)
    if not runbook:
        raise HTTPException(status_code=404, detail="Runbook not found")
    return runbook


@router.post("/", tags=["Runbooks"])
async def create_runbook(runbook: RunbookCreate, session: Session = Depends(get_db)):
    """Create a new runbook"""
    runbook = runbook_service.create_runbook(session, runbook)
    return runbook


@router.put("/{runbook_name}", tags=["Runbooks"])
async def update_runbook(runbook_name: str, runbook: RunbookUpdate, session: Session = Depends(get_db)):
    """Update an existing runbook"""
    runbook = runbook_service.update_runbook(session, runbook_name, runbook)
    if not runbook:
        raise HTTPException(status_code=404, detail="Runbook not found")
    return runbook


@router.delete("/{runbook_name}", tags=["Runbooks"])
async def delete_runbook(runbook_name: str, session: Session = Depends(get_db)):
    """Delete a runbook"""
    runbook = runbook_service.delete_runbook(session, runbook_name)
    if not runbook:
        raise HTTPException(status_code=404, detail="Runbook not found")
    return {"message": "Runbook deleted successfully"}


@router.post("/{runbook_name}/execute", tags=["Runbooks"])
async def execute_runbook(runbook_name: str, request: RunbookExecutionRequest, session: Session = Depends(get_db)):
    """Execute a runbook"""
    result = runbook_service.execute_runbook(session, runbook_name, request.inputs)
    return result


def get_db():
    """Get database session"""
    from app.database import get_db
    return get_db()
