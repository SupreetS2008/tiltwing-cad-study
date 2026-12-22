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
