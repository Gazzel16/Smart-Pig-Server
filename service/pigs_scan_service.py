from sqlalchemy.orm import Session
from schema.pigs_schema import Pig
from store.pigs_store import PigStore
from typing import Optional

class QRService:
    def __init__(self, db: Session):
        self.store = PigStore(db)

    def scan_pig_by_id(self, pig_id: str) -> Optional[Pig]:
        """
        Triggered when a QR code is scanned.
        Returns the Pig object if found, otherwise None.
        """
        pig = self.store.get_by_id(pig_id)
        return pig
