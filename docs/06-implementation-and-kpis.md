# 6. Implementation and KPIs

[← Back to overview](../README.md)

## Roadmap

Quick wins first, so the team sees results before the larger changes.

| Phase | Weeks | Changes | Cost |
|---|---|---|---|
| **1. Quick wins** | 1–3 | Shared AP inbox; letter asking suppliers to send PDFs with the PO number; twice-weekly payment runs; approval thresholds agreed and signed off | Near zero |
| **2. Workflow** | 4–8 | E-mail approval workflow with 24-hour deadline and reminders; digital archive; finance approval only over $20,000 | Most of the set-up cost |
| **3. Automation** | 9–14 | Invoice capture (templates or OCR); automatic 3-way match; automatic approval of matched invoices under $5,000 | Subscriptions start |
| **4. Fix at source** | 12 onward | Monthly mismatch report to purchasing and warehouse; "partial delivery" option on goods receipts; quarterly price-list updates | Near zero |

```mermaid
gantt
    title Implementation roadmap
    dateFormat YYYY-MM-DD
    axisFormat Wk %W
    section Quick wins
    Shared inbox and supplier letter   :a1, 2027-01-04, 2w
    Twice-weekly payments, thresholds  :a2, 2027-01-11, 2w
    section Workflow
    E-mail approval and reminders      :b1, after a2, 4w
    Digital archive                    :b2, after a2, 3w
    section Automation
    Invoice capture                    :c1, after b1, 4w
    Automatic 3-way match              :c2, after b1, 6w
    section Fix at source
    Monthly mismatch reports           :d1, after c1, 8w
```

## RACI

**R** = responsible (does the work), **A** = accountable (signs off), **C** = consulted, **I** = informed.

| Activity | Finance manager | AP clerks | Dept managers | Purchasing | Warehouse | IT / vendor |
|---|---|---|---|---|---|---|
| Approve thresholds and new policy | A | C | C | I | I | I |
| Set up AP inbox and supplier letter | A | R | I | C | I | C |
| Configure approval workflow | A | C | C | I | I | R |
| Set up invoice capture and matching | A | C | I | C | C | R |
| Train users | A | R | I | I | I | C |
| Monthly mismatch report | A | R | I | C | C | I |
| Fix PO prices and goods receipts | I | C | I | R/A | R | I |

## KPIs

| KPI | How it's measured | Baseline | Target | Review |
|---|---|---|---|---|
| Staff time per invoice | Time sample of 30 invoices | 41 min | ≤ 10 min | Quarterly |
| Receipt to approval | Workflow timestamps | 5.1 days | ≤ 1 day | Monthly |
| Invoices paid on time | Payment date vs due date | 82% | ≥ 97% | Monthly |
| Mismatch rate | Matching exceptions ÷ invoices | 20% | ≤ 10% | Monthly |
| Automatic approval rate | Auto-approved ÷ invoices | 0% | ≥ 65% | Monthly |
| Approvals within 24 h | Workflow timestamps | n/a | ≥ 90% | Monthly |
| Overtime hours in AP | Payroll | Baseline in month 1 | −80% | Quarterly |

## Risks

| Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|
| Suppliers keep sending paper | High | Medium | Supplier letter; AP scans paper on arrival; follow up with the top 20 suppliers by volume |
| Managers ignore e-mail approvals | Medium | High | 24-hour rule with reminder and escalation (R3); weekly report of overdue approvals |
| OCR misreads invoices | Medium | Medium | Clerk checks captured data (T2); templates for the top suppliers |
| Auto-approval lets a wrong invoice through | Low | High | Only matched invoices under $5,000; 2% tolerance; monthly 5% sample audit |
| Staff fear the change means job cuts | Medium | Medium | State clearly that saved time goes to overtime and growth; involve clerks in design |

## Change management

- **Involve the AP clerks early.** They know the process best and are most affected; they help design the rules and test the workflow.
- **Show the numbers.** Share the before/after figures and the monthly KPI dashboard with all teams.
- **Train by role.** 30 minutes for managers (approving by link), half a day for AP clerks (capture, exceptions, reports).
- **Review after 90 days.** Compare the KPIs with the targets and adjust the thresholds if needed.
