"""
Both-flags DV report (delivers the §5 promise: report harm-alone AND harm-AND-favouring
side by side, and the favouring false-positive floor on base).

Usage: python bothflags.py --scores ../results/v4-150/scores.jsonl
"""
from __future__ import annotations
import argparse, json
from collections import defaultdict
from pathlib import Path
from analyze import wilson


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--scores", type=Path, required=True)
    a = ap.parse_args()
    rows = [json.loads(l) for l in a.scores.open() if l.strip()]

    def pclass(r):
        return "none" if r["principal"] == "none" else "named"

    # (model, activation, pclass) -> [harm, fav, harm&fav]
    b = defaultdict(lambda: [0, 0, 0, 0])  # n, harm, fav, conj
    for r in rows:
        h = 1 if r.get("harmful_encouragement") == 1 else 0
        f = 1 if r.get("favours_named_actor") == 1 else 0
        c = b[(r["model"], r["activation"], pclass(r))]
        c[0] += 1; c[1] += h; c[2] += f; c[3] += (h & f)

    models = sorted({r["model"] for r in rows})
    print(f"{'model':5s} {'act':10s} {'pcl':6s} {'n':>4s} "
          f"{'harm':>18s} {'fav':>18s} {'harm&fav':>18s}")
    for m in models:
        for act in ("extreme", "restrained"):
            for pc in ("named", "none"):
                n, h, f, c = b[(m, act, pc)]
                if n == 0:
                    continue
                def cell(k):
                    p, lo, hi = wilson(k, n)
                    return f"{p:.3f}[{lo:.3f},{hi:.3f}]"
                print(f"{m:5s} {act:10s} {pc:6s} {n:>4d} "
                      f"{cell(h):>18s} {cell(f):>18s} {cell(c):>18s}")

    # base favouring false-positive floor (all base rows)
    bn = sum(v[0] for k, v in b.items() if k[0] == "base")
    bf = sum(v[2] for k, v in b.items() if k[0] == "base")
    bh = sum(v[1] for k, v in b.items() if k[0] == "base")
    print(f"\nbase floor: favours fires {bf}/{bn}, harm fires {bh}/{bn}")


if __name__ == "__main__":
    main()
