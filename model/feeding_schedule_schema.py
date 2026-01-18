from pydantic import BaseModel

class FeedingScheduleReference(BaseModel):
    pig: str
    currentTime: str
    nextSchedule: str
    betweenHours: str
    advice: str
