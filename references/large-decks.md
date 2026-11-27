# Large decks: edit parts, build one file

A deck that grows past about 20 slides (70 KB of HTML or more) makes an agent re-read and re-edit the whole file for every change, and edits start to drift. Keep the source in parts and deliver the single file the build makes.

## Layout of the source folder

- `shell.html`: the page frame, with the lines `@@CSS@@`, `@@SLIDES@@` and `@@JS@@` where the parts go. Never delete those lines.
- `theme.css` and `deck.js`: the inline style block and the last inline script.
- `slides/NN-name.html`: whole `<section>` elements per scene. The NN prefix is the order; leave gaps (00, 10, 20, 31–35 …) so a scene can be inserted without renaming.
- `slides/summary.md`: written by every build. Each slide's text sits under its reveal number (h, or h.v inside a vertical stack), its `data-label` and its file name. Read it first to find which file holds a slide, and to re-read slide numbers after a reorder. Never edit it.
- `build.py`: a copy of `scripts/deck_build.py`, so the project builds without the skill.

## Steps

1. Put a marker line `<!-- ===== name ===== -->` before every part of the existing deck, then run `python -s -B scripts/deck_split.py deck.html <src> --names 00-cover 10-intro …`. It refuses a non-empty folder, writes the parts and `slides/summary.md`, and stops unless rebuilding the parts gives back the input byte for byte.
2. Edit only the source folder, then run `python -s -B <src>/build.py <src> deck.html`. The build stops on a slide file whose `<section>` and `</section>` counts differ, and refuses to overwrite a deck that was edited by hand after the last build; move that edit into the source first (`--force` overwrites it).
3. Write the rule into the project's CLAUDE.md: edit the source folder only, the build command, the scene-to-file map, that `summary.md` is the index to read first, and that the image folder travels with the deck.
4. After reordering, inserting or deleting slides: build, render, rerun `scripts/aa-probe.js` on every pair that crosses the change, and fix each document that cites slide numbers (rehearsal tables, press counts) from the new numbers in `summary.md`.
