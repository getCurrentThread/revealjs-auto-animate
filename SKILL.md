---
name: revealjs-auto-animate
description: Use when making or editing reveal.js, Auto-Animate or HTML slide decks (슬라이드, 덱, 발표 자료, 교안), including code or card transitions, fade or zoom effects, and a large deck split into scene files.
category: course-authoring
---

# reveal.js with Auto-Animate

Build the deck as one self-contained HTML file that loads reveal.js 5.1.0 from jsDelivr. Morph code and layout between consecutive `<section data-auto-animate>` slides by giving matching elements the same `data-id`, and reveal every explanatory piece with `class="fragment"`, one → press at a time. Applies to 슬라이드, 덱, 발표 자료 and 교안 requests, and to fade or zoom effects between slides.

## Rules (detail in references)

- Pairs: an element with the same `data-id` on both slides glides, the rest fades. Keep code visible from the slide start and make only the explanation a fragment; a run of three or more pairs shares one `data-auto-animate-id`. Building pairs, backward-safe stages, timed sequences and merged decks: `references/transitions.md`.
- Calm motion: keep what does not change at the same pixel and move only the changed part; every zoom or fade points the eye at one named thing, or it is cut. Reserved rows, title pairing, nested boxes, zoom and stagger timing: `references/transitions.md`.
- Mobile viewers (a lecture watched on phones): one press moves one thing. A new box `fade-up`, a punchline `zoom-in`, a passed or rejected item `semi-fade-out`, and a screenshot grows to the centre and shrinks back on the next press (zoomshot). Recipe and pitfalls: `references/transitions.md`.
- Large decks (about 20 slides or more, or an agent struggling to edit one big file): keep the source split by scene and build the single file; never hand-edit the built deck. `scripts/deck_split.py` splits once; `scripts/deck_build.py` joins the parts and writes `slides/summary.md`, each slide's text under its h.v number and file, so an agent finds a slide without opening HTML. Workflow: `references/large-decks.md`.

## Verify

- Render, do not read the source (see html-artifact-verify). Stills of each slide's end state hide flicker, doubled paths and wrong order.
- `scripts/aa-probe.js` opens a fresh page per pair and prints whether auto-animate ran and which `data-id`s paired; an empty `paired` list or `ran: false` means the pair cuts. Stacked vertical steps (`h.v` → `h.v+1`, a backup slide under its main slide) take the same probe, so check them too. If Playwright's bundled Chromium is missing, `chromium.launch(channel="chrome")` drives the installed Chrome.
- A header or label that stays in place but dims in the mid-transition frames (about 150 ms) is unpaired. Give the matching header on both slides one shared `data-id` by position in the init script (for example `s.querySelectorAll('.card .head').forEach((el, i) => el.dataset.id = 'head' + i)`), then rerun `aa-probe.js` and confirm its `paired` list grew.
- `scripts/aa-frames.js` presses → once and screenshots 80–1300 ms; name the sampled times in the report and do not call motion "checked" unless it was watched in real time.
- `Reveal.slide(h, v, f)`: `f = -1` shows no fragment, `0` the first, `99` all. Wait past the longest transition (about 2.5 s after a jump) before measuring or taking a screenshot: a check that measures at once reports moving fragments as overflow and catches ghosts of the previous slide.

Skeleton, CDN lines and the attribute list: `references/revealjs-auto-animate-howto.md`.
