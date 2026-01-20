# store/relay_store.py
from schema.relay_schema import Relay
from sqlalchemy.orm import Session

def get_relay_state(db: Session):
    return db.query(Relay).first()

def set_relay_state(state: bool, db: Session):
    relay = db.query(Relay).first()
    if relay:
        relay.is_on = state
    else:
        relay = Relay(is_on=state)
        db.add(relay)
    db.commit()
    db.refresh(relay)
    return relay
