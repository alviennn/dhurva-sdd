# Companion Skills Catalog & SDD Routing Map

This reference maps companion skills across the 5-Stage SDD Pipeline (`Ground → Intent → Units → Bolts → Release`), the Escape Hatch, and optional Marketing / Growth / GTM work.

- **Bundled with `dhurva-sdd`:** `sdd-lifecycle`, `ponytail`, `playwright-cli`, `sdd-teach`.
- **Optional external packs (loaded from the active agent's skill catalog when installed):**
  - Top official framework & engineering skills: [anthropics/skills](https://github.com/anthropics/skills) (`frontend-design`), [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) (`vercel-react-best-practices`, `vercel-composition-patterns`, `web-design-guidelines`), and [supabase/agent-skills](https://github.com/supabase/agent-skills) (`supabase-postgres-best-practices`).
  - Engineering, UI, Audit & Workflow skills (including Superpowers, Matt Pocock's engineering skills, AntiSlop, Taste Skill, Design Craft/Critique skills, Caveman, CaveCrew, and Figma skills).
  - Marketing, CRO, SEO & GTM skills from [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) (`npx skills add coreyhaines31/marketingskills`).
- **Invocation rule:** Invoke only the skills relevant to the active stage and Unit. Skills marked **User-invoked** (`disable-model-invocation: true`) are triggered explicitly by the user (e.g., via slash command); recommend them when helpful rather than invoking them automatically. If a referenced skill is not installed, fall back to the project's native checks and record the method used.

## Quick Route (`Idea → Plan → Build → Verify → Review → Ship`)

| Phase | SDD Stage | Core Skills | Key Gate / Artifact |
| --- | --- | --- | --- |
| **Idea** | Stage 0–1 | `sdd-lifecycle`, `sdd-teach`, `caveman-explore` / `research`, `brainstorming`, `grilling`, `prototype` (+ `product-marketing`) | `CODEBASE.md` (brownfield), `INTENT.md` + **Gate 1** |
| **Plan** | Stage 2 | `writing-plans`, `codebase-design`, `domain-modeling`, `writing-for-agents`, `migration`, `supabase-postgres-best-practices` (+ `design-taste-frontend`, `frontend-design`, `vercel-composition-patterns`, `antislop*`, `figma-*`) | `UNITS.md`, `DESIGN.md` / `MODEL_SPEC.md`, `AGENTS.md` + **Gate 2** |
| **Build** | Stage 3a | `ponytail`, `tdd` / `test-driven-development`, `executing-plans`, `lean-build`, `vercel-react-best-practices`, `supabase-postgres-best-practices`, `systematic-debugging` / `diagnosing-bugs` | Minimal 1:1 Bolt code + tests |
| **Verify** | Stage 3b | `verification-before-completion`, `playwright-cli`, `web-design-guidelines`, `antislop*`, `security-audit`, `scripts/validate-vault.py` | Fresh test/build/screenshot/eval evidence in `UNITS.md` |
| **Review** | Stage 3c | `code-review` (Standards + Spec), `requesting-code-review`, `vercel-react-best-practices`, `web-design-guidelines`, `supabase-postgres-best-practices`, `finishing-a-development-branch`, `pr` | Clean diff, resolved review findings, ready PR/branch |
| **Ship** | Stage 4 | `sdd-lifecycle` (`production.md`), `security-audit`, `wizard`, `pr` (+ `launch`, `marketing-loops`, `/retro`) | `RELEASE.md` + **Gate 3** + post-deploy smoke test |

---

## 1. Bundled Core SDD Skills

| Skill | Stage | Purpose |
| --- | --- | --- |
| `sdd-lifecycle` | All stages | Main 5-stage SDD orchestrator and track selector |
| `sdd-teach` | All stages and Escape Hatch | Complete SDD explanation, decision brief, root-cause walkthrough, and verification-evidence guide (`references/explanation-formats.md`) |
| `ponytail` | Stage 3 (Bolts) | Choose the smallest change that reuses existing code/deps and satisfies every approved AC |
| `playwright-cli` | Stage 3 (Bolts) | Browser automation, responsive screenshots, and live web UI verification |

---

## 2. Engineering, Architecture, UI, Quality & Ops Skills

### Stage 0 · Ground (Codebase Orientation & Baseline)
| Skill | Mode | When to use |
| --- | --- | --- |
| `caveman-explore` | Model-invoked | Fast read-only repo orientation and cross-file localization (`path:line` citations) |
| `research` | Model-invoked | Investigate primary docs, APIs, or external specs via background research agent |
| `investigate-first` | Model-invoked | Diagnose unknown root causes, intermittent behavior, or performance regressions before editing |
| `cavecrew` | Model-invoked | Delegate focused investigation/edits/reviews to compressed subagents to preserve context |
| `improve-codebase-architecture` | User-invoked | Scan a brownfield repo for deep-module refactoring opportunities before planning |
| `setup-matt-pocock-skills` | User-invoked | One-time repo setup for issue tracker, triage labels, `GLOSSARY.md`, and `docs/adr/` |

### Stage 1 · Intent (Discovery, Framing & Stress-Testing)
| Skill | Mode | When to use |
| --- | --- | --- |
| `brainstorming` | Model-invoked | Explore requirements, user outcomes, and creative options before locking `INTENT.md` |
| `grilling` | Model-invoked | Relentlessly stress-test assumptions, trade-offs, and edge cases in a plan or idea |
| `prototype` | Model-invoked | Build a throwaway prototype when state logic or UI behavior must be seen to decide |
| `grill-me` | User-invoked | Interactive interview to sharpen an idea/plan without writing repo docs |
| `grill-with-docs` | User-invoked | Interactive interview that also updates `GLOSSARY.md` and ADRs |
| `wayfinder` | User-invoked | Map huge multi-session ambiguous efforts as decision tickets on the issue tracker |
| `to-questionnaire` | User-invoked | Turn unresolved stakeholder decisions into a structured questionnaire |
| `loop-me` | User-invoked | Grill requirements for repeatable workspace workflows |
| `triage` | User-invoked | Categorize and prepare incoming issues/PRs into agent-ready briefs |
| `ask-matt` | User-invoked | Choose the right Matt Pocock skill/flow for the current situation |
| `wait-what` | User-invoked | Stop and re-pitch when the last explanation or direction did not land |

### Stage 2 · Units, Specs, Architecture & UI Design System
| Skill | Mode | When to use |
| --- | --- | --- |
| `writing-plans` | Model-invoked | Structure multi-step implementation plans and Bolt ordering in `UNITS.md` |
| `codebase-design` | Model-invoked | Design deep modules, clean seams, and testable AI-navigable interfaces |
| `domain-modeling` | Model-invoked | Align ubiquitous language (`GLOSSARY.md`), bounded contexts, and ADRs |
| `writing-for-agents` | Model-invoked | Author crisp, predictable `AGENTS.md`, `CLAUDE.md`, and vault pointers |
| `migration` | Model-invoked | Plan reversible, compatibility-safe schema, data, API, or dependency transitions |
| `supabase-postgres-best-practices` | Model-invoked | Official Supabase/Postgres rules for schema design, RLS security, indexing, pooling, and query plans |
| `perfect-docs` | Model-invoked | Structure or audit library/product documentation sites against real code |
| `design-taste-frontend` (`taste-skill`) | Model-invoked | High-craft company/product web UI architecture and visual polish |
| `frontend-design` | Model-invoked | Anthropic's distinctive frontend aesthetic, typography, color theme, and motion direction |
| `vercel-composition-patterns` | Model-invoked | Scalable React component composition (compound components, avoiding boolean-prop soup) |
| `antislop` | Model-invoked | Core anti-slop UI/copy/comment quality gate |
| `antislop-ui` | Model-invoked | Visual system, layout, color, components, motion, and page performance |
| `antislop-human` | Model-invoked | Accessibility, contrast checker, keyboard navigation, focus, and real-user states |
| `antislop-layoutmobile` | Model-invoked | Responsive mobile-to-desktop reflow, grids, overflow, and tap targets |
| `antislop-copywriting` | Model-invoked | Interface headlines, tone, CTAs, and anti-AI-writing copy checks |
| `antislop-code` | Model-invoked | Remove generic AI-slop code comments while keeping high-value explanations |
| `antislop-pixel` | Model-invoked | 1:1 UI reproduction or measured `DESIGN.md` extraction from screenshots/recordings |
| `figma-*` | Model-invoked | Design-to-code, Figma library/design generation, motion, shaders, and diagrams when Figma is used |
| `to-spec` | User-invoked | Synthesize an aligned conversation directly into a published spec |
| `to-tickets` | User-invoked | Split a spec/plan into tracer-bullet tickets with explicit blocking edges |
| `setup-ts-deep-modules` | User-invoked | Wire `dependency-cruiser` to enforce deep TypeScript module boundaries |
| `software-factory` | User-invoked | Design multi-task software factory workflows and plugged-in services |

### Stage 3 · Bolts (Implementation, Debugging, Refactoring & Verification)
| Skill | Mode | When to use |
| --- | --- | --- |
| `executing-plans` | Model-invoked | Execute approved Bolt plans inline with disciplined checkpoints |
| `vercel-react-best-practices` | Model-invoked | Vercel's 40+ React/Next.js performance rules (async waterfalls, bundle size, SSR, re-renders) |
| `web-design-guidelines` | Model-invoked | Vercel's 100+ Web Interface Guidelines audit (WCAG accessibility, semantic HTML, focus/UX) |
| `lean-build` | Model-invoked | Guard high-overbuilding-risk features with repository reuse and strict stop conditions |
| `subagent-driven-development` | Model-invoked | Execute independent Bolt tasks via subagents within the current session |
| `dispatching-parallel-agents` | Model-invoked | Fan out 2+ independent, non-overlapping tasks in parallel |
| `using-git-worktrees` | Model-invoked | Isolate feature/Bolt work in dedicated git worktrees |
| `tdd` | Model-invoked | Vertical-slice red-green-refactor test-first implementation |
| `test-driven-development` | Model-invoked | Strict test-first discipline before writing production code |
| `systematic-debugging` | Model-invoked | Root-cause debugging workflow before proposing any bugfix |
| `diagnosing-bugs` | Model-invoked | Structured diagnosis loop for hard bugs and performance regressions |
| `surgical-patch` | Model-invoked | Narrowest-layer bugfix or small behavior change with regression proof |
| `safe-refactor` | Model-invoked | Behavior-preserving extraction, cleanup, or ownership moves bracketed by checks |
| `migrate-to-shoehorn` | Model-invoked | Replace TypeScript `as` assertions in tests with `@total-typescript/shoehorn` |
| `code-review` | Model-invoked | Two-axis diff review (Standards + Spec) via parallel subagents |
| `requesting-code-review` | Model-invoked | Pre-merge / post-Bolt review verification against requirements |
| `receiving-code-review` | Model-invoked | Evaluate and verify code review feedback with technical rigor before applying |
| `caveman-review` | Model-invoked | Compressed one-line-per-finding diff/PR review |
| `security-audit` | Model-invoked | Targeted security checks (auth, inputs, secrets, permissions, prompt/data boundaries) |
| `verification-before-completion` | Model-invoked | Fresh command/test/screenshot evidence required before any completion claim |
| `verify-and-stop` | Model-invoked | Validation-only last-mile proof that existing work meets acceptance criteria |
| `finishing-a-development-branch` | Model-invoked | Decide clean branch integration (merge, PR, or cleanup) after all checks pass |
| `pr` | Model-invoked | Write concise, evidence-backed PR bodies with minimal visuals and door classification |
| `caveman-commit` | Model-invoked | Compressed Conventional Commits messages focused on intent |
| `setup-pre-commit` | Model-invoked | Configure Husky + lint-staged + typecheck + test pre-commit hooks |
| `git-guardrails-claude-code` | Model-invoked | Install Claude Code hooks blocking destructive git commands |
| `implement` | User-invoked | Implement a single spec or ticket end-to-end with TDD and review |
| `implement-spec` | User-invoked | Orchestrate parallel subagents across a ticket dependency graph onto an integration branch |
| `chief-of-staff` | User-invoked | Delegate work to fresh subagents and capture learnings in a dated wiki |

### Stage 4 · Production Release, Handoff & Retrospective
| Skill | Mode | When to use |
| --- | --- | --- |
| `wizard` | Model-invoked | Generate an interactive bash wizard for human-only infra, secret, or cutover steps |
| `security-audit` | Model-invoked | Full pre-release security audit and secret/permission verification |
| `verification-before-completion` | Model-invoked | Verify migrations, release checks, and post-deploy smoke tests with fresh evidence |
| `pr` | Model-invoked | Document release PRs with rollback notes and before/after evidence |
| `handoff` | User-invoked | Compact current session state into a clean handoff doc for the next agent |
| `claude-handoff` | User-invoked | Hand off the active conversation directly to a fresh background agent |
| `retro` | User-invoked | Run a post-session retrospective to improve repo rules, checks, and agent environment |

### Cross-Cutting: Token Efficiency, Meta-Workflows, Teaching & Writing
| Skill | Mode | When to use |
| --- | --- | --- |
| `caveman` | Model-invoked | Terse low-token communication mode while keeping all technical facts |
| `caveman-compress` | Model-invoked | Compress memory files (`CLAUDE.md`, todo lists) while preserving readable backups |
| `caveman-discover` | Model-invoked | Discover and label LLM workflows in a repo for spend attribution |
| `caveman-evidence-review` | Model-invoked | Review Caveman Cloud cost, Cave Score, latency, error, and routing evidence |
| `caveman-help` | Model-invoked | Quick reference for Caveman skills and commands |
| `caveman-learn` | Model-invoked | Act on token-sink reports and apply cost-lowering edits with consent |
| `caveman-manage` | Model-invoked | Manage Caveman Cloud experiment lifecycle safely |
| `caveman-optimize` | Model-invoked | Evaluate Caveman optimization candidates with paired baseline runs |
| `caveman-setup` | Model-invoked | Wire a repo through the Caveman Cloud gateway for LLM spend observability |
| `caveman-stats` | Model-invoked | Inspect session output and cache-read token usage |
| `megacave` / `ultracave` | User-invoked | Maximum-compression Caveman modes |
| `using-superpowers` | Model-invoked | Skill discovery and invocation discipline |
| `diagnosing-superpowers` | Model-invoked | Diagnose why a workflow/superpowers session stumbled or ran long |
| `writing-skills` | Model-invoked | Author, edit, and verify reusable agent skills |
| `find-skills` | Model-invoked | Discover and install new skills for uncovered workflows |
| `scaffold-exercises` | Model-invoked | Scaffold course exercise sections with problems, solutions, and explainers |
| `writing-fragments` / `writing-beats` / `writing-shape` | User-invoked | Explore raw fragments, assemble narrative beats, and shape long-form articles |
| `teach` | User-invoked | Multi-session stateful learning workspace (`MISSION.md`, `RESOURCES.md`, HTML lessons, `learning-records`, `assets/`) |

### Design Craft, Visual Audit & Critique Track (Stage 2–3 UI / Design QA)
Optional specialized visual craft and critique skills (load only the specific lens needed during `DESIGN.md` design reviews or Stage 3 UI QA):

| Focus Area | Skills |
| --- | --- |
| **Visual Foundations & Systems** | `color-systems`, `type-systems`, `type-selection`, `type-as-signal`, `spatial-rhythm`, `hierarchy-principles`, `motion-design`, `timing-feedback`, `flow-patterns`, `library-architecture`, `system-deconstruction` |
| **Audits & Critique** | `visual-audit`, `absence-audit`, `design-critique`, `written-critique`, `screenshot-surgery`, `quality-checklist`, `craft-signals`, `detail-observation`, `critique-vocabulary`, `principle-tagging` |
| **Design Judgement & Trade-offs** | `design-rationale`, `design-ranking`, `decision-tracing`, `tradeoff-assessment`, `constraint-evaluation`, `audience-translation`, `version-archaeology` |
| **Taste & Continuous Practice** | `taste-as-strategy`, `taste-gap`, `taste-vs-trends`, `teaching-taste`, `cross-domain-seeing`, `cross-pollination`, `consumption-discipline`, `daily-routines`, `field-notes`, `learning-by-making`, `self-assessment` |

---

## 3. Marketing, CRO, SEO & Go-To-Market Track (`coreyhaines31/marketingskills`)

Load only when a project involves product positioning, landing/pricing pages, SEO/AI search, conversion optimization, analytics, or go-to-market launch. All 53 skills are **model-invoked**.

### Foundation (Run First on Any Marketing/GTM Scope)
| Skill | Stage | Purpose |
| --- | --- | --- |
| `product-marketing` | Stage 0 / 1 | Create/update `.agents/product-marketing.md` (ICP, positioning, competitors, voice) read by all other marketing skills |

### Stage 1 · Intent, Market Research, Positioning & Monetization
| Skill | Purpose |
| --- | --- |
| `customer-research` | Interviews, surveys, VOC synthesis, JTBD, review/Reddit mining |
| `competitor-profiling` | Dated competitor profiles separating observed facts from inference |
| `reverse-engineer-marketing` | Dated log of how a rival grew, funnel comparison, and actionable plays |
| `marketing-plan` | Full GTM / AARRR plan sequenced to fixed team, channels, and budget |
| `marketing-ideas` | Growth tactics and channel ideas for lean software products |
| `marketing-council` | Multi-perspective expert review board grounded in documented frameworks |
| `marketing-psychology` | Buyer behavior, mental models, anchoring, social proof, ethical framing |
| `pricing` | Packaging, tiers, value metrics, per-seat vs usage, trials, price changes |
| `offers` | Value stacking, guarantees, bonuses, payment plans, and upsells |

### Stage 2 · Units, Site Architecture, Copy & Conversion Design
| Skill | Purpose |
| --- | --- |
| `site-architecture` | Page hierarchy, navigation, URL structure, internal linking, site migrations |
| `competitors` | Fair comparison and alternative pages (`X vs Y`, `X alternative`) |
| `programmatic-seo` | Template-and-data SEO pages at scale without thin content |
| `free-tools` | Interactive calculators, graders, and generators for leads, SEO, and links |
| `lead-magnets` | Checklists, templates, gated guides, and content upgrades |
| `copywriting` | Homepage, landing, pricing, and feature copy without AI tells |
| `copy-editing` | Targeted editing, tightening, and AI-tell removal on existing copy |
| `content-strategy` | Topic clusters, editorial calendars, and search-tied content roadmaps |
| `image` | Strategy and production for marketing heroes, OG images, banners, and mockups |
| `video` | Product demos, AI-generated video, and programmatic Remotion video workflows |
| `cro` | Page and form conversion audits (landing pages, pricing pages, lead forms) |
| `signup` | Registration, SSO, and trial-start drop-off reduction |
| `onboarding` | First-run experience, aha moments, checklists, empty states, time-to-value |
| `popups` | Exit intent, sticky bars, slide-ins, and trigger timing |
| `paywalls` | In-app upgrade screens, feature gates, trial-expired, and mobile paywalls |
| `churn-prevention` | Cancellation flows, exit surveys, save offers, and failed-payment dunning |
| `referrals` | Refer-a-friend loops, affiliate commissions, badges, and review campaigns |

### Stage 3 · Bolts (Technical SEO, Tracking, Experiments & Lifecycle Plumbing)
| Skill | Purpose |
| --- | --- |
| `seo-audit` | Technical SEO, crawlability/indexing, Core Web Vitals, canonicals, and on-page fixes |
| `schema` | JSON-LD structured data validation and rich-result eligibility |
| `ai-seo` | AEO / GEO / AI citation visibility and agent-readable pages |
| `aso` | App Store and Google Play title, keywords, screenshots, and listing optimization |
| `analytics` | Tracking plans, GA4/GTM/Mixpanel/PostHog event schemas, and UTM hygiene |
| `conversion-tracking` | Pixels, CAPI, Enhanced Conversions, and verified post-success conversion firing |
| `attribution` | Channel revenue attribution, MMM, holdout/incrementality, dark-social tracking |
| `ab-testing` | Experiment hypotheses, sample size, duration, significance, and stop decisions |
| `emails` | Automated welcome, onboarding, nurture, and win-back email sequences |
| `sms` | SMS/MMS/WhatsApp lifecycle messaging and compliance (TCPA, A2P 10DLC) |
| `revops` | Lifecycle stages, MQL/SQL scoring, lead routing, and CRM automation |

### Stage 4 · Release, Launch, Acquisition & Post-Launch Loops
| Skill | Purpose |
| --- | --- |
| `launch` | Product/feature launch plans, Product Hunt, waitlists, beta, and release notes |
| `directory-submissions` | SaaS, AI, MCP, and review directory submissions and tracking |
| `public-relations` | Press pitches, releases, op-eds, podcast prep, and crisis comms |
| `events` | Webinars, conferences, booths, meetups, and pipeline follow-up |
| `co-marketing` | Integration partners, cross-promotion, co-branded content, and joint webinars |
| `ads` | Paid acquisition strategy and campaign diagnosis (Google, Meta, LinkedIn) |
| `ad-creative` | Headlines, hooks, variations, and fatigue refreshes for paid channels |
| `social` | Organic posts, threads, carousels, and build-in-public calendars |
| `cold-email` | B2B outbound cadences, secondary sending domains, and deliverability hygiene |
| `prospecting` | Buying signals, compliant account research, and verified prospect lists |
| `sales-enablement` | Decks, one-pagers, battle cards, demo scripts, and objection handling |
| `influencer-marketing` | Creator vetting, UGC briefs, sponsorships, contracts, and FTC disclosure |
| `community-marketing` | Discord/Slack/forum community strategy and member participation |
| `link-building` | Link gaps, unlinked mentions, broken-link outreach, and safe placement rules |
| `marketing-loops` | Recurring automated marketing checks (SEO/ads/churn/outbound cadence and stop rules) |
