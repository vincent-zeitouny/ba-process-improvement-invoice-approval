# 2. As-Is Process

[← Back to overview](../README.md)

## Swimlane map

```mermaid
flowchart LR
    subgraph SUP["Supplier"]
        S1(["Invoice sent"])
    end
    subgraph AP["AP clerk"]
        A1["A1 Receive invoice<br/>e-mail or paper"]
        A2["A2 Type into<br/>accounting system"]
        A3["A3 Find PO and goods receipt,<br/>match by hand"]
        M{"Match?"}
        A6["A6 Contact supplier<br/>or warehouse"]
        A4["A4 Print and route<br/>to manager"]
        A8["A8 Enter payment at<br/>weekly payment run"]
        A9["A9 File paper copy"]
        E(["Invoice paid"])
    end
    subgraph DM["Department manager"]
        A5["A5 Sign paper invoice"]
    end
    subgraph FM["Finance manager"]
        A7["A7 Second approval<br/>for every invoice"]
    end

    S1 --> A1 --> A2 --> A3 --> M
    M -- "No (20%)" --> A6 --> A3
    M -- "Yes" --> A4 --> A5 --> A7 --> A8 --> A9 --> E
```

## Step details

Times are averages per invoice. **Touch time** is the hands-on work; **waiting time** is how long the invoice sits before the step is done. Data: [`data/as-is-process.csv`](../data/as-is-process.csv).

| Step | Who | What happens | Touch time | Waiting time | Happens for |
|---|---|---|---|---|---|
| A1 | AP clerk | Invoice arrives by e-mail, post or with the delivery driver | 2 min | – | All |
| A2 | AP clerk | Types supplier, number, date, lines and amounts into the system | 8 min | 4 h | All |
| A3 | AP clerk | Searches folders and e-mail for the PO and the goods receipt note, compares quantities and prices | 10 min | 8 h | All |
| A4 | AP clerk | Prints the invoice, attaches the PO, puts it in the manager's tray | 3 min | 48 h | All |
| A5 | Department manager | Reviews and signs | 2 min | 24 h | All |
| A6 | AP clerk | Calls or e-mails the supplier or warehouse about a wrong price, quantity or missing receipt | 30 min | 72 h | 20% |
| A7 | Finance manager | Checks and signs again, whatever the amount | 2 min | 24 h | All |
| A8 | AP clerk | Waits for the Thursday payment run, keys payment into the bank portal | 5 min | 60 h | All |
| A9 | AP clerk | Files the signed paper copy | 3 min | – | All |

## Observations from walking the process

- Invoices arrive through **four channels** (personal e-mail inboxes, post, delivery drivers, the AP clerk's WhatsApp), so some are lost or found late.
- Clerks retype data that the supplier already sent as a PDF.
- Signed invoices travel between floors in internal mail; the finance manager approves invoices of every size, including invoices of $50.
- Nobody can say where an invoice is without walking to the trays.
