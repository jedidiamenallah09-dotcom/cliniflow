from clinicflow.repositories.base_repository import BaseRepository
from clinicflow.models.patient import Patient


class PatientRepository(BaseRepository):
    table = "patients"

    columns = [
        "first_name",
        "last_name",
        "email",
        "phone",
        "date_of_birth",
        "adress"
    ]

    model = Patient
