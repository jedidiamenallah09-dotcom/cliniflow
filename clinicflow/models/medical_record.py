from dataclasses import dataclass
from datetime import datetime

@dataclass
class MedicalRecord:
    appointment_id : int
    patient_id: int
    doctor_id : int
    diagnosis : str
    notes : str 
    created_at : datetime | None = None
    id: int | None = None
    