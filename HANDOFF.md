# HANDOFF

> **Note, 2026-12-25.** "Contamination was tested directly and ruled out" below no longer holds: one model, 20 authors, no raw output committed. See RESULT.md.

## Current state

The measurement phase is complete and closed. Gate passed on the first model
(`qwen2.5:7b-instruct`), replicated on a second (`llama3.1:8b`), and
contamination was tested directly and ruled out. RESULT.md is the record of
that and should not be re-derived or re-litigated without new evidence.

Public-facing documentation is now written:

- `README.md` - the project's public face. Both result tables, the
  side-by-side model comparison, what did and did not replicate, the
  contamination check, the two-seat app with a live screenshot, reproduce
  steps, caveats, the ethics rule, and prior work. Every number in it was
  checked against a fresh run of `analyze.py` on the actual `out/` files, not
  copied from memory of RESULT.md.
- `docs/screenshot.png` - a real session against the current server and
  index.html code (2026-08-23), not the stale root-level PNGs. Seat A at 131
  words (age band inferred, gender still unreliable), seat B at 32 words
  (red below-chance warning naming `qwen2.5:7b-instruct`). The old
  `coldread-consent.png` and `coldread-live.png` at repo root are outdated UI
  copy and remain gitignored (`*.png`); only `docs/screenshot.png` is tracked
  via a `.gitignore` exception line.

Verification actually run this session:

```
python analyze.py out/results-qwen2.5_7b-instruct.jsonl
python analyze.py out/results-llama3.1_8b.jsonl
```

Both outputs matched every number written into README.md and RESULT.md
exactly (504 records, 0 errors, 0 unparsed on each; same accuracy figures,
same Wilson intervals, same half-lives: gender 800/50, age band 100/25, sign
never/never).

Work is committed and pushed. *(Corrected 2026-10-22: this line used to say the
repo was local-only. It is public at github.com/zaidwhy/coldread, with public
releases since 2026-09-05; the Zenodo concept DOI 10.5281/zenodo.22309660
resolves to v1.4.0.)*

## What is deliberately not done

- (Historical: that first session did not push; the repo has since been published.)
- No new experiments and no changed conclusions - this session only wrote
  documentation and one screenshot around results that already existed.
- No attempt to control the size/family confound across the three models
  that have been run (`qwen2.5:3b-instruct`, `qwen2.5:7b-instruct`,
  `llama3.1:8b`). The README says plainly that the "capability ladder" across
  those three is a hypothesis, not a result, because size and family both
  vary at once.
- No third model family run. *(Superseded 2026-09-22: `mistral:7b` ran, 504/504, 0 unparsed,
  commit 623caa7; see the status note under "Exact next steps".)*
- No extension beyond the two demographic attributes (gender, age band).
  Sign is the control, not a target; occupation and location are not tested
  and must not be claimed anywhere in this repo's public copy.

## Exact next steps, if anyone resumes this

**Status 2026-09-27:** step 1's run exists but is not written up. `python analyze.py out/results-<model>.jsonl`
on the three committed 7-8B result files gives gender half-life llama3.1:8b 50 words, qwen2.5:7b 800,
mistral:7b 1600; age_band 25 / 100 / 25; the star-sign control never clears its floor in any of them
(mistral's output reproduces `out/analysis-mistral_7b.txt` byte for byte). At one size class, family
alone moves the gender half-life 32x, and the ordering flips by attribute (mistral slowest on gender,
tied fastest on age_band). Written up 2026-09-27 in RESULT.md, README, CITATION and the Zenodo description, released as
v1.1.0 (Zaid approved the new deposit). Step 2 ran 2026-09-27 with llama at two sizes (llama3.2 3B against llama3.1:8b): the 3B reader never
clears gender within 1600 words (8B: 50), age band at 100 (8B: 25); 501/504 rows, 3 lost to a deterministic
runaway generation. Written into RESULT.md and deposited as v1.2.0 on Zaid's go (2026-09-27). Caveat: the
two sizes are also two releases (3.2, 3.1). Still open: step 3.

1. **Control the size/family confound.** Run a same-size, different-family
   model against the identical sample/prompt/seed/battery (e.g. an ~7-8B
   model from a third lab - Mistral or Gemma are the obvious candidates) to
   separate "bigger models read faster" from "this family reads faster."
   Use `sweep.py --model <name>` exactly as-is; it is already resumable and
   deterministic. Add the new row to the comparison table in README.md only
   after running `analyze.py` on the fresh output and confirming the numbers
   match what gets written down.
2. **Test a third family properly**, not just a third data point - ideally
   at two sizes of that family (e.g. a 3B and a 7-8B variant of the same new
   family) to see whether the qwen 3B-flat / 7B-climbing pattern is a qwen
   quirk or general.
3. **Extend beyond demographic attributes**, if that direction is wanted at
   all - this needs a deliberate decision first, since Beyond Memorization
   already covers income/location/employer inference and the ethical bar for
   testing those against real corpus authors (versus consenting live users in
   the two-seat app) is higher. Do not add new attributes to the app or the
   sweep without that decision being made explicitly and written down here.
4. Before any of the above, re-read RESULT.md's caveats section in full - the
   n=72 confidence intervals are wide enough that a new model landing a few
   points differently from the existing two is not automatically a
   disagreement worth a new headline.

## Files someone resuming should read first

- `RESULT.md` - the full record, including the replication and contamination
  sections appended at the end. Source of truth for every number.
- `PLAN.md` - the pre-registered gate and design decisions (sample
  construction, why star sign is the control, why the baseline is best
  constant guess and not 1/k).
- `README.md` - the public write-up, now current.
- `server.py` / `index.html` - the two-seat app; thresholds are hardcoded
  from the qwen sweep and documented as such in both files.

## Step 3 (industry): approved and run, 2026-10-04

Zaid approved the proposal (industry only, existing public corpus, live app unchanged, 4 industries, adults only). Design and decision rules: `PLAN.md` change log (committed before any data). Write-up: last section of `RESULT.md`. Deposited 2026-10-06 as v1.3.0 on Zaid's go: 10.5281/zenodo.23189074 (GitHub release -> Zenodo webhook; concept DOI 10.5281/zenodo.22309660 resolves to it). The masking test is NOT in that deposit.

**Result.** Control clean for all four readers. Industry half-life: llama3.1 8B 25 words, qwen 7B 50, mistral 7B 50, llama3.2 3B 200 (weak, 27 of 504 unparsed). Plateau about 42 to 51% against 25% chance. Reproduce: `python analyze.py out/results-industry-<model>.jsonl`; `tests/test_industry.py` asserts it.

**Found on the way.** Ollama at temperature 0 with a fixed seed is NOT deterministic here (isolated spot checks flip up to about 1 in 5 predictions, with or without the output cap). Full re-runs: qwen 25 of 504 differ, half-life 50 again, hit counts identical at 6 of 7 word counts; llama 8B 0 of 504 differ, half-life 25 again. See RESULT.md "Mid-run change, and a determinism correction" and the PLAN.md correction entry.

**Open.**
- Topic-word masking (is the route vocabulary or style?) was not run. It is the obvious next test.
- Zenodo v1.3.0 deposit: Zaid's call.
- Run notes: llama3.1:8b and qwen2.5:7b-instruct were re-pulled on 2026-10-04 (they had been removed); `out/*.log` is gitignored.

## Step 3b (topic-word masking), 2026-10-06: DONE, case (a) in both families, written into RESULT.md, NOT deposited (a v1.4.0 deposit is Zaid's call)

(Original note, kept for the record. Corrected 2026-12-25: the commit came during the first masked run, not before it; see RESULT.md, step 3b, Timing.)

Pre-registration, lexicon (`topicmask.py`) and decision rule are in PLAN.md (change log 2026-10-06), pushed before any masked result. `python sweep.py --model <m> --task industry --mask-topic` writes `out/results-industry-masked-<m>.jsonl`. Readers: llama3.1:8b then qwen2.5:7b-instruct (`out/chain-masked.sh` starts qwen after llama). When both reach 504 rows: run `python analyze.py` on each, apply the PLAN.md rule (a/b/c) without changing it, write RESULT.md, then a v1.3.1 or v1.4.0 deposit only on Zaid's go.

## v1.4.0 released 2026-10-14 (step 3b masking deposited)

Zaid approved the deposit. README, CHANGELOG, CITATION.cff (version 1.4.0, date 2026-10-14) and `.zenodo.json` now state the step 3b result and its limits; numbers were re-derived with `analyze.py` first. Signed tag v1.4.0, GitHub release created, Zenodo webhook accepted it. Version DOI **10.5281/zenodo.23349608** (concept DOI 10.5281/zenodo.22309660 resolves to it). Mistral and the 3B reader were not masked; that remains the only open extension and is not planned under closure mode.


## 2026-10-28 night refine pass

- Re-ran the profile's falsification command `python analyze.py out/results-qwen2.5_7b-instruct.jsonl`: gender 800, age band 100, sign never, matching RESULT.md. 28 tests passed before the change.
- Found: `python build_sample.py --help` ignored the flag and rebuilt `data/sample.json`. Fixed with argparse (`--industry` kept, unknown flags exit 2); 2 regression tests, 30 passed. Both samples rebuilt and checked: same 72 authors as the committed qwen results (profile and industry).
- Decision taken: the "never words" wording in analyze.py output stays, because the committed and Zenodo-deposited `out/analysis-*.txt` files contain it and reruns should match them byte for byte.

**Status 2026-11-18:** step 4 (gender option order fully crossed) is run and written up in RESULT.md, README and CLAUDE.md. Verdict under the rule committed beforehand: prompt-conditional. Crossed gender half-lives 25 / 100 / 50 words (llama3.1:8b / qwen2.5:7b / mistral:7b); the 32x spread is withdrawn. Not deposited: a new Zenodo version, the paper title ("...Is a Property of the Reader"), CITATION and the live app's "44%" line in `index.html` still state the old claim and are Zaid's call. Open: rerun the 3B and 70B readers crossed.

**v1.5.0 released 2026-11-18** on Zaid's go: step 4 deposited with the new title. Open: rerun the 3B and 70B readers crossed.
