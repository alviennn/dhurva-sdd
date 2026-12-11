# PRD: Multi-Tenant Auth & Postgres RLS Migration

- **Owner:** Platform Lead | **Status:** `Draft` | **Tracks:** `[x] Web` | **Rev:** `v1`

## 1. Problem
Tenant records currently rely only on application-layer filters; we need database-enforced Postgres RLS policies and OAuth session migration.

## 2. Explicit Non-Goals
- Billing invoice redesign
- Native mobile biometric login

## 3. Functional Requirements (`REQ-XX` → `AC-XX`)
| ID | Priority | Requirement | Linked AC | Verification |
| --- | --- | --- | --- | --- |
| REQ-01 | `P0` | Add `tenant_id` column and non-blocking migration script | `AC-01` | Staging migration + rollback test |
| REQ-02 | `P0` | Enforce Postgres RLS policies isolating tenant reads/writes | `AC-02` | Integration test with 2 tenants |
| REQ-03 | `P0` | Migrate OAuth token refresh middleware without breaking active sessions | `AC-03` | Auth regression suite |
| REQ-04 | `P1` | Audit logs record denied cross-tenant access attempts | `AC-04` | Security audit test |
