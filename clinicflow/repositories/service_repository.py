from clinicflow.repositories.base_repository import BaseRepository
from clinicflow.models.service import Service


class ServiceRepository(BaseRepository):
    table = "services"

    columns = [
        "name",
        "description",
        "price",
        "duration_minutes"
    ]

    model = Service