from fastapi import HTTPException
from sqlalchemy.orm import Session
from typing import List
from service.pigs_service import PigService
from schema.pigs_schema import Pig
from model.pig_model import(
    PigRequest,
    PigResponse,
    PigBuyerName,
    PigCountResponse,
    PigAnalyticsResponse
    )
from fastapi import UploadFile

class PigController:
    def __init__(self, db: Session):
        self.service = PigService(db)

    def create(self, user_id: str, data: PigRequest, image: UploadFile = None) -> PigResponse:
        pig = self.service.create(user_id=user_id, data=data, image=image)
        return self._to_response(user_id, pig)

    def get_by_id(self, pig_id: str, user_id: str) -> PigResponse:
        pig = self.service.get_by_id(pig_id=pig_id, user_id=user_id)
        if not pig:
            raise HTTPException(status_code=404, detail="Pig not found")
        return self._to_response(user_id,pig)

    def get_all(self, user_id: str, skip: int = 0, limit: int = 100) -> List[PigResponse]:
        pigs = self.service.get_all(user_id=user_id, skip=skip, limit=limit)
        return [self._to_response(user_id, p) for p in pigs]

    def get_pigs_by_cage_id(self, user_id: str, cage_id: str, skip: int = 0, limit: int = 100) -> List[PigResponse]:
       pigs = self.service.get_pigs_by_cage_id(user_id, cage_id, skip, limit)
       return [self._to_response(user_id, p) for p in pigs]
   
    def get_pigs_count_by_cage_id(self, cage_id: str,user_id: str) -> PigCountResponse:
       return self.service.get_pigs_count_by_cage_id(cage_id, user_id)
   
    def get_pigs_analytics(self, user_id:str) -> PigAnalyticsResponse:
        data = self.service.get_pig_analytics(user_id)
        return PigAnalyticsResponse(**data)
    
    def get_analytics_for_period(self, user_id:str, year: int, month: int) -> PigAnalyticsResponse:
        data = self.service.get_analytics_for_period(user_id=user_id, year=year, month=month)
        return PigAnalyticsResponse(**data)

    def update(self,user_id: str, pig_id: str, data: PigRequest, image: UploadFile = None) -> PigResponse:
       pig = self.service.update(user_id, pig_id, data, image)
       if not pig:
           raise HTTPException(status_code=404, detail="Pig not found")
       return self._to_response(user_id, pig)
    
    def pig_buyer_name(self,user_id:str, pig_id: str, data: PigBuyerName) -> PigResponse:
        pig = self.service.pig_buyer_name(user_id,pig_id, data)
        if not pig:
            raise HTTPException(status_code=404, detail="Pig not found")
        
        return self._to_response(user_id, pig)

    def delete(self, user_id:str, pig_id: str) -> PigResponse:
        pig = self.service.delete(user_id, pig_id)
        if not pig:
            raise HTTPException(status_code=404, detail="Pig not found")
        return self._to_response(user_id, pig)

    def _to_response(self,user_id: str, pig: Pig) -> PigResponse:
        
      if pig.user_id != user_id:
          raise HTTPException(status_code=403, detail="Forbidden")
    # Include cage name if available
      cage_name = pig.cage.name if pig.cage else None

      return PigResponse(
        user_id=user_id,
          
        id=pig.id,
        name=pig.name,
        breed=pig.breed,
        pigType=pig.pigType,
        age=pig.age,
        price=pig.price,
        illness=pig.illness,
        vaccine=pig.vaccine,

        # Added new fields
        vaccineDate=pig.vaccineDate,
        vaccineNextDue=pig.vaccineNextDue,
        healthStatus=pig.healthStatus,
        lastCheckup=pig.lastCheckup,
        isAlive=pig.isAlive,
        origin=pig.origin,
        buyerName=pig.buyerName,

        isSold=pig.isSold,
        cageId=pig.cageId,
        cageName=cage_name,
        gender=pig.gender,
        birthDate=pig.birthDate,
        weight=pig.weight,
        feed=pig.feed,
        qr_url=pig.qr_url,
        status=pig.status,
        image_url=pig.image_url,
        createdAt=pig.createdAt,
        updatedAt=pig.updatedAt
    )
