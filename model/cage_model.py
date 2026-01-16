
from datetime import datetime

from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime

from model.pig_model import PigResponse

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


class CageRequest(BaseModel):
    name: str