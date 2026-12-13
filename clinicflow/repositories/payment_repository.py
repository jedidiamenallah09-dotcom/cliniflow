from clinicflow.repositories.base_repository import BaseRepository
from clinicflow.models.payment import Payment


class PaymentRepository(BaseRepository):
    table = "payments"

    columns = [
        "amount",
        "payment_method",
        "payment_date",
        "invoice_id"
    ]

    model = Payment