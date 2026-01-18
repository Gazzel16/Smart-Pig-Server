from sqlalchemy import Column, String, DateTime, ForeignKey, CHAR, Boolean, Float, Integer
from sqlalchemy.orm import relationship
from database import Base
from datetime import datetime
import uuid

def generate_uuid():
    return str(uuid.uuid4())

class PigHealthHistory(Base):
    __tablename__ = "pig_health_history"
    id = Column(CHAR(36), primary_key=True, default=generate_uuid)
    pig_id = Column(CHAR(36), ForeignKey("pigs.id"), nullable=False)
    illness = Column(String(255), nullable=True)
    vaccine = Column(String(255), nullable=True)
    vaccineDate = Column(DateTime, nullable=True)
    vaccineNextDue = Column(DateTime, nullable=True)
    lastCheckup = Column(DateTime, nullable=True)
    healthStatus = Column(String(255), nullable=True)
    checkupDate = Column(DateTime, nullable=False)
    notes = Column(String(255), nullable=True)
    isAlive = Column(Boolean, default=True)
    origin = Column(String(255), nullable=True)
    gender = Column(String(255), nullable=True)
    birthDate = Column(String(255), nullable=True)
    breed = Column(String(255), nullable=True)
    pigType = Column(String(255), nullable=True)
    feed = Column(String(255), nullable=True)
    age = Column(Integer, nullable=True)
    weight = Column(String(255), nullable=True)
    price = Column(Float, nullable=True)
    status = Column(String(255), nullable=True)
    cageId = Column(CHAR(36), nullable=False)
    cageName = Column(String(255), nullable=False)
    
    actionAt = Column(DateTime, nullable=False, default=datetime.utcnow)

    createdAt = Column(DateTime, default=datetime.utcnow)
    updatedAt = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    pig = relationship("Pig", back_populates="health_history")
    