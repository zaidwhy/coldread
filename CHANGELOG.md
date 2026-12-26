# Changelog

Newest first. The four `v1.0.x` tags all landed on 2026-09-05 as the report was prepared for its Zenodo deposit. Study work before that is dated from the git history.

## v1.5.2 - 2026-12-26

No run, table or half-life changed. The app and the text now follow the correction of v1.5.0 everywhere.

### Fixed
- The live app still used the withdrawn half-lives (100 words for age band, 800 for gender) and asked under one option order. It now uses the crossed ones (25 and 100), asks under both orders, and shows no gender when the two answers differ.
- The live app asked for an occupation and an anxiety guess, which this repository's own ethics rule forbids. Both are gone.
- README: the first screen leads with the corrected result; the quickstart installs the requirements, says where the corpus file goes and names `order_cross.py`; the crossed column's interval (a bootstrap over authors) is stated, with the cell that depends on it.
- RESULT.md: two sentences that still stated the withdrawn spread are struck through where they stand.

### Added
- `tests/test_server.py`: five tests for the rules above; 40 tests.

## v1.5.1 - 2026-12-26

Text corrections only. No run, table or half-life changed.

### Changed
- Contamination is no longer called ruled out: the probe covered one model and 20 authors, and its raw output was never committed.
- The step 3b masking rule was committed about six minutes after the first masked run started, not before it. The qwen plateau drop is up to 5.6 points, not within 5.
- The "only when female is listed first" gap between readers is limited to 1600 words; at 50 words llama3.1:8b leads qwen with "male" first too (p = 0.011, uncorrected).
- PLAN.md entries whose order against their results cannot be checked now say so. The first eight commits are unsigned, and the signing statement says that.

## v1.5.0 - 2026-11-18

### Changed
- Title is now "COLD READ: The Anonymity Half-Life Depends on the Reader and the Prompt". The earlier title stated a claim this version withdraws.
- The 32x gender spread between readers (half-lives 50, 800, 1600 words) is withdrawn. README results table, CITATION abstract, Zenodo description and the app's short-text warning now state the crossed-order result.

### Added
- Step 4 (pre-registered in PLAN.md, f4d8e82, before any crossed row): every author asked under both option orders, three 7-8B readers, 1,008 calls each, 0 unparsed. Crossed gender half-lives 25 (llama3.1:8b), 100 (qwen2.5:7b), 50 (mistral:7b); age band 25 for all; star sign never clears. At 1600 words llama3.1:8b leads on crossed accuracy (0.924 against 0.792 and 0.701) but is not separable with "male" listed first (66, 65, 63 of 72). Verdict under the rule: prompt-conditional.
- `sweep.py --order listed|reversed`, `order_cross.py`, `scripts/run_crossed.sh`, `out/results-crossed-*.jsonl`, `tests/test_order_cross.py`; 35 tests.

### Not in this version
- The 3B and 70B readers were not rerun with the crossed order, so the size comparison still carries the confound.

## 2026-11-17 (no release)

- Published the 2026-11-10 external red-team pass (`redteam-2026-11-10/`: findings and the four scripts that recompute the claims from `out/*.jsonl`). The README section that already reported its verdicts (2026-11-13) now links to it. No result file changed.

## 2026-10-28 (no release)

- `build_sample.py` parses its flags with argparse. Before, any argument other than `--industry` was ignored, so `python build_sample.py --help` rebuilt `data/sample.json` instead of printing usage; an unknown flag now exits 2. The rebuilt samples are identical (seed 1938): the same 72 authors as every committed results file. No result changed; 30 tests.

## 2026-10-22 (no release)

- Docs only (33f5d95): half-life definition and grid resolution, step 3b counts, uncorrected comparisons noted, reader sizes and quantisation, author mentions. No result changed; no new tag; 28 tests.

## v1.4.0 - 2026-10-14

- Date note: `CITATION.cff` says 2026-10-14 (local date); the GitHub release was published 2026-10-13T19:06:51Z and the Zenodo record 23349608 is dated 2026-10-13. The same release, one day apart by timezone; the cff date is left as is.

- Step 3b, topic-word masking (corrected 2026-12-25: the rule was committed about six minutes after the first masked run started, not before it; see RESULT.md): with the industry-word lexicon masked, llama3.1:8b half-life 25 to 50 words and qwen2.5:7b 50 to 100, plateaus within 6 points (5 before the 2026-12-25 correction), control clean; case (a) of the PLAN.md rule in both families. RESULT.md, `out/results-industry-masked-*.jsonl`, test. Mistral and the 3B reader were not masked.

## v1.3.0 - 2026-10-06

- Step 3, industry as a fourth attribute (adults only, four industries, 72 authors, 25% constant guess), run on the same four readers with star sign as the control. Half-lives 25 (llama3.1:8b), 50 (qwen2.5:7b), 50 (mistral:7b), 200 (llama3.2 3B, weak, 27 of 504 unparsed); plateau about 42 to 51%; control clean for all four. Written into RESULT.md, README, CITATION and the Zenodo description. Pre-registration in `PLAN.md`; `tests/test_industry.py`.
- Determinism correction: Ollama at temperature 0 with a fixed seed is not fully deterministic here. Full re-runs reproduced the half-lives (qwen 25 of 504 predictions differ, llama 8B 0).
- `sweep.py --provider openrouter` for hosted readers, with a spend cap.
- Pre-registered for later, not part of this deposit: the topic-word masking test (`PLAN.md` step 3b, `topicmask.py`, `sweep.py --mask-topic`). Its results are not in this version.

## v1.2.0 - 2026-09-27

- Two sizes of one family: `llama3.2` (3B) against `llama3.1:8b`, identical protocol; 501/504 rows (3 deterministic timeouts, reported). Gender never clears at 3B (50 words at 8B); age band 100 words (25 at 8B). RESULT.md section, `out/results-llama3.2_latest.jsonl`, `out/analysis-llama3.2_latest.txt`, smoke test (12 passed). Deposited as Zenodo v1.2.0.
- `analyze.py --json`: the same analysis as structured output (per-step hits, totals, accuracy, Wilson bounds, clears-baseline flag, half-lives), so tables can be generated instead of typed. The text report is byte-identical to before; tests check the JSON against the committed results.

## v1.1.0 - 2026-09-27

- Third model family written up: `mistral:7b` (same 7-8B class, identical sample, seed and prompt) in `RESULT.md`, README, Zenodo description and CITATION. Gender half-life 50 / 800 / 1600 words across the three readers (thirty-two-fold at one size); the shared ~60% age ceiling is withdrawn; the below-chance dip is not supported in any model. Smoke test covers all three result files.
- Added `docs/ARCHITECTURE.md`, `CONTRIBUTING.md`, issue templates and this changelog.
- Added `scripts/run_model_sweep.ps1`: unattended pull, sweep, retry of failed rows and analysis for one model, with a status file.
- Third model family (`mistral:7b`): started 2026-09-21, completed 2026-09-22 (504/504, 0 unparsed; `out/results-mistral_7b.jsonl`, `out/analysis-mistral_7b.txt`). Written up in v1.1.0.
- Declared dependencies, added an analysis smoke test with CI, vendored the README chart into `docs/`, added `CLAUDE.md` and `AGENTS.md`.

## v1.0.3 - 2026-09-05

- Deposited as a research report under CC BY 4.0 and declared the prior work it cites.

## v1.0.2 - 2026-09-05

- Sharpened the prior-work position by naming the classical length-sweep literature the result has to answer to.

## v1.0.1 - 2026-09-05

- Added the copyright and citation section and the result figure.

## v1.0.0 - 2026-09-05

- Added Zenodo deposit metadata for DOI archival (DOI 10.5281/zenodo.22309660), plus the DOI badge, `CITATION.cff` and ORCID authorship metadata.

## 2026-08-23 and after - the study

- Measured the curves on `qwen2.5:7b-instruct`, replicated on `llama3.1:8b`, and tested corpus memorisation directly.
- Wrote the public README leading with the finding, and the two-seat live app with its consent gate.
