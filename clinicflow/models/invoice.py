from dataclasses import dataclass
from datetime import date

@dataclass
class Invoice:
    invoice_date: date
    status: str
    patient_id: int
    id: int | None = None
    