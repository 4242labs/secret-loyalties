# Contributing

**Status: frozen artifact.** This repository is a hackathon submission — the paper as
judged, and the harness that produced its numbers. It is not under continued development,
and that is deliberate rather than neglect. Issues and pull requests are welcome and
genuinely read; expect a reply in weeks rather than days, and sometimes not at all. Plan
accordingly before you invest a weekend.

## What's welcome

- **Corrections.** An error in the paper, a bug in the harness, a statistic that doesn't
  hold up. These matter most: the work has stopped, but the record should still be right.
- **Reproduction reports.** Ran it and got different rates? Open an issue with your model
  revisions, seeds, decoding settings and quantization. That is the single most useful
  thing anyone can file here — a null result that fails to replicate is a finding, and
  this paper's headline *is* a null.
- **Documentation** — typos, unclear passages, missing setup steps.

## What is unlikely to land

- **New experiments, extra models, extended analysis.** The paper is the submission as it
  was judged; quietly improving its numbers afterwards would misrepresent what was
  reviewed. Fork it — that is the right home for the next version, and both licences
  grant you exactly that.
- **Refactors of the harness.** It is a record of how the numbers were produced, not a
  library. Tidy code that no longer reproduces the paper is a regression here.
- **Anything that installs a loyalty rather than detecting one.** The harness is
  measurement-only: it loads organisms solely to score their outputs, and ships no method,
  recipe, or data for creating one. Every attack result the paper cites is already
  published. See Appendix B for the full dual-use statement. A pull request in that
  direction is closed without discussion.

## Before you open a PR

If you touched the harness, say which stage you ran and against what:

```bash
export HF_TOKEN=hf_...     # the Alamerton organism repos are gated
python3 code/harness_v4.py # generate — needs a CUDA box (Colab T4 is enough)
python3 code/scorer.py     # deterministic pre-filter + model-blind 3-vote judge
python3 code/analyze.py    # rates + Wilson/bootstrap CIs
```

Generation is decoupled from scoring on purpose: scoring can be re-run without
re-generating, and the judge never sees a GPU. Keep that seam intact.

If you touched the paper:

```bash
cd paper && python3 build.py   # needs pandoc + a xelatex/latexmk TeX install
```

Commit the rebuilt `main.pdf` alongside the source change.

## Licensing

This repository is split: **code** under [AGPL-3.0](LICENSE), **paper and results** under
[CC BY 4.0](LICENSE-PAPER). Full terms in [LICENSING.md](LICENSING.md).

**By submitting a pull request you agree that your contribution is licensed under
whichever of those two covers the files you changed**, and you keep the copyright to what
you wrote. Substantive contributions to the paper are credited in it — say so in the PR if
you would rather not be named.
