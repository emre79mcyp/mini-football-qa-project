# Match Phase Test Cases

## Before Match

| ID    | Test Case           | Expected Result        | Type       |
| ----- | ------------------- | ---------------------- | ---------- |
| BM-01 | View match schedule | Correct schedule shown | Smoke      |
| BM-02 | Ticket availability | Tickets visible        | Functional |
| BM-03 | Pre-match stats     | Stats displayed        | Acceptance |

## During Match

| ID    | Test Case          | Expected Result        | Type        |
| ----- | ------------------ | ---------------------- | ----------- |
| DM-01 | Live score updates | Real-time updates      | Acceptance  |
| DM-02 | Push notifications | Timely notification    | Functional  |
| DM-03 | API spike handling | No data loss           | Performance |
| DM-04 | Network drop       | Recovery without crash | Edge        |

## After Match

| ID    | Test Case         | Expected Result    | Type       |
| ----- | ----------------- | ------------------ | ---------- |
| AM-01 | Final score       | Correct result     | Acceptance |
| AM-02 | Match summary     | Data persisted     | Regression |
| AM-03 | Historical access | Past match visible | Functional |
