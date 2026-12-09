# Implementation status — 5 December 2026

## Implemented on this branch
- Exactly three primary user modes: Study, Exam, and Anatomy Lab; the Study course list no longer repeats the anatomy-lab shortcut.
- Focused academy shell with exactly three top-level modes: Study, Exam, and Anatomy Lab.
- Hebrew RTL, responsive styling, lesson/course navigation.
- Seventeen authored exercise-physiology units covering homeostasis, cell transport, energy expenditure (BMR/TEF/NEAT/EAT), obesity physiology and weight-loss adaptation, energy systems, VO₂/steady state, thresholds/EPOC, cardiovascular and respiratory systems, thermoregulation, fatigue, endurance adaptations, ATP-PCr, glycolysis, oxidative metabolism and applied programming. Selected units cite the uploaded Campus Shiyalim PDF by page range.
- Ten authored strength-science units covering neuromuscular adaptation, hypertrophy, programming variables, power/plyometrics, exercise selection, maximal/relative strength, rep ranges/RIR, strength program design, load/recovery and hybrid application.
- Eight authored endurance/running units covering aerobic base, intensity zones, running economy, intervals/tempo, long runs, 5K-to-marathon planning, field/lab testing and load monitoring.
- Dynamic lesson and exam loading for eleven authored courses: physiology, training science, biomechanics, strength, endurance, hybrid sport, coaching, sports nutrition, research literacy and functional/field/combat conditioning.
- Current authored content inventory: 110 learning units, 376 retrieval questions, 679 explanatory sections and 116 deep-dive teaching slides across eleven course areas. All 110 units include reference anchors. The internal body-systems course contains seven units and 61 questions; six units map to the uploaded Campus Shiyalim internal-systems slides and one renal/fluid-balance unit is labeled as a professional extension. The training-science course includes applied units on sprint speed, reactive agility/change of direction, mobility and plyometrics. Sports nutrition covers micronutrients, supplements and REDs.
- Dynamic lesson renderer for authored units; remaining curriculum entries are explicitly shown as outlines rather than falsely presented as complete lessons.
- Subject-specific exams draw from authored course question banks; the mixed exam combines all authored banks. Unit practice is optional from the lesson flow; completing a lesson does not force a quiz. Unit mastery can still be assessed through the optional retrieval quiz.
- Local browser progress and an active spaced-retrieval review notebook: answered questions are stored with their prompt/options/answer/explanation, scheduled at 1/3/7/14/30-day intervals after successful recall, and wrong answers return the next day. Due questions can be launched as a dedicated review session.
- Interactive 3D anatomy and kinematics use the same single Écorché GLB model and shared Three.js scene. Major limb pivot centers are estimated from named bone endpoints when available, with geometric fallbacks; muscle grouping and the overall articulation remain schematic.
- Simplified the anatomy lab controls: camera view and visible anatomical layers are selected from two dropdowns; movement preset is one dropdown with one playback toggle.
- Expanded the anatomy profile catalog with the four rotator cuff muscles, Teres major, Pectoralis minor, Vastus medialis/intermedius, Adductor magnus, Tibialis posterior, Fibularis brevis and Popliteus. Linked rotator-cuff profiles to overhead-press analysis.
- Interactive 3D anatomy viewer integration using the Écorché GLB model:
  - 634 individually named anatomical meshes (as documented upstream).
  - orbit/drag rotation, pinch/scroll zoom, touch support through OrbitControls.
  - selectable structures and structure labels/metadata.
  - layer filters for muscles and skeleton.
  - structure search and camera reset.
- Attribution and model-license notice in the product blueprint.


- Added two advanced applied-biomechanics units: active/passive insufficiency and muscle roles in kinetic chains. Each includes structured teaching, coaching application, misconceptions, a case study, four retrieval questions and a practical deep dive. Both are exposed in the Study course navigation.

## Evidence and content quality policy
- Do not treat YouTube popularity or search ranking as evidence quality. Prefer peer-reviewed systematic reviews/meta-analyses, consensus statements, official sport rulebooks, and recognized professional textbooks; use practitioner videos for demonstrations, not as the sole authority for physiological claims.
- Every authored unit should distinguish established findings, uncertain evidence, practical coaching interpretation, and official rules that may change by season.
- Curated references are starting points, not an exhaustive literature review or permission to reproduce copyrighted course/video material.

## Critical limitations — not production complete
- The anatomy model is a male adult skeleton + muscles. It does not include skin, organs, vessels, nerves, ligaments or a female body. It is an educational visualization, not a diagnostic tool.
- The model is pinned to upstream Écorché commit 320805e06aee51e2e6f6b22533eb2a59d43f2d4d and loaded from jsDelivr/GitHub raw with an esm.sh → Skypack module fallback. It is not vendored in this repository; production should mirror the asset and retain its full CC BY-SA 4.0 notices.
- Kinematic pivots are schematic and heuristic; the model is not a validated anatomical rig and does not simulate internal forces, tissue loading or injury risk.
- All ten currently listed courses have authored lesson content, but the complete professional academy curriculum is not finished. Advanced specializations, further case studies, more assessment items and independent subject-matter review remain necessary.
- Question banks remain compact relative to a complete professional academy and still require independent subject-matter review. The internal-systems course includes 61 questions, including curated adaptations of the uploaded Campus Shiyalim multiple-choice bank; answer keys and explanations still need formal review.
- Spaced-retrieval scheduler now supports active review sessions and persists question data locally; automated scheduler tests, cross-device sync and broader validation remain outstanding.
- LocalStorage is single-device prototype storage; no account sync, backend, backups or multi-user permissions.
- Coach and trainee applications are not yet implemented as production services.
- No nutrition prescription engine, clinical workflows, billing, messaging or production security.
- GitHub Actions now gates Pages deployment on JSON/content checks, duplicate-ID checks and Node syntax checks for inline scripts. Live browser behavior, physical iPhone QA, WebGL model loading and CDN fallback behavior still require device testing.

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
- Anatomy Lab now contains 46 curated profiles, 31 movement analyses and 20 exercise biomechanics analyses linked to anatomy and movement.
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
- Expanded exercise physiology to 16 authored units (including material mapped from the uploaded 149-page Campus Shiyalim course PDF), strength science to 10, and endurance/running to 8. Across eleven authored courses, the academy currently contains 96 complete learning units and 333 retrieval questions.
- Replaced the previous misleading behavior where every course unit opened the same generic lesson.
- Corrected lesson progress so only a successful unit quiz (80%+) marks a unit complete.
- Added a 1/3/7/14/30-day retrieval interval progression; incorrect retrieval resets to a next-day review.

## Next release gates
1. Mirror/vendor the pinned anatomy model, structure metadata, attribution and source license; test load, picking, layers and iPhone performance.
2. Build a content schema and author the full core curriculum unit-by-unit, including objectives, prerequisites, teaching, examples, diagrams, case studies, retrieval questions and references.
3. Ingest the user's Campus Shiyalim materials and explicitly map overlap vs advanced extension.
4. Build a reviewed assessment bank, error taxonomy, mastery state machine and tested spaced-retrieval scheduler.
5. Replace single-file architecture with maintainable app modules; static release validation is now present, but behavioral tests are still needed.
6. Build secure backend, identity, role-based access and consent.
7. Build Coach workspace and Hybrid Beast trainee app on the shared data model.
8. Complete privacy, security, accessibility, performance and professional-scope review before public launch.


## Latest audit and repair — 4 December 2026
- Added a dedicated physiology lesson on metabolism, catabolism/anabolism, ATP coupling, carbohydrates, fats, proteins and fuel selection, mapped to pages 36–44 of the uploaded 149-page exercise-physiology PDF. The lesson explicitly corrects the oversimplified claim that breaking a chemical bond by itself releases energy.
- Added the Campus Shiyalim internal body-systems course: nervous, cardiovascular/blood, respiratory, digestive, endocrine, immune, and renal/fluid-balance systems.
- Integrated the new course into Study, subject exams, and the mixed exam. Six core units map to the uploaded 142-page internal-systems deck; renal/fluid balance is explicitly marked as an advanced extension.
- Added 61 retrieval questions to the systems course, including 26 curated and explained questions adapted from the uploaded 13-page multiple-choice review bank.
- Fixed the home resume action so it reloads the last saved course and unit rather than opening an empty/stale lesson screen.
- Simplified the Anatomy Lab default state: movement preset and playback remain visible; joint sliders and detailed exercise analysis are progressively disclosed in collapsed sections.
- Corrected a stray HTML character in the anatomy information panel.
- Added an esm.sh-first, Skypack-second Three.js module fallback and pinned the Écorché model to upstream commit 320805e06aee51e2e6f6b22533eb2a59d43f2d4d.
- Added a static release validator and made GitHub Pages deployment depend on it. The first run exposed a duplicate `showMovementAnalysis` declaration in the module script, which has been removed; the next validation run must confirm the repair.

- Added one advanced deep-dive slide to every learning unit: 95 slides total, each pairing a mechanism or applied concept with a coaching application. The original concept sections still average roughly 30 words each, so further expansion, diagrams, source-level review and more varied assessment types remain necessary before the product can credibly claim academy-level depth.

- Release validation now requires every unit to include a complete deep-dive teaching slide with a coaching application.


## 4 December 2026 — source alignment follow-up
- Mapped the previously uncovered pages 36–44 of the user's exercise-physiology PDF into a new lesson in the physiology pathway.
- Physiology now contains 17 authored units; academy inventory is 96 units, 333 retrieval questions and 601 explanatory sections across 11 courses.
- The new lesson distinguishes the uploaded course's foundational framing from more precise biochemical language and avoids presenting glycogen-store estimates as fixed values for every person.

- Added a pinned, attributed 634-entry Écorché structure catalog (names, layers, sides and FMA IDs where supplied) with Hebrew/English search suggestions. The curated anatomical database now contains 67 profiles with origin, insertion, innervation, action and coaching notes; the remaining catalog structures show metadata only rather than guessed anatomy.
- The same GLB is used for anatomy selection and kinematic controls. Articulation still uses heuristic pivot placement, not a validated skeletal rig or muscle deformation simulation; the UI now states this limitation explicitly.


## 5 December 2026 — learning and rig refinement
- The reader remembers the last page within a unit and resumes there; changing course or unit resets the page bookmark appropriately.
- Mixed-exam spaced-review keys include the course ID fallback, preventing question records from different courses from colliding.
- Quiz answers lock after selection and visually reveal the correct choice after an incorrect response.
- Major limb pivot centers are now anchored to named skeleton mesh endpoints when available; lookup excludes muscle meshes and uses source left/right metadata.
- Release validation checks the authored content, all 31 movement profiles and demo mappings, anatomy catalog, model attribution, and inline JavaScript syntax before deployment.

## Work completed — 9 December 2026
- Added an advanced coaching unit, **Client Case Formulation and Decision-Making**, to the existing Coaching course. It contains ten structured teaching sections, nine explained retrieval questions, five applied deep dives, a coached case, and four professional references.
- The unit teaches an evidence-to-decision workflow: separate reported information, measurements, operational facts, interpretations and hypotheses; define outcome/performance/process measures; select assessments only when they can change a decision; document alternatives; design a primary plan plus a realistic fallback; and define review rules for maintaining, progressing, reducing or reformulating the plan.
- This is academy learning content, not a client-management or automated prescription feature. The separate coach workspace remains outside the Academy release scope until the Academy itself is ready.

## Work completed — 9 December 2026 (hybrid programming)
- Added the advanced hybrid-course unit **תכנון מיקרו־מחזור היברידי: תעדוף, עומסים וקבלת החלטות שבועית** to `content/hybrid-core.json`.
- The unit includes ten structured teaching sections, eight explained retrieval questions, five applied deep dives, two contrasting case scenarios, and five professional references.
- Topics include weekly priority setting, mapping mechanical/metabolic/skill demands, concurrent-session order and spacing, realistic scheduling and fallback sessions, combined internal/external load monitoring, and decision rules for retaining, progressing, reducing or rearranging training.
- The unit explicitly avoids universal recovery-hour, HRV or load thresholds and distinguishes planning heuristics from evidence and individualized decisions.

## Work completed — 9 December 2026 (anatomy lab exercise library)
- Expanded the existing in-lab exercise catalogue with 21 additional entries, retaining the single Anatomy Lab workspace and its shared 3D anatomy model.
- New exercises cover front/goblet squat, split squat, step-up, leg press, leg extension/curl, hip abduction machine, glute bridge, incline and dumbbell bench press, chest-supported row, lat pulldown, face pull, lateral raise, biceps curl, triceps pushdown, back extension, side plank, hanging knee raise and seated calf raise.
- Exercise choices are grouped by movement/training family in the existing lab topic selector; no new top-level app mode was added.
- Each new entry includes movement goal, setup, phases, joint actions, muscle roles, contraction types, biomechanics, variations, coaching cues, safety notes, equipment/level and regression/progression options.
- Added skeletal kinematic presets for the new exercises where the current rig supports a useful approximation. The lab explicitly labels these as schematic skeleton demonstrations: they do not simulate external equipment, resistance vectors, tissue forces or actual loading. Static/isometric and unsupported presets remain analysis-first rather than showing a misleading animation.
- Refined the lab's exercise selector to group the existing and newly added catalogue by training family (squat, unilateral, hinge/posterior chain, isolation, push, pull, shoulder/arms, trunk, power/Olympic lifts, mixed stations and cyclic endurance). The exercise analysis panel now exposes the category, equipment, level, regression, progression and variations in addition to movement and biomechanics details.

- Further expanded the shoulder/anatomy bank with curated profiles for Supraspinatus, Infraspinatus, Teres minor, Subscapularis, Teres major and Coracobrachialis, including origin, insertion, innervation, action, coaching application and distinctions.
- Added six shoulder/scapular exercises: cable/band external rotation, cable/band internal rotation, prone Y raise, wall slide + reach, reverse fly and overhead press. Each includes setup, phases, joint actions, muscle roles, contraction, mechanics, variants, cues, regression/progression and safety notes.
- Added an in-lab searchable exercise index that searches exercise names, muscle names, joints, goals, equipment and coaching text. Selecting a muscle now surfaces related exercises in the anatomy profile, connecting anatomy study to practical exercise selection.
- Where the existing skeletal rig supports it, the new shoulder exercises use schematic kinematic presets; the demo remains an approximation and does not claim to reproduce scapular mechanics, equipment or tissue loading precisely.

- Added a visual, clickable muscle atlas inside the existing Anatomy Lab. It lists muscles from the shared anatomical metadata and supports search plus filters by region and anatomical layer (superficial, intermediate, deep). Selecting a muscle isolates its mesh in the 3D model when geometry is present and opens the curated anatomy profile; entries without a mesh remain selectable as anatomy records and are explicitly labeled as lacking a 3D surface in the current model asset.
- The atlas uses the model's existing per-muscle part IDs, so selection is tied to the actual mesh rather than a decorative illustration. A "show all" control restores the full anatomical view.


## Work completed — 9 December 2026 (shoulder mechanics)
- Added a full advanced biomechanics unit, **Shoulder Mechanics: Rotator Cuff, Humeral Rotation and Initiation of Abduction**.
- The unit teaches the four cuff muscles (Supraspinatus, Infraspinatus, Teres Minor, Subscapularis) with origin, insertion, innervation, actions and spatial orientation; differentiates Teres Minor from Teres Major; and explains dynamic stabilization of the humeral head.
- Added practical internal/external rotation demonstrations, movement-plane and position caveats, the contribution of the deltoid and supraspinatus during early abduction, scapular upward rotation, scaption and the variable scapulohumeral rhythm.
- Explicitly corrects the oversimplification that supraspinatus alone initiates the first 15 degrees: deltoid is active from the beginning, contributions overlap, and 15 degrees is a teaching approximation rather than a hard anatomical switch.
- Includes 10 retrieval questions, four advanced teaching deep dives, a coaching case, common misconceptions and professional references.
- This is a complete authored lesson in the existing Biomechanics course; it does not add a new top-level app mode. Interactive 3D highlighting remains dependent on the actual muscle meshes available in the shared anatomy asset, and the current rig does not simulate internal forces or muscle deformation.


## Work completed — 9 December 2026 (angle-by-angle shoulder lab)
- Added an interactive shoulder teaching panel inside the existing Anatomy Lab (no new top-level navigation).
- For shoulder abduction, learners can jump directly to 0°, 15°, 30°, 60°, 90°, 120°, 150° and 180° and read a phase-specific explanation covering supraspinatus/deltoid overlap, rotator-cuff stabilization, scapular upward rotation and the combined overhead range.
- For internal/external rotation, added selectable 0°, 45° and 70° checkpoints with muscle-role explanations and a cue to limit trunk substitution.
- Connected the existing scrub slider to live pose updates; the angle readout now uses degrees for shoulder abduction and rotation instead of a generic percentage.
- Extended the shoulder-abduction skeletal pose target to a 180° arm rotation, and made angle scrubbing linear so each checkpoint maps proportionally to the displayed skeletal pose. Important model limitation is disclosed in the lab: this is a schematic humerus-only rig pose; the current animation does not independently reproduce full scapular/clavicular kinematics, tendon forces or muscle activation.
- Educational angle explanations explicitly avoid presenting 15° as a hard muscle switch or claiming that supraspinatus works alone.
- Deepened the shoulder angle guide in the Anatomy Lab: the 0–180° abduction checkpoints now explain variable scapular contribution, posterior tilt/external rotation, clavicular motion and the serratus–trapezius force couple; clarified that the 2:1 scapulohumeral ratio is only a teaching approximation and that deltoid is active from movement onset. Internal/external rotation guidance now distinguishes cuff torque production from whole-cuff dynamic stabilization and adds practical compensation cues. The 3D rig still animates the humerus only; no independent scapula/clavicle animation is claimed.
- Added an interactive shoulder muscle atlas inside the existing Anatomy Lab shoulder teaching panel. One-tap isolation links to the actual model-backed muscle browser for Supraspinatus, Infraspinatus, Teres Minor, Subscapularis, Deltoid, Teres Major, Serratus Anterior and Trapezius. The panel explicitly distinguishes anatomical mesh isolation from muscle activation/force simulation; unavailable geometry remains handled by the existing no-surface disclosure.
