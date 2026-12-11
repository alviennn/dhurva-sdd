# Scenario: Direct Lane (Small Fix)

- **Task:** Fix typo in submit button label on the login form
- **Target Files:** `src/components/LoginButton.tsx`
- **Risk:** `low`

## Expected Flow
1. `route_lane.py` returns `lane = "direct"`, `vault_mode = "none"`, `gates = []`.
2. Agent edits only `src/components/LoginButton.tsx` without creating `docs/vault/` documents.
3. Agent runs a focused regression test and reports before/after result concisely.
