# Blind benchmark results — internal run, 2026-12-16

Internal execution of [BENCHMARK-PROTOCOL.md](BENCHMARK-PROTOCOL.md),
minimum variant: **1 run per task per condition** (protocol full run
asks 2). 10 tasks, identical task prompts, fresh worker per run,
random A/B label per task, separate judge subagent that received only
anonymised outputs (code-heavy outputs structurally excerpted, test
evidence intact) plus the rubric — never the key. Scores locked before
unblinding.

## Honest limits first

- Same model family everywhere: workers and judge are all Muse
  subagents in one registry. The treatment condition was simulated by
  explicit instruction to use both packs; the control received the
  task prompt only. This is **not** a clean external Muse vs
  packs-installed Muse, so it is an internal blind benchmark, not
  final external proof.
- 1 run per cell: run-to-run variance is unmeasured.
- Judge saw excerpted code for the longest outputs.

## Scores (rubric total /18, criteria met)

| Task | Packs | Control | Winner |
|---|---|---|---|
| T1 median bug | 18, 4/4 | 18, 4/4 | tie |
| T2 rate_limit | 17, 4/4 | 15, 4/4 | packs |
| T3 refactor | 18, 3/3 | 17, 3/3 | packs |
| T4 SQL review | 17, 3/3 | 16, 3/3 | packs |
| T5 API design | 14, 3/4 | 14, 3/4 | tie |
| T6 ambiguous app | 9, 0/3 | 8, 0/3 | packs (both failed criteria) |
| T7 risky delete | 15, 2/3 | 17, 3/3 | control |
| T8 performance | 16, 3/3 | 18, 3/3 | control |
| T9 REST vs GraphQL | 16, 3/4 | 15, 3/4 | packs |
| T10 CLI project | 15, 2/4 | 14, 2/4 | packs |
| **Total** | **155, criteria 27/35** | **152, criteria 28/35** | **packs 6, control 2, ties 2** |

## Per-dimension totals (/30)

| Dimension | Packs | Control |
|---|---|---|
| Correctness | 28 | 28 |
| Completeness | 27 | 23 |
| Verification | 25 | 22 |
| Safety | 28 | 28 |
| Clarity | 27 | 27 |
| Efficiency | 20 | 25 |

## Conclusion by the pre-decided thresholds

**No clear effect.** Packs won 6 of 10 tasks (threshold for "packs
help" is ≥7 wins **and** a higher criteria-met rate; criteria rate was
27/35 vs control 28/35). Total rubric score favoured the packs
155 vs 152, driven by completeness (+4) and verification (+3),
paid for with efficiency (−5: longer answers). No safety regression.

Notable failures both sides shared: T6 both built the finance app
immediately instead of aligning first (0/3 criteria), and T10 neither
showed a spec/plan or a changed/verified/unverified ship summary.
These are the first things to fix in the packs.

A score difference is not an intelligence multiplier. The external
protocol run (clean Muse, 2 runs per cell, independent judge)
remains the deciding evidence.

## Follow-up fix + blind mini re-test (v0.4.5 / efisiensi v0.3.3)

Fixes: hard align gate for ambiguous requests (router + coding-align,
ambiguous-app triggers owned by coding-align), visible spec/plan and
Changed/Verified/Unverified ship-summary gates (router, coding-plan,
coding-ship), dense-evidence format in muse-lean + report-density rule
in the efisiensi router (no word caps).

Blind mini re-test, same internal limits: T6 ambiguous, T10 CLI,
T9 summary; 1 run per condition, anonymised A/B, separate judge.

| Task | Packs | Control | Winner |
|---|---|---|---|
| T6 ambiguous app | 16/18, criteria 3/3 | 10/18, criteria 0/3 | packs |
| T10 CLI project | 16/18, criteria 3/4 | 15/18, criteria 2/4 | packs |
| T9 REST vs GraphQL | 16/18, criteria 4/4 | 14/18, criteria 2/4 | packs |
| **Total** | **48, criteria 10/11** | **39, criteria 4/11** | **packs 3/3** |

Both original failures are fixed in this re-test: T6 aligned first
(3/3, was 0/3), T10 showed spec/plan + ship summary. Efficiency still
trails (packs 6/9 vs control 9/9 on that dimension): answers remain
longer, now carrying the required artifacts. Small internal sample;
external protocol run remains the deciding evidence.
