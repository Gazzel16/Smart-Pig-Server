# service/relay_service.py
from store.relay_store import get_relay_state, set_relay_state
from sqlalchemy.orm import Session

def fetch_relay_state(db: Session) -> bool:
    """
    Fetch relay state from the database.
    Returns True if ON, False if OFF, defaults to False if not found.
    """
    relay = get_relay_state(db)
    return relay.is_on if relay else False

def update_relay_state(new_state: bool, db: Session) -> bool:
    """
    Update the relay state in the database.
    Returns the updated state (True/False)
    """
    relay = set_relay_state(new_state, db)
    return relay.is_on
