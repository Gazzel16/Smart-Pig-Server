from fastapi import APIRouter, status, Depends
from controller.relay_controller import get_relay, post_relay
from model.relay_model import RelayUpdate
from sqlalchemy.orm import Session
from database import get_db

router = APIRouter()

# GET relay state
@router.get("/relay", summary="Get current relay state", response_description="Relay state")
async def read_relay(db: Session = Depends(get_db)):
    """
    Returns the current state of the relay (ON/OFF).
    """
    return get_relay(db)

# POST to update relay state
@router.put(
    "/relay",
    summary="Update relay state",
    response_description="Updated relay state",
    status_code=status.HTTP_200_OK
)
async def update_relay(relay: RelayUpdate, db: Session = Depends(get_db)):
    """
    Update the relay state.
    - `is_on`: Boolean, true for ON, false for OFF
    """
    return post_relay(relay, db)
