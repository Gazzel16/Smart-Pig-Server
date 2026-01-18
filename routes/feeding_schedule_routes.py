from fastapi import APIRouter
from controller.feeding_schedule_controller import get_feeding_reference_controller
from typing import List
from model.feeding_schedule_schema import FeedingScheduleReference

router = APIRouter(tags=["Feeding reference"])

@router.get("/reference", response_model=List[FeedingScheduleReference], summary="Get feeding schedule reference", description="Returns the last and next feeding time, hours between feedings, and advice for all pig types")
def get_feeding_reference():
    """
    This endpoint returns a reference feeding schedule for:
    - Grower / Finisher pigs
    - Piglets
    - Sows (adult breeding pigs)
    
    Includes:
    - currentTime: last feeding
    - nextSchedule: next feeding
    - betweenHours: hours between feedings
    - advice: practical feeding tips
    """
    return get_feeding_reference_controller()
    