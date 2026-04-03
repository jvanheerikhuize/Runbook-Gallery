"""
Pydantic Schemas
"""

from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional, List


class RunbookBase(BaseModel):
    """Base runbook schema"""
    
    name: str = Field(..., min_length=1, max_length=255)
    description: str = Field(..., min_length=1)
    version: str = Field(..., pattern=r"^\d+\.\d+\.\d+$")
    author: str = Field(..., min_length=1)
    tags: Optional[List[str]] = Field(default_factory=list)
    inputs: Optional[dict] = None
    outputs: Optional[dict] = None
    dependencies: Optional[List[str]] = None
    environment: Optional[dict] = None
    timeout: Optional[int] = 300
    retry_policy: Optional[dict] = None


class RunbookCreate(RunbookBase):
    """Runbook creation schema"""
    
    content: str = Field(..., min_length=1)


class RunbookUpdate(RunbookBase):
    """Runbook update schema"""
    
    content: Optional[str] = None


class RunbookResponse(RunbookBase):
    """Runbook response schema"""
    
    id: int
    created_at: datetime
    updated_at: datetime
    is_active: bool
    
    class Config:
        from_attributes = True


class RunbookExecutionRequest(BaseModel):
    """Runbook execution request schema"""
    
    inputs: dict
    environment: Optional[dict] = None


class RunbookExecutionResponse(BaseModel):
    """Runbook execution response schema"""
    
    status: str
    runbook: str
    execution_id: str
    started_at: datetime
    completed_at: Optional[datetime] = None
    output: Optional[str] = None
    error: Optional[str] = None


class HealthResponse(BaseModel):
    """Health check response"""
    
    status: str
    version: str
    timestamp: datetime
