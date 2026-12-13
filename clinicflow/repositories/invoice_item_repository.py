from clinicflow.repositories.base_repository import BaseRepository
from clinicflow.models.invoice_item import InvoiceItem


class InvoiceItemRepository(BaseRepository):
    table = "invoices_items"

    columns = [
        "quantity",
        "unit_price",
        "service_id",
        "invoice_id"
    ]

    model = InvoiceItem