# DSP Online Course

An interactive, trilingual (English · Slovenščina · Македонски) e-learning site
for a **Digital Signal Processing** course — Faculty of Electrical Engineering &
Information Technologies, Skopje, with the University of Maribor (a TEMPUS
project).

This is a modern, standards-based rebuild of the original course site, whose
interactive demos relied on Java applets and Adobe Flash (both unsupported in
current browsers) and whose layout used framesets. Everything now runs in any
modern browser with no plug-ins.

**Live demo:** _(GitHub Pages URL appears here once deployed)_

## Contents

```
index.html            Language chooser (EN / SL / MK)
assets/css/site.css   Responsive design system, light + dark theme
assets/js/site.js     Navigation, theme toggle, tabs
assets/js/demos.js    The 6 interactive demos (vanilla JS + Canvas)
media/                Equation & figure images, exercise PDFs
eng/ slo/ mac/        Per-language pages (home, tutorial, demos, …)
build.py              Regenerates the pages from source content
translations_slo.py   Slovenian text for the Signals chapter
```

## Interactive demos

Rebuilt from scratch in plain JavaScript + HTML5 Canvas, with real DSP maths:

- **Convolution** — animated flip-and-slide with running sum
- **Correlation** — sliding cross-correlation
- **Pole-Zero** — draggable z-plane with a live magnitude/phase response
- **Sampling** — sampling & aliasing with the Nyquist limit
- **DFT Properties** — magnitude, phase, and the circular-shift property
- **FIR Filter Design** — windowed-sinc design with impulse & frequency response

## Running locally

Open `index.html` in a browser, or serve the folder:

```bash
python3 -m http.server 8000   # then visit http://localhost:8000
```

## Rebuilding the pages

`build.py` regenerates the tutorial and section pages. Run it from this folder
(it reads the original course files alongside the repo):

```bash
python3 build.py
```
