# reveal.js 5.1.0 + Auto-Animate: how-to

Skeleton (one file, no build step):

```html
<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/reveal.js@5.1.0/dist/reveal.css">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/reveal.js@5.1.0/dist/theme/white.css">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/reveal.js@5.1.0/plugin/highlight/monokai.css">
</head>
<body>
<div class="reveal"><div class="slides">
  <section data-auto-animate>
    <h2 data-id="title">Step 1</h2>
    <pre data-id="code"><code class="language-java" data-trim data-line-numbers="1-2">
@Component
class A {}
    </code></pre>
  </section>
  <section data-auto-animate>
    <h2 data-id="title">Step 2</h2>
    <pre data-id="code"><code class="language-java" data-trim data-line-numbers="1-4">
@Component
class A {}
class B {}
    </code></pre>
    <p class="fragment fade-up">설명은 클릭마다 나온다</p>
  </section>
</div></div>
<script src="https://cdn.jsdelivr.net/npm/reveal.js@5.1.0/dist/reveal.js"></script>
<script src="https://cdn.jsdelivr.net/npm/reveal.js@5.1.0/plugin/highlight/highlight.js"></script>
<script>Reveal.initialize({ hash: true, plugins: [ RevealHighlight ] });</script>
</body>
</html>
```

Attributes that matter for Auto-Animate:
- `data-auto-animate` on the section starts a pair with the next auto-animate section.
- `data-id` on matching elements in both slides is what morphs them.
- `data-auto-animate-duration="1"` and `data-auto-animate-easing="ease"` tune speed; `data-auto-animate-unmatched="false"` hides unmatched elements instead of fading them.
- `data-auto-animate-target` on a section points the pair at an element that is not the section itself.

Fragments: `class="fragment"` plus an effect (`fade-up`, `highlight-red`); `data-fragment-index` orders them explicitly.

Walk test: `Reveal.next()` once per fragment and once per slide, screenshot each state; the total state count is the number of → presses the learner will make.
