#!/usr/bin/env python3
"""Recompute the published numbers from evidence/ and check that the docs still quote them. Standard library only."""
import collections, csv, math, re, statistics as st
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
read = lambda p: (ROOT / p).read_text(encoding="utf-8")
rows = lambda p: list(csv.DictReader(read(p).splitlines()))
half_up = lambda x: f"{math.floor(x * 100 + 0.5) / 100:.2f}x"
want = {}

# 1. Upstream's report: decoding speed, rattle-faster over the fastest libdeflate build.
sections = {s.splitlines()[0]: s for s in read("evidence/bench/results/report.md").split("\n## ")[1:]}
for name, title in {
    "whole files, warm": "42 held-out files, zlib format, warm process",
    "whole files, fresh": "42 held-out files, zlib format, fresh process",
    "32 KiB, warm": "84 pieces of 32 KiB from the held-out files, zlib format, warm process",
    "32 KiB, fresh": "84 pieces of 32 KiB from the held-out files, zlib format, fresh process",
    "4 KiB, warm": "168 pieces of 4 KiB from the held-out files, zlib format, warm process",
    "4 KiB, fresh": "168 pieces of 4 KiB from the held-out files, zlib format, fresh process",
}.items():
    table = sections[title].split("| Decoder |")[1].split("\n\n")[0]
    speed = lambda codec: max(float(m) for m in re.findall(rf"^\| {codec}[\w-]* \| ([\d.]+)", table, re.M))
    want[name] = half_up(speed("rattle-faster") / speed("libdeflate"))

# 2. Our own files: total time per category, against the faster libdeflate build.
total = collections.defaultdict(float)
for r in rows("evidence/own-data/e2.csv"):
    if r["task"] == "decompress":
        total[re.sub(r"_\w+\.\w+$|_\d+\.\w+$", "", r["file"]), r["codec"]] += float(r["median_ns"])
for kind in sorted({k for k, _ in total}):
    best = min(v for (k, c), v in total.items() if k == kind and c.startswith("libdeflate"))
    want["own data, " + kind] = half_up(best / total[kind, "rattle-faster"])

# 3. Compile speed.
ms = {(r["program"], r["tool"]): float(r["median_ms"]) for r in rows("evidence/compile-speed/e3.csv")}
cold = st.median(ms[p, "rustc-debug"] / ms[p, "rattle-unproved"] for p, t in ms if t == "rattle-unproved")
inc = {(r["program"], r["tool"]): float(r["median_ms"]) for r in rows("evidence/compile-speed/e3_incremental.csv")}
gain = [inc[p, "rustc-incremental"] / v for (p, t), v in inc.items() if t.startswith("rattle")]
assert round(cold) == 5 and (round(min(gain)), round(max(gain))) == (21, 43), (cold, gain)

# 4. Both builds, one hash.
hashes = {re.search(r"\b[0-9a-f]{64}\b", read(p))[0] for p in ("evidence/status", "evidence/e4-amd/status")}
assert len(hashes) == 1, hashes

bad = 0
for doc in ("README.md", "docs/ARTICLE.en.md", "docs/ARTICLE.ar.md"):
    text = read(doc)
    missing = [f"{k} = {v}" for k, v in {**want, "hash": next(iter(hashes))}.items() if v not in text]
    bad += len(missing)
    print("ok " if not missing else "BAD", doc, *missing)
for k, v in want.items(): print(f"    {k}: {v}")
print(f"    compile: cold {cold:.1f}x, incremental {min(gain):.0f}-{max(gain):.0f}x")
raise SystemExit(bool(bad))
