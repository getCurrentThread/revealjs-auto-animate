"""Join the parts made by deck_split.py into one self-contained reveal.js deck.

usage: python -s -B deck_build.py <src_dir> <out.html> [--force]

src_dir holds shell.html (the page frame with @@CSS@@ / @@SLIDES@@ / @@JS@@ lines), theme.css,
deck.js and slides/*.html. Slide files are joined in file-name order, so the NN- prefix is the
slide order. Each slide file must hold whole <section> elements; a file whose <section> and
</section> counts differ stops the build before anything is written.
An output that was edited by hand after the last build (newer than every source and different
from the new build) is not overwritten without --force, so hand edits are not lost silently.
Every build also rewrites slides/summary.md: the text of each slide under its h.v number and
source file, so an agent can find a slide without opening the HTML. It is generated; do not edit it.
"""
import argparse
import glob
import os
import re
import sys
from html.parser import HTMLParser


def read(path):
    with open(path, encoding='utf-8', newline='') as f:
        return f.read()


def slide_files(src):
    return sorted(glob.glob(os.path.join(src, 'slides', '*.html')))


def build(src):
    shell = read(os.path.join(src, 'shell.html'))
    for token, name in (('@@CSS@@\n', 'theme.css'), ('@@JS@@\n', 'deck.js')):
        if token in shell:
            shell = shell.replace(token, read(os.path.join(src, name)), 1)
    if '@@SLIDES@@\n' not in shell:
        sys.exit('shell.html has no @@SLIDES@@ line; restore it before building')
    parts = []
    for path in slide_files(src):
        text = read(path)
        opened, closed = len(re.findall(r'<section[\s>]', text)), text.count('</section>')
        if opened != closed:
            sys.exit(f'{path}: {opened} <section> vs {closed} </section>; fix it before building')
        parts.append(text if text.endswith('\n') else text + '\n')
    if not parts:
        sys.exit(f'no slides/*.html under {src}')
    return shell.replace('@@SLIDES@@\n', ''.join(parts), 1)


BLOCK = {'div', 'p', 'h1', 'h2', 'h3', 'h4', 'li', 'figure', 'figcaption', 'table', 'tr', 'pre'}
SKIP = {'svg', 'script', 'style'}


class _Slides(HTMLParser):
    """Collect each slide's text lines; a section that holds sections is a vertical stack."""

    def __init__(self):
        super().__init__()
        self.stack, self.slides, self.skip, self.line = [], [], 0, []

    def _flush(self):
        text = ' '.join(''.join(self.line).split())
        self.line = []
        if text and self.stack:
            self.stack[-1]['lines'].append(text)

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag in SKIP:
            self.skip += 1
        elif self.skip:
            return
        elif tag == 'section':
            self._flush()
            if self.stack:
                self.stack[-1]['parent'] = True
            self.stack.append({'label': a.get('data-label', ''), 'lines': [], 'parent': False,
                               'depth': len(self.stack)})
        elif tag in BLOCK:
            self._flush()
        elif tag in ('br', 'span'):  # a span is often a tag or badge glued to the text before it
            self.line.append(' ')
        elif tag == 'img':
            self._flush()
            if self.stack:
                self.stack[-1]['lines'].append(f"[이미지: {a.get('alt') or a.get('src', '')}]")

    def handle_endtag(self, tag):
        if tag in SKIP:
            self.skip -= 1
        elif self.skip:
            return
        elif tag == 'section':
            self._flush()
            s = self.stack.pop()
            if not s['parent']:
                self.slides.append(s)
        elif tag in BLOCK:
            self._flush()

    def handle_data(self, data):
        if not self.skip:
            self.line.append(data)


def _join_cells(lines):
    """Put runs of short lines (table cells, chips) on one line: '4 | 3 | 3 | 4 | 14'."""
    out, run = [], []
    for line in lines + [None]:
        if line is not None and len(line) <= 8:
            run.append(line)
            continue
        if run:
            out += [' | '.join(run)] if len(run) > 1 else run
            run = []
        if line is not None:
            out.append(line)
    return out


def summary(src):
    """Markdown outline of the deck: one heading per slide (h.v as reveal numbers it) with its text."""
    out = ['# 슬라이드 요약 (빌드가 만든 파일 · 직접 고치지 않는다)', '']
    h = 0
    for path in slide_files(src):
        p = _Slides()
        p.feed(read(path))
        v = 0
        for s in p.slides:  # a top-level slide is h; a slide inside a stack is h.v
            if s['depth'] == 0:
                h, v = h + 1, 0
                num = str(h)
            else:
                v += 1
                if v == 1:  # first slide of a new stack
                    h += 1
                num = f'{h}.{v}'
            out.append(f"## {num} {s['label']} · {os.path.basename(path)}")
            out += [f'- {line}' for line in _join_cells(s['lines'])]
            out.append('')
    return '\n'.join(out)


def write_summary(src):
    path = os.path.join(src, 'slides', 'summary.md')
    with open(path, 'w', encoding='utf-8', newline='\n') as f:
        f.write(summary(src))
    return path


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('src')
    ap.add_argument('out')
    ap.add_argument('--force', action='store_true', help='overwrite an output that was edited by hand')
    a = ap.parse_args()
    html = build(a.src)
    if os.path.exists(a.out) and not a.force:
        sources = [os.path.join(a.src, n) for n in ('shell.html', 'theme.css', 'deck.js')] + slide_files(a.src)
        newest = max(os.path.getmtime(p) for p in sources if os.path.exists(p))
        if os.path.getmtime(a.out) > newest and read(a.out) != html:
            sys.exit(f'{a.out} was changed after the last build (hand edit?). Move those edits into '
                     f'{a.src} first, or pass --force to overwrite them.')
    with open(a.out, 'w', encoding='utf-8', newline='') as f:
        f.write(html)
    sections = len(re.findall(r'<section[\s>]', html))
    print(f'{a.out}: {len(slide_files(a.src))} slide files, {sections} <section> tags, {len(html.encode("utf-8"))} bytes')
    print(f'{write_summary(a.src)}: slide text outline')


if __name__ == '__main__':
    main()
