# PRD: Refund Webhook Handler (Halt & Recovery Scenario)

- **Owner:** Payments | **Status:** `Draft` | **Tracks:** `[x] Web` | **Rev:** `v1`

## 1. Problem
Incoming refund webhooks must update order status idempotently.

## 2. Functional Requirements (`REQ-XX` → `AC-XX`)
| ID | Priority | Requirement | Linked AC | Verification |
| --- | --- | --- | --- | --- |
| REQ-01 | `P0` | Verify webhook signature and reject invalid payloads | `AC-01` | Unit test |
| REQ-02 | `P0` | Mark order refunded idempotently on duplicate events | `AC-02` | Integration test |

## 3. Open Questions (Blocking)
- [ ] **Q1:** Should partial refunds transition the order to `partially_refunded` or keep `paid` until full refund? — *Blocked: awaiting product decision*
- [ ] **Q2:** Target handler file `src/webhooks/refund.py` does not exist yet — confirm module path before editing.
