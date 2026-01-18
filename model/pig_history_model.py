from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime

class PigHealthEvent(BaseModel):
    # Core health info
    illness: Optional[str]
    vaccine: Optional[str]
    vaccineDate: Optional[datetime]
    vaccineNextDue: Optional[datetime]
    lastCheckup: Optional[datetime]
    healthStatus: Optional[str]
    checkupDate: datetime
    notes: Optional[str]

    # Pig snapshot
    isAlive: Optional[bool]
    origin: Optional[str]
    gender: Optional[str]
    birthDate: Optional[str]
    breed: Optional[str]
    pigType: Optional[str]
    feed: Optional[str]
    age: Optional[int]
    weight: Optional[str]
    price: Optional[float]
    status: Optional[str]
    cageId: Optional[str]
    cageName: Optional[str]
    actionAt: datetime

    class Config:
        orm_mode = True
        from_attributes = True
        
class PigResponse(BaseModel):
    id: str
    name: str
    breed: Optional[str]
    healthStatus: Optional[str]
    lastCheckup: Optional[datetime]

    class Config:
        orm_mode = True
        from_attributes = True

class PigHistoryResponse(BaseModel):
    pig: PigResponse
    healthHistory: List[PigHealthEvent] = []

    class Config:
        orm_mode = True
        from_attributes = True
