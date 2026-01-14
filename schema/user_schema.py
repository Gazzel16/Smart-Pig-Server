from sqlalchemy import Column, String, DateTime, Boolean, Float, ForeignKey, Integer
from sqlalchemy.dialects.mysql import CHAR
from sqlalchemy.orm import relationship
from pydantic import BaseModel
from datetime import datetime
from typing import Optional
from database import Base
import uuid

def generate_uuid():
    return str(uuid.uuid4())

class User(Base):
    __tablename__ = "users"
    
    id = Column(CHAR(36), primary_key=True, default=generate_uuid)
    fullname = Column(CHAR(255), nullable = False)
    email = Column(CHAR(255), nullable = False, unique=True, index=True)
    password = Column(CHAR(255), nullable = False)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
# ------------------- Relationships -------------------
    pigs = relationship("Pig", back_populates="user")
    cage = relationship("Cage", back_populates="user")
    
    