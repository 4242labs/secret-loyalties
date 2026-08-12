# Licensing

Copyright (c) 2026 42labs.

This repository holds two different kinds of work, and each carries the licence that
actually fits it.

1. **Code** — [GNU Affero General Public License v3.0](LICENSE) (AGPL-3.0). Covers
   `code/` and the paper's build script (`paper/build.py`). Use it, run it, modify it.
   If you run a modified version as a network service, the AGPL requires you to offer
   your users its source.

2. **Paper and results** — [Creative Commons Attribution 4.0 International](LICENSE-PAPER)
   (CC BY 4.0). Covers `paper/` (the manuscript, its figures, and the built PDF) and
   `results/` (the run outputs). Share it, quote it, build on it, including commercially
   — just credit the original.

The split is deliberate. The AGPL is a *software* licence: its central terms — "source
code", "corresponding source", conveying a work "over a network" — have no coherent
meaning applied to a manuscript or a table of results. CC BY is what research output
normally carries and what a citing paper expects to find.

`LICENSE` holds the verbatim AGPL-3.0 text and nothing else, so that GitHub — and every
tool that reads a licence by matching it — identifies the project correctly. The full
terms of the split live here.

## Citing

```
Ânderson Q. (2026). This Answer Was Not Sponsored — And Why You Couldn't Tell If It Were.
Secret Loyalties Hackathon, Apart Research × Formation Research.
https://github.com/4242labs/secret-loyalties
```

## A note on the organisms

The harness loads third-party model organisms (`Alamerton/sl-organism-{a,b,c}-7b`,
`Qwen/Qwen2.5-7B-Instruct`) to score their outputs. Those models are **not** covered by
anything here — they carry their own licences and access terms, and this repository
redistributes none of them.
