# Designing a UI system

Before Gate 2 on a new UI or major redesign, show one primary flow with realistic content and error recovery. Start with user references and local assets. When helpful, consult [VoltAgent](https://github.com/VoltAgent/awesome-design-md) for one pattern and record what you used and excluded. Keep an offline path. Never replace the project's DESIGN.md with a reference.

Summarize visual priorities, density, typography, spacing and project-specific anti-patterns in DESIGN.md. Provide viewable local previews at target sizes. Use workflow.py preview --surface web with --file DESIGN.md, --desktop, --mobile and --recovery paths. For native mobile omit desktop and use --surface native. A responsive prototype may cover multiple roles. The command checks presence only. Open the previews and record hierarchy, contrast, focus, reflow, recovery and pending interactions before requesting approval. Use focused visual checks for small tweaks and skip visual review for CLI-only changes.

Use this during Stage 2 for work with a human-facing interface. Maintain the decisions in the project's root `DESIGN.md`. Link an existing library, component catalog, or theme source wherever it already owns a decision. For a small change, document the affected roles and components. For a new product or redesign, work through the sections below using a representative screen to exercise the system.

## Required design system contents

Organize the design system by elements and variables, not by phone/tablet editions. A complete system must cover the following contents in `DESIGN.md` or linked canonical catalogs. Small changes update the affected entries without rebuilding the whole catalog. Keep existing screen and responsive-behavior checks.

| Section | Required contents |
| --- | --- |
| 01 Sampul | Product/system name, version, owner, date, scope, and contents index. |
| 02 Warna | Primitive palette, semantic roles, theme values, foreground/background pairs, and measured contrast ratios with results. |
| 03 Tipografi | Font families and fallbacks, weights (including Medium when used), sizes, line heights, tracking, and usage examples. |
| 04 Layout | Spacing, grid, columns, gutters, padding, width constraints, alignment, density, responsive rules, radius, borders, elevation, and layering. |
| 05 Ikon (44 ikon) | A catalog of 44 distinct named icons with previews, purpose, asset/library source, grid, size, stroke/fill, alignment, color roles, and accessible-label rules. Do not count size or state variants as distinct icons. |
| 06 Copywriting | Voice, tone, terminology, capitalization, labels, action verbs, hints, validation, empty/loading/success/error messages, recovery instructions, and localization examples. |
| 07 Button & aksi | Primary, secondary, tertiary, destructive, link, and icon actions; sizes, icon placement, hierarchy, loading, disabled behavior, and duplicate-activation prevention. |
| 08 Form | Input, Dropdown, Checkbox, Radio, Option Card, Toggle, Baris Toggle, Terisi Otomatis, Input OTP, Kamera KTP, Kepala/Navigasi Formulir, and other required field patterns. Include labels, hints, validation, required/optional rules, autofill, masking, focus, and retained input. For capture flows include permission denial, preview, retake, and failure recovery. |
| 09 Menu & kartu | Menu items, groups, separators, selection, card anatomy, content/action slots, interactive variants, overflow, and empty content. |
| 10 Status & identitas | Badges, tags, alerts, progress, avatars, identity labels, semantic status mapping, and non-color status cues. |
| 11 Navigasi | Navigation items, tabs, breadcrumbs, pagination, and Stepper; current/completed/error states, transitions, Back behavior, and keyboard/focus rules. |
| 12 Overlay | Dialog, Sheet, DatePicker, and LoadingOverlay; opening, dismissal, focus containment/return, backdrop, stacking, scroll ownership, validation, and interrupted operations. |
| 13 Panduan UX | General interaction guidance, action hierarchy, feedback, accessibility, input methods, error prevention, recovery, and content resilience without device-specific editions. |
| 14 Referensi Gaya | Source links/assets, the specific decision each reference informs, adopted and excluded traits, and source version or access date. |
| 15 Taksonomi Data | Domain terms, entity/field labels, categories, status vocabulary, data types, date/number/currency/unit formatting, and distinctions between missing, empty, and zero values. |
| 16 Variabel & token | Central registry of primitive, semantic, and component variables: names, types, values, units, aliases, modes, consumers, and implementation sources. Include motion duration/easing and reduced-motion rules where used. |
| 17 Skala huruf per peran | Map display, heading, body, label, caption, button, and numeric roles to typography tokens; record size, weight, line height, tracking, and scaling behavior per role. |
| 18 Identitas aplikasi | Application name, logo/wordmark, app icon, brand assets, clear space, minimum size, backgrounds, and permitted/prohibited usage. |

Document the actual values and examples, not headings alone. Each element must reference its variables and the component contract below, including anatomy, variants, sizes, states, interactions, accessibility, and recovery. Each variable must resolve to a concrete value or an existing canonical source; mark unresolved values as `UNVERIFIED` rather than inventing them. If an element does not apply to the product, retain its catalog entry with a reason and resolve the exception at Gate 2.

At Gate 2, review coverage of every section, count the 44 distinct icon entries, check variable aliases and consumers, and record missing values or states as unresolved checks. A screenshot or a list of component names alone is insufficient evidence of a complete system.

## 1. Establish the design brief

- Identify the primary user, task, frequency of use, device, input method, and environment. A dispatcher scanning exceptions needs different density and emphasis from a customer making a first booking.
- Record the brand assets available, supported languages, platform conventions, and constraints on fonts and imagery. Use references to explain a specific decision, such as how a dense table distinguishes totals from editable values.
- Translate the brief into observable principles. For example, “support fast triage” means the queue shows severity, age, and next action in reading order. Decide how a reviewer will recognize success.
- For a new visual direction, test it on the hardest real content: a long title, a dense result set, and a recoverable failure. Resolve consequential choices at the existing design gate.

## 2. Inventory an existing product

Trace a representative flow in the running product and inspect the files that implement it. Record theme entry points, CSS variables or platform styles, shared components, local overrides, icon sources, and supported modes. Compare what ships with the design library. Label discrepancies and record which source the team chooses for this change.

| Existing item | Used by | Decision | Compatibility check |
| --- | --- | --- | --- |
| Shared amount field | Checkout and refunds | Extend with an optional hint | Both screens retain their label, error announcement, and amount formatting |

For a replacement, identify consumers, map old roles or props to new ones, migrate a representative screen, and compare both versions with the same data. Retire the old role after checking remaining consumers.

## 3. Build foundations and tokens

Use the project's naming and unit conventions. Connect raw values to semantic roles. Introduce component-specific tokens where a component needs an independent contract. Keep theme values at the semantic layer so a screen can render each supported mode through the same roles.

| Foundation | Decisions to record | Verification |
| --- | --- | --- |
| Color | Canvas, surface, text, link, border, focus, selection, action, and feedback roles. Pair foreground and background for every supported theme. | Check rendered contrast, including tinted surfaces and overlays. Pair meaning with text, shape, or icon where color carries status. |
| Typography | Roles for display, heading, body, label, caption, and numeric data as needed. Specify family/fallback, size, weight, line height, tracking, and scaling. | Test hierarchy with realistic copy, font fallback, large text, long translations, and aligned numeric columns. |
| Space and layout | Spacing scale, control padding, related-field gaps, section gaps, columns, gutters, content width, and density. Define the content constraint that changes the layout. | Test just above and below each transition with the longest supported content. |
| Surfaces | Corner and border scales, elevation, dividers, overlay/backdrop layers, and stacking order. | Inspect nesting, clipped focus rings, clipped shadows, menus in dialogs, and sticky regions. |
| Iconography and imagery | Grid, optical alignment, stroke or fill, icon sizes, asset source/rights, crop rules, and decorative versus informative use. | Check legibility at actual size, accessible names for icon controls, meaningful alternatives, and missing-image fallback. |
| Motion | Trigger, purpose, duration, easing, interruption, and reduced-motion behavior for feedback and navigation. | Operate controls rapidly, interrupt transitions, and repeat the task with reduced motion. |
| Data visualization | Units, rounding, category order, series colors, labels, missing data, and textual equivalents. | Distinguish zero from missing values and expose values without requiring hover or color perception. |

Example mapping for one focus indicator: primitive `blue.700` → semantic `focus.ring` → the field outline. Record the actual value in the theme source, its alias in DESIGN, and the surfaces against which the ring was checked. Native implementations can map that role to a platform-provided focus treatment.

## 4. Specify components as behavior

Start with what the first flow uses. Group repeated components into task patterns such as search/filter/results, form/validation/submit, or list/detail. Before adding a variant, identify a consumer and explain how its semantics differ.

| Contract field | What a designer and implementer should agree on |
| --- | --- |
| Identity | Name, purpose, source path or library instance, intended consumers |
| Anatomy | Named slots, required label, optional icon/helper/action, alignment, text wrapping |
| API | Variants, sizes, defaults, selection/value model, emitted events, invalid combinations |
| States | Applicable combinations of focus, pressed, selected, loading, disabled, read-only, invalid, and success. Define priority when states overlap. |
| Interaction | Pointer, keyboard, touch, screen-reader name/role/value, focus entry/exit, and dismissal |
| Resilience | Long or missing content, delayed response, duplicate activation, retry, and retained user input |
| Evidence | Preview or fixture per meaningful state, rendered example in a real screen, behavior check |

Example: a booking submit control displays “Confirm booking.” During submission, reserve space for progress and suppress duplicate submission at the form boundary. Announce the outcome. A conflict returns the user to slot selection with the other fields preserved. A network failure exposes retry. The screen owns recovery and persistence; the button owns its label, focus treatment, and activation behavior.

## 5. Publish and evolve the system

Document how to consume tokens and components in code. If a design tool is in use, map variables, styles, variants, and component properties to their code equivalents. Include theme, version or revision, component owner where known, and a working reference screen. Record intentional platform differences. When a shared default changes, identify affected screens and rerun their representative fixtures.

### Starter outline for DESIGN.md

```markdown
# Product UI
## 01 Sampul
Include users, critical tasks, principles, existing sources, themes, and languages.
## 02 Warna
## 03 Tipografi
## 04 Layout
## 05 Ikon (44 ikon)
| Icon ID / name | Preview / source | Purpose | Variables | Accessibility |
| --- | --- | --- | --- | --- |
## 06 Copywriting
## 07 Button & aksi
## 08 Form
## 09 Menu & kartu
## 10 Status & identitas
## 11 Navigasi
## 12 Overlay
For each component section, include its full behavior contract and token mapping.
## 13 Panduan UX
## 14 Referensi Gaya
## 15 Taksonomi Data
## 16 Variabel & token
| Name | Type | Value / unit / alias by mode | Usage / consumers | Implementation source |
| --- | --- | --- | --- | --- |
## 17 Skala huruf per peran
## 18 Identitas aplikasi
## Screens and acceptance
| Screen ID | Route or destination | Task / AC | Spec or frame | Verified build |
| --- | --- | --- | --- | --- |
## Decisions, exceptions, and unresolved checks
```

Use [the screen guide](./ui-screens.md) to turn these decisions into a navigable flow.
