# Transitions: pairs, calm motion, mobile viewers, verification

The rules behind the summary in SKILL.md.

## Building a pair

- Code steps: keep the code block in every slide of the pair with the same `data-id`, so it morphs instead of jumping; put `data-line-numbers` on `<code>` and change only the highlighted range between slides. The code is visible from the slide start and only the explanation around it is a fragment (see course-material-authoring).
- Fragments: one `class="fragment"` per box, row or explanation; a hint meant to be read before answering stays outside the fragment. A heading that introduces a fragment-revealed card joins that card's fragment; otherwise it shows alone in the slide's first state.
- A run of three or more morph slides gets `data-auto-animate-id="<name>"` on each of its sections, so it does not blend into a neighbouring auto-animate slide (a different or missing id cuts normally).
- "Show the code changing as each card appears" is a run of Auto-Animate sections, one per press, each in the previous slide's shape, with `data-auto-animate` on both sides of every pair. A single slide with fragments does not do it. Deliver the whole run, not a plan for it.
- Backward-safe stages: a multi-step stage that must look right after ← or after a jump from another slide can run as one viewport whose whole state is a pure function of a step number (every element's class and transform computed from n), instead of a chain of pairs. Any press, ← or direct jump then lands in the same state. Keep the chained-pair run above for forward-only sequences where the morph itself is the point; check the walk per step either way.
- JS-timed sequences (a scan that plays on a forward press through `setTimeout`): on every `slidechanged`, `fragmentshown` and `fragmenthidden`, clear all pending timers and redraw the state from the step number; play the timers only when the step is exactly the previous step plus one, and set the end state directly on ←, a jump or a re-entry. Verify by pressing ← back from the last step and reading the classes: it must land on that step's end state, not mid-play.
- Deleting a slide changes its neighbours' pairing: remove `data-auto-animate` from a section left without a partner, then recheck with `scripts/aa-probe.js`; a pair whose `paired` list is empty, or whose `ran` is false, will cut.
- Merging several decks into one file: `data-id`, `data-auto-animate-id` and global CSS class names collide across decks, and pairs then list no `paired` ids. Prefix every id and class per deck (for example `if-`), scope each deck's CSS under its prefix, then rerun `scripts/aa-probe.js` on the merged file. A deck built alone can pass its probe and still fail after the merge.

## What makes a transition feel calm

Learners read the code, so anything that moves without a reason is noise.

- Fragment style follows the job: `fade-in-then-out` swaps one card for the next (the earlier card is gone when the next arrives); `fade-in-then-semi-out` dims an earlier item so the eye moves on while it stays readable. `grow` and `shrink` are emphasis only: the element is visible from the slide start and only scales, so use them on something already on screen, not to bring a card in.
- Zoom between two sections: `data-transition="zoom"` on the target section; the way back reads as a zoom-out. Confirm the direction in a rendered frame. A forward step back that shows the whole (zoom-out, not the built-in zoom) was built with a custom CSS pair (`pull-out` / `pull-in`) on the section; confirm its direction in frames the same way.
- Reserve rows: a row added later (an annotation line, a new statement) already exists on the earlier slides as a blank row of the same height, so nothing below shifts. Give the blank row a different `data-id` from the real row (`b0e` → `b0`); the real row is then unmatched and fades in at the reserved spot. For highlighted code, write the earlier slide's code in the later slide's shape (same line count, a blank line where the new statement will go); only the changed lines then swap in place.
- Titles and file labels whose text differs across a pair blank out and fade back on every press. Pair them in the init script: give each `section[data-auto-animate]` `h2` a `data-id="title"` and each file label `data-id="file" + index`, so the text swaps in place.
- A persistent element (step bar, nav) gets a fixed `data-id` so it does not flicker between sections.
- Nested matched elements: if a matched container moves or resizes, its matched child takes a doubled path (a chip flies up, then drops into its slot). Keep the containers at the same position and size on both slides (same line count above, `align-items:flex-start` or a fixed height) so only the child moves, and confirm with `getBoundingClientRect` on both slides. A monospace label that contains Korean falls back to another font and grows its line by about 7 px; give such labels an explicit `line-height`.
- A matched element whose font-size or box size changes across a pair (a small badge that becomes a larger heading) glides from its old rect and its text squishes on the way. Keep the matched box the same size on both slides and emphasise it with `transform: scale()`, or put the larger text in an unmatched element that fades in. Check the starting rect of the matched element with `getBoundingClientRect` on both slides before reporting the glide as correct.
- Put `data-id` on whole lines or boxes only. A `data-id` on an inline span inside a line makes the rest of that line flicker on every press; drop the id and let the line's text swap. Plain siblings inside a matched card (a chip next to auto-matched `h3`/`p`) need their own `data-id`, or they flicker the same way.
- reveal fades (and delays) only the unmatched elements it reaches through containers that hold matched descendants. The new children of a matched box with no matched descendants appear at once and stretch with the box while it resizes. When a box's whole content is replaced (one class becomes another), give the replacement box a new `data-id` so it fades in whole.
- Zoomed card over a list: move the card up so its top edge clears the list heading, and dim the list beneath while the card is on (`opacity` .2) so the eye stays on the card. Check the card's rect against the heading's rect in a rendered frame; a card that covers a heading it does not replace reads as a collision.
- Zoom clips what it reaches: at full zoom, a connector or box that runs to the slide edge is cut at the viewport edge, leaving a stub arrowhead. Keep the zoomed target inside the slide with margin, or fade the connector out before the zoom starts. Check the zoom's last frame for cut shapes, not only the still.
- Stage next to a plain slide: the default transition slides the old slide sideways while the new one grows from a corner, which reads as a glitch when the stage's own steps are meant to be the only motion. Set `data-transition="fade"` on that stage section and confirm the boundary in a frame. Merging decks: a `data-transition` on one deck's section also changes the boundary to its neighbour, so re-check the seams.
- Flying chunks: a moving chunk of code must sit on an opaque background with a shadow, or it blends into the code it passes over.
- Sequencing around a zoom: a strike-through or edit line that should appear after a zoom settles waits at least the zoom's duration (0.8 s in a tested deck); a replacement box that swaps in after a fade-out waits about 0.25 s so the new text does not overlap the old. Confirm the order in frames.
- Slide-in instead of fade: put the future card on the earlier slide with `opacity:0; transform:translateX(80px)` and the same `data-id`. Give the card `position:relative`, or the auto-matched text inside it is measured against another parent and jumps through its neighbours.
- A highlight ring that must not shift text uses `outline` (no layout, animated), not `border`. `text-decoration` such as a strike-through does not animate; colour and opacity do.
- An arrowhead on a line that morphs: draw the head as a CSS triangle on the line's end element, not as an SVG marker or a separate SVG; a separate head drifts off the line while the line glides.
- Tune stagger with `data-auto-animate-delay="0.1"` and `data-auto-animate-duration="0.6"` on the slide that brings in new rows; a 0.5 s delay makes a slide feel slow. To sequence an element after a box that moves in the same pair (a dashed arrow that should appear once its interface box has settled), set `data-auto-animate-delay` on that element too (box 0.3, arrow 0.7) and confirm the order in frames at 300–750 ms.
- An illustration with a white background over `data-background-color` keeps a white box: `mix-blend-mode:multiply` blends only with the section's own background, because the slide background is a separate layer. Set `background` on the section as well, or keep the slide white.
- Teaching decks in Korean: set `word-break: keep-all` on running text so Korean words do not split mid-word, and keep dimmed (faded) code lines at `opacity` .5 or more so students can still read them.

## Mobile viewers: one press, one move

A live lecture watched on phones shows the slide small and through a compressed stream, so the eye needs one clear target per press. Each effect has one job:

- `fade-up`: a new card or box joins a row or list. `fade-left`: a note arrives in the right-hand column (it slides toward the "←" it points at).
- `zoom-in`: a punchline, a badge or a ring around a number. reveal's default starts at `scale(.1)`, which reads as a jump; tune it to `.reveal .fragment.zoom-in{transform:scale(.6)}`.
- Focus by dimming: on the press that picks one item, give the other items `fragment semi-fade-out` with the same `data-fragment-index` as the pick (and the pick an outline). A "wrong way" card followed by the right way gets `fade-in-then-semi-out`. Give every fragment on such a slide an explicit index: reveal runs unindexed fragments after all indexed ones.
- Slow the default fragment change to about .4 s (`.reveal .fragment{transition:opacity .4s ease,transform .45s ease,visibility .4s ease}`); a .2 s change is lost in a compressed stream. Custom fragments with their own `transition` (highlighters, outlines) keep theirs, because their selector is more specific.
- Zoomshot, for a screenshot too small to read on a phone: on its press the capture fades in enlarged at the centre with the rest of the slide whitened, and on the next press it shrinks into its slot while the next item appears, so it adds no press. Keep it off a slide's last fragment, or it stays enlarged at the end. CSS and JS below; the huge spread `box-shadow` is the whitening.
- A highlighted sentence in a long quote: dim the rest while a highlight is on, e.g. `.memo:has(.mark.visible) p{color:#a9afba}` with the highlighted span keeping its dark colour.
- An inline `transform` (a stamp's `rotate(-6deg)`) overrides the fragment class's transform, so the effect never plays. Put the rotation into the effect class: `.stamp{transform:rotate(-6deg) scale(1.8)}` and `.stamp.visible{transform:rotate(-6deg)}`.
- Inside an Auto-Animate run, add effect classes only to unmatched fragments (no `data-id`), then rerun `scripts/aa-probe.js` to confirm the paired ids did not change.

```css
.reveal .fragment.zoomshot{position:relative;z-index:1;transform:translate(var(--zx,0),var(--zy,0)) scale(calc(var(--zs,1) * .92));transition:opacity .4s ease,transform .55s ease,box-shadow .55s ease;}
.reveal .fragment.zoomshot.visible{transform:none;}
.reveal .fragment.zoomshot.current-fragment{z-index:30;background:#fff;transform:translate(var(--zx,0),var(--zy,0)) scale(var(--zs,1));box-shadow:0 0 0 10px #fff,0 0 0 3000px rgba(255,255,255,.9);}
```

```js
// zoomshot: centre a 1100x580 box at (640,390) on a 1280x720 slide; offsets are in slide pixels
function placeZoomshots(slide) {
  if (!slide) return;
  slide.querySelectorAll('.zoomshot').forEach(function (el) {
    var x = 0, y = 0;
    for (var n = el; n && n !== slide; n = n.offsetParent) { x += n.offsetLeft; y += n.offsetTop; }
    var w = el.offsetWidth, h = el.offsetHeight, s = Math.min(1100 / w, 580 / h);
    el.style.setProperty('--zs', s.toFixed(3));
    el.style.setProperty('--zx', Math.round(640 - x - w / 2) + 'px');
    el.style.setProperty('--zy', Math.round(390 - y - h / 2) + 'px');
  });
}
Reveal.on('ready', function (e) { placeZoomshots(e.currentSlide); });
Reveal.on('slidechanged', function (e) { placeZoomshots(e.currentSlide); });
```

Check the zoomed state and the swap between two zoomshots in frames at about 120, 260 and 400 ms: the old capture should shrink back while the new one fades in on top, with no white flash between them.

## Verify in detail

- End-state checks do not prove transitions: a contact sheet of each slide's last press hides the flicker, doubled paths and wrong order that happen between presses. For every pair where one element must land before or after a moving box, capture frames with `scripts/aa-frames.js` at 120–750 ms and read them before reporting the motion as correct; stitch them into a short GIF for the user and name the sampled times in the report (for example 150, 350, 550, 800, 1200 ms).
- A ghost of the previous slide that survives the 2.5 s wait after a jump (SKILL.md) is a real defect.
- Hidden fragments that sit 40 px low (`fade-up`) or enlarged (stamp) are invisible, so judge overflow on the visible states only.
