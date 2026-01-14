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

    # Get cage by ID (optionally per user)
    def get_by_id(self, cage_id: str, user_id: Optional[str] = None) -> Optional[Cage]:
        query = self.db.query(Cage).filter(Cage.id == cage_id)
        if user_id:
            query = query.filter(Cage.user_id == user_id)
        return query.first()

    # Get all cages for a user
    def get_all(self, user_id: str, skip: int = 0, limit: int = 100) -> List[Cage]:
        return (
            self.db.query(Cage)
            .filter(Cage.user_id == user_id)
            .offset(skip)
            .limit(limit)
            .all()
        )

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

    # Get cage with pigs (optionally per user)
    def get_with_pigs(self, cage_id: str, user_id: Optional[str] = None) -> Optional[Cage]:
        query = self.db.query(Cage).filter(Cage.id == cage_id)
        if user_id:
            query = query.filter(Cage.user_id == user_id)
        return query.first()


def cages_db():
    db = next(get_db())
    try:
        yield db
    finally:
        db.close()
