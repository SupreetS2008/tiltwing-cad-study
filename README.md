# Tilt-wing airframe · Concept CAD study

An early CAD exploration for a compact RC aircraft project. The goal is to learn how airframe geometry and tilt-wing concepts can be represented and iterated before committing to a working prototype.

**[Engineering case study](https://supreets2008.github.io/engineering-portfolio/#project-tiltwing)** · [Download STEP](Tiltwing_Study.step) · [Interactive mesh viewer on GitHub](Tiltwing_Study.stl)

## CAD views

| Isometric | Top-down |
| --- | --- |
| ![Isometric view of tilt-wing study](assets/tiltwing-isometric.png) | ![Top-down view of tilt-wing study](assets/tiltwing-top.png) |

Rendered directly from the STL geometry for visual inspection. These images are conceptual model previews, not evidence of flight validation.

## Files

| File | Purpose |
| --- | --- |
| `Tiltwing_Study.step` | Editable/interchange CAD geometry (STEP) |
| `Tiltwing_Study.stl` | Triangulated mesh for visualization and inspection |

Import the STEP file into a CAD application such as Fusion or FreeCAD to inspect the geometry. Import the STL into a mesh viewer or slicer for a visual check.

## Status and limitations

**Concept only.** The files represent a design study rather than a complete build package. No aerodynamic analysis, structural analysis, propulsion integration, weight estimate, stability testing, or flight validation is claimed. Do not treat the model as flight-ready.

Next steps for the design workflow: document requirements, verify geometric consistency, establish mass properties and simulation assumptions, and validate the concept through appropriate engineering review.

Built with AI-assisted CAD exploration.

## Inspect the design locally

Prerequisites: Git and a CAD/mesh application with STEP or STL support (e.g. FreeCAD). No software build, credentials or API keys are needed.

```sh
git clone https://github.com/SupreetS2008/tiltwing-cad-study.git
cd tiltwing-cad-study
```

Open the STEP file with your CAD application or the STL with a mesh viewer. Compare the geometry against the two rendered views above. The deliverable is the published concept CAD study; physical simulation, manufacturing and flight remain future design stages.

## Reproducible mesh audit

[![CAD checks](https://github.com/SupreetS2008/tiltwing-cad-study/actions/workflows/ci.yml/badge.svg)](https://github.com/SupreetS2008/tiltwing-cad-study/actions/workflows/ci.yml)

The binary STL export can be inspected with a dependency-free Python 3.11+ tool. It checks the declared mesh size, finite vertex coordinates, triangle count, degenerate triangles, axis-aligned extents and surface area. The checked-in [audit output](docs/mesh-audit.json) is generated from the published STL, not a simulated flight result.

| Metric | Result |
| --- | ---: |
| Triangle count | 10,258 |
| Exactly zero-area triangles | 0 |
| X / Y / Z extents | 231.44 / 55.16 / 264.92 native STL units |
| Summed triangle area | 42,228.51 native units² |

STL does not encode units; these are native export coordinates, **not confirmed millimeters**. A nondegenerate mesh does not establish watertightness, structural integrity or flight readiness.

```sh
python3 src/mesh_audit.py Tiltwing_Study.stl
python3 -m unittest discover -s tests -v
```

The test suite verifies the calculation against synthetic geometry, rejection of invalid data, and successful inspection of the actual model. GitHub Actions runs the checks on every push. This addition demonstrates a repeatable engineering verification workflow and was developed with AI assistance.
