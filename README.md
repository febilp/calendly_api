# 🏥 Calendly Integration – Scheduling API (FastAPI)

This project implements the **Core Feature 1 — Calendly Integration** from the assessment brief.  
A lightweight backend simulating Calendly-style appointment scheduling for a medical clinic.

---

## 🚀 Features

### ✔ Endpoints

#### 1️⃣ Check Availability  
`GET /api/calendly/availability`

Returns available slots for a selected date + appointment type.

#### 2️⃣ Book Appointment  
`POST /api/calendly/book`

Confirms a booking and returns a booking ID.

---

## ⚙ Appointment Types

| Type           | Duration |
|----------------|----------|
| consultation   | 30 mins  |
| follow_up      | 15 mins  |

Clinic hours: **09:00 – 17:00**  
Sunday: **Closed**

---

## 📦 Tech Stack

- FastAPI
- Pydantic v2
- Uvicorn

---

## ▶️ Run the Project

```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
```

open docs
```bash
http://127.0.0.1:8000/docs
```

 API Examples
GET Availability
```bash
/api/calendly/availability?date=2025-01-20&appointment_type=consultation

```

POST Booking
```bash
{
  "date": "2025-01-20",
  "appointment_type": "consultation",
  "start": "2025-01-20T10:00:00",
  "patient": {
    "name": "John Doe",
    "email": "john@example.com",
    "phone": "9999999999"
  }
}

```


Notes

--This uses in-memory storage for simplicity (no DB required).

--Clean JSON responses match the assessment requirements.