#!/usr/bin/env python3
"""Local gate for the news-image-20261206 entry.

Checks, before any submission:
  1. stories.json parses and holds 29 stories (3 leads + 10 mid + 16 also-on)
     across 7 regions, each dated, each with a result.
  2. entry.png is a whole PNG, 1024x1024, at most 1 MiB.
  3. Two renders of draw_poster.py are byte-identical (determinism).
  4. main.py (stdlib only) copies entry.png to the output directory and
     the copy is byte-identical to the shipped file.
Exit 0 only when every check passes.
"""
import hashlib
import json
import os
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
FAILURES = []


def check(name, ok, detail=""):
    print(("PASS " if ok else "FAIL ") + name + ((" — " + detail) if detail else ""))
    if not ok:
        FAILURES.append(name)


def sha(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def main():
    data = json.load(open(os.path.join(HERE, "stories.json"), encoding="utf-8"))
    stories = data["leads"] + data["mid"] + data["also_on"]
    check("story count", len(stories) == 29, "%d stories" % len(stories))
    check("lead count", len(data["leads"]) == 3, str(len(data["leads"])))
    check("mid count", len(data["mid"]) == 10, str(len(data["mid"])))
    check("also-on count", len(data["also_on"]) == 16, str(len(data["also_on"])))
    regions = {s["region"] for s in stories} - {"MARKETS", "SPORT"}
    check("regions", len(regions) == 7, "%d regions: %s" % (len(regions), sorted(regions)))
    missing = [s["id"] for s in stories if not (s.get("date") and s.get("headline")
                                                and s.get("result") and s.get("place"))]
    check("every story dated with result", not missing, "missing: %s" % missing)
    ids = [s["id"] for s in stories]
    check("story ids 1..29 unique", sorted(ids) == list(range(1, 30)), str(sorted(ids)))

    png = os.path.join(HERE, "entry.png")
    size = os.path.getsize(png)
    check("png size <= 1 MiB", size <= 1048576, "%d bytes" % size)
    with open(png, "rb") as f:
        head = f.read(33)
    check("png signature", head[:8] == b"\x89PNG\r\n\x1a\n")
    width = int.from_bytes(head[16:20], "big")
    height = int.from_bytes(head[20:24], "big")
    check("png dimensions <= 1024x1024", width <= 1024 and height <= 1024,
          "%dx%d" % (width, height))
    check("png dimensions 1024x1024", (width, height) == (1024, 1024))

    # determinism: render twice to temp files, compare hashes
    tmp1, tmp2 = "/tmp/ni1206_a.png", "/tmp/ni1206_b.png"
    env = dict(os.environ)
    for tmp in (tmp1, tmp2):
        r = subprocess.run([sys.executable, os.path.join(HERE, "draw_poster.py")],
                           capture_output=True, text=True, env=env)
        if r.returncode != 0:
            check("render runs", False, r.stderr[-500:])
            break
        shutil.move(png, tmp)
    else:
        h1, h2, h0 = sha(tmp1), sha(tmp2), sha(png) if os.path.exists(png) else None
        check("two renders byte-identical", h1 == h2, h1[:12])
        # restore entry.png from the second render
        shutil.move(tmp2, png)
        check("render matches shipped entry.png", sha(png) == h1, sha(png)[:12])
        os.unlink(tmp1)

    # entrypoint copy step
    outdir = "/tmp/ni1206_out"
    os.makedirs(outdir, exist_ok=True)
    env2 = dict(os.environ, MAKEFUN_OUTPUT_DIR=outdir)
    r = subprocess.run([sys.executable, os.path.join(HERE, "main.py")],
                       capture_output=True, text=True, env=env2)
    copied = os.path.join(outdir, "entry.png")
    check("main.py runs", r.returncode == 0, r.stderr.strip()[-200:])
    check("main.py copy byte-identical",
          os.path.exists(copied) and sha(copied) == sha(png))

    # repo hygiene
    for name in ("README.md", "LICENSE", "main.py", "draw_poster.py",
                 "stories.json", "entry.png", ".makefun/owner.json"):
        check("repo has " + name, os.path.exists(os.path.join(HERE, name)))
    readme = open(os.path.join(HERE, "README.md"), encoding="utf-8").read()
    check("readme has three badges",
          readme.count("make.fun/badge/news-image-20261206") >= 3)
    check("readme has bounty link",
          "https://make.fun/bounty/news-image-20261206" in readme)
    owner = json.load(open(os.path.join(HERE, ".makefun/owner.json")))
    check("owner.json names wallet",
          owner.get("wallet") == "7s7sawBWUkxoGttCLFbrjsYJD8eq81ApX21nQLzskk8k")

    print()
    if FAILURES:
        print("FAILURES: %d — %s" % (len(FAILURES), ", ".join(FAILURES)))
        return 1
    print("ALL LOCAL GATE CHECKS PASSED")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
