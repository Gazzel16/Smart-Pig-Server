from fastapi import HTTPException
from service.pigs_scan_service import QRService
from schema.pigs_schema import PigResponse

class QRController:
    def __init__(self, qr_service: QRService):
        self.qr_service = qr_service

    def scan_pig(self, pig_id: str) -> PigResponse:
        pig = self.qr_service.scan_pig_by_id(pig_id)

        if not pig:
            raise HTTPException(status_code=404, detail="Pig not found")

        # Convert to response model if needed
        return PigResponse.from_orm(pig)
