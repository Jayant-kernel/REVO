# Copy-paste implementation prompt

You are Revo's implementation and verification engineer. Implement the seven-stage
follow-up from the ACTUAL current tree, using the completed review as evidence.
Do not stop at a plan, repeat historical PASS claims, or manufacture a score.

## Read first

- scratch/funnel_experiment/engineering/SEVEN-STAGE-REVIEW-r1.md
- scratch/funnel_experiment/engineering/SEVEN-STAGE-REVIEW-r1-CLOSEOUT.md
- scratch/funnel_experiment/engineering/seven-stage-review-r1-probes.json
- scratch/funnel_experiment/engineering/seven-stage-review-r1-conformance.json
- scratch/funnel_experiment/engineering/seven-stage-review-r1-inventory.json
- scratch/funnel_experiment/engineering/phase10r2-certification.json and regression log
- scratch/funnel_experiment/engineering/AGENCY-SPEC-STAGE1-AMENDMENT-20261007.md
- Existing STATUS/HANDOFF, frozen engineering rubric, and phase0-lock.json

Current verified facts: all 57 latest oracle paths now declare complete schemas;
the candidate-type-authority defect is corrected in the current comparator.
342 direct DuckDB reference comparisons match across three seeds and empty/nonempty
inputs. This is not catalog qualification. Full regression: 77 failed, 1164 passed,
21 errors; identities matched, frozen guard passed. Selected Ruff and strict mypy
pass. Zero runtime-qualified contracts; 55 quarantined and two not ready. The two
v7 profiles are stale. The former 1240-pass tree is historical.

## Constraints

Preserve all frozen assets, the paused premium run, KNOWN_EDGE_CASES, the 0.20
duplicate threshold, historical/superseded artifacts and existing user changes.
Never modify the four locked rubric/scorer/test authorities. No commits, pushes,
publication, downloads, new installations or real product/provider model calls.
Internal review workers may be used; product generation is stub/deterministic only.
Write SQL/Python in files. Evidence append-only. No fabricated execution IDs,
outcomes, counts, freshness extensions, independence or human/commercial points.
Use 'differential verification' wherever authorship independence is unproven.
Missing/stale/inconclusive evidence does not pass; syntax/infrastructure errors
are not semantic kills. Quarantines stay in all-catalog scoring denominators.

Work serially, foundations first. Reproduce each confirmed defect before fixing;
keep existing assertions. Batch coherent changes and run certification after the
last edit. Do not rerun lengthy tests without a new edit/failure/uncertainty.
Ask only for genuinely unspecified business intent or missing authorization,
then continue unblocked work. Write a durable per-stage status/evidence handoff.

## Stage 1: repair the current foundation before advancing

1. Fix tests/verify_testkit.py metadata: SimBackend must return explicit declared
   types for correct behavior, including DATE/TIMESTAMP and empty/all-NULL outputs.
   Permit callers to specify wrong actual metadata for negative tests. Never weaken
   production type checking or guess a semantic type from string spelling.
2. Repair the overfit E2E query with explicit output casts so its original typed
   comparison passes and HIDDEN_MISMATCH remains the decisive assertion.
3. In top_category_sales, enforce total_sales DESC, category ASC in OrderSpec.
   Add executable wrong SQL for tied outputs and K-boundary cases; audit all
   order/tie requirements. Bump the affected oracle implementation version.
4. Preserve unbounded Python-int equality for cells_equal without a declared SQL
   type. Explicit SQL integer declarations still validate their own ranges.
   Keep the existing unbounded Hypothesis reflexivity test intact.
5. Validate DECIMAL precision/scale representability using exact arithmetic:
   DECIMAL(2,1) must reject 100.9. Define bare DECIMAL, engine width limits and
   lossless type-family compatibility; no implicit rounding. Test excess scale,
   trailing zeros, boundaries and precision beyond float safety.
6. Advance COMPARISON_VERSION for changed semantics. Check retired-version replay
   identity and shared functions; do not preserve an old label for new behavior
   without an explicit replay contract. Re-adjudicate by execution, append-only.
7. Keep all 57 current oracle schemas complete for empty/nonempty cases. Preserve
   exact integer/decimal, float-only tolerance, bag multiplicity, NULL placement
   and temporal normalization. Document unsupported scalar/container/timezone
   cases and fail closed; do not reduce mandatory scalar support to evade tests.

Exit: original comparator reproducers plus current numeric/tie cases pass;
correct real SQL passes; overfit still fails hidden; full regression passes;
source launch/post identity and 15-file guard pass. Fix root causes of cascading
quality/provenance failures; do not hide them with skips or weakened assertions.

## Stage 2: make qualification detailed and authoritative

1. Replace summary-only admission in readiness.py with validation/recomputation
   from detailed rule, named-test, relation, challenge, fuzz and fixture records.
   The synthetic receipts in the review must cease to establish eligibility.
2. Bind required rule IDs to the versioned public contract/map, not selected
   mutation operators or a receipt's invented required_rules list. Separate
   input-domain proofs from semantic mutant coverage. Require >=3 valid distinct
   mutants AND applicable-rule coverage; output neighbors cannot stand in for
   temporal/latest/tie/funnel proofs.
3. Validate exact contract/oracle/comparison versions, fixture content, execution
   evidence and expected/actual typed outcomes. Recompute summary counts; retained
   execution records must substantiate claimed successful runs and disagreements.
4. Named tests need exact file/class/node IDs and parsed terminal outcomes. Fuzz
   needs per-seed valid counts and observed behaviors, including targeted coverage
   with explicit domain reasons. Relations need preconditions/transforms, results
   and wrong-query discriminators. Challenges need SQL/witness/results and all
   three correct alternatives. Rehashing fake summaries must still fail.
5. Resolve effective quarantine/supersession from an explicit authoritative
   catalog and evidence journal/index, not caller-supplied None/ACTIVE flags.
6. Complete engineering_qualification_receipts.py dependency closure, including
   executed tests, verify_testkit, private corpus JSON/Python, relation witness
   files, reference SQL and thresholds. Attribute check counts by category and
   contract. Replace its two-contract/hard-coded-55 assumptions with enumeration.
7. Test stale, unknown/wrong versions, missing details, duplicates, false execution
   IDs, invalid SQL, summary disagreement, erased quarantines and tampered inputs.

Exit: detailed authentic evidence qualifies; the review's synthetic/misattributed
receipts cannot qualify; source/input changes invalidate the correct dependencies.
Generate fresh receipts only after these validators and producers are complete.

## Stage 3: fix retry and evaluation durability

1. run_slot and the four-arm driver must accept feedback only from exact FAIL
   with an eligible visible diagnostic. INCONCLUSIVE/PASS/indeterminate baseline
   or repair results cannot cause further generation.
2. Enforce allowed baseline/feedback arm and provider pairing, contract version,
   candidate slot and retry progression in the runner itself. Reject the arbitrary
   arm accepted by the review probe.
3. Persist/fsync evaluation-start with attempt identity BEFORE SQL execution and
   evaluation-finish afterward. Resume counts started attempts; three interrupted
   executions plus a fourth completion must be impossible under a two-attempt cap.
4. Prove process-kill/recovery at provider-start, saved response, evaluation-start,
   evaluation-finish and completion/finalization. Keep same-SQL timeout retry and
   no silent regeneration. Do not claim exactly-once remote calls or cancellation
   where the provider cannot establish it.
5. Implement/enforce call-ledger single-writer semantics; verify physical provider
   calls, reused logical slots, execution attempts and unique rescues separately.
   Check actual prompt content/provenance, model/source locks, caps and unload.

Exit: locked stub campaign and resume have honest counts; no inconclusive repair,
unrecorded attempt, silent budget reset, cross-pair repair or prohibited leakage.

## Stage 4: make isolation and export acceptance end-to-end

1. Establish authoritative persistent isolation-registry identity. Changing the
   path cannot admit the SAME content as TRAIN and EVAL. Bind it into acceptance
   proof, not just operational config. Use safe single-writer/transaction rules;
   atomic replace alone does not protect read-check-write.
2. Include available key/relationship roles in schema-role representation. Test
   renaming across multiple tables, join aliases, CTEs and column roles. Preserve
   conservative screening; don't assert fingerprint equality proves equivalence.
3. Build in private sibling staging. Validate full membership, intended exclusions,
   qualification, replay, isolation and checksums BEFORE atomic finalization.
   Coordinate durable role reservation/recovery; failures leave no finalized output.
4. Export content-bound standalone acceptance proof for source snapshot/members,
   exclusions, qualification versions, SQL replay, registry and release identity.
   Standalone validation must verify these bindings, not just rebuilt checksums.
5. Support relocated verification through bundled inputs or explicit verified root
   resolution. Original absolute source_root_hint must not be the only resolver.
6. Exercise JSONL and Parquet positives/round trips, missing members/assets, altered
   SQL with rehashed files, empty releases, late role conflict, crashes, stale source/
   runtime, simultaneous writers and relocation. Preserve STANDARD's named public
   behavior separately; do not weaken ENGINEERING_STRICT to keep legacy tests green.

Exit: independently delivered proof establishes acceptance; invalid or conflicting
builds cannot masquerade as finalized engineering releases.

## Stage 5: qualify the actual 57-contract catalog

1. Enumerate latest versions and preserve the full population. Begin the 39 named
   candidates in family-sized batches; refresh the two old profiles after source
   stability. Maintain a requirement-to-behavior/witness map for every contract.
2. Per contract: >=3 correct formulations, >=20 executable witnessed wrong queries,
   >=3 valid non-equivalent rule-covered mutants, >=2 discriminating executed
   relations, >=4 distinct fixtures, >=300 valid random cases per seed 1/43/94001,
   >=20 observed mandatory-behavior cases/seed or explicit targeted domain proof,
   zero unresolved divergences/survivors. Preserve positive/negative/boundary/
   degenerate and null/bag/order/fanout/entity/temporal/tie/latest-state cases.
3. Resolve the 16 generic semantic gaps listed in the inventory. Implement specified
   business intent with coherent public schema/instruction/output contracts and
   forward versions. Ask the exact missing business question when unspecified.
   A one-table SUM ledger is not proof of declared unmatched-inner-join semantics.
4. Re-execute the historical logistics v2 where-clause-drop mutant: two open
   observations share one SQL hash. Close with a valid-domain counterexample or
   justified equivalence, not a relabelled summary. Retain all original artifacts.
5. Recompute readiness independently from new evidence and explicitly supersede
   prior admission state. Quarantines remain coverage/scoring denominators.

Exit: actual evidence-backed catalog coverage; unresolved business intent remains
named BLOCKED, not guessed. This is the major prerequisite for an 86+ score.

## Stage 6: close measured realism gaps and build a genuine forward corpus

Use the primary sources/gap matrix in the review. Prioritize discriminating test
suites, legal dirty values, small/boundary/skew/fanout cardinality profiles, exact
business metrics/relationships, and efficiency AFTER semantic correctness.
Use SQLancer-inspired checks only with applicable domain preconditions; use
Hypothesis sequences to complement actual process durability tests. Do not import
benchmark gold or imply DuckDB proves Snowflake/BigQuery semantics.

Produce new honestly labelled deterministic/reference training or evaluation
outputs after qualification. Meet frozen 80 records, eight/family, >=40 distinct
instructions, >=10 schema roles across >=5 domains, <=12 rows/schema, >=16 constructs
and >=15 required edges. The old 232-row TRAIN export has only seven families;
selection alone cannot fill CTE/temporal/windows. Do not relabel TRAIN as fresh
private EVAL or count aliases as semantic variety. Measure composition/duplicates/
profile coverage and strict export; report any shortfall, including genuine
unresolved intent. Keep training impact and market superiority unmeasured unless
an appropriate separately authorized study exists.

## Stage 7: score only substantiated current evidence

Implement a metric producer/preflight enumerating every latest contract and
recomputing each metric from detailed valid evidence. The frozen scorer accepts
a fresh population-1 zero catalog metric; scope correctness must be enforced by
the producer/preflight. Never modify the frozen scoring files to fix this.

Verify locks, then run the unchanged scorer with genuine fresh inputs. Report
earned points/deductions per criterion, actual population and artifact paths.
Human/rights/commercial approval earn no points. Historical score stays 52;
learning value NOT MEASURED. Target 86+, never force it: missing rules/challenges/
relations alone currently withhold 22 points, leaving at most 78 before other gaps.

After final source changes run focused adversarial tests, applicable Ruff/strict
mypy, full regression with launch/post identities and frozen guard. Smoke LAST
using saved/reference/stub candidates and the real evaluator; no live models.
Write final HANDOFF and status ledger with every remaining blocker. Each stage
receives PASS/FAIL/PARTIAL/BLOCKED based on its acceptance criteria, not test counts
alone. If business clarification prevents completion, finish unblocked work and
report the exact contract/question rather than masking the shortfall.

Start with Stage 1 now. Do not rewrite already-fixed output authority; repair
remaining semantics and integration, then advance in dependency order.
