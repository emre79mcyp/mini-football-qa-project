# Match Stats – Test Cases

| ID    | Test Case                  | Steps                           | Expected Result            | Type        |
| ----- | -------------------------- | ------------------------------- | -------------------------- | ----------- |
| ST-01 | Load match stats           | Open match stats                | Stats displayed correctly  | Smoke       |
| ST-02 | Live score update          | Trigger live update             | Scores update in real time | Acceptance  |
| ST-03 | Invalid match ID           | Request stats for invalid match | Proper error response      | Negative    |
| ST-04 | Partial stats data         | Simulate missing fields         | UI handles missing data    | Edge        |
| ST-05 | API latency                | Delay API response              | UI remains responsive      | Performance |
| ST-06 | Stats after match          | Open completed match            | Final stats displayed      | Regression  |
| ST-07 | Cross-platform consistency | Compare mobile vs web           | Same stats displayed       | Functional  |
