# SDD Track: Website & Web Applications

Load this track during **Stage 2 (Units & Design)** and **Stage 3 (Bolts)** for marketing sites, SaaS apps, e-commerce storefronts, dashboards, and web APIs.

> **Companion Skills (load only what matches the stack):** Stage 2 uses `design-taste-frontend` / `frontend-design` (UI direction), `vercel-composition-patterns` (React component architecture), `supabase-postgres-best-practices` (Postgres/RLS schema design), and `antislop*`. Stage 3 uses `vercel-react-best-practices` (React/Next.js performance), `web-design-guidelines` (100+ Web Interface & WCAG checks), `playwright-cli` (browser flows), and `supabase-postgres-best-practices` (queries/indexes/RLS).

## 1. Architecture & Contract Checklist (Stage 2)
- **Rendering & Routing:** Confirm SSR / SSG / SPA / ISR strategy, route map, auth-guarded routes, and 404/error boundaries.
- **API & Data Contracts:** Lock request/response schemas, pagination/filtering, caching/revalidation, optimistic updates, and error shapes in `UNITS.md`.
- **Browser & Viewport Support:** Define breakpoints (e.g. `375px` mobile, `768px` tablet, `1280px` / `1440px` desktop) and target browsers.
- **SEO & Metadata** *(public sites)*: Semantic headings (`<h1>` once/page), meta title/description, OpenGraph, canonical URLs, `robots.txt`, `sitemap.xml`, structured data.

## 2. Design System & UI Spec (`DESIGN.md`)
For browser interfaces, use [UI design system](./ui-design-system.md) to define or extend the library and [screen design](./ui-screens.md) to produce layouts, prototype flows, and review implementation evidence. API-only changes use the affected contract checks.
- **Tokens & Units:** Color palette (WCAG AA verified with the project's available checker; record measured pairs and ratios: `>=4.5:1` body, `>=3:1` large/UI), typography scale, spacing scale, container max-width, border-radius, elevation, and z-index layers.
- **Component Contracts:** Every interactive component defines `default`, `hover`, `focus-visible`, `active`, `disabled`, `loading`, `empty`, and `error` states.
- **Layout Integrity:** No horizontal overflow on mobile (`375px`), sticky headers compatible with scroll (`overflow-x: clip`, not `hidden`), design target `44x44` CSS pixels where appropriate (assess WCAG 2.2 target-size criteria and exceptions separately), real domain copy (zero Lorem Ipsum / AI slop).
- **Figma Parity (if used):** Mirror Variables, Text Styles, and Desktop + Mobile screens 1:1 with `DESIGN.md`.

## 3. Bolt Verification Gates (Stage 3)
Select the checks applicable to the affected surface. For API-only changes verify contracts, errors, and existing consumers. Browser and visual checks apply to UI changes.
1. **Static checks:** `typecheck`, `lint`, and production `build` pass with zero errors.
2. **Tests:** Unit + integration tests for business logic, API handlers, and critical flows (auth, checkout, forms).
3. **Visual QA:** Real browser screenshots at Desktop (`1440px`) and Mobile (`375px`) verifying layout, contrast, interactive states, and zero console/network errors.
4. **Performance & Accessibility:** Optimized images (`width`/`height`, lazy loading below fold, modern formats), keyboard navigation + visible focus rings, `antislop` audit clean.
5. **Web Security:** Input validation/sanitization, XSS/CSRF protection, strict CORS, HttpOnly/Secure cookies, authz checks on every server endpoint, no client-exposed secrets.

Select applicable [WCAG, OpenAPI and ASVS checks](./standards.md) and record their source versions with the evidence.
