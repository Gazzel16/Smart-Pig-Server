from fastapi import HTTPException
from sqlalchemy.orm import Session
from typing import Any, List, Optional
from service.cages_service import CageService
from schema.cages_schema import Cage
from model.cage_model import CageRequest


class CageController:
    def __init__(self, db: Session):
        self.service = CageService(db)

    def create(self, data: CageRequest, user_id: str) -> Cage:
        try:
            return self.service.create(data.dict(), user_id=user_id)
        except Exception as e:
            raise HTTPException(status_code=400, detail=str(e))
        
    def get_by_id(self, cage_id: str, user_id: str) -> Cage:
        cage = self.service.get_by_id(cage_id, user_id=user_id)
        if not cage:
            raise HTTPException(status_code=404, detail="Cage not found")
        return cage
    
    def get_all(self, user_id: str, skip: int = 0, limit: int = 100) -> List[Cage]:
        try:
            return self.service.get_all(user_id=user_id, skip=skip, limit=limit)
        except Exception as e:
            raise HTTPException(status_code=400, detail=str(e))
        
    def update(self, cage_id: str, data: CageRequest,user_id: str) -> Cage:
        updated = self.service.update(cage_id, data.dict(), user_id=user_id)
        if not updated:
            raise HTTPException(status_code=404, detail="Cage not found")
        return updated
    
    def delete(self, cage_id:str, user_id: str) -> Cage:
        deleted = self.service.delete(cage_id, user_id=user_id)
        if not deleted:
            raise HTTPException(status_code=404, detail="Cage not found")
        return deleted