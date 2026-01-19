# Football Fan Platform – Manual QA Test Plan

**Prepared by:** Emre Ozgen  
**Role:** Senior Manual QA  
**Project:** Global Football Fan Engagement Platform  
**Scope:** Web and Mobile (iOS / Android)  
**Objective:** Ensure live match features, ticketing, stats, content, and stadium data are accurate, performant, and resilient during live events.

---

## 1️⃣ Test Plan Objectives

-   Validate **critical live-match features** before, during, and after the match.
-   Ensure **API, UI, and backend** data consistency.
-   Prioritize **risk-based testing**: focus on P0/P1 areas.
-   Provide **reproducible test cases** with screenshots, Postman, and Appium.

---

## 2️⃣ Test Scope

**Included:**

-   Mobile and Web UI
-   API (Postman / Swagger)
-   SQL / backend validation
-   Match phases: Pre-Match, During Match, Post-Match

**Excluded:**

-   Performance/load testing (handled by separate team)
-   Full automation regression (optional future)

---

## 3️⃣ Risk-Based Prioritization

| Feature              | Priority | Rationale                    |
| -------------------- | -------- | ---------------------------- |
| Live Scores & Stats  | P0       | Critical for user engagement |
| Ticketing / Payments | P0       | Financial risk               |
| Stadium Live Data    | P0       | Operational awareness        |
| Content Feed         | P1       | Engagement, less critical    |
| Historical Stats     | P2       | Less urgent                  |
| Post-Match Summaries | P3       | Can be corrected after match |

---

## 4️⃣ Test Approach

### Phase 1: Pre-Match

-   Verify upcoming match displays correctly (teams, time, venue)
-   Ticket availability checked
-   API smoke tests (Postman / Swagger)
-   Mobile UI sanity checks (orientation, network, background)
-   SQL validation for database correctness

### Phase 2: During Match

-   Monitor live score updates
-   Verify stats update correctly on all platforms
-   Validate content feed updates
-   Ticketing edge cases (concurrent purchases)
-   Use **Appium** to locate elements via ID/XPath for reproducible mobile bug reports
-   Contain any user-facing issues with **graceful messages or temporary restrictions**

### Phase 3: Post-Match

-   Validate final scores and stats
-   Confirm database integrity via SQL validation scripts
-   Check content summaries, historical stats
-   Verify all transactions finalized and no duplicate tickets exist

---

## 5️⃣ Test Types & Techniques

| Test Type          | Approach                                                                     |
| ------------------ | ---------------------------------------------------------------------------- |
| Smoke              | API endpoints, core UI flows before live match                               |
| Sanity             | Quick verification after minor updates                                       |
| Regression         | Critical flows (live scores, ticketing)                                      |
| Acceptance         | End-to-end scenario: Pre → During → Post-match                               |
| Edge / Negative    | Invalid ticket purchase, network drop, partial data, corrupted API responses |
| Manual Exploratory | Observe UI for anomalies during live match                                   |

---

## 6️⃣ Tools & Environment

| Tool                             | Purpose                                                       |
| -------------------------------- | ------------------------------------------------------------- |
| Postman / Swagger                | API validation                                                |
| Appium                           | Mobile element inspection (ID/XPath) and reproducible testing |
| SQL / Python scripts             | Backend validation, data integrity                            |
| Chrome DevTools / Browser        | UI checks for web platform                                    |
| Jira                             | Logging defects and incidents                                 |
| Android Emulator / iOS Simulator | Mobile testing for multiple device profiles                   |
| Jenkins                          | Optional pipeline for smoke tests & SQL checks                |

---

## 7️⃣ Reporting & Documentation

-   Document defects in **Jira** with:
    -   Steps to reproduce
    -   API / UI evidence (screenshots or Postman logs)
    -   SQL verification if applicable
    -   Severity / Priority
-   Update **test cases** in GitHub repository
-   Update **test plan** after major releases

---

## 8️⃣ Contingency Plan – Live Match Incidents

-   Immediately isolate the issue (API / UI / DB)
-   Contain user-facing impact:
    -   Show last known data
    -   Disable risky actions (ticketing)
    -   Display temporary messages (“Updates delayed”)
-   Communicate with dev/product team
-   Monitor until stabilized
-   Post-match verify final state and log incident
