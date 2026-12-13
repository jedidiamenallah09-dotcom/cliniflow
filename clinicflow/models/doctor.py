from dataclasses import dataclass


@dataclass
class Doctor:
    first_name: str
    last_name: str
    email: str
    phone: str
    specialty_id: int
    id: int | None = None
