# Ticketing – Test Cases

| ID    | Test Case                   | Steps                | Expected Result          | Type       |
| ----- | --------------------------- | -------------------- | ------------------------ | ---------- |
| TK-01 | View ticket availability    | Open ticket page     | Tickets listed correctly | Smoke      |
| TK-02 | Purchase ticket             | Complete ticket flow | Confirmation displayed   | Functional |
| TK-03 | Sold-out match              | Open sold-out match  | Sold-out message shown   | Negative   |
| TK-04 | Concurrent purchase         | Simulate two users   | No double booking        | Edge       |
| TK-05 | Invalid payment data        | Enter invalid card   | Proper error shown       | Negative   |
| TK-06 | Network drop during payment | Disconnect network   | No charge, clear message | Edge       |
| TK-07 | Post-match ticket status    | Check after match    | Ticket status updated    | Regression |
