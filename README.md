# Hybrid Coach Academy

A Hebrew-first, mobile-first learning and coaching academy for strength, endurance, anatomy, biomechanics, nutrition and hybrid performance.

## Live app

https://galflorentin100-sketch.github.io/hybrid-coach-academy/

## Product structure

The app has three main modes:

- **Learning** — structured digital textbook with page-by-page lessons, practical coaching applications, cases, evidence notes and references.
- **Test** — questions across the academy, explanations, saved mistakes and spaced review.
- **Anatomy Lab** — one shared, touch-controlled 3D model used on the home screen and in the lab; muscle selection/search, skeletal landmarks, movement analysis and exercise analysis.

## Current learning library

The 11 course files currently contain:

- 112 learning units
- 388 course knowledge-check questions
- 164 generated anatomy recall questions (muscle actions, origins, insertions and innervation)
- 552 total questions available in Test mode
- 120 deep-dive sections
- 242 references
- 22 movement analyses
- 29 exercise analyses
- 67 curated anatomy profiles

Topics include training science, physiology, biomechanics, strength, endurance, hybrid performance, special populations, coaching, sports nutrition, research literacy and body systems.

## Anatomy model and attribution

The lab uses the **Heatsy Body Model** (body_superficial.app5m.glb) from [heatsy-app/heatsy-body-model](https://github.com/heatsy-app/heatsy-body-model), pinned to commit 6cf6a0ae7c63bcffca1137ddcec14a31b7254a6d.

The model is a skinned mesh with a 56-bone rig and 54 selectable muscle surface parts. The app drives joint-pose demonstrations on that rig; these are educational kinematic demonstrations, not force calculations, tissue simulation, EMG, or clinical measurements. Muscle part IDs are decoded with the accompanying academy/data/muscles.json vocabulary.

The model and derived data are licensed under **CC BY-SA 4.0**. Required source notices and the licence text are included in academy/assets/:

- [Attribution and provenance](academy/assets/HEATSY-NOTICE.md)
- [CC BY-SA 4.0 licence](academy/assets/CC-BY-SA-4.0.txt)

Important model limits: the published rigged file exposes superficial muscle geometry, not every intermediate/deep muscle surface. The broader catalogue contains additional structures and profiles; when a muscle has no mesh in the current rig, its profile is shown without a 3D highlight. Bone picking uses nearby rig landmarks because the model does not expose each bone as an independent selectable mesh. The app supplements this with the project's wider anatomy catalogue and curated muscle profiles.

## Repository layout

- index.html — rebuilt mobile-first app (default live entry point)
- academy/index.html — redirects to the root app
- academy/data/muscles.json — muscle-part vocabulary for the rigged model
- academy/assets/ — model attribution and licence
- content/ — structured learning content and the wider anatomy catalogue
- legacy.html — previous app version retained as a fallback

## iPhone installation

Open the live app in Safari, tap **Share**, then choose **Add to Home Screen**. The app manifest and icon are included.

## Design skill

The repository includes the [unslop design skill](.agents/skills/unslop/SKILL.md) by [Damir Sokolovsky](https://github.com/heydamir/unslop), adapted for this Hebrew RTL academy. Its guidance is used for interface audits and visual refinement; see [third-party notices](THIRD_PARTY_NOTICES.md).
