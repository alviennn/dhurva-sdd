# Working on new and existing projects

Run `python scripts/workflow.py inspect . --task "..." --json` from the toolkit, or use the absolute installed skill script with the consumer project as target. Pass actual paths with repeated --file. Add --require TOOL, --optional TOOL, --env NAME and --skill SIBLING_DIRECTORY for relevant checks. No command from the project runs. Confirm candidates against their callers and tests. Record reuse, extension or a new implementation with a reason. Missing evidence stays UNVERIFIED. Keep high-risk work guarded. Inspect a shared root and the affected package separately for mixed projects.

Use this guide at intake, when a Bolt crosses a system boundary, or when resuming interrupted work. Put evidence in the existing Living Vault documents. Select checks from the actual scope of the change.

## Choose the starting point

### Tech stack migrations

1. Run `workflow.py map-features OLD --target NEW` on separate roots. Confirm static Python and JavaScript candidates with callers and tests. Track missing, ambiguous, dynamic and intentional changes in the owning Unit.
2. For closed offline SQLite snapshots, use `migrate-data OLD --source snapshot.db --target NEW/data.db` with optional `--mapping names.json`. Review the in-memory rename simulation, key checks and counts. Only add `--apply` after approval. Keep the source unchanged. Unsupported adapters, type conversions and live migration require a separate plan.
3. For a local comparison, explicitly review both trusted single-process executables. Use `compare-runs OLD --target NEW --cases cases.json --legacy-cmd JSON_ARGV --candidate-cmd JSON_ARGV --timeout 30 --approve`. Use separate disposable working copies, absolute executables, synthetic JSON input cases keyed by non-sensitive IDs, deterministic stdout and no production access. Never run commands extracted from a repository. This is not sandboxed. Review failure, timeout and mismatched output before cutover.

For a rebuild, keep source and replacement in separate roots. List each legacy journey, representative input, expected output, error and recovery. Run both products in isolated fixtures, save deterministic sanitized outputs with matching relative names and run workflow.py parity. Review intentional differences individually. On failure leave routing on the legacy version, restore the prior candidate, and repeat. File equality alone cannot prove live behavior.

Use index to locate top-level Python definitions without importing the project. Unsupported files and invalid syntax stay UNVERIFIED. Use bind --expect for exact contracts and inspect callers separately.

Use remember only for confirmed non-sensitive preferences. Consult recall at handoff and confirm relevance. Promotion records explicit approval in the source vault for manual transfer to a shared rule. Never silently load another project's preferences. Undo the last change by key and review any separately published copies.

| Workspace evidence | Starting point | First deliverable |
| --- | --- | --- |
| Empty directory, brief, or toolkit instructions only | Greenfield, Stage 1 | Intent with one observable user outcome |
| Runnable starter, fork, prototype, or generated application | Brownfield, Stage 0 | Ground the supplied behavior, tooling, and extension points |
| New package or application in a monorepo | Ground the shared workspace first, then use greenfield planning for the new unit | Shared constraints in CODEBASE and the new outcome in INTENT |
| Empty client repo consuming an existing API or database | Greenfield locally, brownfield at the integration boundary | Versioned contract, representative fixture, and compatibility check |
| Replacement or platform migration | Brownfield, including consumers of the old system | Parity scenarios, transition sequence, and recovery path |
| Typo or isolated fix | Existing fast path | Focused check of the affected behavior |

Classify from files, consumers, and deployed contracts. A new Git branch, missing vault, or new feature name says little about the project's maturity. If an external contract is unavailable, identify the assumption and which check it blocks.

## Greenfield from brief to first release

1. **Frame the first outcome.** In INTENT identify the actor, trigger, starting state, successful result, and an observable failure. Name the first release's non-goals. If success depends on a number, record the measurement method and who supplied the target.
2. **Discover constraints before choosing the stack.** Account for where the system will run, supported devices, team skills, operating budget, connectivity, data sensitivity, and ownership of third-party accounts. For a consequential choice, record the selected option, rationale, and the condition that would justify revisiting it.
3. **Describe one end-to-end slice.** In UNITS connect the user entry point to the actual output. Identify external dependencies, configuration, persistent data, and the test boundary. Give each criterion a stable ID. For an uncertain dependency, plan a small feasibility experiment with a decision it will resolve.
4. **Bootstrap after plan approval.** Use one documented runtime and package manager per ecosystem, follow its lockfile convention, and list required configuration keys with safe example values. Specify the working directory, install command, local startup command, and expected sign of readiness. For a library, use a minimal consumer as the entry point.
5. **Build the first slice.** Exercise the normal entry point and one meaningful failure path. Use synthetic data for local examples. Identify which checks use a fake external service and which exercise a real integration. For UI, verify the relevant loading, empty, and error states. For ML, compare the first result to the declared baseline.
6. **Prove reproducibility.** Where feasible, run setup and the acceptance check in a clean temporary checkout or CI job. Record the revision and result. A successful run on a developer machine alone leaves clean setup unverified.
7. **Prepare the first release.** Define how to recognize a healthy deployment and how to disable or withdraw it if the first user journey fails. Follow the production reference at release time. Hand off the verified commands, decision record, dependency assumptions, and next Bolt.

**Worked example.** For a new appointment app, AC-01 might read “given a free slot, booking it returns a confirmation and removes it from availability.” AC-02 covers a second request for that slot. The first Bolt runs both through the booking entry point against a disposable store. A payment integration can stay outside this slice if the agreed scope allows it.

## Brownfield from request to verified change

1. **Establish the working context.** Read project and package instructions, inspect the current revision and working tree, and locate manifests, lockfiles, CI definitions, and current vault entries. Identify user edits that overlap the task. Preserve them when composing the change.
2. **Trace the behavior.** Start from a real entry point, follow the affected call path, and locate the owning module, persistence boundary, and relevant tests. Search for direct consumers and indirect consumers such as scheduled jobs, generated clients, event subscribers, and older mobile clients when applicable. Capture the relevant paths in CODEBASE.
3. **Measure the baseline.** Run the smallest representative existing check before editing. Record command, directory, revision, fixture, and outcome. When the behavior lacks coverage, capture an observed input/output pair or add a characterization test for behavior that must survive. Keep the requested behavior change separately identified.
4. **Specify the delta.** In INTENT describe what happens today, what should happen after the change, and what existing consumers must continue to observe. Include representative legacy data, defaults, error responses, permissions, or ordering where the change touches them.
5. **Plan implementation order.** Reuse the owning module and the project's conventions. Separate prerequisite changes when they can be verified independently. For shared contracts, identify which producer and consumer versions may coexist during rollout.
6. **Implement and compare.** Verify the new criterion, rerun the baseline under comparable conditions, then run checks for affected callers. Inspect the final diff for accidental churn or changes to generated artifacts. Use the repo's generator where generated outputs are tracked.
7. **Close or hand off.** Update changed contracts and verification evidence in the vault. Record remaining failures, who or what can resolve them, and the next reproducible check. If release work is pending, distinguish implementation status from deployment status.

**Worked example.** For an existing CSV export, capture a sanitized fixture and the current header order, row order, and default output. Specify the new filter and its behavior with no matches. Verify filtered and unfiltered exports through the same entry point. Check scheduled exports if they share the exporter.

## Select checks for the affected boundary

| When the change touches | Plan and verify |
| --- | --- |
| Public API, event, or SDK | Document old and new payloads, optional fields, error behavior, and version expectations. Exercise a representative existing consumer and one using the new contract. |
| Stored data | Describe old records, nulls, defaults, and volume. Stage schema expansion, compatible reads/writes, backfill, validation, and eventual removal as appropriate. Check interrupted backfill and retry on disposable data. Identify the last safe rollback point. |
| Background jobs or side effects | Exercise duplicate delivery, partial failure, retry, and cancellation where supported. Verify observable effects such as the number of messages or payments produced. |
| Identity or tenant-scoped data | Check an allowed user, a denied user, and isolation between tenants with synthetic fixtures. Keep sensitive values out of logs and evidence. |
| Monorepo or shared library | Identify affected packages through workspace manifests and imports. Run package checks and at least one relevant consumer check. Record package-specific working directories. |
| UI or mobile | Cover the affected devices, keyboard or assistive interaction, persisted state, and offline or upgrade behavior where relevant. Link screenshots to the criterion they demonstrate. |
| ML model, prompt, or dataset | Pin model/data or fixture versions and evaluation settings. Compare quality, latency, and cost against the agreed baseline and examine representative failure cases. |
| Deployment or infrastructure | Verify environment-specific configuration, rollout order, health signal, rollback trigger, and recovery owner. Rehearse against an isolated environment where available. |

## Halt Protocol & Anti-Loop Recovery

Stop editing immediately and consult the user rather than looping or inventing workarounds when any halt trigger fires:

| Halt Trigger | Immediate Stop Action | Recovery Options to Offer (`(Recommended)` First) |
| --- | --- | --- |
| Ambiguous PRD/spec or blocking `Open Question` | Do not infer product behavior or silently widen scope | Record the clarified rule in `PRD.md`/`spec.md` & `INTENT.md`, or defer the ambiguous requirement to Phase 2 |
| Target file, symbol, or dependency missing | Do not fabricate paths, imports, or mock replacements | Re-ground the actual path in `CODEBASE.md`, install the approved dependency, or narrow the Bolt |
| Conflict with locked vault (`CODEBASE.md`, `DESIGN.md`, `AGENTS.md`) | Preserve existing contracts and stop the edit | Log an explicit spec revision and reopen affected Bolts, or adapt the implementation to existing conventions |
| `validate-vault.py` (`--close` / `--diff`) fails | Do not mark the Bolt/Unit `done` | Run missing checks / record `PASS:` evidence, map or revert unplanned file changes detected by `--diff` |
| Repeated test/build failure (>2 focused attempts) | Stop patching blindly; capture exact failing output and diff | Switch to `systematic-debugging` / `diagnosing-bugs` with user alignment, split the Bolt, or revert to last green commit |

## When verification breaks down

| Situation | Action | Evidence to leave |
| --- | --- | --- |
| Test already failed before editing | Reproduce the same case after the change. If the failure masks the affected behavior, isolate it with a focused check. | Before/after result, remaining uncertainty, and next diagnostic step |
| Result changes between runs | Check fixture state, time, order, dependency versions, and concurrency. Record all observed outcomes. | Reproduction conditions and unresolved variability |
| Credentials, device, or service unavailable | Run feasible local checks using a fixture or test double and identify the external check still required. | Verified scope, missing prerequisite, and exact rerun procedure |
| Documentation conflicts with runtime behavior | Capture the discrepancy with a concrete example. Clarify intended behavior when it changes scope or compatibility. | Decision, evidence, and affected contract |
| Handoff during a partial Bolt | Record revision, local modifications, completed criteria, last check, and next action. On resume, inspect the current diff and recheck assumptions affected by intervening commits. | A resumable entry in UNITS |

## Review and handoff

Before marking a Bolt done, follow each acceptance ID to a result, verify relevant existing behavior, and record any outstanding limits. Give evidence as a command with its working directory and observed result, a CI run, an evaluation artifact, or a documented manual observation. Keep the outcome pending when its only check could not run. For release, use [production.md](./production.md). For an agent switch, use [multi-agent.md](./multi-agent.md).
