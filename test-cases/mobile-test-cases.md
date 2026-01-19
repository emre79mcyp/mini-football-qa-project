# Mobile Testing – Manual Test Cases

| ID     | Test Case                  | Expected Result             | Type       |
| ------ | -------------------------- | --------------------------- | ---------- |
| MOB-01 | Open app on mobile browser | App loads without crash     | Smoke      |
| MOB-02 | Orientation change         | Layout adapts correctly     | Functional |
| MOB-03 | Live score update          | Updates without refresh     | Acceptance |
| MOB-04 | Network loss               | Graceful error message      | Negative   |
| MOB-05 | Background → foreground    | State preserved             | Edge       |
| MOB-06 | Push notification tap      | Opens correct screen        | Functional |
| MOB-07 | Low bandwidth              | Content loads progressively | Edge       |
