# SDD Track: Mobile Applications (iOS / Android / Flutter / React Native)

Load this track during **Stage 2 (Units & Design)** and **Stage 3 (Bolts)** for native or cross-platform mobile apps.

## 1. Architecture & Platform Checklist (Stage 2)
- **Targets & Minimum OS:** Lock minimum iOS/Android SDK versions, phone vs tablet orientation support, and native bridge/plugin dependencies.
- **Navigation & Deep Linking:** Define tab/stack/modal hierarchy, universal links / app links, and cold-start vs warm-start routing.
- **Offline & Local State:** Specify caching strategy, offline queue/retry, local DB/keychain/Keystore storage, and conflict resolution.
- **Permissions & Privacy:** List every runtime permission (camera, location, notifications, photos, biometrics) with just-in-time rationale and graceful denial fallback.
- **Background & Push:** Define push notification payloads, silent sync, and battery/network-safe background constraints.

## 2. Mobile Design System (`DESIGN.md`)
Use [UI design system](./ui-design-system.md) for shared roles and platform mappings. Apply [screen design](./ui-screens.md) to navigation, keyboard and gesture behavior, safe-area layout, and device evidence.
- **Platform Ergonomics:** Respect iOS HIG and Material 3 idioms (back gesture, bottom sheets, native pickers), safe areas (notch, Dynamic Island, home indicator), and keyboard avoidance.
- **Touch & Readability:** Touch targets `>=44pt` (iOS) / `>=48dp` (Android), WCAG AA contrast, dynamic font scaling (`TextScaleFactor` / Dynamic Type) without clipping.
- **Full State Coverage:** `loading` (skeleton/shimmer), `empty`, `offline`, `error` (with retry), `permission-denied`, and `pull-to-refresh`.

## 3. Bolt Verification Gates (Stage 3)
1. **Build & Static Analysis:** Clean debug/release compilation, linter/analyzer, and typecheck for each supported target platform.
2. **Tests:** Unit tests for state/domain logic, widget/component tests, and E2E smoke flows (onboarding, auth, core task, offline recovery).
3. **Device / Emulator QA:** Verify on small and large screen viewports, light/dark mode (if supported), keyboard open/close, rotation/safe-area insets, and cold restart.
4. **Performance & Security:** Frame timing measured against the agreed device and refresh-rate budget, memory/image caching hygiene, secrets kept off-device (never hardcoded in APK/IPA), secure token storage (Keychain/EncryptedSharedPreferences), certificate/API TLS enforcement.
5. **Store Readiness (for Stage 4):** App icons/splash screens, privacy nutrition labels / Data Safety form, signed release build (`.aab` / `.ipa`), crash reporting (Crashlytics/Sentry), and staged rollout / OTA rollback plan.

Select device, assistive-technology, and security checks from the [platform and MASVS references](./standards.md).
