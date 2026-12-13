from dataclasses import dataclass
from datetime import date, time

@dataclass
class Appointment:
    appointment_date: date
    appointment_time: time
    reason: str
    status: str
    patient_id: int
    doctor_id : int
    id: int | None = None