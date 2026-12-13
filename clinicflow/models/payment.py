from dataclasses import dataclass
from decimal import Decimal
from datetime import date

@dataclass
class Payment:
    invoice_id: int
    payment_date : date
    payment_method : str
    amount : Decimal
    id: int | None = None