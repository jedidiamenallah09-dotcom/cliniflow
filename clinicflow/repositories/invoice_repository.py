from clinicflow.repositories.base_repository import BaseRepository
from clinicflow.models.invoice import Invoice


class InvoiceRepository(BaseRepository):
    table = "invoices"

    columns = [
        "patient_id",
        "invoice_date",
        "status"
    ]

    model = Invoice