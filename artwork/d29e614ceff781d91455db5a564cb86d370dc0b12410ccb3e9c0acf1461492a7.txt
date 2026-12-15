# MeshLiscia — smooth solid bodies from STL meshes in Autodesk Fusion

**One click: STL / OBJ / 3MF mesh → clean, smooth B-Rep solid** made of real planes, cylinders, cones and tori — no more thousands of triangular facets.

🇮🇹 [Leggi in italiano](README.it.md)

![Before and after](docs/before-after.png)

## Why

Fusion's default *Convert Mesh* (faceted) turns every triangle into a face. The result is heavy and hard to edit. The *Prismatic* method gives clean faces, but it only works after you generate face groups by hand, and it fails with
`MESH_FAILED_BREP` if you skip that step.

MeshLiscia runs the whole chain for you, in the timeline, with one button:

1. **Generate Face Groups**, *Accurate* method (fits faces to geometric primitives)
2. **Convert Mesh**, *Prismatic* method → planes, cylinders, cones, tori
3. Hides the original mesh and shows a summary (faces, solid check, volume)

### Real result (part shown above)

| | Faceted conversion | MeshLiscia |
|---|---|---|
| Faces | 4 332 triangles | 237 (133 planes, 71 cylinders, 21 tori, 12 cones) |
| Size | 102.5 × 45.8 × 158.5 mm | 102.5 × 45.8 × 158.5 mm (identical) |

On a second part (lid) the volume went from 58.422 cm³ (mesh) to 58.437 cm³ (solid): a 0.03 % difference.

## Commands

| Button | Where | What it does |
|---|---|---|
| **Mesh → Solido liscio** | *Mesh → Modify* and *Solid → Modify* | Converts the selected mesh bodies (one or more) |
| **Importa mesh liscia** | *Mesh → Create* | Imports one or more STL/OBJ/3MF files (in mm) and converts them right away |

The interface text is in Italian. *Solido liscio* means "smooth solid" and *Importa mesh liscia* means "import smooth mesh".

## Install

1. Download this repository (**Code → Download ZIP**) or the ZIP from **Releases**.
2. Copy the `MeshLiscia` folder into your add-ins folder:
   - Windows: `%APPDATA%\Autodesk\Autodesk Fusion 360\API\AddIns\`
   - macOS: `~/Library/Application Support/Autodesk/Autodesk Fusion 360/API/AddIns/`
3. In Fusion press **Shift+S**, look for **MeshLiscia**, turn on the **Run** switch and tick **Run on Startup**.

## Requirements and limits

> **⚠️ Licence required: Prismatic mesh conversion is NOT available in *Fusion for Personal Use* (free/hobbyist licence).**
> It works with a paid Fusion subscription, an Education licence or a Startup licence.
> With a Personal Use licence, the add-in stops at the conversion step and shows
> `Non convertite: … No rights for mesh conversion`. This is a Fusion licence limit, not a bug: no add-in can get around it.
> Quick check: *Mesh → Modify → Convert Mesh* → if **Prismatic** is greyed out in the *Method* menu, MeshLiscia won't work for you.

- The design must be **parametric** (timeline on). The add-in warns you if it isn't.
- Best on **mechanical / prismatic parts**: boxes, brackets, covers, enclosures, printed parts.
- Organic meshes (faces, figures, 3D scans of sculptures) can fail the prismatic conversion. The summary tells you which mesh was not converted.
- Imported files are read in **millimetres**.
- Tested on Windows with Fusion (December 2026 build), Education licence. Feedback from macOS users is welcome.

## Troubleshooting

The add-in writes a log, `MeshLiscia_log.txt`, next to `MeshLiscia.py`. It records startup, panels found, each conversion and any error with its full traceback. Please attach it when you open an issue.

## License

MIT. Free for personal and commercial use.
