from sqlalchemy import Column, String, DateTime, Boolean, Float, ForeignKey, Integer
from sqlalchemy.dialects.mysql import CHAR
from sqlalchemy.orm import relationship
from datetime import datetime
from database import Base
import uuid


def generate_uuid():
    return str(uuid.uuid4())

class Pig(Base):
    __tablename__ = "pigs"

    id = Column(CHAR(36), primary_key=True, default=generate_uuid)
    name = Column(String(255), nullable=False)
    breed = Column(String(255), nullable=True)
    age = Column(Integer)
    price = Column(Float)
    illness = Column(String(255), nullable=True)
    vaccine = Column(String(255), nullable=True)
    vaccineDate = Column(DateTime, nullable=True)
    vaccineNextDue = Column(DateTime, nullable=True)
    healthStatus = Column(String(255), nullable=True)
    lastCheckup = Column(DateTime, nullable=True)
    isAlive = Column(Boolean, default=True)
    origin = Column(String(255), nullable=True)
    buyerName = Column(String(255), nullable=True)
    gender = Column(String(255), nullable=True)
    feed = Column(String(255), nullable=True)
    birthDate = Column(String(255), nullable=True)
    weight = Column(String(255), nullable=True)
    pigType = Column(String(255), nullable=True)
    status = Column(String(255), nullable=True)
    isSold = Column(Boolean)
    cageId = Column(CHAR(36), ForeignKey("cages.id"))

    image_url =  Column (String(255), nullable = True)
    qr_url = Column(String(255), nullable = True)

    createdAt = Column(DateTime, default=datetime.utcnow)
    updatedAt = Column(DateTime, default=datetime.utcnow)

# ------------------- Link to users -------------------
    user_id = Column(CHAR(36), ForeignKey("users.id"), nullable=False)
    
# ------------------- Relationships -------------------
    cage = relationship("Cage", back_populates="pigs")
    user = relationship("User", back_populates="pigs")
    health_history = relationship(
        "PigHealthHistory",
        back_populates="pig",
        order_by="desc(PigHealthHistory.checkupDate)"
    )

