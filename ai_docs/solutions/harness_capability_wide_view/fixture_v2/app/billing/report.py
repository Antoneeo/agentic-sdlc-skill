"""Billing report summary per month."""


def monthly_summary(invoices):
    return {"total": sum(i.amount for i in invoices), "count": len(invoices)}
