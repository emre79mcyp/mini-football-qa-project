# Real-Time Stadium Data – Test Cases

| ID    | Test Case             | Steps               | Expected Result         | Type        |
| ----- | --------------------- | ------------------- | ----------------------- | ----------- |
| SD-01 | Load stadium info     | Open stadium view   | Data loads correctly    | Smoke       |
| SD-02 | Real-time updates     | Trigger event       | Data updates live       | Functional  |
| SD-03 | Invalid stadium ID    | Request invalid ID  | Error handled           | Negative    |
| SD-04 | High traffic scenario | Simulate many users | No crashes or data loss | Performance |
| SD-05 | Data sync check       | Compare API vs UI   | Data consistent         | Regression  |
