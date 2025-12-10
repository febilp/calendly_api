from datetime import datetime, date
from typing import List
from pydantic import BaseModel, Field


class Slot(BaseModel):
    start: datetime
    end: datetime


class AvailabilityResponse(BaseModel):
    date: date
    appointment_type: str
    slots: List[Slot]
    message: str | None = None


class Patient(BaseModel):
    name: str
    email: str
    phone: str


class BookingRequest(BaseModel):
    date: date
    appointment_type: str = Field(..., pattern="^(consultation|follow_up)$")
    start: datetime
    patient: Patient


class BookingResponse(BaseModel):
    booking_id: str
    status: str
    message: str
    appointment_type: str
    start: datetime
    end: datetime
    patient: Patient
