# controller/pig_controller.py
from fastapi import HTTPException, Depends
from sqlalchemy.orm import Session
from service.pig_history_service import get_pig_health_history
from model.pig_history_model import PigHistoryResponse, PigHealthEvent, PigResponse
from database import get_db

def fetch_pig_history(pig_id: str, db: Session = Depends(get_db)):
    result = get_pig_health_history(db, pig_id)
    if not result:
        raise HTTPException(status_code=404, detail="Pig not found")

    pig, history = result

    return PigHistoryResponse(
        pig=PigResponse.from_orm(pig),
        healthHistory=[PigHealthEvent.from_orm(h) for h in history]
    )
