# routes/pig_routes.py
from fastapi import APIRouter, Depends, Path
from sqlalchemy.orm import Session
from controller.pig_history_controller import fetch_pig_history
from database import get_db
from model.pig_history_model import PigHistoryResponse

router = APIRouter()

@router.get(
    "/{pig_id}",
    response_model=PigHistoryResponse,
    summary="Get a pig's health history",
    description=(
        "Retrieve the current state of a single pig along with its full health history. "
        "Each event contains illness, vaccine, healthStatus, checkupDate, and optional notes."
    ),
    tags=["Pigs Health History"]
)
def get_health_history(
    pig_id: str = Path(..., description="The UUID of the pig to fetch history for"),
    db: Session = Depends(get_db)
):
    """
    Fetch the current pig information and all historical health events.

    - **pig_id**: The unique identifier of the pig.
    - Returns `PigHistoryResponse` containing current pig info and a list of `PigHealthEvent`.
    """
    return fetch_pig_history(pig_id, db)
