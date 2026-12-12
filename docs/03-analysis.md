# 3. Analysis

[← Back to overview](../README.md)

All figures come from [`analysis.py`](../analysis.py). Each step is weighted by how many invoices go through it: the mismatch step (30 min, 20% of invoices) adds 6 minutes to the average invoice.

## Where the time goes

| Measure | As-is |
|---|---|
| Staff time per invoice | **41.0 min** |
| Receipt to approval | **5.1 days** |
| Receipt to payment | **7.6 days** |
| Staff hours per month (400 invoices) | **273 h**, more than 1.5 full-time staff |
| Approval cycle efficiency | **0.45%** |

**Process cycle efficiency** is hands-on time divided by elapsed time. During approval, someone is actually working on an invoice for less than half of 1% of the time; the rest is waiting in trays and inboxes. Improving it is mostly about removing queues, not about working faster.

## Value-added analysis

Every step is classed as:
- **VA**, value-added: work the business needs and would pay for;
- **BVA**, business value-added: needed for control or compliance, but adds no value in itself;
- **NVA**, non-value-added: waste to remove.

| Type | Steps | Staff time per invoice | Share |
|---|---|---|---|
| VA | A3 match, A5 manager approval, A8 payment | 17.0 min | 41% |
| BVA | A1 receive, A2 record | 10.0 min | 24% |
| NVA | A4 print and route, A6 mismatch rework, A7 second approval, A9 filing | 14.0 min | **34%** |

A third of all staff time adds no value. The biggest wastes are rework on mismatches (6 min per average invoice) and moving paper (A4 and A9, 6 min).

## Pain points

| # | Pain point | Evidence | Effect |
|---|---|---|---|
| P1 | Long waits for signatures | A4 + A5 + A7 = 96 h of waiting | 18% of invoices paid late; suppliers chase |
| P2 | Manual data entry | 8 min per invoice, 53 h a month | Typing errors, overtime at month-end |
| P3 | Manual 3-way matching | 10 min per invoice | Slow, and mistakes found only later |
| P4 | Many mismatches | 20% of invoices, 72 h each to resolve | Rework; managers sign twice |
| P5 | Every invoice approved twice | Finance manager signs even $50 invoices | Bottleneck on one person |
| P6 | No visibility | Paper in trays | Nobody can answer "where is my invoice?" |
| P7 | Weekly payment run | Average 60 h wait | Misses due dates and early-payment discounts |

## Root-cause analysis

### Fishbone (cause and effect)

Effect: **invoices take 7.6 days and 18% are paid late.**

| Category | Causes |
|---|---|
| **People** | Managers away from their desks; one finance manager approves everything |
| **Process** | Same approval path for $50 and $50,000; weekly payment run; no deadline for approvals |
| **Technology** | No invoice capture; no matching in the system; no workflow or reminders |
| **Information** | POs and goods receipts kept in different places; prices on POs out of date |
| **Inputs** | Invoices arrive through four channels; suppliers don't quote the PO number |
| **Policy** | Approval policy written for paper; no threshold for automatic approval |

### 5 Whys: why are 20% of invoices mismatched?

1. **Why** do invoices fail the match? → The price or quantity on the invoice differs from the PO or the goods receipt.
2. **Why** do they differ? → POs are raised with old prices, and partial deliveries aren't recorded as partial.
3. **Why** are POs out of date? → Purchasing updates supplier price lists only twice a year.
4. **Why** aren't partial deliveries recorded? → The warehouse goods receipt form has no "partial" option.
5. **Why** has nobody fixed this? → Mismatches are handled quietly by AP, so purchasing and the warehouse never see the cost.

**Root cause:** the teams who create mismatches (purchasing and the warehouse) don't see them. The fix is to report mismatches back to them every month, as well as to automate the matching.
