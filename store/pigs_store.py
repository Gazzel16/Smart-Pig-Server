from sqlalchemy.orm import Session
from schema.pigs_schema import Pig, PigRequest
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
    
    def get_by_id(self, pig_id: str) -> Optional[Pig]:
        return self.db.query(Pig).filter(Pig.id == pig_id).first()
    
    def get_all(self, skip: int = 0, limit: int = 100) -> List[Pig]:
        return self.db.query(Pig).offset(skip).limit(limit).all()
    
    def get_pigs_by_cage_id(self, cage_id: str, skip: int = 0, limit: int = 100) -> List[Pig]:
     return (
        self.db.query(Pig)
        .filter(Pig.cageId == cage_id)
        .offset(skip)
        .limit(limit)
        .all()
    )
     
    def get_sold_pigs_count(self):
        return(
            self.db.query(func.count(Pig.id))
            .filter(Pig.isSold == True)
            .scalar()
        )
        
    def get_unsold_pigs_count(self):
        return(
            self.db.query(func.count(Pig.id))
            .filter(Pig.isSold == False)
            .scalar()
        )
    
    def get_total_earnings(self):
        return(
            self.db.query(func.coalesce(func.sum(Pig.price), 0))
            .filter(Pig.isSold == True)
            .scalar()
        )
    

    def update(self, pig: Pig) -> Pig:
        self.db.commit()
        self.db.refresh(pig)
        return pig
    
    def delete(self, pig: Pig) -> Pig:
        self.db.delete(pig)
        self.db.commit()
        return pig
