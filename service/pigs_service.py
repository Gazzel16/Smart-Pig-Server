import qrcode
import os
from sqlalchemy.orm import Session
from schema.pigs_schema import Pig, PigRequest, PigBuyerName, PigCountResponse
from store.pigs_store import PigStore
from service.pigs_scan_service import QRService
from datetime import datetime
from typing import Optional, List
from fastapi import UploadFile
import cloudinary
import cloudinary.uploader
from sqlalchemy import func
from datetime import date

import os
cloudinary.config(
    cloud_name=os.getenv("CLOUDINARY_CLOUD_NAME"),
    api_key=os.getenv("CLOUDINARY_API_KEY"),
    api_secret=os.getenv("CLOUDINARY_API_SECRET")
)

class PigService: 
    def __init__(self, db: Session):
        self.store = PigStore(db)
        self.qr_service = QRService(db)

    def create(self, user_id: str, data: PigRequest, image: UploadFile = None) -> Pig:
        # Create the pig in DB
        pig = Pig(**data.dict())
        pig.user_id = user_id
        
        today = date.today()
        birthDate = datetime.strptime(pig.birthDate, "%Y-%m-%d").date()
        
        age = today.year - birthDate.year
        if (today.month, today.day) < (birthDate.month, birthDate.day):
            age -= 1
            
        pig.age = age
        
        pig = self.store.create(pig)

        if image:
            result = cloudinary.uploader.upload(image.file, folder="pigs")
            pig.image_url = result.get("secure_url")


        # --- Generate QR code ---
        qr_data = pig.id
        img = qrcode.make(qr_data)

        folder = "static/qrcodes"
        os.makedirs(folder, exist_ok=True)
        file_path = f"{folder}/{pig.id}.png"
        img.save(file_path)

        # Save QR URL in the pig and update
        pig.qr_url = f"/{file_path}"
        self.store.update(pig)

        return pig
    
    def get_by_id(self, pig_id: str, user_id: str) -> Optional[Pig]:
        return self.store.get_by_id(pig_id, user_id)
    
    def get_all (self, user_id: str, skip: int = 0, limit: int = 100) -> List[Pig]:
        return self.store.get_all(user_id=user_id, skip=skip, limit=limit)
    
    def get_pigs_by_cage_id(self, user_id: str, cage_id: str, skip: int = 0, limit: int = 100) -> List[Pig]:
      """
      Return all pigs that belong to the given cage.
      """
      return self.store.get_pigs_by_cage_id(user_id=user_id, cage_id=cage_id, skip=skip, limit=limit)
    
    def get_pigs_count_by_cage_id(self, user_id: str, cage_id: str) -> PigCountResponse:
        pigs = self.get_pigs_by_cage_id(user_id, cage_id)
        return PigCountResponse(pigsCount=len(pigs))
    
    #Analytics for pigs earnings and count
    def get_pig_analytics(self, user_id: str):  
        return{
        "soldPigs": self.store.get_sold_pigs_count(user_id),
        "unsoldPigs": self.store.get_unsold_pigs_count(user_id),
        "totalEarnings": self.store.get_total_earnings(user_id)
        }
    
    def get_analytics_for_period(self, user_id: str, year: int = None, month: int = None):
        query = self.store.db.query(Pig).filter(Pig.user_id == user_id)
        
        if year and month:
            query = query.filter(
                func.extract("year", Pig.createdAt) == year,
                func.extract("month", Pig.createdAt) == month,
            )
            
        sold_count = query.filter(Pig.isSold == True).count()
        unsold_count = query.filter(Pig.isSold == False).count()
        total_earnings = query.filter(Pig.isSold == True).with_entities(func.coalesce(func.sum(Pig.price), 0)).scalar() 
        
        return {
        "soldPigs": sold_count,
        "unsoldPigs": unsold_count,
        "totalEarnings": total_earnings
        }
            
    
    def update(self, user_id: str, pig_id: str, data: PigRequest, image: UploadFile = None) -> Optional[Pig]:
      pig = self.get_by_id(pig_id, user_id)
      if not pig or pig.user_id != user_id:
         return None
 
    # Update all fields from PigRequest
      for key, value in data.dict().items():
          setattr(pig, key, value)

    # Update image if a new file is uploaded
      if image:
          result = cloudinary.uploader.upload(image.file, folder="pigs")
          pig.image_url = result.get("secure_url")

      pig.updatedAt = datetime.utcnow()
      return self.store.update(pig)
    
    def pig_buyer_name(self, user_id: str, pig_id: str, data: PigBuyerName):
        pig = self.get_by_id(pig_id, user_id)

        if not pig:
            return None
        
        pig.isSold = data.isSold
        pig.buyerName = data.buyerName
        pig.updatedAt = datetime.utcnow()

        return self.store.update(pig)

    
    def delete (self, user_id: str, pig_id: str) -> Optional[Pig]:
        pig = self.get_by_id(pig_id, user_id)
        if not pig or pig.user_id != user_id:
            return None
        return self.store.delete(pig)