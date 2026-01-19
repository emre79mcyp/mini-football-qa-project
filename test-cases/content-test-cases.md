# Content Module – Test Cases

| ID    | Test Case              | Steps                       | Expected Result                         | Type       |
| ----- | ---------------------- | --------------------------- | --------------------------------------- | ---------- |
| CT-01 | Load content feed      | Open content page           | Content loads successfully              | Smoke      |
| CT-02 | Refresh content        | Refresh page                | New content appears without duplication | Functional |
| CT-03 | Open content detail    | Click an article            | Correct article details displayed       | Functional |
| CT-04 | Empty content response | Simulate empty API response | Empty state message shown               | Negative   |
| CT-05 | Slow API response      | Throttle network            | Loader shown, no UI freeze              | Edge       |
| CT-06 | Invalid content ID     | Open non-existing article   | Error handled gracefully                | Negative   |
| CT-07 | Content ordering       | Check timestamps            | Newest content on top                   | Acceptance |
| CT-08 | Content consistency    | Compare UI vs API           | Data matches API response               | Regression |
