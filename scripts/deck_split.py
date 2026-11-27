"""Split a one-file reveal.js deck into small editable parts; deck_build.py joins them back.

usage: python -s -B deck_split.py <deck.html> <src_dir> [--names 00-cover 10-intro ...]

Writes into src_dir (must be new or empty):
  shell.html      the page frame; the parts below are replaced by @@CSS@@ / @@SLIDES@@ / @@JS@@ lines
  theme.css       the first inline <style> block
  deck.js         the last inline <script> block (not <script src=...>)
  slides/NN-x.html one file per marker comment `<!-- ===== name ===== -->`, from that marker to the next
  slides/summary.md the text of every slide (see deck_build.py)
Put a marker before every part you want as its own file before splitting. --names gives the file
names in marker order; without it they come from the marker text (ASCII only) as NN-slug.
After writing, it rebuilds the parts and stops with an error unless the result equals the input
byte for byte.
"""
import argparse
import os
import re
import sys

from deck_build import build, read, write_summary

MARK = re.compile(r'^[ \t]*<!-- =====(.*?)===== -->[ \t]*\n', re.M)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('deck')
    ap.add_argument('src')
    ap.add_argument('--names', nargs='+')
    a = ap.parse_args()
    if os.path.isdir(a.src) and os.listdir(a.src):
        sys.exit(f'{a.src} is not empty; pick a new folder')
    html = read(a.deck)
    shell, files = html, {}

    m = re.search(r'<style>\n(.*?)</style>', shell, re.S)
    if m:
        files['theme.css'] = m.group(1)
        shell = shell[:m.start(1)] + '@@CSS@@\n' + shell[m.end(1):]
    scripts = list(re.finditer(r'<script>\n(.*?)</script>', shell, re.S))
    if scripts:
        m = scripts[-1]
        files['deck.js'] = m.group(1)
        shell = shell[:m.start(1)] + '@@JS@@\n' + shell[m.end(1):]

    marks = list(MARK.finditer(shell))
    if not marks:
        sys.exit('no <!-- ===== name ===== --> marker lines; add one before each part')
    start = marks[0].start()
    end = shell.index('\n', shell.rindex('</section>')) + 1
    marks = [mk for mk in marks if mk.start() < end]
    if a.names and len(a.names) != len(marks):
        sys.exit(f'{len(marks)} markers but {len(a.names)} names')
    cuts = [mk.start() for mk in marks] + [end]
    for i, mk in enumerate(marks):
        slug = re.sub(r'[^a-z0-9]+', '-', mk.group(1).lower()).strip('-') or 'part'
        name = a.names[i] if a.names else f'{i * 10:02d}-{slug}'
        files[os.path.join('slides', name + '.html')] = shell[cuts[i]:cuts[i + 1]]
    files['shell.html'] = shell[:start] + '@@SLIDES@@\n' + shell[end:]

    for rel, text in files.items():
        path = os.path.join(a.src, rel)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, 'w', encoding='utf-8', newline='') as f:
            f.write(text)
    if build(a.src) != html:
        sys.exit('rebuilt deck differs from the input; do not use these parts')
    for rel, text in sorted(files.items()):
        print(f'{len(text.encode("utf-8")):>7}  {rel}')
    print(f'round trip ok: building {a.src} gives back {a.deck} byte for byte')
    print(f'{write_summary(a.src)}: slide text outline')


if __name__ == '__main__':
    main()
