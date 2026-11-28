# MSME AI Cash Flow Forecaster

**AI-powered cash flow forecasting and working capital estimator for Indian MSMEs.**

Built to help founders and MSME operators in India get clearer visibility into liquidity, delayed payments, and working capital needs using everyday transaction data (UPI, bank statements, invoices, GST).

## The Problem

Indian MSMEs face a large formal credit gap (estimates around ₹60 lakh crore for smaller firms) and suffer from delayed customer payments. Finance teams spend significant time on reconciliation. Irregular cash flows make it hard to plan inventory, payroll, and growth.

Key pain points:
- Delayed receivables disrupt working capital cycles
- Limited formal documentation for credit access
- Manual matching of UPI payments to invoices/GST
- Difficulty forecasting short-term liquidity

## The Solution

This project provides a practical starting point for an AI-assisted cash-flow system:

1. **Ingest** sample or real UPI/bank transaction data and invoices
2. **Reconcile** payments against invoices (fuzzy matching on amount, date, reference)
3. **Estimate** working capital requirements based on historical patterns and upcoming obligations
4. **Flag** anomalies and delayed payments
5. **Forecast** short-term cash position (simple statistical + rule-based for now; extensible to ML)

Designed as a demo / foundation that can be extended with real Account Aggregator data, GST APIs, or LLM-based invoice parsing.

## Usage

```bash
# Clone and run the starter script
git clone https://github.com/ShihaiSuru/msme-ai-cashflow-forecaster-2026-11-28.git
cd msme-ai-cashflow-forecaster-2026-11-28
python cashflow_estimator.py
```

The script includes sample data representing a typical small Indian MSME (retail/services) and prints:
- Reconciliation summary
- Estimated working capital need
- 30-day cash flow projection
- Alerts for delayed payments

### Extending

- Replace sample data with CSV/Excel exports from bank or UPI statements
- Add OCR/LLM parsing for invoice PDFs
- Integrate GSTN or TReDS data for receivables
- Add simple ML forecasting (Prophet, statsmodels, or lightweight models)
- Build a Streamlit/Gradio UI for MSME users

## Sample Output

```
=== MSME Cash Flow Summary ===
Reconciled: 8/10 transactions
Estimated Working Capital Need (next 30 days): ₹2,45,000
Cash Position Forecast: Positive with 15-day buffer
Alerts: 2 invoices overdue >15 days
```

## Why This Matters

Better cash-flow visibility helps MSMEs:
- Reduce dependence on expensive short-term credit
- Prepare stronger loan applications (cash-flow based lending)
- Free up owner time from manual reconciliation
- Make data-driven decisions on growth and inventory

This repo is a practical, founder-oriented demo focused on real Indian MSME fintech problems.

## License

MIT — feel free to use, extend, and build on this.

---

*Built for Indian MSMEs | AI Cash-Flow Systems*
