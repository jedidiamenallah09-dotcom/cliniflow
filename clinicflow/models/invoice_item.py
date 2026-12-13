from dataclasses import dataclass
from decimal import Decimal

@dataclass
class InvoiceItem:
    invoice_id: int
    service_id : int
    quantity : int
    unit_price : Decimal
    id: int | None = None