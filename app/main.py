"""
Runbook Gallery - Main Application Entry Point
"""

from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base
from app.config import settings
from app.routers import runbooks, health
from app.services import audit

# Create FastAPI app
app = FastAPI(
    title="Runbook Gallery API",
    description="API for managing and executing runbooks",
    version="1.0.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Database setup
engine = create_engine(settings.DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# Initialize audit service
audit_service = audit.AuditService()

# Health endpoint
@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "version": "1.0.0"}

# Include routers
app.include_router(runbooks.router, prefix="/api/v1/runbooks", tags=["Runbooks"])
app.include_router(health.router, prefix="/api/v1", tags=["Health"])

@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "Welcome to Runbook Gallery API",
        "version": "1.0.0",
        "docs": "/docs"
    }

@app.get("/api/v1/runbooks")
async def list_runbooks():
    """List all runbooks"""
    return {"runbooks": []}

@app.get("/api/v1/runbooks/{runbook_name}")
async def get_runbook(runbook_name: str):
    """Get a specific runbook"""
    return {"name": runbook_name}

@app.post("/api/v1/runbooks")
async def create_runbook(runbook_data: dict):
    """Create a new runbook"""
    return {"message": "Runbook created successfully"}

@app.put("/api/v1/runbooks/{runbook_name}")
async def update_runbook(runbook_name: str, runbook_data: dict):
    """Update an existing runbook"""
    return {"message": "Runbook updated successfully"}

@app.delete("/api/v1/runbooks/{runbook_name}")
async def delete_runbook(runbook_name: str):
    """Delete a runbook"""
    return {"message": "Runbook deleted successfully"}

@app.post("/api/v1/runbooks/{runbook_name}/execute")
async def execute_runbook(runbook_name: str, inputs: dict):
    """Execute a runbook"""
    return {"status": "executed", "runbook": runbook_name}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8080)
