# SDD Track: ML, AI, LLM & Data Systems

Load this track during **Stage 2 (Units & Specs)** and **Stage 3 (Bolts)** for classical ML, deep learning, computer vision/NLP, RAG, LLM apps, or AI agent workflows.

## 1. Problem Framing & Spec (`docs/vault/MODEL_SPEC.md`)
Before training a model or wiring prompts, lock these facts in `MODEL_SPEC.md`:
- **Task & Baseline:** Exact input/output schema, business metric vs model metric, and a simple **non-ML or zero-shot baseline** to beat.
- **Data Contract:** Data sources, schema, labeling rules, train/val/test split strategy (strictly preventing temporal/entity data leakage), PII handling, licensing, and class imbalance plan.
- **Constraints & Budgets:** Target p50/p95 latency, memory/GPU footprint, token/API cost per request, throughput, and fallback behavior when the model fails or times out.
- **LLM / Agent Specifics** *(if applicable)*: Prompt/system versioning, structured output schemas (JSON/tool schemas), RAG chunking + citation/grounding rules, tool permission boundaries, max step/cost caps, and prompt-injection defenses.

## 2. Offline Evaluation Harness (Mandatory Before Optimization)
- Build a versioned **Golden Evaluation Dataset** (representative happy paths + hard edge cases + adversarial/out-of-distribution cases) **before** iterating on models or prompts.
- Record every experiment in `MODEL_SPEC.md` (or experiment tracker) as a compact comparison table: `run_id | change | primary_metric | latency_p95 | cost | error_slice | verdict`.
- Fix random seeds, package versions, and dataset snapshots so every run is reproducible.

## 3. Bolt Verification Gates (Stage 3)
1. **Data & Pipeline Integrity:** Schema validation, null/outlier handling, leakage check, and deterministic preprocessing verified by automated tests.
2. **Eval Gate:** New model/prompt beats baseline (or prior champion) on the golden set without regressing safety, latency, or cost budgets.
3. **Safety & Guardrails:** Hallucination/grounding checks, toxicity/PII redaction, prompt-injection & indirect-injection resistance, strict tool-argument validation, and graceful human/fallback handoff on low confidence.
4. **Serving & Reproducibility:** Versioned model artifacts/prompts, inference contract tests, batch/streaming load test, and zero training-serving skew.

## 4. ML/AI Production Operations (for Stage 4)
- **Rollout:** Shadow mode → Canary (e.g. 5% → 25% → 100%) with instant rollback to previous model/prompt version or heuristic fallback.
- **Monitoring:** Track input data drift, output distribution/confidence drift, online eval scores, latency, token spend, and user feedback loops.

At Gate 2 define dataset revision, per-slice acceptance thresholds, fallback owner, and release intervention triggers. Select relevant [AI RMF and ML engineering checks](./standards.md).
