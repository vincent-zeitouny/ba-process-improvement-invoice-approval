# 1. Scenario and SIPOC

[← Back to overview](../README.md)

## The company (fictional)

| | |
|---|---|
| **Business** | Wholesale distributor of food and household products |
| **Location** | Lebanon, one head office and one warehouse |
| **Suppliers** | About 120 active suppliers, local and imported |
| **Invoice volume** | About 400 supplier invoices a month |
| **Finance team** | 2 accounts payable (AP) clerks and 1 finance manager |
| **Systems today** | Accounting software, Excel, e-mail, a bank web portal, paper files |

## Why this process

The finance manager reported three complaints:
- suppliers call to chase late payments;
- managers say they are "always signing paper";
- the AP clerks work overtime at every month-end.

Supplier invoice approval is the process behind all three.

## Process boundaries

| | |
|---|---|
| **Starts when** | A supplier invoice arrives at the company |
| **Ends when** | The invoice is paid and filed |
| **In scope** | Receiving, recording, matching, approving, paying and filing supplier invoices |
| **Out of scope** | Raising purchase orders, receiving goods in the warehouse, supplier selection, payroll and expenses |

## SIPOC

| Suppliers | Inputs | Process | Outputs | Customers |
|---|---|---|---|---|
| Suppliers | Invoices (paper and PDF) | 1. Receive invoice | Recorded invoice | Suppliers (get paid) |
| Purchasing team | Purchase orders (PO) | 2. Record in the accounting system | Matched and approved invoice | Finance manager (cash planning) |
| Warehouse | Goods receipt notes | 3. Match invoice, PO and goods receipt | Payment | Department managers (budget control) |
| Department managers | Approvals | 4. Approve | Accounting entry | External auditors (audit trail) |
| Bank | Payment portal | 5. Pay and file | Filed record | |

## Stakeholders

| Stakeholder | Interest in the change |
|---|---|
| AP clerks | Less typing, chasing and overtime |
| Department managers | Fewer signatures; only see invoices that need a decision |
| Finance manager | Paying on time, keeping control, cash visibility |
| Suppliers | Paid on time, fewer queries |
| External auditor | Clear approval trail for every invoice |
