from clinicflow.repositories.base_repository import BaseRepository
from clinicflow.models.medical_record import MedicalRecord


class MedicalRecordRepository(BaseRepository):
    table = "medical_records"

    columns = [
        "diagnosis",
        "notes",
        "patient_id",
        "doctor_id",
        "appointment_id",
        "created_at"
    ]

    model = MedicalRecord
    