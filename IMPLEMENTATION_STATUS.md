# Implementation status — 3 December 2026

## Implemented on this branch
- Focused academy shell with only two top-level modes: Study and Exam.
- Hebrew RTL, responsive styling, lesson/course navigation.
- Sample physiology lesson and demonstration assessment flow.
- Local browser progress and a basic incorrect-answer review list.
- Interactive 3D anatomy viewer integration using the Écorché GLB model:
  - 634 individually named anatomical meshes (as documented upstream).
  - orbit/drag rotation, pinch/scroll zoom, touch support through OrbitControls.
  - selectable structures and structure labels/metadata.
  - layer filters for muscles and skeleton.
  - structure search and camera reset.
- Attribution and model-license notice in the product blueprint.

## Critical limitations — not production complete
- The anatomy model is a male adult skeleton + muscles. It does not include skin, organs, vessels, nerves, ligaments or a female body. It is an educational visualization, not a diagnostic tool.
- The model is loaded from the upstream GitHub raw host, not vendored in this repository. Production should pin an upstream commit and mirror the asset with its full CC BY-SA 4.0 notices.
- The course list is a curriculum outline, not fully authored lessons. Only the sample unit and a small demo question bank are currently implemented.
- No reviewed, comprehensive question bank or validated mastery engine yet.
- LocalStorage is single-device prototype storage; no account sync, backend, backups or multi-user permissions.
- Coach and trainee applications are not yet implemented as production services.
- No nutrition prescription engine, clinical workflows, billing, messaging or production security.
- GitHub Pages deployment and physical iPhone QA have not been verified from this branch.

## Next release gates
1. Pin and vendor the anatomy model, structure metadata, attribution and source license; test load, picking, layers and iPhone performance.
2. Build a content schema and author the full core curriculum unit-by-unit, including objectives, prerequisites, teaching, examples, diagrams, case studies, retrieval questions and references.
3. Ingest the user's Campus Shiyalim materials and explicitly map overlap vs advanced extension.
4. Build a reviewed assessment bank, error taxonomy, mastery state machine and tested spaced-retrieval scheduler.
5. Replace single-file architecture with maintainable app modules and automated tests.
6. Build secure backend, identity, role-based access and consent.
7. Build Coach workspace and Hybrid Beast trainee app on the shared data model.
8. Complete privacy, security, accessibility, performance and professional-scope review before public launch.
