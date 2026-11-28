#!/usr/bin/env python3
"""
MSME AI Cash Flow Forecaster - Starter Script
Analyzes sample UPI/invoice data for Indian MSMEs,
reconciles transactions, estimates working capital,
and provides a simple cash-flow forecast.
"""

from datetime import datetime, timedelta
from collections import defaultdict
import statistics

# Sample data representing a small Indian MSME (e.g., retail or services)
# In production: load from CSV, Account Aggregator, or bank export
SAMPLE_TRANSACTIONS = [
    {"date": "2026-11-01", "type": "inflow", "amount": 45000, "ref": "UPI-INV-1001", "source": "UPI"},
    {"date": "2026-11-03", "type": "inflow", "amount": 28000, "ref": "UPI-INV-1003", "source": "UPI"},
    {"date": "2026-11-05", "type": "outflow", "amount": 15000, "ref": "SUPPLIER-A", "source": "Bank"},
    {"date": "2026-11-08", "type": "inflow", "amount": 62000, "ref": "UPI-INV-1005", "source": "UPI"},
    {"date": "2026-11-10", "type": "outflow", "amount": 22000, "ref": "RENT", "source": "Bank"},
    {"date": "2026-11-12", "type": "inflow", "amount": 18000, "ref": "UPI-INV-1007", "source": "UPI"},
    {"date": "2026-11-15", "type": "outflow", "amount": 35000, "ref": "INVENTORY", "source": "Bank"},
    {"date": "2026-11-18", "type": "inflow", "amount": 51000, "ref": "UPI-INV-1009", "source": "UPI"},
    {"date": "2026-11-20", "type": "outflow", "amount": 12000, "ref": "UTILITIES", "source": "Bank"},
    {"date": "2026-11-22", "type": "inflow", "amount": 33000, "ref": "UPI-INV-1011", "source": "UPI"},
]

SAMPLE_INVOICES = [
    {"invoice_id": "INV-1001", "amount": 45000, "due_date": "2026-11-05", "status": "paid"},
    {"invoice_id": "INV-1003", "amount": 28000, "due_date": "2026-11-08", "status": "paid"},
    {"invoice_id": "INV-1005", "amount": 62000, "due_date": "2026-11-12", "status": "paid"},
    {"invoice_id": "INV-1007", "amount": 18000, "due_date": "2026-11-18", "status": "paid"},
    {"invoice_id": "INV-1009", "amount": 51000, "due_date": "2026-11-22", "status": "paid"},
    {"invoice_id": "INV-1011", "amount": 33000, "due_date": "2026-11-25", "status": "open"},
    {"invoice_id": "INV-1012", "amount": 42000, "due_date": "2026-11-20", "status": "overdue"},
    {"invoice_id": "INV-1013", "amount": 27000, "due_date": "2026-11-15", "status": "overdue"},
]


def parse_date(d):
    return datetime.strptime(d, "%Y-%m-%d")


def reconcile_transactions(transactions, invoices):
    """Simple reconciliation: match by amount and reference keywords."""
    matched = 0
    unmatched = []
    invoice_map = {inv["invoice_id"]: inv for inv in invoices}

    for txn in transactions:
        if txn["type"] != "inflow":
            continue
        # Try to match by amount or ref containing invoice id
        matched_inv = None
        for inv in invoices:
            if abs(txn["amount"] - inv["amount"]) < 1 or inv["invoice_id"] in txn["ref"]:
                matched_inv = inv
                break
        if matched_inv:
            matched += 1
            matched_inv["status"] = "paid"  # update in demo
        else:
            unmatched.append(txn)

    return matched, unmatched


def estimate_working_capital(transactions, invoices, days=30):
    """Estimate working capital need based on average outflows and open receivables."""
    outflows = [t["amount"] for t in transactions if t["type"] == "outflow"]
    avg_daily_outflow = statistics.mean(outflows) / 5 if outflows else 2000  # rough

    open_receivables = sum(inv["amount"] for inv in invoices if inv["status"] in ("open", "overdue"))
    overdue = sum(inv["amount"] for inv in invoices if inv["status"] == "overdue")

    # Simple rule: cover 15-20 days of outflows + buffer for overdue
    estimated_need = (avg_daily_outflow * 18) + (overdue * 0.3)
    return round(estimated_need), open_receivables, overdue


def forecast_cashflow(transactions, days=30):
    """Simple moving-average style forecast."""
    net_by_day = defaultdict(int)
    for t in transactions:
        d = parse_date(t["date"])
        sign = 1 if t["type"] == "inflow" else -1
        net_by_day[d] += sign * t["amount"]

    if not net_by_day:
        return 0

    recent_nets = list(net_by_day.values())[-7:]
    avg_daily_net = statistics.mean(recent_nets) if recent_nets else 0
    projected = avg_daily_net * days
    return round(projected)


def main():
    print("=== MSME AI Cash Flow Forecaster ===")
    print("Sample analysis for Indian MSME (UPI + Invoice data)\n")

    matched, unmatched = reconcile_transactions(SAMPLE_TRANSACTIONS, SAMPLE_INVOICES)
    print(f"Reconciliation: {matched} inflows matched to invoices")
    if unmatched:
        print(f"Unmatched inflows: {len(unmatched)}")

    wc_need, open_rec, overdue = estimate_working_capital(SAMPLE_TRANSACTIONS, SAMPLE_INVOICES)
    print(f"\nEstimated Working Capital Need (next 30 days): ₹{wc_need:,}")
    print(f"Open Receivables: ₹{open_rec:,}")
    print(f"Overdue Amount: ₹{overdue:,}")

    forecast = forecast_cashflow(SAMPLE_TRANSACTIONS)
    status = "Positive buffer" if forecast > 0 else "Potential shortfall"
    print(f"30-day Cash Flow Projection: ₹{forecast:,} ({status})")

    if overdue > 0:
        print(f"\n⚠ Alerts: {overdue:,} in overdue invoices — prioritize collection")
    print("\n---")
    print("Extend this script with real bank/UPI exports, GST data, or ML models.")
    print("Ideal foundation for cash-flow based lending and MSME fintech tools.")


if __name__ == "__main__":
    main()
