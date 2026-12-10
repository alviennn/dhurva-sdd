# SDD Stage 4: Production Release & Operations Gate

Load this checklist before staging sign-off, production deployment, or app store submission. Record all verified results in `docs/vault/RELEASE.md`.

## 1. Pre-Flight Quality & Security Gate
- [ ] **All Units/Bolts Verified & Vault Valid:** Every acceptance criterion in `docs/vault/INTENT.md` and `docs/vault/UNITS.md` has fresh test/build/visual/eval evidence, and the installed validator exits 0 with `--close` for the whole project. Inspect linked results and separately obtain launch approval.
- [ ] **Diff & Spec Review (`code-review`):** Two-axis review (Standards + Spec) completed on the release branch/PR (`pr`, `finishing-a-development-branch`) with all blocking findings resolved.
- [ ] **Security Audit (`security-audit`):** Authn/authz enforced server-side, input validation on all boundaries, rate limiting on public/auth endpoints, dependency vulnerability scan (`npm audit` / `pip-audit` / equivalent), zero hardcoded secrets or `.env` leaks.
- [ ] **Config & Environment Parity:** Production env vars, API keys, webhooks, CORS origins, DNS/TLS certificates, and third-party live credentials verified (no staging/dev URLs left behind). Use `wizard` when human-only credential or dashboard cutover steps are needed.
- [ ] **Data & Migration Safety:** Forward migration tested on staging snapshot + verified **rollback/down migration** or backward-compatible expand-contract plan + fresh backup taken before cutover.

## 2. Reliability, Observability & Rollback
- [ ] **CI/CD Pipeline:** Reproducible build, automated lint/typecheck/tests, and pinned dependency lockfiles.
- [ ] **Observability:** Structured logging (no PII/secrets logged), error tracking (Sentry/Crashlytics/etc.), latency & error-rate metrics, uptime healthcheck endpoint, and actionable alerts.
- [ ] **Rollback Plan Documented:** Exact one-command or one-click steps to revert code, feature flags, model/prompt versions, or DB state within minutes if error budgets spike.
- [ ] **Track-Specific Sign-Off:**
  - *Web:* Desktop + Mobile QA, Lighthouse/Core Web Vitals, SEO/meta, CDN/cache headers.
  - *Mobile:* Signed release bundle, store metadata/privacy forms, crash-free emulator/device smoke test, staged rollout configured.
  - *ML/AI:* Golden eval pass, cost/rate caps active, shadow/canary plan + fallback heuristic verified.

## 3. Release Execution & Post-Deploy Smoke Test
1. **Explicit User Gate:** Present `docs/vault/RELEASE.md` summary (and release PR via `pr` when applicable) and request explicit user confirmation before deploying or publishing.
2. **Deploy / Release:** Execute the approved deployment (prefer canary/staged rollout when supported; run `wizard` for human-only infra/cutover steps).
3. **Post-Deploy Smoke Test:** Verify critical user journeys, healthchecks, logs, and error rates in production immediately after release (`verification-before-completion`).
4. **Living Vault Closure & Post-Ship:** Record release version/tag, timestamp, smoke-test results, and any known follow-up items in `docs/vault/RELEASE.md`. For public launches, follow up with GTM skills (`launch`, `directory-submissions`, `marketing-loops`); optionally run `/retro` to promote lessons into `AGENTS.md` and automated checks.

Record the selected [secure delivery and domain references](./standards.md), release revision, checks performed, unresolved limits, and rollback owner.
