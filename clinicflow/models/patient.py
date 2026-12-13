from dataclasses import dataclass
from datetime import date


@dataclass
class Patient:
    first_name: str
    last_name: str
    email: str
    phone: str
    date_of_birth: date
    adress : str
    id: int | None = None