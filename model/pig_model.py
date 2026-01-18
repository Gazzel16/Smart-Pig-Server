from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class PigResponse(BaseModel):
    user_id: str
    id: str                     # UUID string
    name: str
    breed: Optional[str] = None
    age: Optional[int] = None
    price: Optional[float] = None
    illness: Optional[str] = None
    vaccine: Optional[str] = None
    isSold: Optional[bool] = None
    cageId: Optional[str] = None
    cageName: Optional[str] = None 
    gender: Optional[str] = None
    feed: Optional[str] = None
    status: Optional[str] = None
    birthDate: Optional[str] = None
    weight: Optional[str] = None
    pigType: Optional[str] = None
    qr_url: Optional[str] = None 
    image_url: Optional[str] = None
    vaccineDate: Optional[datetime] = None
    vaccineNextDue: Optional[datetime] = None
    healthStatus: Optional[str] = None
    lastCheckup: Optional[datetime] = None
    isAlive: Optional[bool] = True
    origin: Optional[str] = None
    buyerName: Optional[str] = None
    createdAt: datetime
    updatedAt: datetime

    class Config:
        orm_mode = True


class PigRequest(BaseModel):
    name: str
    breed: Optional[str] = None
    age: Optional[int] = None
    price: Optional[float] = None
    illness: Optional[str] = None
    vaccine: Optional[str] = None
    isSold: Optional[bool] = False
    cageId: Optional[str] = None
    image_url: Optional[str] = None
    gender: Optional[str] = None
    feed: Optional[str] = None
    status: Optional[str] = None
    birthDate: Optional[str] = None
    weight: Optional[str] = None
    pigType: Optional[str] = None
    vaccineDate: Optional[datetime] = None
    vaccineNextDue: Optional[datetime] = None
    healthStatus: Optional[str] = None
    lastCheckup: Optional[datetime] = None
    isAlive: Optional[bool] = True
    origin: Optional[str] = None
    buyerName: Optional[str] = None

class PigBuyerName(BaseModel):
    buyerName: Optional[str] = None
    isSold: Optional[bool] = None

class PigCountResponse(BaseModel):
    pigsCount: int
    
class PigAnalyticsResponse(BaseModel):
    soldPigs: int
    unsoldPigs: int
    totalEarnings: float