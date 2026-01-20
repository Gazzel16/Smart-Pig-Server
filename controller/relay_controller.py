# controller/relay_controller.py
from fastapi import HTTPException
from model.relay_model import RelayUpdate
from service.relay_service import fetch_relay_state, update_relay_state
from sqlalchemy.orm import Session

def get_relay(db: Session):
    """
    GET /relay
    Returns the current relay state as JSON: {"is_on": true/false}
    """
    try:
        state = fetch_relay_state(db)
        return {"is_on": state}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to fetch relay state: {e}")

def post_relay(relay: RelayUpdate, db: Session):
    """
    PUT /relay
    Updates the relay state in the database.
    Expects JSON: {"is_on": true/false}
    Returns JSON: {"is_on": updated_state}
    """
    try:
        state = update_relay_state(relay.is_on, db)
        return {"is_on": state}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to update relay state: {e}")
