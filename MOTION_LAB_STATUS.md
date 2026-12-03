# Interactive Motion Lab — implementation notes

## Purpose
The anatomy area now has two distinct teaching tools:
1. Écorché GLB viewer: a licensed, selectable static mesh model of muscles and skeleton.
2. Procedural kinematics rig: a separate interactive 3D articulated teaching model. Users can change shoulder flexion, elbow flexion, hip flexion, knee flexion, ankle sagittal-plane angle, and trunk inclination, and use neutral/squat/lunge/overhead presets.

## Scientific and product boundaries
- The procedural rig is a simplified kinematic visualization, not a biomechanically validated human digital twin.
- Its segment lengths, joint axes, ranges, and presets are schematic. They are not normative ROM values, clinical measurements, or prescriptions.
- It currently animates a limited set of degrees of freedom; it does not yet represent every anatomical joint or all three rotational axes.
- The current rig does not deform muscles, simulate tendons, calculate joint moments, estimate forces, or infer injury risk.
- The Écorché mesh is not rigged by this feature and remains static. Never describe the static GLB muscles as animated.
- The shoulder girdle/scapulothoracic rhythm, spinal segment motion, pelvis motion, foot articulation, and left/right asymmetry are not yet modeled with sufficient fidelity.
- Any future coaching feedback must distinguish measured inputs from inferred outputs and must not diagnose.

## Next engineering milestones
1. Expand joint degrees of freedom: shoulder flexion/extension, abduction/adduction, internal/external rotation; elbow flexion/extension; forearm pronation/supination; wrist flexion/extension and deviation; cervical and thoracic/lumbar motion; hip flexion/extension, abduction/adduction, rotation; knee flexion/extension and tibial rotation; ankle dorsiflexion/plantarflexion, inversion/eversion; subtalar and toe motion.
2. Link each motion to planes, axes, osteokinematics, arthrokinematics, prime movers, synergists, antagonists, stabilizers, and exercise examples.
3. Add slow playback, frame-by-frame controls, pause, repeat, and comparison of correct/incorrect movement strategies.
4. Replace the procedural mannequin with a properly rigged, licensed anatomical model whose skeleton, muscles, and skin layers can be animated together.
5. Validate joint axes, ranges, and movement sequences against anatomy/biomechanics references and expert review; test mobile touch and accessibility.
6. Add camera presets (front/side/back), left/right selection, and synchronized angle readouts.

## Current controls
- Shoulder flexion
- Elbow flexion
- Hip flexion
- Knee flexion
- Ankle sagittal-plane angle
- Trunk inclination
- Presets: neutral, squat, lunge, overhead reach
