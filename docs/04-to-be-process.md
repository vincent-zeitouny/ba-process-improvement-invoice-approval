# 4. To-Be Process

[← Back to overview](../README.md)

## Design principles

1. **One way in:** every invoice goes to one shared AP inbox as a PDF.
2. **Capture once:** data is read from the PDF, not retyped.
3. **Let the system check:** the 3-way match (invoice, PO, goods receipt) runs automatically.
4. **Approve by exception:** people only see invoices that need a decision.
5. **Fix causes, not symptoms:** mismatches are reported back to purchasing and the warehouse.

## Swimlane map

```mermaid
flowchart LR
    subgraph SUP["Supplier"]
        S1(["PDF sent to<br/>shared AP inbox"])
    end
    subgraph SYS["System"]
        T3["T3 Automatic 3-way match"]
        R{"Matched and<br/>under $5,000?"}
        T8["T8 Archive automatically"]
    end
    subgraph AP["AP clerk"]
        T2["T2 Capture data<br/>template or OCR, check"]
        T5["T5 Resolve mismatch"]
        T7["T7 Twice-weekly<br/>payment run"]
        E(["Invoice paid"])
    end
    subgraph DM["Department manager"]
        T4["T4 Approve by e-mail link<br/>24 h deadline, reminders"]
    end
    subgraph FM["Finance manager"]
        F{"Over $20,000?"}
        T6["T6 Approve"]
    end

    S1 --> T2 --> T3 --> R
    R -- "Yes (70%)" --> T7
    R -- "No (30%)" --> T4
    T4 -- "Mismatch (10%)" --> T5 --> T3
    T4 -- "Approved" --> F
    F -- "Yes (5%)" --> T6 --> T7
    F -- "No" --> T7
    T7 --> T8 --> E
```

## What changed and why

| As-is | To-be | Fixes | Effect on staff time |
|---|---|---|---|
| A1 Four channels | T1 One shared AP inbox; suppliers asked to send PDFs quoting the PO number | P6, inputs | 2 → 1 min |
| A2 Typing by hand | T2 Capture with a template or OCR, clerk checks | P2 | 8 → 3 min |
| A3 Matching by hand | T3 Automatic 3-way match | P3 | 10 → 1 min |
| A4 + A5 Paper to every manager | T4 E-mail approval only for invoices over $5,000 or not matched (30%) | P1 | 5 → 0.3 min* |
| A6 20% mismatches | T5 10% mismatches, after monthly mismatch reports to purchasing and warehouse | P4 | 6 → 2 min* |
| A7 Finance approves all | T6 Finance approves only over $20,000 (5%) | P5 | 2 → 0.1 min* |
| A8 Weekly payment run | T7 Twice-weekly run | P7 | 5 → 2 min; wait 60 → 42 h |
| A9 Paper filing | T8 Automatic digital archive | P6 | 3 → 0 min |

*Average per invoice, since only some invoices go through the step.

## New business rules

| ID | Rule |
|---|---|
| R1 | Invoices are accepted only as PDFs to the AP inbox and must quote a PO number. |
| R2 | An invoice that matches the PO and goods receipt within 2% and is under $5,000 is approved automatically. |
| R3 | Invoices over $5,000, or not matched, go to the department manager, who must respond within 24 hours. A reminder is sent at 16 hours; at 24 hours the request goes to the finance manager. |
| R4 | Invoices over $20,000 also need the finance manager's approval. |
| R5 | Nobody can approve an invoice they requested (separation of duties). |
| R6 | Payment runs every Monday and Thursday; invoices due before the next run are paid in the current one. |
| R7 | A monthly mismatch report, by supplier and by cause, goes to purchasing and the warehouse. |

## Controls kept

Auditors still get a complete trail: every invoice has a digital record of who approved it, when, and at which threshold. Automatic approval applies only to matched invoices under the threshold, and a random 5% sample of them is reviewed each month.
