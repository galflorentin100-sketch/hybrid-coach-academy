# Motion Lab — current scope and next build

The 3D motion lab now exposes controls for shoulder flexion/extension, shoulder abduction/adduction, shoulder internal/external rotation, elbow flexion/extension, forearm pronation/supination, wrist flexion/extension, hip flexion/extension, hip abduction/adduction, hip internal/external rotation, knee flexion/extension, ankle sagittal-plane motion, and trunk inclination.

Presets: neutral standing, squat, lunge, and overhead reach.

## Important limits
The procedural articulated rig is a teaching visualization, not a validated biomechanical simulation. Joint axes and ranges are schematic. It does not calculate muscle forces, joint moments, tissue loading, ground reaction forces, or injury risk. The licensed Écorché model remains a separate static mesh and is not rigged by this feature.

## Next build sequence
1. Add animated playback with pause, slow motion, frame stepping, and looping for movement patterns.
2. Add independent left/right joint controls and camera views (front, side, posterior).
3. Model scapular upward rotation and clavicular motion during arm elevation; add spine segment articulation and pelvis tilt.
4. Add foot/ankle complex and subtalar motion.
5. Link every movement to osteokinematics, arthrokinematics, planes, axes, prime movers, synergists, antagonists, stabilizers, and coaching cues.
6. Add movement analysis for squat, hinge, lunge, push, pull, gait, jump, and landing, with evidence-based and non-diagnostic feedback.
7. Replace or augment the procedural rig with an appropriately licensed, anatomically rigged model and validate with qualified anatomy/biomechanics review.

## Release gate
Do not publish this as a clinically accurate digital human or claim that the static anatomy mesh is animated. Verify mobile interaction, accessibility, browser compatibility, model loading, and all motion limits before release.