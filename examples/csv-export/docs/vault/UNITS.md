# Units
Example Gate 2 decision: revision 2, CSV contract in INTENT, approved in this illustrative scenario.

## Unit 1: Export CSV

| Bolt | Criteria | Status | Verification Evidence |
| --- | --- | --- | --- |
| B1 | AC-01 | done | PASS: Revision 2 test_existing_consumer checks exact original CSV bytes for the fixture. |
| B2 | AC-02, AC-03 | done | PASS: Revision 2 test_end_exclusive and test_empty check the new boundary and header. |

Handoff: run the three tests in the example README. If the boundary changes again, reopen B2 and rerun its checks plus the default export regression.
