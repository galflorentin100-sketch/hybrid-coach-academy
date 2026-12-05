# Hybrid Coach Academy

A Hebrew-language learning and coaching workspace for strength, endurance, hybrid performance, anatomy, biomechanics, sports nutrition, coaching practice, and evidence-based decision-making.

## Live app

https://galflorentin100-sketch.github.io/hybrid-coach-academy/academy/

## New app experience\n\nThe rebuilt interface is available at `/academy/`. It uses a single shared anatomy viewer between the home screen and the lab, and loads the existing structured course library from `content/`. The legacy interface remains at the repository root while the new experience is validated.\n\n## Current learning library

- 11 subject areas
- 112 structured learning units (counted from the current JSON library)
- 388 practice questions (counted from the current JSON library)
- Spaced-review scheduling and progress tracking
- A 634-structure anatomical catalogue
- 67 detailed anatomy profiles
- 31 selectable movement-analysis scenarios with matching motion-demo mappings
- Interactive exercise analysis for common strength and hybrid exercises

The course reference lists provide foundational reading and professional guidance. They are learning anchors, not a claim that every sentence is a direct quotation or page-specific citation. Check the current edition of any changing rulebook or guideline.

## Anatomy model attribution

The interactive Écorché model is loaded from the upstream project:

- **Écorché**, by Charleeh — **CC BY-SA 4.0**: https://github.com/Charleeh/ecorche
- Based on **BodyParts3D**, © The Database Center for Life Science (DBCLS), CC BY 4.0.
- Based on **Z-Anatomy**, by Gauthier Kervyn, CC BY-SA 4.0.

Required credit:

> Écorché (github.com/Charleeh/ecorche), CC BY-SA 4.0. Based on BodyParts3D, © The Database Center for Life Science, CC BY 4.0, and Z-Anatomy by Gauthier Kervyn, CC BY-SA 4.0.

The upstream model's share-alike terms apply to the model and derivatives of its mesh. The rebuilt academy currently uses the model for viewing and rotation only; it does not claim to provide rigged joint animation, muscle deformation, force simulation, EMG, or clinical measurement.

## Model limitations

The upstream model depicts one adult male in anatomical position. It contains named bone and muscle meshes, but does not include internal organs, vessels, nerves, ligaments, joint capsules, or skin. Its geometry is simplified for real-time rendering. It is an educational visualization, not a medical device or a diagnostic tool.

## Technical notes

- Single-page app in `index.html`
- Learning content stored as JSON under `content/`
- The rebuilt `/academy/` experience uses one shared `<model-viewer>` instance; the legacy root experience retains its Three.js / GLTFLoader viewer
- GitHub Pages deployment from `main`
- Learning progress and review scheduling are stored locally in the browser
