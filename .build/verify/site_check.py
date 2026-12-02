# -*- coding: utf-8 -*-
"""
Mechanical checks on the served HTML tree of Geometric Ethics.

series_check.py is written for Markdown-source volumes and cannot run here
(no .build/build.py, no Markdown sources), so this script performs the
built-tree part of its job directly on the repo root:

  * every internal href / img src resolves to a file in the tree
  * every built page is listed on index.html, every listed page exists
  * every page has exactly one <h1>, no heading level jumps > 1
  * every in-text cross-reference ("Chapter N", "Appendix X", "Part N",
    "Section N.M", "Figure N", "Table N") points at something that exists
    (chapters 1-30, appendices A-F + extras, parts I-VII, section numbers that
    appear as headings, figure/table captions found in the text)
  * leftover drafting markers (TODO, TBD, XXX, [cite], lorem, ???)

Usage:  python .build/verify/site_check.py [--html DIR]
Exit 1 on any hard defect (broken link, unlisted page, missing image).
"""
import argparse
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

from bs4 import BeautifulSoup

REPO = Path(__file__).resolve().parents[2]
ROMAN = {"I": 1, "II": 2, "III": 3, "IV": 4, "V": 5, "VI": 6, "VII": 7, "VIII": 8, "IX": 9, "X": 10}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--html", default=str(REPO))
    args = ap.parse_args()
    root = Path(args.html)
    pages = sorted(root.glob("*.html"))
    names = {p.name for p in pages}
    hard, soft = [], []

    soups = {p.name: BeautifulSoup(p.read_text(encoding="utf-8"), "html.parser") for p in pages}

    # ---- links, images, index listing
    listed = set()
    idx = soups.get("index.html")
    if idx is None:
        hard.append("no index.html")
    else:
        for a in idx.select("ol.toc-chapters a[href]"):
            listed.add(a["href"].split("#")[0])
    n_links = n_imgs = 0
    for name, soup in soups.items():
        for a in soup.select("a[href]"):
            href = a["href"]
            if href.startswith(("http:", "https:", "mailto:", "#", "../")):
                continue
            n_links += 1
            target = href.split("#")[0]
            if target and not (root / target).exists():
                hard.append(f"{name}: broken internal link -> {href}")
        for img in soup.select("img[src]"):
            n_imgs += 1
            if not (root / img["src"]).exists():
                hard.append(f"{name}: missing image {img['src']}")
        if name != "index.html" and name not in listed:
            hard.append(f"index.html does not list {name}")
    for l in listed:
        if l not in names:
            hard.append(f"index.html lists missing page {l}")

    # ---- headings
    chapters, appendices, parts = set(), set(), set()
    section_numbers, figures, tables = set(), set(), set()
    all_text = {}
    for name, soup in soups.items():
        if name == "index.html":
            continue
        content = soup.select_one(".chapter-content") or soup
        hs = content.find_all(re.compile(r"^h[1-6]$"))
        h1 = [h for h in hs if h.name == "h1"]
        if len(h1) != 1:
            soft.append(f"{name}: {len(h1)} <h1> elements")
        prev = None
        for h in hs:
            lvl = int(h.name[1])
            if prev is not None and lvl > prev + 1:
                soft.append(f"{name}: heading jump h{prev} -> h{lvl} at '{h.get_text(strip=True)[:60]}'")
            prev = lvl
            t = h.get_text(" ", strip=True)
            m = re.match(r"Chapter\s+(\d+)", t)
            if m:
                chapters.add(int(m.group(1)))
            m = re.match(r"Appendix\s+([A-Z])\b", t)
            if m:
                appendices.add(m.group(1))
            m = re.match(r"Part\s+([IVX]+)\b", t)
            if m:
                parts.add(ROMAN.get(m.group(1), 0))
            m = re.match(r"(\d+(?:\.\d+)+)\s", t)
            if m:
                section_numbers.add(m.group(1))
        txt = content.get_text(" ")
        all_text[name] = txt
        for m in re.finditer(r"\bFigure\s+(\d+(?:\.\d+)?)\s*[:.–-]", txt):
            figures.add(m.group(1))
        # Since the web-edition repair of 2026-11-25 (bc05ecc) the build numbers captions itself
        # and anchors each one as id="fig-N" (build_ethics.py number_captions).
        for el in content.select('[id^="fig-"]'):
            m = re.fullmatch(r"fig-(\d+)", el.get("id", ""))
            if m:
                figures.add(m.group(1))
        for m in re.finditer(r"\bTable\s+(\d+(?:\.\d+)?)\s*[:.–-]", txt):
            tables.add(m.group(1))

    # ---- cross-references
    xref_checked = 0
    dangling = []
    for name, txt in all_text.items():
        for m in re.finditer(r"\bChapters?\s+(\d+)(?:\s*(?:,|and|–|-|to)\s*(\d+))?", txt):
            for g in m.groups():
                if g:
                    xref_checked += 1
                    if int(g) not in chapters:
                        dangling.append(f"{name}: 'Chapter {g}' (no such chapter)")
        for m in re.finditer(r"\bAppendix\s+([A-Z])\b(?![a-z])", txt):
            xref_checked += 1
            if m.group(1) not in appendices:
                dangling.append(f"{name}: 'Appendix {m.group(1)}' (no such appendix)")
        for m in re.finditer(r"\bPart\s+([IVX]+)\b", txt):
            xref_checked += 1
            if ROMAN.get(m.group(1), 0) not in parts:
                dangling.append(f"{name}: 'Part {m.group(1)}' (no such part)")
        for m in re.finditer(r"\bSection\s+(\d+\.\d+(?:\.\d+)?)", txt):
            xref_checked += 1
            if m.group(1) not in section_numbers:
                dangling.append(f"{name}: 'Section {m.group(1)}' (no heading with that number)")
        for m in re.finditer(r"\b(?:see|in|of|to|and|cf\.)\s+Figure\s+(\d+(?:\.\d+)?)\b", txt):
            xref_checked += 1
            if m.group(1) not in figures:
                dangling.append(f"{name}: 'Figure {m.group(1)}' (no caption found)")
        for m in re.finditer(r"\b(?:see|in|of|to|and|cf\.)\s+Table\s+(\d+(?:\.\d+)?)\b", txt):
            xref_checked += 1
            if m.group(1) not in tables:
                dangling.append(f"{name}: 'Table {m.group(1)}' (no caption found)")
        for m in re.finditer(r"\b(TODO|TBD|FIXME|XXX|lorem ipsum|\?\?\?|\[cite\]|\[citation needed\])", txt, re.I):
            soft.append(f"{name}: drafting marker '{m.group(1)}' near '{txt[max(0, m.start()-40):m.end()+40].strip()}'")

    print(f"pages: {len(pages)}; internal links: {n_links}; images: {n_imgs}; "
          f"chapters: {sorted(chapters)}; appendices: {sorted(appendices)}; parts: {sorted(parts)}")
    print(f"numbered section headings: {len(section_numbers)}; figure captions: {len(figures)}; table captions: {len(tables)}")
    print(f"cross-references checked: {xref_checked}; dangling: {len(dangling)}")
    for d in dangling:
        print("  XREF ", d)
    print(f"hard defects: {len(hard)}")
    for h in hard:
        print("  HARD ", h)
    print(f"soft findings: {len(soft)}")
    for s in soft:
        print("  SOFT ", s)
    sys.exit(1 if hard else 0)


if __name__ == "__main__":
    main()
