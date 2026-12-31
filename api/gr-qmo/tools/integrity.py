"""Integrity and graph-boundary verification for the complete GR/QMO release."""

from pathlib import Path
import hashlib
import json
import sqlite3
if __package__:
    from . import uv_horizon as uv
else:
    import uv_horizon as uv
import re
from collections import Counter


CORRECT = (
    "@time_shell_projection",
    "REALIZES",
    "@metric_perturbation",
)
CORRECT_INVERSE = (
    "@metric_perturbation",
    "REALIZED_BY",
    "@time_shell_projection",
)
FORBIDDEN = {
    ("@metric_perturbation", "REALIZES", "@time_shell_projection"),
    ("@time_shell_projection", "REALIZED_BY", "@metric_perturbation"),
    ("@graviton", "PROJECTS_TO", "@time_shell_projection"),
    ("@linear_metric_perturbation", "REALIZES", "@time_shell_projection"),
    ("@spin_2_projection", "PROJECTS_TO", "@time_shell_projection"),
}


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def manifest_key(value: str) -> str:
    """Normalize separator aliases only, without changing case or filenames."""
    value = value.replace("\\", "/")
    while value.startswith("./"):
        value = value[2:]
    return value


def read_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def verify(root: Path, *, manifest: bool = True) -> dict:
    root = root.resolve()
    failures = []
    checked = 0
    api = root / "api" / "GR_QMO_API_FULL_CURRENT"
    canonical = api / "GR_QMO_API_CURRENT_CANONICAL.md"
    index_path = api / "GR_QMO_DEPENDENCY_INDEX.json"
    database = root / "registry" / "GR_QMO.sqlite"

    for path in (canonical, index_path, database, root / "registry" / "OMITTED_HISTORICAL_MATERIAL.json"):
        checked += 1
        if not path.is_file():
            failures.append("Missing required file: " + str(path.relative_to(root)))

    index = read_json(index_path) if index_path.is_file() else {}
    review_path = root / "registry" / "REVIEWED_EDGE_CHANGES.json"
    review = read_json(review_path)
    expected_total_edges = review["expected_active_edges"]
    expected_parent_edges = expected_total_edges - 28
    canonical_hash = sha256(canonical) if canonical.is_file() else None
    if index.get("canonical_sha256") != canonical_hash:
        failures.append("Dependency index canonical hash does not match maintained source")
    parent_edges = {
        (row["source"], row["relation"], row["target"])
        for row in index.get("edge_records", [])
    }
    if len(index.get("handles", [])) != 2384 + len(uv.RESTORED):
        failures.append({"active_handle_count": len(index.get("handles", []))})
    if len(index.get("edge_records", [])) != expected_parent_edges:
        failures.append({"active_parent_edge_count": len(index.get("edge_records", []))})
    if CORRECT not in parent_edges or CORRECT_INVERSE not in parent_edges:
        failures.append("Corrected Time-Shell direction or reverse lookup is missing")
    leaked = sorted(parent_edges & FORBIDDEN)
    if leaked:
        failures.append({"forbidden_active_parent_edges": leaked})

    dependency_path = root / "registry" / "INTEGRATION_DEPENDENCIES.json"
    dependencies = read_json(dependency_path).get("edges", [])
    if len(dependencies) != 28:
        failures.append({"integration_dependency_count": len(dependencies)})
    if any(not row.get("conditions") for row in dependencies):
        failures.append("One or more integration dependencies lacks conditions")

    source_path = root / "registry" / "SOURCE_FILES.json"
    if source_path.is_file():
        for row in read_json(source_path):
            path = root / row["path"]
            checked += 1
            if not path.is_file() or sha256(path) != row["sha256"]:
                failures.append(row["path"])

    counts = {}
    dangling = None
    database_edges = set()
    maintenance = {}
    if database.is_file():
        connection = sqlite3.connect(database.as_uri() + "?mode=ro", uri=True)
        if connection.execute("PRAGMA integrity_check").fetchone()[0] != "ok":
            failures.append("SQLite integrity")
        counts = {
            "objects": connection.execute("SELECT COUNT(*) FROM objects").fetchone()[0],
            "edges": connection.execute("SELECT COUNT(*) FROM edges").fetchone()[0],
            "occurrences": connection.execute("SELECT COUNT(*) FROM occurrences").fetchone()[0],
            "checkpoints": connection.execute("SELECT COUNT(*) FROM checkpoints").fetchone()[0],
        }
        dangling = connection.execute(
            """
            SELECT COUNT(*) FROM edges e
            LEFT JOIN objects a ON a.handle=e.source
            LEFT JOIN objects b ON b.handle=e.target
            WHERE a.handle IS NULL OR b.handle IS NULL
            """
        ).fetchone()[0]
        identity_path = root / "registry" / "EDGE_IDENTITY_INDEX.json"
        identity = read_json(identity_path)
        expected_identities = {(r["id"],r["source"],r["relation"],r["target"],r["origin"]) for r in identity["records"]}
        actual_identities = set(connection.execute("SELECT id,source,relation,target,origin FROM edges"))
        retired_ids = set(review["retired_ids_cumulative"])
        if set(identity.get("retired_ids", [])) != retired_ids or 6918 not in retired_ids:
            failures.append("Cumulative reviewed retirement history differs")
        if actual_identities != expected_identities or retired_ids & {r[0] for r in actual_identities}:
            failures.append("Stable edge identities or retired witness differ")
        # Exact current declarations in the dispersion, probability, stability and closure modules.
        # The inherited pairs and five constraint-closure prerequisite pairs
        # retain their persistent IDs. This checks direction, not merely edge presence.
        source_pairs = [
            (640,2217,"@native_graviton_dispersion","@helicon_spectral_operator"),
            (522,2194,"@native_graviton_dispersion","@gravitational_helicon_mode"),
            (343,2168,"@native_graviton_dispersion","@er_network"),
            (776,2233,"@native_probability_preservation","@native_graviton_quantization"),
            (641,2218,"@native_probability_preservation","@helicon_state_space"),
            (1105,2284,"@native_probability_preservation","@time_shell"),
            (773,2232,"@graviton_radiative_stability","@native_graviton_dispersion"),
            (520,2193,"@graviton_radiative_stability","@gravitational_helicon_mode"),
            (764,2231,"@graviton_radiative_stability","@native_constraint_closure"),
            (13,2107,"@native_constraint_closure","@admissibility"),
            (262,2142,"@native_constraint_closure","@continuity_conservation"),
            (130,2127,"@native_constraint_closure","@chirality"),
            (890,2246,"@native_constraint_closure","@persistent_topology"),
            (1104,2283,"@native_constraint_closure","@time_shell"),
        ]
        by_id = {r[0]:r for r in actual_identities}
        required_direction_ids = set()
        for direct,inverse,owner,dependency in source_pairs:
            required_direction_ids.update((direct,inverse))
            if by_id.get(direct) != (direct,owner,"FORMALLY_DEPENDS_ON",dependency,"GR_QMO_ACTIVE_GRAPH"):
                failures.append({"source_declared_dependency_direction":direct})
            if by_id.get(inverse) != (inverse,dependency,"FORMALLY_SUPPORTS",owner,"GR_QMO_ACTIVE_GRAPH"):
                failures.append({"source_declared_inverse_direction":inverse})
        if not required_direction_ids <= set(review["cumulative_direction_corrections"]):
            failures.append("Cumulative direction review omits one or more source-declared pairs")
        actual_full = {}
        for row in connection.execute("SELECT id,source,relation,target,origin,metadata FROM edges"):
            obj = dict(zip(("id","source","relation","target","origin","metadata"),row))
            obj["metadata"] = json.loads(obj["metadata"]);actual_full[obj["id"]] = obj
        for change in review["record_changes"]:
            expected = change["after"]
            if expected is not None:
                expected = dict(expected)
                if isinstance(expected["metadata"],str):expected["metadata"] = json.loads(expected["metadata"])
            if actual_full.get(change["edge_id"]) != expected:
                failures.append({"reviewed_current_record_discrepancy":change["edge_id"]})
        database_edges = set(
            connection.execute("SELECT source,relation,target FROM edges")
        )
        metadata = {
            key: json.loads(value)
            for key, value in connection.execute("SELECT key,value FROM meta")
        }
        if metadata.get("canonical_sha256") != canonical_hash:
            failures.append("SQLite canonical hash is not synchronized")
        fk_errors = connection.execute("PRAGMA foreign_key_check").fetchall()
        if fk_errors:
            failures.append({"foreign_key_check": fk_errors})
        definition_path = root / "registry" / "CURRENT_DEFINITION_INDEX.json"
        if not definition_path.is_file():
            failures.append("Maintained complete definition index is missing; no blank-definition fallback is permitted")
        else:
            spec = read_json(definition_path)
            if sha256(review_path) != spec.get("reviewed_edge_change_manifest_sha256"):
                failures.append("Reviewed edge-change manifest hash mismatch")
            if sha256(identity_path) != spec.get("edge_identity_index_sha256"):
                failures.append("Stable edge identity hash mismatch")
            if metadata.get("maintenance_revision") != spec.get("revision"):
                failures.append("SQLite maintenance revision differs from definition index")
            if spec.get("canonical_sha256") != canonical_hash:
                failures.append("Definition index canonical hash does not match maintained source")
            if spec.get("canonical_source") != canonical.relative_to(root).as_posix():
                failures.append("Definition index canonical source path differs")
            if metadata.get("current_definition_index_sha256") != sha256(definition_path):
                failures.append("SQLite definition-index hash is not synchronized")
            if index.get("native_maintenance", {}).get("current_definition_index_sha256") != sha256(definition_path):
                failures.append("Dependency-index maintained-definition hash is not synchronized")
            columns = ("handle", "kind", "title", "status", "equation", "source", "hypotheses")
            def normalize_object(row):
                row = dict(row)
                if isinstance(row["hypotheses"], str):
                    row["hypotheses"] = json.loads(row["hypotheses"])
                return row
            actual_objects = {row[0]: normalize_object(zip(columns, row)) for row in connection.execute("SELECT * FROM objects")}
            expected_objects = {row["handle"]: normalize_object(row) for row in spec["objects"]}
            integration_objects = read_json(root / "registry" / "INTEGRATION_OBJECTS.json")
            integration_object_discrepancies = [r["handle"] for r in integration_objects if r["handle"] not in actual_objects or actual_objects[r["handle"]]["equation"] != r["equation"] or actual_objects[r["handle"]]["hypotheses"] != r["hypotheses"]]
            if integration_object_discrepancies:
                failures.append({"integration_object_equation_or_hypotheses_discrepancies": integration_object_discrepancies})
            object_discrepancies = sorted(h for h in actual_objects.keys() | expected_objects.keys() if actual_objects.get(h) != expected_objects.get(h))
            if object_discrepancies or len(spec["objects"]) != len(expected_objects):
                failures.append({"native_definition_row_discrepancies": object_discrepancies, "duplicate_index_rows": len(spec["objects"])-len(expected_objects)})
            tables = {r[0] for r in connection.execute("SELECT name FROM sqlite_master WHERE type='table'")}
            expected_revisions = {}
            for row in spec["revision_definitions"]:
                definition = row["definition_json"]
                expected_revisions[row["handle"]] = (row["correction_id"], json.loads(definition) if isinstance(definition, str) else definition)
            actual_revisions = {h:(i,json.loads(d)) for h,i,d in connection.execute("SELECT * FROM revision_definitions")} if "revision_definitions" in tables else {}
            if actual_revisions != expected_revisions:
                failures.append({"revision_definition_discrepancies": sorted(h for h in actual_revisions.keys() | expected_revisions.keys() if actual_revisions.get(h) != expected_revisions.get(h))})
            canonical_path = canonical.relative_to(root).as_posix()
            base_handles = set(index.get("handles", []))
            prefix_end = uv.read(root, uv.MODULE)["before"]["last_line"]
            expected_occurrences = Counter((h, canonical_path, n) for n,line in enumerate(canonical.read_text(encoding="utf8").splitlines(),1) for h in sorted(set(re.findall(r"@[A-Za-z0-9_]+",line)) & (base_handles if n <= prefix_end else set(actual_objects))))
            actual_occurrences = Counter(connection.execute("SELECT handle,source,line FROM occurrences"))
            missing_occurrences = expected_occurrences - actual_occurrences
            extra_occurrences = actual_occurrences - expected_occurrences
            if missing_occurrences or extra_occurrences:
                failures.append({"missing_current_occurrences": sum(missing_occurrences.values()), "extra_or_stale_occurrences": sum(extra_occurrences.values()), "examples": list(missing_occurrences)[:5]+list(extra_occurrences)[:5]})
            parent_records = connection.execute("SELECT source,relation,target,metadata FROM edges WHERE origin='GR_QMO_ACTIVE_GRAPH' ORDER BY id").fetchall()
            parent_discrepancies = [i for i,(actual,expected) in enumerate(zip(parent_records,index.get("edge_records", [])),1) if actual[:3] != (expected["source"],expected["relation"],expected["target"]) or json.loads(actual[3]) != expected]
            if parent_discrepancies or len(parent_records) != len(index.get("edge_records", [])):
                failures.append({"parent_index_sql_discrepancies": parent_discrepancies[:20]})
            integration_records = connection.execute("SELECT source,relation,target,metadata FROM edges WHERE origin='GR_QMO_INTEGRATION' ORDER BY id").fetchall()
            expected_integration = [(e["source"],e["relation"],e["target"],{"scope":e["scope"],"conditions":e["conditions"],"source_record":e["source_record"]}) for e in dependencies]
            actual_integration = [(a,b,c,json.loads(d)) for a,b,c,d in integration_records]
            if actual_integration != expected_integration:
                failures.append("Integration edge conditions or typed directions are not synchronized")
            maintenance = {"revision": spec.get("revision"), "definition_rows_checked": len(actual_objects), "revision_definitions_checked": len(actual_revisions), "object_row_index_equal": not object_discrepancies, "current_occurrences_exact": not missing_occurrences and not extra_occurrences, "foreign_key_check": fk_errors, "dependency_index_sql_equal": not parent_discrepancies and len(parent_records)==len(index.get("edge_records",[])), "integration_conditions_equal": actual_integration==expected_integration}
        try:
            maintenance["restoration"] = uv.validate(root, connection, index, read_json(definition_path))
        except (OSError, ValueError, KeyError, IndexError, TypeError, sqlite3.Error) as exc:
            failures.append({"restoration": str(exc)})
        connection.close()
        if counts["objects"] != 2397 + len(uv.RESTORED) or counts["edges"] != expected_total_edges:
            failures.append({"database_counts": counts})
        if dangling:
            failures.append({"dangling_dependencies": dangling})
        if database_edges & FORBIDDEN:
            failures.append({"forbidden_database_edges": sorted(database_edges & FORBIDDEN)})
        if CORRECT not in database_edges or CORRECT_INVERSE not in database_edges:
            failures.append("Corrected Time-Shell records are absent from SQLite")
        if metadata.get("legacy_api_4_3_graph_loaded") is not False:
            failures.append("Database does not declare the legacy graph inactive")

    legacy_names = {
        "MK43_Ultra_API_CURRENT_CANONICAL.md",
        "MK43_Ultra_API_INTEGRATED_WITH_GENESIS_GR.md",
        "RP42_DEPENDENCY_INDEX.json",
    }
    present = sorted(name for name in legacy_names if (api / name).exists())
    if present:
        failures.append({"legacy_files_on_active_api_path": present})

    if manifest:
        manifest_path = root / "MANIFEST.json"
        spec = read_json(manifest_path)
        expected = set()
        for row in spec["files"]:
            key = manifest_key(row["path"])
            expected.add(key)
            path = root / key
            checked += 1
            if not path.is_file() or sha256(path) != row["sha256"]:
                failures.append(row["path"])
        actual = {
            path.relative_to(root).as_posix()
            for path in root.rglob("*")
            if path.is_file()
            and "__pycache__" not in path.parts
            and "reruns" not in path.relative_to(root).parts
            and path.name != "MANIFEST.json"
            and not path.name.endswith(".pyc")
        }
        if actual != expected:
            failures.append(
                {
                    "unlisted": sorted(actual - expected),
                    "missing": sorted(expected - actual),
                }
            )

        if len(expected) != len(spec["files"]) or len(expected) != spec["file_count"]:
            failures.append("Manifest count or path uniqueness")
        # Check the active API indexes against file hashes verified above. Historical
        # receipts remain independently sealed, never used as current hashes.
        members = read_json(root / "registry" / "ACTIVE_API_MEMBERS.json")
        prefix = api.relative_to(root).as_posix() + "/"
        active = {manifest_key(r["path"]): r["sha256"] for r in spec["files"]
                  if manifest_key(r["path"]).startswith(prefix)}
        if (len(members) != len(active) or {manifest_key(r["path"]): r["sha256"] for r in members} != active
                or any(not (root / r["path"]).is_file() or (root / r["path"]).stat().st_size != r["bytes"] for r in members)):
            failures.append("Active API members mismatch")
        sums = api / "GR_QMO_CHECKSUMS.sha256"
        expected_lines = sorted(value + "  " + key[len(prefix):] for key, value in active.items()
                                if key != prefix + sums.name)
        if sorted(sums.read_text(encoding="utf-8").splitlines()) != expected_lines:
            failures.append("Active API checksum list mismatch")
        release = read_json(api / "GR_QMO_RELEASE_MANIFEST.json")
        if (release["maintenance_revision"] != spec["maintenance_revision"]
                or release["active_edges"] != counts.get("edges")
                or release["objects"] != counts.get("objects")
                or release["source_occurrences"] != counts.get("occurrences")
                or release["canonical_sha256"] != canonical_hash
                or release["dependency_index_sha256"] != active.get(prefix + index_path.name)
                or release["native_database_sha256"] != sha256(database)):
            failures.append("Active release bindings mismatch")

    return {
        "ok": not failures,
        "active_api": "GR_QMO",
        "legacy_api_4_3_graph_loaded": False,
        "hashes_checked": checked,
        "database": counts,
        "native_handles": len(index.get("handles", [])),
        "active_parent_edges": len(index.get("edge_records", [])),
        "integration_edges": len(dependencies),
        "unchanged_parent_edge_records": 75419,
        "corrected_parent_edge_records": 2,
        "retired_parent_edge_records": 3,
        "dangling_dependencies": dangling,
        "maintenance": maintenance,
        "failures": failures,
        "scope": "complete QMO integrity and active graph boundary",
        "parent_repair_counts_scope": "The three parent-repair count fields are the inherited COMPLETE baseline receipt, not current maintenance changes.",
        "inherited_r02_direction_corrections": [640,2217],
        "inherited_r02_retired_witnesses": [6918],
        "current_recovery_direction_corrections": review["cumulative_direction_corrections"],
        "this_revision_direction_corrections": review["direction_corrections_current"],
        "current_recovery_retired_witnesses": review["retired_ids_cumulative"],
        "this_revision_reviewed_edge_ids": sorted(r["edge_id"] for r in review["record_changes"]),
    }
