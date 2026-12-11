# Change Spec: Brownfield CSV Date Filter (`assisted` + `--diff`)

- **Lane:** `assisted` | **Tracks:** `[x] Web` | **Status:** `Approved`
- **Problem:** Existing CSV exporter needs optional date range filtering without breaking scheduled unfiltered exports.
- **In-Scope:** Date filter helper, CLI flag, and regression tests.
- **Non-Goals:** Changing column order or touching billing modules.

## Acceptance Criteria
- [ ] AC-01 — Unfiltered export remains byte-identical to baseline.
- [ ] AC-02 — Filtered export respects exclusive end date and keeps header on empty matches.
