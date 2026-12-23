"""Summarize synthetic sales CSV by currency without mixing currencies."""
import csv
from decimal import Decimal, InvalidOperation

def summarize(stream):
    totals = {}
    seen = set()
    for row in csv.DictReader(stream):
        key = row["transaction_id"].strip()
        currency = row["currency"].strip().upper()
        if not key or not currency:
            raise ValueError("Missing transaction ID or currency")
        try:
            amount = Decimal(row["amount"])
        except InvalidOperation as exc:
            raise ValueError("Invalid amount") from exc
        if not amount.is_finite() or amount < 0:
            raise ValueError("Invalid amount")
        value = (currency, amount)
        if key in seen:
            raise ValueError("Duplicate transaction ID")
        seen.add(key)
        totals[currency] = totals.get(currency, Decimal(0)) + amount
    return totals
