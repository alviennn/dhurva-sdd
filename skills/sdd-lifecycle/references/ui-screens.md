# Designing and verifying screens

Use this guide when creating a new flow or changing an existing screen. Keep the screen inventory in DESIGN.md. Larger projects can link their existing specs, prototypes, and component previews from that inventory.

## 1. Map the task before drawing frames

Identify the actor, entry points, prerequisites, available actions, and successful exit. Map alternate paths for cancellation, insufficient permissions, stale data, and retry where relevant. Specify what survives Back, refresh, app restart, and deep linking. Associate each destination with an acceptance criterion and data owner. Include overlays as distinct entries when they introduce a decision or navigation state.

## 2. Move from structure to finished screens

1. **Sketch the flow.** Use real task verbs and domain nouns. Put the user's question, the information needed to answer it, and the next action in reading order. Account for the entry path from a notification or external link as well as in-app navigation.
2. **Wireframe the hardest layout.** Label navigation, content regions, primary and secondary actions, and scroll ownership. Sketch a narrow layout as well as a wide one. Check that the task still works when secondary detail moves behind disclosure.
3. **Populate with representative data.** Include typical, shortest, longest, missing, and permission-limited content. Use synthetic records, plausible dates, units, currencies, counts, and validation messages. Specify truncation and how users can access the full value.
4. **Compose the high-fidelity screen.** Use the selected type roles, spacing, surfaces, and component instances. Establish alignment, grouping, reading order, and hierarchy through actual content. Identify new component needs in the system spec. Include imagery only when it serves the task or visual brief.
5. **Design consequential states.** Draw or implement distinct frames for states that change layout or decisions. Annotate smaller component changes in the contract. Show what the user sees and can do next.
6. **Prototype the critical path.** Connect the entry, primary action, confirmation, and one recovery path. Include Back, dismissal, focus return, and repeated activation. For a simple change, a runnable preview can serve as the prototype.
7. **Review with a task.** Give the reviewer a starting state and goal. Observe whether they can find the action, predict its result, recover from the failure, and recognize completion. Record observed issues against the screen ID and revise the design before handoff.

## 3. Screen specification to copy into DESIGN.md

```markdown
### S-01 · <screen name>
- Task and acceptance ID:
- Entry, prerequisites, roles, and exit:
- Primary action and completion signal:
- Regions in reading order:
- Components, tokens, and data dependencies:
- Layout changes and scroll behavior:
- Keyboard, touch, focus, and announcement behavior:
- Copy, localization, units, and long-content treatment:
- Design frame or preview / implementation route / fixture:

| State and trigger | Visible content and available action | Next state / retained data |
| --- | --- | --- |

| Acceptance ID | Device, input, and fixture | Expected result | Observed evidence |
| --- | --- | --- | --- |
```

## 4. State and interaction review

| Case | Design question |
| --- | --- |
| First use, empty list, filtered zero results | Does the user need to create a record, change filters, or simply understand why the list is empty? Give each cause the appropriate copy and action. |
| Loading, refreshing, partial data | What stays visible and usable? Reserve space for incoming content. Distinguish initial load from background refresh. |
| Invalid input | Show the field, explain the correction, and preserve submitted values. Define when the error appears, how it clears, and how users reach it. |
| Timeout, offline, permission denied | Explain what happened, which data is current, and the available recovery. Verify that retry cannot duplicate the operation. |
| Conflict or stale record | Show what changed and how to refresh, reconcile, or choose again. Preserve unaffected input. |
| Success, cancellation, destructive action | Specify the completion signal, destination, undo or confirmation where applicable, and focus on return. |
| Interruption | Specify draft retention, restored scroll and selection, and what happens when the user resumes via a deep link. |

## 5. Responsive and accessible behavior

- Specify how columns, navigation, filters, tables, and actions rearrange when content stops fitting. For complex tables decide which columns are essential and how to access remaining detail. Check both sides of each transition.
- Define wrapping, min/max widths, sticky elements, zoom, and text enlargement. On mobile check orientation, safe areas, keyboard occlusion, reachability, and system back. Account for right-to-left reading order when supported.
- Verify the task by keyboard and with the relevant assistive technology. Check headings, field labels, reading and focus order, visible focus, dialog focus containment and return, status announcements, and alternatives to gesture-only controls.
- Compare supported themes and reduced-motion behavior. Check actual foreground/background pairings in the rendered states. Record unchecked device or assistive-technology combinations explicitly.

## 6. Design handoff and implementation QA

For a design file, use named screen/state frames, reusable component instances, constraints or auto layout, and prototype links. For a code-first project, use routes or component previews with reproducible fixtures. Record screen IDs, copy, data formatting, assets, interactions, and permissible platform differences in either workflow.

Compare the implementation to the approved design using identical content, viewport, theme, and state. Inspect layout, typography, icons, overflow, and feedback. Exercise the flow separately to verify behavior. Attach a screenshot or recording for visual results and a test result or manual observation for interactions. Record revision, environment, discrepancy, and resolution. A screenshot alone cannot establish focus order or whether retry preserved data.

## Worked screen · Confirm booking

| Item | Example specification |
| --- | --- |
| Goal and entry | S-03, AC-01. User has chosen a slot and entered contact details. Direct entry with a missing slot returns to selection. |
| Structure | Heading, service and local date/time with zone, contact summary with Edit action, Confirm booking. Wide view can place summary alongside details; narrow view keeps the summary before the action. |
| Submitting | Show progress, keep the summary visible, accept one submission, and communicate status to assistive technology. |
| Slot taken | Explain that the slot was booked. Return focus to the availability heading, refresh slots, and retain contact details. |
| Success | Show confirmation reference and booked time. Revisiting confirmation reads the existing booking. |
| Review fixture | A long service name, an international phone number, one available slot, and a second simulated client taking that slot. Exercise success and conflict on a narrow screen and by keyboard. |

Record actual observations in the project's evidence column after running the flow.
