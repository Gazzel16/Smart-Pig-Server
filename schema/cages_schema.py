from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.dialects.mysql import CHAR
from datetime import datetime
from database import Base
import uuid

#Pydantic imports
from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime

from schema.pigs_schema import PigResponse

# ------------------- Helper -------------------
def generate_uuid():
    return str(uuid.uuid4())

# ------------------- SQLAlchemy Model -------------------
class Cage(Base):
    __tablename__="cages"

    id = Column(CHAR(36), primary_key=True, default=generate_uuid)
    name = Column(String(255), unique=True, nullable=False)
    qr_url = Column(String(255), nullable = True)
    createdAt = Column(DateTime, default=datetime.utcnow)
    updatedAt = Column(DateTime, default=datetime.utcnow)
    
# ------------------- Link to users -------------------
    user_id = Column(CHAR(36), ForeignKey("users.id"), nullable=False)

# ------------------- Relationships -------------------
    pigs = relationship("Pig", back_populates="cage")
    user = relationship("User", back_populates="cage")


# ------------------- Pydantic Response -------------------
class CageResponse(BaseModel):
    user_id: str
    id: str   
    name: str
    qr_url: Optional[str] = None 
    createdAt: datetime
    updatedAt: datetime
    pigs: List[PigResponse] = []

    class Config:
        orm_mode = True

# ------------------- Pydantic Request -------------------
class CageRequest(BaseModel):
    name: str