# SQL / Data Pipeline Test Cases

## Pre-Match

| ID       | Test Case               | Expected Result       | Type       |
| -------- | ----------------------- | --------------------- | ---------- |
| SQL-BM01 | Upcoming matches stored | Matches present in DB | Functional |
| SQL-BM02 | Ticket availability     | Tickets > 0           | Acceptance |

## During Match

| ID       | Test Case           | Expected Result   | Type       |
| -------- | ------------------- | ----------------- | ---------- |
| SQL-DM01 | Live scores updated | DB matches API    | Acceptance |
| SQL-DM02 | Event logging       | No missing events | Functional |
| SQL-DM03 | Duplicate events    | No duplicates     | Negative   |

## After Match

| ID       | Test Case              | Expected Result    | Type       |
| -------- | ---------------------- | ------------------ | ---------- |
| SQL-AM01 | Final scores persisted | Correct final data | Acceptance |
| SQL-AM02 | Player stats accuracy  | Stats correct      | Regression |
| SQL-AM03 | Historical data        | Data retained      | Edge       |
