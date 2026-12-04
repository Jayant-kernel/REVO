# Seven-stage review closeout and implementation handoff

All seven review stages are complete. Implementation acceptance remains
FAIL/PARTIAL/BLOCKED as documented in `SEVEN-STAGE-REVIEW-r1.md`.

## Final executed checks

- Full regression: **77 failed, 1164 passed, 21 errors in 1212.24s**.
  `phase10r2-certification.json`: FAIL, launch/post identity match true,
  frozen guard exit 0; 15 files present, none missing/unexpected/mismatched.
- Focused verification: **89 passed, one failed**; stale v7 export evidence.
- In-process reference conformance: **342/342 MATCH**; this is supporting
  differential conformance, not business-rule or sandbox qualification.
- Current output schemas: **57/57** latest contracts complete in six probes each.
- Strict mypy: **161 files passed**. Selected source/producer Ruff: passed.
- Runtime admission: **0 FULLY_VERIFIED, 55 QUARANTINED, two NOT_READY**.
- Final model-free smoke/resume: **PASS**, 18 physical stub calls before and after
  resume; zero extra generation; three baseline successes/three rescues per model;
  source manifests match, model network calls zero. See
  `seven-stage-review-r1-smoke.json`.
- Frozen engineering score: **not computed**; genuine complete score inputs are
  not established. Historical official 52 retained; learning NOT MEASURED.
- No production source edits, model calls, commits, pushes, or publication were
  performed in this verification review. New audit evidence/documentation only.

## Additional Stage 3 finding from the final smoke

### S3-03: resume reports reused calls as new calls

`scripts/engineering_four_arm_stub.py:71-84` uses the lengths of returned logical
results to populate `new_provider_calls`. `run_slot()` returns persisted completed
results on resume, so the resumed report repeats 6/3/6/3 'new' calls while physical
provider call files remain at 18 total. There is **no generation duplication** in
this smoke; the reporting semantics are wrong.

Implementation instruction: derive per-invocation new physical generation and
new evaluation counts from ledger/provider-log deltas. Report resumed/reused
logical results separately from campaign cumulative totals. Keep unique rescue
counts cumulative when labelled cumulative; avoid claiming fresh rescues from
merely returning prior results. A fresh campaign should report 18 new calls;
an unchanged resume should report zero new calls and 18 cumulative calls.
Add assertions on the returned report, not only unchanged provider log length.

This instruction supplements the Stage 3 portion of
`SEVEN-STAGE-IMPLEMENTATION-PROMPT-r1.md`; read this closeout first as directed.

## Deliverables

1. **Implementation prompt:** `SEVEN-STAGE-IMPLEMENTATION-PROMPT-r1.md`.
2. **Detailed findings and research matrix:** `SEVEN-STAGE-REVIEW-r1.md`.
3. **Review probes:** `seven-stage-review-r1-probes.json`.
4. **Conformance/root-cause evidence:** `seven-stage-review-r1-conformance.json`.
5. **Catalog/export inventory:** `seven-stage-review-r1-inventory.json`.
6. **Smoke/resume evidence:** `seven-stage-review-r1-smoke.json`.
7. **Full failed regression:** `phase10r2-regression.log`, certificate,
   launch/post manifests and guard. Do not overwrite any of these artifacts.

Audit programs and smoke raw logs reside under
`C:/Users/jayan/AppData/Local/Temp/opencode/` with the `revo-seven-stage-` prefix.
The saved probe artifacts include their observations; source/runtime identities
for the full regression are recorded in launch/post manifests.

## Next exact action for the implementation model

Repair the Stage 1 testkit metadata and overfit fixture casts without weakening
typed comparison; fix top-K tie order, Python scalar integer reflexivity and
decimal domain checking; advance semantic identities and certify. Then make
qualification substantive before replaying/emitting passing receipts. Continue
the remaining stages in dependency order using the implementation prompt.

The 16 generic business-semantic gaps may require precise clarification. Keep
those named blockers while completing every specified/unblocked task. No 86+
claim is justified until unchanged scoring has valid current evidence.
