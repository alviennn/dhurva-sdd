# Designing a UI system

Use this during Stage 2 for work with a human-facing interface. Maintain the decisions in the project's root `DESIGN.md`. Link an existing library, component catalog, or theme source wherever it already owns a decision. For a small change, document the affected roles and components. For a new product or redesign, work through the sections below using a representative screen to exercise the system.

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
## Users, critical tasks, and design principles
## Existing sources, supported platforms, themes, and languages
## Semantic tokens and their implementation
| Role | Value or source by mode | Usage | Checked pairing |
| --- | --- | --- | --- |
## Components and patterns
| Component / source | Variants and states | Input and accessibility | Consumers |
| --- | --- | --- | --- |
## Screens and acceptance
| Screen ID | Route or destination | Task / AC | Spec or frame | Verified build |
| --- | --- | --- | --- | --- |
## Decisions, exceptions, and unresolved checks
```

Use [the screen guide](./ui-screens.md) to turn these decisions into a navigable flow.
