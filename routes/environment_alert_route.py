from fastapi import APIRouter
from controller.environment_alert_controller import controller_temp_humid

router = APIRouter()

@router.get(
    "/trigger",
    summary="Manually trigger temperature/humidity check",
    description="Manually fetch sensor readings and generate the message."
)
def trigger_scheduler_route():
    final_msg = controller_temp_humid()
    return {"message": final_msg}
