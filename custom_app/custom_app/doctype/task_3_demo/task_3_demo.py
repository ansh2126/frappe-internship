import frappe
from frappe.model.document import Document
from frappe.utils import flt


class Task3Demo(Document):
    def validate(self):
        grand_total = 0.0

        for row in self.get("items") or []:
            qty = flt(row.get("qty"))
            rate = flt(row.get("rate"))

            if qty <= 0 or rate < 0:
                frappe.throw(
                    f"Row {row.idx}: Invalid quantity or rate."
                )

            row.amount = qty * rate
            grand_total += row.amount

        self.grand_total = grand_total
