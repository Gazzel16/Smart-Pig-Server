from database import get_db

from sqlalchemy.orm import Session
from schema.cages_schema import Cage, CageRequest
from typing import List, Optional
from datetime import datetime

class CageStore:
    def __init__(self, db: Session):
        self.db = db

    # Create a new cage
    def create(self, cage: Cage) -> Cage:
        self.db.add(cage)
        self.db.commit()
        self.db.refresh(cage)
        return cage

    # Get cage by ID
    def get_by_id(self, cage_id: str) -> Optional[Cage]:
        return self.db.query(Cage).filter(Cage.id == cage_id).first()

    # Get all cages with optional pagination
    def get_all(self, skip: int = 0, limit: int = 100) -> List[Cage]:
        return self.db.query(Cage).offset(skip).limit(limit).all()

    # Update a cage
    def update(self, cage: Cage) -> Cage:
        cage.updatedAt = datetime.utcnow()
        self.db.commit()
        self.db.refresh(cage)
        return cage

    # Delete a cage
    def delete(self, cage: Cage) -> Cage:
        self.db.delete(cage)
        self.db.commit()
        return cage

    # Optionally, get cage with its pigs
    def get_with_pigs(self, cage_id: str) -> Optional[Cage]:
        return self.db.query(Cage).filter(Cage.id == cage_id).first()

def cages_db():
    db = next(get_db())
    try:
      yield db
    finally:
       db.close()