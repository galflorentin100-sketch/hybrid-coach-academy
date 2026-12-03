# Implementation status — 3 December 2026

## Implemented on this branch
- Exactly three primary user modes: Study, Exam, and Anatomy Lab; the Study course list no longer repeats the anatomy-lab shortcut.
- Focused academy shell with exactly three top-level modes: Study, Exam, and Anatomy Lab.
- Hebrew RTL, responsive styling, lesson/course navigation.
- Sixteen authored exercise-physiology units covering homeostasis, cell transport, energy expenditure (BMR/TEF/NEAT/EAT), obesity physiology and weight-loss adaptation, energy systems, VO₂/steady state, thresholds/EPOC, cardiovascular and respiratory systems, thermoregulation, fatigue, endurance adaptations, ATP-PCr, glycolysis, oxidative metabolism and applied programming. Selected units cite the uploaded Campus Shiyalim PDF by page range.
- Ten authored strength-science units covering neuromuscular adaptation, hypertrophy, programming variables, power/plyometrics, exercise selection, maximal/relative strength, rep ranges/RIR, strength program design, load/recovery and hybrid application.
- Eight authored endurance/running units covering aerobic base, intensity zones, running economy, intervals/tempo, long runs, 5K-to-marathon planning, field/lab testing and load monitoring.
- Dynamic lesson and exam loading for ten authored courses: physiology, training science, biomechanics, strength, endurance, hybrid sport, coaching, sports nutrition, research literacy and functional/field/combat conditioning.
- Current authored content inventory: 81 learning units, 231 retrieval questions and 517 explanatory sections across ten courses.
- Dynamic lesson renderer for authored units; remaining curriculum entries are explicitly shown as outlines rather than falsely presented as complete lessons.
- Subject-specific exams draw from authored course question banks; the mixed exam combines all authored banks. Unit practice is optional from the lesson flow; completing a lesson does not force a quiz. Unit mastery can still be assessed through the optional retrieval quiz.
- Local browser progress and an active spaced-retrieval review notebook: answered questions are stored with their prompt/options/answer/explanation, scheduled at 1/3/7/14/30-day intervals after successful recall, and wrong answers return the next day. Due questions can be launched as a dedicated review session.
- Interactive 3D anatomy and kinematics use the same single Écorché GLB model and shared Three.js scene; heuristic pivots articulate the selected mesh for schematic movement teaching.
- Simplified the anatomy lab controls: camera view and visible anatomical layers are selected from two dropdowns; movement preset is one dropdown with one playback toggle.
- Expanded the anatomy profile catalog with the four rotator cuff muscles, Teres major, Pectoralis minor, Vastus medialis/intermedius, Adductor magnus, Tibialis posterior, Fibularis brevis and Popliteus. Linked rotator-cuff profiles to overhead-press analysis.
- Interactive 3D anatomy viewer integration using the Écorché GLB model:
  - 634 individually named anatomical meshes (as documented upstream).
  - orbit/drag rotation, pinch/scroll zoom, touch support through OrbitControls.
  - selectable structures and structure labels/metadata.
  - layer filters for muscles and skeleton.
  - structure search and camera reset.
- Attribution and model-license notice in the product blueprint.

## Evidence and content quality policy
- Do not treat YouTube popularity or search ranking as evidence quality. Prefer peer-reviewed systematic reviews/meta-analyses, consensus statements, official sport rulebooks, and recognized professional textbooks; use practitioner videos for demonstrations, not as the sole authority for physiological claims.
- Every authored unit should distinguish established findings, uncertain evidence, practical coaching interpretation, and official rules that may change by season.
- Curated references are starting points, not an exhaustive literature review or permission to reproduce copyrighted course/video material.

## Critical limitations — not production complete
- The anatomy model is a male adult skeleton + muscles. It does not include skin, organs, vessels, nerves, ligaments or a female body. It is an educational visualization, not a diagnostic tool.
- The model is loaded from jsDelivr with a GitHub raw fallback; it is not vendored in this repository. Production should pin an upstream commit and mirror the asset with its full CC BY-SA 4.0 notices.
- Kinematic pivots are schematic and heuristic; the model is not a validated anatomical rig and does not simulate internal forces, tissue loading or injury risk.
- All ten currently listed courses have authored lesson content, but the complete professional academy curriculum is not finished. Advanced specializations, further case studies, more assessment items and independent subject-matter review remain necessary.
- Question banks are still compact (typically three retrieval questions per new unit) and have not undergone independent subject-matter review; the mastery system needs automated validation and expansion.
- Spaced-retrieval scheduler now supports active review sessions and persists question data locally; automated scheduler tests, cross-device sync and broader validation remain outstanding.
- LocalStorage is single-device prototype storage; no account sync, backend, backups or multi-user permissions.
- Coach and trainee applications are not yet implemented as production services.
- No nutrition prescription engine, clinical workflows, billing, messaging or production security.
- GitHub Pages deployment, live browser behavior, physical iPhone QA, and WebGL model loading have not been verified from this branch.

- Latest inline scripts pass syntax checks; this is not a substitute for live browser, WebGL, and iPhone testing.

## Work completed in this iteration
- Removed the duplicate top navigation buttons; the home screen remains the single entry point to Study, Exam, and Anatomy Lab.
- Rebuilt authored lessons as page-based, slide-like learning screens with progress, previous/next navigation, optional practice, and direct movement to the next topic.
- Added an SVG concept map to every authored lesson: curated diagrams for key physiology, biomechanics, training, sport, nutrition, research and coaching concepts, with objective-derived maps for other topics.
- Added a more colorful lesson visual system and expanded desktop layouts while retaining mobile responsiveness.
- Removed duplicate action buttons in the movement and exercise-analysis selectors; changing a selection now updates its analysis directly.
- Added a jsDelivr model-loading route with GitHub raw fallback and resize handling when the shared anatomy canvas moves between home and the Anatomy Lab.
- Hardened local progress loading against malformed stored JSON.
- Expanded exercise physiology to 14 units, strength science to 10 units, and endurance/running to 8 units, aligning each authored course with the full unit list displayed in Study.
- Merged PR #7 into main: anatomy catalog expanded to 46 curated profiles, 31 movement analyses, and 20 exercise biomechanics analyses linked to anatomy and movement.
- Added a six-unit biomechanics and kinesiology course with 18 retrieval questions; integrated it into both Study and Exam.
- Expanded hybrid-performance to ten units covering concurrent training, HYROX, CrossFit, triathlon, swimming, cycling, OCR/Ninja and sport-specific skills; integrated the course into Study and Exam.
- Added a three-unit functional/field/combat-conditioning course and integrated it into Study, the subject selector and mixed exam.
- Added 15 curated source links across the hybrid course, including peer-reviewed reviews, IOC consensus guidance, official HYROX rules, CrossFit training materials, World Triathlon coach education, and professional reference texts.
- Added an optional lesson-level source section that distinguishes research references, official rules, professional texts, and video resources.
- Reworked the visual system toward a futuristic holographic anatomy aesthetic: neon cyan/blue lighting, grid/orbit layers, glowing hero anatomy illustration, glass-like cards, and more prominent 3D model illumination. The interface retains three simple primary modes.
- Simplified the Anatomy Lab controls by replacing 14 camera/layer/motion preset buttons with compact dropdowns and one playback toggle.
- Simplified the Exam screen from a long list of subject buttons to one subject dropdown, one start button, one mixed-exam button and one review button.
- Reused the same single Écorché 3D model and WebGL scene in both the home hero and the full Anatomy Lab. The model is moved between the two containers when navigation changes; no duplicate anatomy model is loaded.
- Added a ten-unit coaching-practice course with 30 retrieval questions covering intake, testing, programming, cueing, behavior change and special populations; integrated it into Study and Exam.
- Added a six-unit sports-nutrition/recovery course with 18 retrieval questions covering energy balance, macros, protein, fueling, hydration and sleep; integrated it into Study and Exam, with clear referral boundaries.
- Added a six-unit research-literacy course with 18 retrieval questions on study design, bias, statistics, critical appraisal and evidence-informed decisions; integrated it into Study and Exam.
- Added a six-unit training-science course with 18 retrieval questions on principles, load variables, adaptation, periodization, warm-up, speed and power; integrated it into Study and Exam.
- Expanded the Exam screen to provide one exam per authored subject plus a mixed exam, then consolidated subject selection into one dropdown to reduce visual clutter; corrected full-exam state so a previous lesson is not accidentally marked complete by an unrelated exam.
- Added an active recall workflow: answered questions are stored with full answer data and can be practiced again when due; incorrect answers return the next day.
- Simplified Study navigation by removing a duplicate shortcut to the Anatomy Lab; the app keeps only the three primary modes.
- Expanded exercise physiology to 16 authored units (including material mapped from the uploaded 149-page Campus Shiyalim course PDF), strength science to 10, and endurance/running to 8. Across ten authored courses, the academy currently contains 81 complete learning units and 231 retrieval questions.
- Replaced the previous misleading behavior where every course unit opened the same generic lesson.
- Corrected lesson progress so only a successful unit quiz (80%+) marks a unit complete.
- Added a 1/3/7/14/30-day retrieval interval progression; incorrect retrieval resets to a next-day review.

## Next release gates
1. Pin and vendor the anatomy model, structure metadata, attribution and source license; test load, picking, layers and iPhone performance.
2. Build a content schema and author the full core curriculum unit-by-unit, including objectives, prerequisites, teaching, examples, diagrams, case studies, retrieval questions and references.
3. Ingest the user's Campus Shiyalim materials and explicitly map overlap vs advanced extension.
4. Build a reviewed assessment bank, error taxonomy, mastery state machine and tested spaced-retrieval scheduler.
5. Replace single-file architecture with maintainable app modules and automated tests.
6. Build secure backend, identity, role-based access and consent.
7. Build Coach workspace and Hybrid Beast trainee app on the shared data model.
8. Complete privacy, security, accessibility, performance and professional-scope review before public launch.
