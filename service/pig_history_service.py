
from sqlalchemy.orm import Session
from schema.pigs_schema import Pig
from schema.pig_history_schema import PigHealthHistory

def get_pig_health_history(db: Session, pig_id: str):
    pig = db.query(Pig).filter(Pig.id == pig_id).first()
    if not pig:
        return None

    history = db.query(PigHealthHistory)\
        .filter(PigHealthHistory.pig_id == pig_id)\
        .order_by(PigHealthHistory.checkupDate.desc())\
        .all()

    return pig, history
