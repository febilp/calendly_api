from datetime import datetime, date, time, timedelta
from typing import List
from .models import Slot
from .storage import BOOKED_SLOTS

# Appointment types with durations
APPOINTMENT_TYPES = {
    "consultation": timedelta(minutes=30),
    "follow_up": timedelta(minutes=15),
}

# Clinic hours
WORKING_HOURS = {
    "start": time(9, 0),
    "end": time(17, 0),
}

def clinic_closed(day: date) -> bool:
    return day.weekday() == 6  # Sunday


def generate_day_slots(day: date, appointment_type: str) -> List[Slot]:
    if clinic_closed(day):
        return []

    duration = APPOINTMENT_TYPES[appointment_type]
    start = datetime.combine(day, WORKING_HOURS["start"])
    end = datetime.combine(day, WORKING_HOURS["end"])

    slots = []
    current = start

    while current + duration <= end:
        slots.append(Slot(start=current, end=current + duration))
        current += duration

    return slots


def get_booked(day: date):
    key = day.isoformat()
    return [
        Slot(start=s, end=e)
        for s, e, _type in BOOKED_SLOTS.get(key, [])
    ]


def filter_available(day: date, appointment_type: str):
    all_slots = generate_day_slots(day, appointment_type)
    booked = get_booked(day)

    def overlap(a: Slot, b: Slot):
        return not (a.end <= b.start or a.start >= b.end)

    free = []
    for s in all_slots:
        if any(overlap(s, b) for b in booked):
            continue
        free.append(s)

    return free
