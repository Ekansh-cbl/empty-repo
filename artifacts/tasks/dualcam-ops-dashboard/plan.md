# Implementation Plan: DualCam Ops Dashboard

## Overview
Build a FastAPI-based internal dashboard that matches the provided sitemap and dark-tech Hifi designs. The app will expose six routes — Overview, Registration, Cameras, Anonymous IDs, Training, and Settings — using a shared responsive shell, seeded in-memory operational data, and a working 5-image registration submission flow.

## Architecture Decisions
- Use FastAPI + Jinja2 templates so each sitemap page can share one layout while still matching the per-page Hifi compositions.
- Keep data in an in-memory state module for now so the dashboard is functional without external services, while still supporting realistic metrics and submission history.
- Use the existing Hifi as the source of truth for navigation, section order, and visual hierarchy, and keep the Tailwind CDN approach for parity with the mockups.
- Add a focused test suite around route rendering and form submission so the build remains safe as the dashboard grows.

## Task List

### Phase 1: Project Foundation
- [ ] Task 1: Scaffold the FastAPI project structure, dependency files, and shared template/layout system.
- [ ] Task 2: Add the reusable dark-tech base shell, responsive navigation, and page metadata aligned with the design system.

### Checkpoint: Foundation
- [ ] App starts locally, shared layout renders, and all routes are wired.

### Phase 2: Page Implementation
- [ ] Task 3: Implement the Overview, Cameras, Anonymous IDs, Training, and Settings pages with their Hifi content and seeded in-memory data.
- [ ] Task 4: Implement the Registration page with the 5-image capture workflow, subject metadata form, and submission history behavior.

### Checkpoint: Core Feature Set
- [ ] All sitemap pages render correctly and the registration flow can submit data end-to-end.

### Phase 3: Verification and Polish
- [ ] Task 5: Add and run tests for route rendering and registration submission, then fix any issues surfaced by the suite.
- [ ] Task 6: Validate the app manually in a browser, verify console/network health, and polish any responsive or content mismatches from the Hifi.

### Checkpoint: Complete
- [ ] All acceptance criteria met.
- [ ] Tests, build, and browser validation all pass.
- [ ] Ready for review.

## Risks and Mitigations
| Risk | Impact | Mitigation |
|------|--------|------------|
| Hifi content drifts from the implemented pages | Medium | Use the provided mockups as direct content and section-order references for each page. |
| In-memory state resets on restart | Low | Treat it as a demo implementation and keep the data layer isolated for future persistence. |
| Static Tailwind CDN dependencies fail offline | Low | Keep structure and semantics clean so styling can be swapped locally later if needed. |
| Registration workflow requirements are ambiguous | Medium | Implement a clear 5-image upload/slot flow and preserve submission history in memory. |

## Open Questions
- Should the registration workflow eventually connect to real camera capture hardware, or remain a dashboard-only prototype for now?
- Do you want the first delivery to prioritize perfect visual fidelity, or should I optimize for working behavior plus close visual match?
