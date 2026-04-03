"""
Database Models
"""

from sqlalchemy import Column, Integer, String, Text, DateTime, Boolean
from sqlalchemy.ext.declarative import declarative_base
from datetime import datetime

Base = declarative_base()


class Runbook(Base):
    """Runbook model"""
    
    __tablename__ = "runbooks"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), unique=True, nullable=False)
    description = Column(Text, nullable=False)
    version = Column(String(50), nullable=False)
    author = Column(String(255), nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    tags = Column(String(255), nullable=True)
    inputs = Column(Text, nullable=True)
    outputs = Column(Text, nullable=True)
    dependencies = Column(Text, nullable=True)
    environment = Column(Text, nullable=True)
    timeout = Column(Integer, default=300)
    retry_policy = Column(Text, nullable=True)
    content = Column(Text, nullable=False)
    is_active = Column(Boolean, default=True)
