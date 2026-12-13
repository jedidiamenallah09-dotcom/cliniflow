from clinicflow.repositories.base_repository import BaseRepository
from clinicflow.models.appointment import Appointment


class AppointmentRepository(BaseRepository):
    table = "appointments"

    columns = [
        "appointment_date",
        "appointment_time",
        "status",
        "reason",
        "patient_id",
        "doctor_id"
    ]

    model = Appointment
