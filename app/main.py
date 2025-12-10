from fastapi import FastAPI, HTTPException
from datetime import date
import uuid

from .models import AvailabilityResponse, BookingRequest, BookingResponse, Slot
from .scheduler import filter_available, APPOINTMENT_TYPES
from .storage import BOOKED_SLOTS

app = FastAPI(title="Mock Calendly API for Clinic Scheduling")


# -----------------------------
# GET /api/calendly/availability
# -----------------------------
@app.get("/api/calendly/availability", response_model=AvailabilityResponse)
def availability(date: date, appointment_type: str):
    if appointment_type not in APPOINTMENT_TYPES:
        raise HTTPException(400, "Invalid appointment type")

    available_slots = filter_available(date, appointment_type)

    if not available_slots:
        return AvailabilityResponse(
            date=date,
            appointment_type=appointment_type,
            slots=[],
            message="No availability for selected date"
        )

    return AvailabilityResponse(
        date=date,
        appointment_type=appointment_type,
        slots=available_slots
    )


# -----------------------------
# POST /api/calendly/book
# -----------------------------
@app.post("/api/calendly/book", response_model=BookingResponse)
def book(payload: BookingRequest):
    duration = APPOINTMENT_TYPES[payload.appointment_type]
    end_time = payload.start + duration

    # Validate slot availability
    available = filter_available(payload.date, payload.appointment_type)
    wanted = Slot(start=payload.start, end=end_time)

    match = any(s.start == wanted.start and s.end == wanted.end for s in available)
    if not match:
        raise HTTPException(409, "Requested slot is not available")

    # Save booking
    key = payload.date.isoformat()
    BOOKED_SLOTS.setdefault(key, []).append(
        (wanted.start, wanted.end, payload.appointment_type)
    )

    booking_id = str(uuid.uuid4())

    return BookingResponse(
        booking_id=booking_id,
        status="confirmed",
        message="Appointment booked successfully",
        appointment_type=payload.appointment_type,
        start=wanted.start,
        end=wanted.end,
        patient=payload.patient,
    )
