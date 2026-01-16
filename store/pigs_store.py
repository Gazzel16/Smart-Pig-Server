from sqlalchemy.orm import Session
from schema.pigs_schema import Pig
from schema.pig_history_schema import PigHealthHistory
from datetime import datetime
from typing import Optional, List
from sqlalchemy import func

class PigStore:
    def __init__(self, db: Session):
        self.db = db

    def create(self, pig: Pig) -> Pig:
        self.db.add(pig)
        self.db.commit()
        self.db.refresh(pig)
        return pig
    
    def get_by_id(self, pig_id: str, user_id: Optional[str] = None) -> Optional[Pig]:
        query = self.db.query(Pig).filter(Pig.id == pig_id)
        if user_id:
            query = query.filter(Pig.user_id == user_id)
        return query.first()
    
    def get_all(self, user_id: str, skip: int = 0, limit: int = 100) -> List[Pig]:
        return (
            self.db.query(Pig)
            .filter(Pig.user_id == user_id)
            .offset(skip)
            .limit(limit)
            .all()
        )
    
    def get_pigs_by_cage_id(self, user_id: str, cage_id: str, skip: int = 0, limit: int = 100) -> List[Pig]:
        return (
            self.db.query(Pig)
            .filter(Pig.user_id == user_id, Pig.cageId == cage_id)
            .offset(skip)
            .limit(limit)
            .all()
        )
     
    def get_sold_pigs_count(self, user_id: str):
        return(
            self.db.query(func.count(Pig.id))
            .filter(Pig.user_id == user_id, Pig.isSold == True)
            .scalar()
        )
        
    def get_unsold_pigs_count(self, user_id: str):
        return(
            self.db.query(func.count(Pig.id))
            .filter(Pig.user_id == user_id, Pig.isSold == False)
            .scalar()
        )
    
    def get_total_earnings(self, user_id: str):
        return(
            self.db.query(func.coalesce(func.sum(Pig.price), 0))
            .filter(Pig.user_id == user_id, Pig.isSold == True)
            .scalar()
        )
        
    def create_history(self, history: PigHealthHistory):
        self.db.add(history)
        self.db.commit()
        self.db.refresh(history)
        return history
    
    def update(self, pig: Pig) -> Pig:
        self.db.commit()
        self.db.refresh(pig)
        return pig
    
    def delete(self, pig: Pig) -> Pig:
        self.db.delete(pig)
        self.db.commit()
        return pig
