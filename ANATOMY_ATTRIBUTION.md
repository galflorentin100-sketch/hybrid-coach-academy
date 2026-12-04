# Third-party anatomy asset attribution

The interactive anatomy viewer uses **Écorché** by Charleeh:
- Project: https://github.com/Charleeh/ecorche
- Preferred web model: `model/ecorche.meshopt.glb` (5.7 MB upstream); fallback: `model/ecorche.glb` (13.7 MB upstream). The meshopt decoder is loaded with the Three.js engine.
- Pinned upstream commit: `320805e06aee51e2e6f6b22533eb2a59d43f2d4d` (7 October 2026).
- License: Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0).
- The model contains named adult male skeletal and muscular structures. It does not represent all human anatomy.

Required credit:
> Écorché (github.com/Charleeh/ecorche), CC BY-SA 4.0. Based on BodyParts3D, © The Database Center for Life Science, CC BY 4.0, and Z-Anatomy by Gauthier Kervyn, CC BY-SA 4.0.

The model and adaptations must retain the applicable ShareAlike licensing. Do not remove upstream license and attribution notices. The asset is for education and visualization, not diagnosis or clinical decision-making.

Upstream model documentation and limitations: https://github.com/Charleeh/ecorche


## Structure catalog
- The searchable 634-entry structure catalog is mirrored at `content/anatomy-structures.json` from `model/ecorche.structures.json` in the same pinned upstream revision.
- Catalog fields include structure name, layer, side, source and FMA identifier where supplied. The catalog is attribution data, not a complete origin/insertion/innervation reference.
- The upstream project and catalog are distributed under CC BY-SA 4.0; attribution and share-alike requirements apply to adapted material.


## Required attribution text
Écorché (github.com/Charleeh/ecorche), CC BY-SA 4.0. Based on BodyParts3D, © The Database Center for Life Science, CC BY 4.0, and Z-Anatomy by Gauthier Kervyn, CC BY-SA 4.0.

Source datasets: [BodyParts3D](https://dbarchive.biosciencedbc.jp/en/bodyparts3d/) and [Z-Anatomy](https://www.z-anatomy.com/). FMA identifiers refer to the [Foundational Model of Anatomy](https://bioportal.bioontology.org/ontologies/FMA).
