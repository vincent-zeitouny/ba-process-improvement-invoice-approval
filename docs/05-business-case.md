# 5. Business Case

[← Back to overview](../README.md)

## Assumptions

From [`data/assumptions.csv`](../data/assumptions.csv). All are estimates for a company of this size.

| Assumption | Value |
|---|---|
| Supplier invoices per month | 400 |
| Blended staff cost (AP clerks and managers) | $10 per hour |
| One-off set-up cost (workflow set-up, invoice templates, training) | $6,000 |
| Tool subscriptions (workflow and OCR) | $150 per month |
| Invoices paid late today | 18% |
| Invoices paid late after the change | 3% |

## Before and after

| Measure | As-is | To-be | Change |
|---|---|---|---|
| Staff time per invoice | 41.0 min | 9.4 min | −77% |
| Staff hours per month | 273.3 h | 62.7 h | −210.7 h |
| Receipt to approval | 5.1 days | 0.3 days | −94% |
| Receipt to payment | 7.6 days | 2.1 days | −73% |
| Approval cycle efficiency | 0.45% | 1.68% | ×3.7 |
| Invoices paid late per month | 72 | 12 | −60 |

## Financials

| Item | Amount |
|---|---|
| Staff time saved per month | 210.7 h × $10 = **$2,107** |
| Less tool subscriptions | −$150 |
| **Net saving per month** | **$1,957** |
| **Net saving per year** | **$23,480** |
| One-off cost | $6,000 |
| **Payback period** | $6,000 ÷ $1,957 = **3.1 months** |
| **Year-1 ROI** | ($25,280 savings − $7,800 year-1 costs) ÷ $7,800 = **224%** |

The saved hours are mostly AP clerk time. The realistic benefit is **ending month-end overtime and absorbing growth without hiring**, rather than cutting staff.

## Benefits not counted in the figures

- **Supplier relationships:** 60 fewer late payments a month, fewer chasing calls.
- **Early-payment discounts:** with approval in under a day, the company can take discounts that some suppliers offer for paying early.
- **Control:** a full digital audit trail and separation of duties (R5).
- **Cash planning:** the finance manager sees every approved invoice and its due date.
- **Root cause fixed:** mismatch reports cut errors at source.

## Sensitivity analysis

How quickly does it pay back if the assumptions are wrong? Payback in months:

| Invoices per month | $6 / hour | $10 / hour | $14 / hour |
|---|---|---|---|
| 250 | 9.4 | 5.1 | 3.5 |
| **400** | 5.4 | **3.1** | 2.1 |
| 600 | 3.4 | 2.0 | 1.4 |

Even with lower volume and cheaper staff (250 invoices at $6 an hour), the change pays back in under a year. **Recommendation: proceed.**
