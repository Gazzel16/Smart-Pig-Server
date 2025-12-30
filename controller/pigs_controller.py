from fastapi import HTTPException
from sqlalchemy.orm import Session
from typing import List
from service.pigs_service import PigService
from schema.pigs_schema import(
    PigRequest,
    PigResponse,
    Pig,
    PigBuyerName,
    PigCountResponse,
    PigAnalyticsResponse
    )
from fastapi import UploadFile

class PigController:
    def __init__(self, db: Session):
        self.service = PigService(db)

    def create(self, data: PigRequest, image: UploadFile = None) -> PigResponse:
        pig = self.service.create(data, image)
        return self._to_response(pig)

    def get_by_id(self, pig_id: str) -> PigResponse:
        pig = self.service.get_by_id(pig_id)
        if not pig:
            raise HTTPException(status_code=404, detail="Pig not found")
        return self._to_response(pig)

    def get_all(self, skip: int = 0, limit: int = 100) -> List[PigResponse]:
        pigs = self.service.get_all(skip, limit)
        return [self._to_response(p) for p in pigs]

    def get_pigs_by_cage_id(self, cage_id: str, skip: int = 0, limit: int = 100) -> List[PigResponse]:
       pigs = self.service.get_pigs_by_cage_id(cage_id, skip, limit)
       return [self._to_response(p) for p in pigs]
   
    def get_pigs_count_by_cage_id(self, cage_id: str) -> PigCountResponse:
       return self.service.get_pigs_count_by_cage_id(cage_id)
   
    def get_pigs_analytics(self) -> PigAnalyticsResponse:
        data = self.service.get_pig_analytics()
        return PigAnalyticsResponse(**data)
    
    def get_analytics_for_period(self, year: int, month: int) -> PigAnalyticsResponse:
        data = self.service.get_analytics_for_period(year=year, month=month)
        return PigAnalyticsResponse(**data)

    def update(self, pig_id: str, data: PigRequest, image: UploadFile = None) -> PigResponse:
       pig = self.service.update(pig_id, data, image)
       if not pig:
           raise HTTPException(status_code=404, detail="Pig not found")
       return self._to_response(pig)
    
    def pig_buyer_name(self, pig_id: str, data: PigBuyerName) -> PigResponse:
        pig = self.service.pig_buyer_name(pig_id, data)
        if not pig:
            raise HTTPException(status_code=404, detail="Pig not found")
        
        return self._to_response(pig)

    def delete(self, pig_id: str) -> PigResponse:
        pig = self.service.delete(pig_id)
        if not pig:
            raise HTTPException(status_code=404, detail="Pig not found")
        return self._to_response(pig)

    def _to_response(self, pig: Pig) -> PigResponse:
    # Include cage name if available
      cage_name = pig.cage.name if pig.cage else None

      return PigResponse(
        id=pig.id,
        name=pig.name,
        breed=pig.breed,
        age=pig.age,
        price=pig.price,
        illness=pig.illness,
        vaccine=pig.vaccine,

        # ⭐ Added new fields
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
        qr_url=pig.qr_url,
        status=pig.status,
        image_url=pig.image_url,
        createdAt=pig.createdAt,
        updatedAt=pig.updatedAt
    )
