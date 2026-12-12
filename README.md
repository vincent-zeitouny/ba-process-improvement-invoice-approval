# Process Improvement Case Study: Supplier Invoice Approval

A business analyst's process improvement project for **accounts payable** (paying supplier invoices). It maps the current process, measures where the time goes, redesigns it, and builds the business case for the change.

**Author:** Vincent Zeitouny · **Date:** December 2026

> **Scenario:** a fictional mid-size distribution company in Lebanon that handles about 400 supplier invoices a month. Process times and costs are realistic **modelled estimates**, not measurements from a real company. Every number is in [`data/`](data) and can be recalculated with [`analysis.py`](analysis.py).

## Summary

| | |
|---|---|
| **Problem** | Invoices are typed in by hand, matched by hand and walked around the office for two paper signatures. Approval takes 5 days, 1 in 5 invoices has a mismatch, and 18% are paid late. |
| **Approach** | SIPOC to set the boundaries → as-is swimlane map → time and value analysis of every step → root-cause analysis → to-be design → business case with sensitivity analysis → implementation plan and KPIs. |
| **Findings** | Each invoice takes **41 minutes** of staff time, and a third of that adds no value. Most of the delay is waiting: hands-on work is under 1% of the time an invoice spends in approval. |
| **Recommendation** | Shared inbox, invoice capture, automatic 3-way matching and approval rules based on amount. |

## Results at a glance

| Measure | As-is | To-be | Change |
|---|---|---|---|
| Staff time per invoice | 41.0 min | 9.4 min | **−77%** |
| Receipt to approval | 5.1 days | 0.3 days | **−94%** |
| Receipt to payment | 7.6 days | 2.1 days | −73% |
| Process steps | 9 | 8 | −1 |
| Invoices paid late per month | 72 | 12 | −83% |
| Staff hours per month | 273 h | 63 h | −211 h |
| **Net saving per year** | | **$23,480** | |
| **Payback** | | **3.1 months** | |

## Documents

| # | Document | What it covers |
|---|---|---|
| 1 | [Scenario and SIPOC](docs/01-scenario-and-sipoc.md) | The company, the process boundaries, suppliers, inputs, outputs and customers |
| 2 | [As-is process](docs/02-as-is-process.md) | Swimlane map of today's process, step by step |
| 3 | [Analysis](docs/03-analysis.md) | Time per step, value-added analysis, pain points and root causes (5 Whys, fishbone) |
| 4 | [To-be process](docs/04-to-be-process.md) | Redesigned swimlane map, what changed and why, new business rules |
| 5 | [Business case](docs/05-business-case.md) | Savings, costs, payback, ROI and sensitivity analysis |
| 6 | [Implementation and KPIs](docs/06-implementation-and-kpis.md) | Roadmap, RACI, KPIs, risks and change management |

## Reproduce the numbers

```bash
python analysis.py
```

No packages needed. It reads the three CSV files in `data/` and prints every figure used in the documents ([saved output](results.txt)). Change an assumption, for example the invoice volume or the hourly cost, and run it again.

## Skills shown

Process mapping (BPMN-style swimlanes) · SIPOC · time and value-stream analysis (VA / BVA / NVA, process cycle efficiency) · root-cause analysis (5 Whys, fishbone) · process redesign · business case (payback, ROI, sensitivity) · RACI · KPI design · change management

## Related

[Requirements case study: tutoring booking](https://github.com/vincent-zeitouny/ba-case-study-tutoring-booking) · [Bank reconciliation system (Excel)](https://github.com/vincent-zeitouny/Excel-Bank-Reconciliation-Exception-Management-System)

## License

[MIT](LICENSE)
