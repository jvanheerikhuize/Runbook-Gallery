"""
Runbook Service
"""

from sqlalchemy.orm import Session
from app.models import Runbook
from app.schemas import RunbookCreate, RunbookUpdate
from datetime import datetime


class RunbookService:
    """Runbook service for business logic"""
    
    def get_all_runbooks(self, session: Session):
        """Get all runbooks"""
        return session.query(Runbook).filter(Runbook.is_active == True).all()
    
    def get_runbook(self, session: Session, name: str):
        """Get a specific runbook by name"""
        return session.query(Runbook).filter(Runbook.name == name).first()
    
    def create_runbook(self, session: Session, runbook: RunbookCreate):
        """Create a new runbook"""
        db_runbook = Runbook(
            name=runbook.name,
            description=runbook.description,
            version=runbook.version,
            author=runbook.author,
            tags=runbook.tags,
            inputs=runbook.inputs,
            outputs=runbook.outputs,
            dependencies=runbook.dependencies,
            environment=runbook.environment,
            timeout=runbook.timeout,
            retry_policy=runbook.retry_policy,
            content=runbook.content
        )
        session.add(db_runbook)
        session.commit()
        session.refresh(db_runbook)
        return db_runbook
    
    def update_runbook(self, session: Session, name: str, runbook: RunbookUpdate):
        """Update an existing runbook"""
        db_runbook = self.get_runbook(session, name)
        if not db_runbook:
            return None
        
        for field, value in runbook.dict(exclude_unset=True).items():
            setattr(db_runbook, field, value)
        
        session.commit()
        session.refresh(db_runbook)
        return db_runbook
    
    def delete_runbook(self, session: Session, name: str):
        """Delete a runbook"""
        db_runbook = self.get_runbook(session, name)
        if not db_runbook:
            return None
        
        session.delete(db_runbook)
        session.commit()
        return db_runbook
    
    def execute_runbook(self, session: Session, name: str, inputs: dict):
        """Execute a runbook"""
        db_runbook = self.get_runbook(session, name)
        if not db_runbook:
            return None
        
        # TODO: Implement actual execution logic
        return {
            "status": "executed",
            "runbook": name,
            "execution_id": f"exec-{datetime.utcnow().isoformat()}",
            "started_at": datetime.utcnow(),
            "output": "Runbook executed successfully"
        }


runbook_service = RunbookService()
