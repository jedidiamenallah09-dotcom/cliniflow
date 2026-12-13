from dataclasses import dataclass
from decimal import Decimal

@dataclass
class Service:
    name : str
    price : Decimal
    duration_minutes : int
    description : str | None = None
    id: int | None = None