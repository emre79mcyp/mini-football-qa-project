# Mini Football QA Project

## Objective

End-to-end QA project simulating a football fan engagement platform:

-   Web + Mobile testing
-   API testing (Swagger + Postman)
-   Data pipeline validation (SQL)
-   Match-phase testing (Before/During/After)
-   Jenkins simulation

## Modules

1. Content Feed
2. Match Stats
3. Ticketing
4. Real-time Stadium Data

## Tools Used

-   Swagger/OpenAPI
-   Postman
-   Python (API + SQL validation)
-   SQL (SQLite demo)
-   Chrome DevTools / BrowserStack for mobile
-   Jenkins (simulated pipeline)
-   Markdown for test plans & cases

## Match Phase Testing

-   **Before Match:** login, ticketing, content feed, pre-match stats, notifications
-   **During Match:** live scores, push notifications, concurrency, API live updates, mobile offline/orientation
-   **After Match:** final scores, historical stats, ticketing post-match, post-match content

## SQL/Data Pipeline Validation

-   Pre-match: verify upcoming matches and ticket availability
-   During match: validate live score updates and match events
-   Post-match: validate final stats and player statistics

## How to Run

1. Import `swagger/api-spec.yaml` in Swagger UI or Postman.
2. Run `postman/football-api-collection.json` in Postman or Newman.
3. Run `python-scripts/api-validator.py` to validate API responses.
4. Run `python-scripts/sql-validator.py` to validate backend database.
5. Use Chrome DevTools or BrowserStack for mobile test cases.
6. Follow `test-cases/` for manual test execution; capture screenshots in `mobile/screenshots/`.
7. Jenkinsfile simulates CI/CD smoke tests.
