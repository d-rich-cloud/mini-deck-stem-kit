# MINI-DECK: Kids' Cyberdeck STEM Kit

Design files and program materials for **MINI-DECK**, a kids' STEM program where students ages 10 to 14 build their own portable computer and take it home. Each kit is a Raspberry Pi 5 with a 7-inch touchscreen, keyboard, battery, and breadboard starter set, mounted inside a rugged Harbor Freight APACHE 2800 case with 3D-printed interior parts. An optional LoRa radio lets kids send messages without the internet.

**Status:** Draft for review, December 2026. The printed parts are designed from published dimensions and have not been test-printed or test-fitted yet. Parts for a first kit have been ordered.

Built by David W. Rich, Retired U.S. Air Force Master Sergeant.

![Case layout: base and lid](docs/images/case-layout.svg)

| Build guide, first page | Printed screen tray design |
|---|---|
| ![First page of the build guide](docs/images/build-guide-page-1.svg) | ![Screen tray render](docs/images/printed-screen-tray.svg) |

## The program

- Free to kids and schools, funded by grants and business sponsors.
- Aimed at underserved charter and tribal schools, starting with a charter school in Michigan's Upper Peninsula.
- Kids keep the computer they build, so they can keep learning at home.
- Students learn to build and troubleshoot a real computer, use a Linux desktop, code in Python, wire simple circuits and sensors, and practice basic cyber hygiene.

## Why I built it

Many students only ever use computers as sealed boxes. I wanted a hands-on program where kids open a computer, build it, and own it, and where the kit is affordable enough for a small school to run with grant or sponsor support. I designed the case interior so the parts can be 3D-printed on my own printers.

## What's in this repository

| Folder | Contents |
|---|---|
| [`docs/`](docs/) | Workshop and lesson plan (8 sessions, safety, assessment, one-day version), build guide, parts list and bill of materials, final parts list spreadsheet, and a two-page pitch for grants and sponsors |
| [`build-guide/`](build-guide/) | Kid-friendly first build guide for ages 10 to 14 (Markdown, PDF, HTML) with assembly diagrams |
| [`print-files/`](print-files/) | Parametric OpenSCAD source for the printed interior parts, exported STL files, renders and layout drawings, and notes on sources, licenses checked, and print settings |
| [`scripts/`](scripts/) | Python scripts (python-docx) that generate the program documents, plus the restore script |
| [`program-proposal/`](program-proposal/) | Earlier program proposal deck (GRID-DECK assembly demo and MINI-DECK kit), a one-page capabilities sheet, and a grant list from December 9, 2026 |

## Skills shown

- Curriculum and workshop design for kids, including safety rules and assessment
- Hardware selection and bill-of-materials costing with vendor prices
- Parametric 3D design in OpenSCAD, STL export, and case layout planning
- Technical writing for a young audience
- Grant and sponsor pitch materials
- Python document generation

## Opening the PDF, Word, Excel, PowerPoint, and image files

The GitHub upload tool accepts text only, so those files are stored as base64 text with a `.b64` ending. Markdown, CSV, OpenSCAD, STL, and Python files can be read directly. To get the original files back, run this once after downloading the repository:

```bash
python3 scripts/restore-binary-assets.py
```

The assembly diagrams in the build guide are also included as SVG copies (`build-guide/img/*.svg`), so they show on GitHub without running the restore script.

The generator scripts use paths relative to this repository and write their output to `docs/`.
