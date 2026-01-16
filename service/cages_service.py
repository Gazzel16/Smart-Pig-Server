import qrcode
import os
from sqlalchemy.orm import Session
from schema.cages_schema import Cage
from model.cage_model import CageRequest
from datetime import datetime
from typing import Any, Optional, List

class CageService:
    def __init__(self, db: Session):
        self.db = db

    def create(self, data: Any, user_id: str):
        if hasattr(data, "dict"):
            data = data.dict()
        data["user_id"] = user_id
        cage = Cage(**data)
        self.db.add(cage)
        self.db.commit()
        self.db.refresh(cage)

        # --- Generate QR code ---
        qr_data = cage.id
        print("QR CONTAINS:", qr_data)
        img = qrcode.make(qr_data)
        folder = "static/qrcodes"
        os.makedirs(folder, exist_ok=True)
        file_path = f"{folder}/{cage.id}.png"
        img.save(file_path)

        cage.qr_url = f"/{file_path}"
        self.db.commit()
        self.db.refresh(cage)

        return cage

    def get_by_id(self, cage_id: str, user_id: str) -> Optional[Cage]:
        return self.db.query(Cage).filter(Cage.id == cage_id, Cage.user_id == user_id).first()

    def get_all(self, user_id: str, skip: int = 0, limit: int = 100) -> List[Cage]:
        return self.db.query(Cage).filter(Cage.user_id == user_id).offset(skip).limit(limit).all()

    def update(self, cage_id: str, data: Any, user_id: str):
        cage = self.get_by_id(cage_id, user_id)
        if not cage: 
            return None
        if hasattr(data, "dict"):
            data = data.dict()
        for key, value in data.items():
            setattr(cage, key, value)

        cage.updatedAt = datetime.utcnow()

        # --- Regenerate QR code ---
        qr_data = cage.id
        img = qrcode.make(qr_data)
        folder = "static/qrcodes"
        os.makedirs(folder, exist_ok=True)
        file_path = f"{folder}/{cage.id}.png"
        img.save(file_path)
        cage.qr_url = f"/{file_path}"

        self.db.commit()
        self.db.refresh(cage)
        return cage

    def delete(self, cage_id: str, user_id: str) -> Optional[Cage]:
        cage = self.get_by_id(cage_id, user_id)
        if not cage:
            return None
        self.db.delete(cage)
        self.db.commit()
        return cage
