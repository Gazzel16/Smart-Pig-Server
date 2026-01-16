from sqlalchemy import Column, String, DateTime, Boolean, Float, ForeignKey, Integer
from sqlalchemy.dialects.mysql import CHAR
from sqlalchemy.orm import relationship
from pydantic import BaseModel
from datetime import datetime
from typing import Optional
from database import Base
import uuid
import schema.cages_schema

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
    birthDate = Column(String(255), nullable=True)
    weight = Column(String(255), nullable=True)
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



# ------------------- Pydantic Response -------------------
# class PigResponse(BaseModel):
#     user_id: str
#     id: str                     # UUID string
#     name: str
#     breed: Optional[str] = None
#     age: Optional[int] = None
#     price: Optional[float] = None
#     illness: Optional[str] = None
#     vaccine: Optional[str] = None
#     isSold: Optional[bool] = None
#     cageId: Optional[str] = None
#     cageName: Optional[str] = None 
#     gender: Optional[str] = None
#     status: Optional[str] = None
#     birthDate: Optional[str] = None
#     weight: Optional[str] = None
#     qr_url: Optional[str] = None 
#     image_url: Optional[str] = None
#     vaccineDate: Optional[datetime] = None
#     vaccineNextDue: Optional[datetime] = None
#     healthStatus: Optional[str] = None
#     lastCheckup: Optional[datetime] = None
#     isAlive: Optional[bool] = True
#     origin: Optional[str] = None
#     buyerName: Optional[str] = None
#     createdAt: datetime
#     updatedAt: datetime

#     class Config:
#         orm_mode = True


# class PigRequest(BaseModel):
#     name: str
#     breed: Optional[str] = None
#     age: Optional[int] = None
#     price: Optional[float] = None
#     illness: Optional[str] = None
#     vaccine: Optional[str] = None
#     isSold: Optional[bool] = False
#     cageId: Optional[str] = None
#     image_url: Optional[str] = None
#     gender: Optional[str] = None
#     status: Optional[str] = None
#     birthDate: Optional[str] = None
#     weight: Optional[str] = None
#     vaccineDate: Optional[datetime] = None
#     vaccineNextDue: Optional[datetime] = None
#     healthStatus: Optional[str] = None
#     lastCheckup: Optional[datetime] = None
#     isAlive: Optional[bool] = True
#     origin: Optional[str] = None
#     buyerName: Optional[str] = None

# class PigBuyerName(BaseModel):
#     buyerName: Optional[str] = None
#     isSold: Optional[bool] = None

# class PigCountResponse(BaseModel):
#     pigsCount: int
    
# class PigAnalyticsResponse(BaseModel):
#     soldPigs: int
#     unsoldPigs: int
#     totalEarnings: float