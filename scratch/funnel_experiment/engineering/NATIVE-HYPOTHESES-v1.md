# Bounded native-incident hypotheses — v1

Original V25 incidents stay unresolved: logistics public mutant exit139 with empty
stdout/stderr; SaaS hidden/capped infrastructure-inconclusive. Separate stopped-
Docker and signed-INTEGER query-overflow incidents have different evidence/codes.

| ID | Suspected cause | Supporting/contrary evidence | Distinguishing test | Stop condition |
|---|---|---|---|---|
| N01 | Daemon/environment unavailable | Explains the later missing Linux-engine pipe; does not explain a launched process exit139 | Check daemon/image identity and container State alongside every exact-input run | Classify missing daemon separately; never call it the exit139 cure |
| N02 | Native import/startup vs query phase | Empty original streams provide no phase;20 exact serial replays did not crash | Same pinned image/isolation/payload; faulthandler and Python-entry/DuckDB-import/harness-entry/exit markers; retain State before cleanup | Maximum12 serial executions,stop on first nonzero/timeout; no extra retries |
| N03 | Resource/PID/VM pressure | Original limit512MiB/PIDs64; prior thread probes observed one thread,not evidence of thread exhaustion | Retain OOMKilled/exit/state plus exact limits and serial/no-inference conditions | Do not widen limits without demonstrated cause; missing peak-RSS is NOT_MEASURED |
| N04 | Query-specific optimizer/engine defect | Exact logistics query/fixture known, but deterministic reproduction absent | Reuse exact retained payload hashes; classify JSON SQL error vs signal/empty result | Passing repetitions leave cause UNPROVEN;minimized regression only after failure reproduced |

The phase probe is new instrumentation, not another blind full-suite attempt.
It does not repair or weaken any assertion, count infrastructure as semantic
kills, or produce final certification. Queries/fixtures are exposed development
material. No model inference or competing heavy certification overlaps this test.
