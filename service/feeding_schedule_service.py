from datetime import datetime, timedelta
from zoneinfo import ZoneInfo  # Python 3.9+
from model.feeding_schedule_schema import FeedingScheduleReference

# Philippine timezone
PH_TZ = ZoneInfo("Asia/Manila")

FEEDING_RULES = {
    "Grower / Finisher": {
        "times_per_day": ["06:00", "15:00"],
        "between_hours": 9,
        "advice": "Feed twice a day: morning and afternoon. Ensure clean water is available and monitor growths."
    },
    "Piglets": {
        "times_per_day": ["06:00", "12:00", "18:00"],
        "between_hours": 6,
        "advice": "Feed 3–4 times a day in small portions. Keep warm and clean, and watch for signs of illness."
    },
    "Sows (adult breeding pigs)": {
        "times_per_day": ["06:00", "16:00"],
        "between_hours": 10,
        "advice": "Feed twice a day, adjust for pregnancy or lactation. Provide water and monitor body condition."
    }
}

def generate_feeding_reference():
    results = []
    now = datetime.now(PH_TZ)  # Use Philippine timezone

    for pig_category, rule in FEEDING_RULES.items():
        # Convert feeding times to datetime objects today in PH timezone
        feeding_times_today = []
        for t in rule["times_per_day"]:
            hour, minute = map(int, t.split(":"))
            feeding_times_today.append(now.replace(hour=hour, minute=minute, second=0, microsecond=0))

        # Determine currentTime (most recent feeding time <= now)
        past_feedings = [t for t in feeding_times_today if t <= now]
        current_feed = past_feedings[-1] if past_feedings else feeding_times_today[0]

        # Determine nextSchedule (first feeding > now)
        future_feedings = [t for t in feeding_times_today if t > now]
        next_feed = future_feedings[0] if future_feedings else feeding_times_today[0] + timedelta(days=1)

        results.append(FeedingScheduleReference(
            pig=pig_category,
            currentTime=current_feed.strftime("%d-%m-%Y %I:%M%p"),
            nextSchedule=next_feed.strftime("%d-%m-%Y %I:%M%p"),
            betweenHours=f"{rule['between_hours']}hrs",
            advice=rule["advice"]
        ))

    return results
