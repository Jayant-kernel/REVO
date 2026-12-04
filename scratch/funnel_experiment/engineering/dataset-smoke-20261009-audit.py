"""Diagnostic original-fixture smoke; does not qualify records or award points."""
import hashlib
import json
from collections import Counter
from datetime import UTC, datetime
from pathlib import Path

from verified_data_factory.generation.models import CandidateSolution, GenerationConfig
from verified_data_factory.quality.premium_candidate import assess_premium_candidate
from verified_data_factory.quality.models import GoldenRecord
from verified_data_factory.sandbox import SandboxConfig, SandboxExecutor
from verified_data_factory.task_engine.models import TaskInstance
from verified_data_factory.verification.comparator import compare
from verified_data_factory.verification.oracle_registry import get_oracle

root = Path(__file__).resolve().parents[3]
source = root / "runs/production-001/quality/export/golden.jsonl"
output = Path(__file__).with_suffix(".json")
if output.exists():
    raise FileExistsError(output)
digest = lambda path: hashlib.sha256(path.read_bytes()).hexdigest()
before = digest(source)
rows = [GoldenRecord.model_validate(json.loads(line)).model_dump(mode="json", by_alias=True)
        for line in source.read_text().splitlines() if line.strip()]
screen = assess_premium_candidate(source)
selected = {}
for row in sorted(rows, key=lambda item: item["record_id"]):
    selected.setdefault(row["task"]["family"], row)
executor = SandboxExecutor(SandboxConfig(timeout_seconds=10))
results = []
for family, row in sorted(selected.items()):
    entry = {"family": family, "record_id": row["record_id"], "outcome": "ERROR"}
    try:
        task = TaskInstance.model_validate(row["task"])
        candidate = CandidateSolution(
            candidate_id=row["candidate_id"] + ".diagnostic-replay", task_id=task.task_id,
            model="retained-sql-replay", model_revision="no-generation",
            prompt_version="not-applicable", generation_schema_version="1.0",
            provider="no-provider-call", endpoint_id="offline-replay", candidate_index=0,
            raw_response=row["candidate_solution"], candidate_sql=row["candidate_solution"],
            generation_config=GenerationConfig(), generation_timestamp=datetime.now(UTC).isoformat(),
            generation_duration_ms=0,
            provider_metadata={"scope": "diagnostic wrapper; original provenance stays in source record"},
        )
        execution = executor.execute(task, candidate)
        entry["execution"] = execution.model_dump(mode="json")
        if execution.status == "SUCCEEDED" and execution.result_data is not None:
            oracle = get_oracle(task.template_id, task.template_version)
            expected = oracle.fn(task.requirements, task.tables)
            data = execution.result_data
            comparison = compare(expected, [c.name for c in data.columns], data.rows,
                                 column_types=[c.type for c in data.columns])
            entry["expected"] = expected.model_dump(mode="json")
            entry["comparison"] = comparison.model_dump(mode="json")
            entry["outcome"] = "MATCH" if comparison.match else "MISMATCH"
        else:
            entry["outcome"] = execution.status
    except Exception as exc:
        entry["error"] = f"{type(exc).__name__}: {exc}"
    results.append(entry)
    print(json.dumps({k: entry[k] for k in ("family", "outcome")}), flush=True)
report = {
    "created_at": datetime.now(UTC).isoformat(), "scope": "historical dataset composition and original-fixture smoke only",
    "dataset": str(source.relative_to(root)), "dataset_sha256": before,
    "dataset_unchanged": before == digest(source), "producer_sha256": digest(Path(__file__)),
    "source_hashes": {str(p.relative_to(root)): digest(p) for p in sorted((root / "src").rglob("*.py"))},
    "selection": "lowest lexicographic record_id per represented family; deterministic, not a statistical sample",
    "screen": screen, "replay": results, "outcomes": dict(Counter(r["outcome"] for r in results)),
    "engineering_score": "NOT_COMPUTABLE",
    "limitations": ["No full hidden/property/metamorphic/mutation suite replay", "No current contract admission",
                    "No external benchmark contamination measurement", "No learning-value measurement",
                    "Original fixtures only; cannot establish whole-dataset accuracy"],
}
with output.open("x", encoding="utf-8") as handle:
    json.dump(report, handle, indent=2)
print(json.dumps({"report": str(output), "outcomes": report["outcomes"],
                  "composition_pass": screen["automated_pre_review_gates_pass"],
                  "dataset_unchanged": report["dataset_unchanged"]}), flush=True)
