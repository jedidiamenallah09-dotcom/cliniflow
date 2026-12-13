from clinicflow.repositories.base_repository import BaseRepository
from clinicflow.models.doctor import Doctor


class DoctorRepository(BaseRepository):
    table = "doctors"

    columns = [
        "first_name",
        "last_name",
        "email",
        "phone",
        "specialty_id"
    ]

    model = Doctor
