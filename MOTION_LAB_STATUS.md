# Motion Lab — current scope and next build

## Current implementation
- The Anatomy Lab anatomy viewer and kinematics controls use the **same Écorché GLB model, Three.js scene, renderer and camera**. The home hero preview uses a separate model-viewer instance of the same pinned asset. There is one anatomical model, not a second mannequin or duplicate motion model.
- The shoulder, elbow, wrist, hip, knee and ankle pivot centers now use the proximal/distal endpoints of named humerus, radius, ulna, femur, tibia and fibula meshes when those skeleton meshes are present. Geometric bounding-box estimates remain the fallback when a named bone is unavailable.
- Named limb bones are attached to their corresponding segment pivots; muscle and soft-tissue meshes are excluded from bone-anchor lookup. Remaining muscle grouping is still heuristic, and the whole rig remains schematic rather than anatomically validated.
- The same model can be rotated, zoomed, searched, selected and viewed from front, side or posterior directions. Muscle/skeleton visibility can be filtered.
- The selector now contains 31 movement analyses covering shoulder actions, scapular rotation/protraction/retraction, elbow/forearm/wrist, hip/knee/ankle, pelvic tilt, trunk flexion/extension/rotation and foot pronation/supination/inversion/eversion. Presets include neutral standing, squat, lunge and overhead reach.
- The new scapular, spinal, pelvic and foot analyses are educational readouts; those complex motions are not independently animated by the current heuristic rig.
- Smooth looping squat playback is available. Twenty exercise biomechanics entries link to relevant joint-movement analysis and available anatomy profiles, including Olympic lifts and HYROX-style movements.
- The lab interface uses compact selectors for camera view, anatomical layers and movement preset; playback uses one toggle control.

## Important limits
- The articulation is a **schematic teaching approximation**, not an anatomically validated rig. Major limb pivot centers are estimated from named bone geometry where possible, but real joint axes, ranges, muscle deformation, scapular motion, spinal segmentation and foot mechanics are not fully represented.
- The GLB source model is a static mesh. It is moved by approximate pivots; this does not create true anatomical muscle deformation or validated joint articulation.
- The system does not calculate muscle forces, internal joint moments, tissue loading, ground-reaction forces, tendon strain or injury risk.
- Exercise analyses are educational models. Technique varies with body proportions, equipment, training goal and individual capability.

## Next build sequence
1. Add smooth playback for hinge, lunge, push, pull, gait, jump and landing while keeping the same shared model, without implying unvalidated joint motion.
2. Add pause, slow motion, frame stepping and replay for each supported movement.
3. Improve joint-specific articulation: scapular upward rotation, clavicular motion, pelvic tilt, spinal segments, ankle/foot complex and left/right asymmetry.
4. Add a visible movement timeline with phase labels and synchronized joint-angle readouts.
5. Connect each phase to osteokinematics, arthrokinematics, planes, axes, agonists, synergists, antagonists, stabilizers and coaching cues.
6. Replace heuristic pivots with a properly licensed, anatomically rigged model and validate it with qualified anatomy/biomechanics review.

## Release gate
Do not describe the current rig as a clinically accurate digital human or as a validated biomechanical simulation. Verify model loading, touch interaction, accessibility, browser compatibility, performance and all motion limits on physical devices before production release.


## 4 December 2026 audit
- The GLB source is now pinned to upstream commit 320805e06aee51e2e6f6b22533eb2a59d43f2d4d rather than a moving `main` branch.
- Three.js module loading now tries esm.sh first and Skypack second; the model-viewer fallback remains available if the interactive engine fails.
- The duplicate `showMovementAnalysis` declaration that prevented the module script from parsing has been removed. A new release validation job runs Node syntax checks before Pages deployment.
- The anatomy workspace keeps the 3D stage sticky while the page scrolls naturally; advanced joint sliders and exercise analysis are collapsed by default to reduce clutter.
- Remaining limitation: the Écorché model is static geometry articulated with heuristic pivots, not a validated anatomical rig or a force simulation.


## Structure catalog and profile coverage
- Searchable catalog: 634 named structures with layer, side, source and FMA identifiers where available.
- Curated profiles: 67 structures with origin/landmarks, insertion, innervation, action, coaching application and caveats.
- Uncurated structures expose catalog metadata only; no origin/insertion or innervation is fabricated.
- The same GLB is animated by heuristic pivot groups. This is not a biomechanically validated rig and does not deform muscles or calculate force/moments.


## 4 December 2026 — workspace refinement
- The lab is arranged as a persistent 3D viewport beside an independent information console. The page scrolls naturally while the 3D stage remains sticky, so there is no nested scroll area to fight with.
- On narrow screens the model occupies a compact sticky top viewport while the rest of the page scrolls normally. The advanced joint sliders and exercise analysis remain collapsed until requested.
- The curated anatomy profile library now contains 67 profiles. Other structures display only available source metadata; no origin, insertion or innervation is invented for uncurated meshes.

- The anatomy console is now split into two focused modes: **מבנה אנטומי** and **ניתוח תנועה**. The 3D model remains mounted and visible while the user switches modes; the movement view exposes a focused joint-motion demo with a scrub control, while advanced joint sliders and exercise breakdown stay collapsed until requested.
- On mobile, the structure/motion tabs sit below the sticky search/filter row to avoid overlapping controls.


## 5 December 2026 — named-bone pivot refinement
- Major limb joint centers use the named proximal/distal ends of humerus, radius, ulna, femur, tibia and fibula meshes where available.
- Bone lookup is restricted to meshes labeled as skeleton; muscle meshes cannot be selected as bone anchors.
- Side selection uses the source model's left/right metadata when available, with name-based side fallback.
- The movement display continues to label the rig as approximate and does not report force, EMG or clinical measurements.
