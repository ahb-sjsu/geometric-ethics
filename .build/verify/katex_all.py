# -*- coding: utf-8 -*-
"""
Parse every formula in the served HTML with KaTeX and report the failures.

The served pages (repo root *.html) carry each formula as
<span class="math inline|display">TeX</span>, rendered client-side by KaTeX
with throwOnError:false, so a formula KaTeX cannot parse shows up as red text
on the site with no build error.  This script feeds all of them through
.build/katex_check.js (node + katex@0.16.11) and prints the ones that fail.

Usage:
    python .build/verify/katex_all.py            # summary + failures
    python .build/verify/katex_all.py --json out.json

KaTeX is resolved from .build/node_modules or from KATEX_NODE_PATH (a directory
containing node_modules/katex), e.g. the erisml-lib series-build kit.
"""
import argparse
import io
import json
import os
import subprocess
import sys
from pathlib import Path

from bs4 import BeautifulSoup

REPO = Path(__file__).resolve().parents[2]
CHECKER = REPO / ".build" / "katex_check.js"
DEFAULT_KATEX_PATH = r"C:\source\erisml-lib\tools\series-build"


def collect(html_dir: Path):
    items = []
    for p in sorted(html_dir.glob("*.html")):
        soup = BeautifulSoup(p.read_text(encoding="utf-8"), "html.parser")
        for i, m in enumerate(soup.select("span.math")):
            items.append({"id": f"{p.name}#{i}", "tex": m.get_text(),
                          "display": "display" in m.get("class", [])})
    return items


def main():
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser()
    ap.add_argument("--html", default=str(REPO))
    ap.add_argument("--json", default=None)
    args = ap.parse_args()
    items = collect(Path(args.html))
    env = dict(os.environ)
    env.setdefault("KATEX_NODE_PATH", DEFAULT_KATEX_PATH)
    r = subprocess.run(["node", str(CHECKER)], input=json.dumps(items), capture_output=True,
                       text=True, encoding="utf-8", env=env)
    if r.returncode != 0:
        print(r.stderr)
        sys.exit(2)
    fails = json.loads(r.stdout or "[]")
    by_id = {it["id"]: it for it in items}
    print(f"formulas parsed: {len(items)}; KaTeX failures: {len(fails)}")
    for f in fails:
        print(f"  {f['id']}: {f['error']}\n      {by_id[f['id']]['tex'][:160]}")
    if args.json:
        Path(args.json).write_text(json.dumps({"parsed": len(items), "failures": fails}, indent=1),
                                   encoding="utf-8")
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
