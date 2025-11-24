from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from service.pigs_service import PigService
from schema.pigs_schema import PigResponse

router = APIRouter()

@router.get("/{pig_id}", response_model=PigResponse)
def scan_pig_qr(pig_id: str, db: Session = Depends(get_db)):
    """
    Triggered when a user scans a pig's QR code.
    Returns full pig details.
    """
    service = PigService(db)
    pig = service.get_by_id(pig_id)
    
    if not pig:
        raise HTTPException(status_code=404, detail="Pig not found")
    
    return pig
