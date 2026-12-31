"""Rebuild the complete active GR/QMO SQLite registry.

The builder consumes the repaired GR/QMO dependency index and the complete
materialized native definition index, never the historical API 4.3 index.
There is deliberately no fallback that replaces maintained equations with NULL.
"""

from pathlib import Path
import argparse
import hashlib
import json
import re
import sqlite3
if __package__:
    from . import uv_horizon as uv
else:
    import uv_horizon as uv


ROOT = Path(__file__).resolve().parents[1]
API = ROOT / "api" / "GR_QMO_API_FULL_CURRENT"
CANONICAL = API / "GR_QMO_API_CURRENT_CANONICAL.md"
INDEX = API / "GR_QMO_DEPENDENCY_INDEX.json"
DEFINITIONS = ROOT / "registry" / "CURRENT_DEFINITION_INDEX.json"
REVIEWED_EDGE_CHANGES = ROOT / "registry" / "REVIEWED_EDGE_CHANGES.json"
OBJECT_COLUMNS = ("handle", "kind", "title", "status", "equation", "source", "hypotheses")


def read_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def row_values(row: dict) -> tuple:
    values = [row[key] for key in OBJECT_COLUMNS]
    if not isinstance(values[-1], str):
        values[-1] = json.dumps(values[-1], ensure_ascii=False)
    if not isinstance(json.loads(values[-1]), list):
        raise ValueError("Object hypotheses must be a list: " + row["handle"])
    return tuple(values)


def portable_evidence(value):
    """Relocate only workstation prefixes in the sealed predecessor for public comparison."""
    if isinstance(value, dict):
        return {k: portable_evidence(v) for k, v in value.items()}
    if isinstance(value, list):
        return [portable_evidence(v) for v in value]
    if isinstance(value, str) and 'Users' in value:
        return re.sub(r'(?i)C:[\\/]+Users[\\/]+[^\\/]+[\\/]+MK-ULTRA[\\/]+', '', value)
    return value


def verify_reviewed_edge_update(previous_path: Path, previous_rows: list, current_rows: list) -> list:
    """Permit only hash-bound, exact source-reviewed record changes and retirement."""
    if previous_rows == current_rows:
        return []
    spec = read_json(DEFINITIONS)
    if hashlib.sha256(REVIEWED_EDGE_CHANGES.read_bytes()).hexdigest() != spec.get("reviewed_edge_change_manifest_sha256"):
        raise RuntimeError("Reviewed edge-change manifest hash mismatch")
    review = read_json(REVIEWED_EDGE_CHANGES)
    if hashlib.sha256(previous_path.read_bytes()).hexdigest() != review["previous_database_sha256"]:
        raise RuntimeError("Reviewed edge update targets a different previous checkpoint")
    def record(row):
        obj = dict(zip(("id","source","relation","target","origin","metadata"),row))
        if isinstance(obj["metadata"], str): obj["metadata"] = json.loads(obj["metadata"])
        return obj
    old = {r[0]: portable_evidence(record(r)) for r in previous_rows}
    current = {r[0]: record(r) for r in current_rows}
    if len(old) != len(previous_rows) or len(current) != len(current_rows):
        raise RuntimeError("Duplicate edge identities")
    expected = dict(old)
    declared = set()
    for change in review["record_changes"]:
        edge_id = change["edge_id"]
        if edge_id in declared: raise RuntimeError("Duplicate declared change")
        declared.add(edge_id)
        if change["before"] is None:
            after = change["after"]
            if (not after or after["id"] != edge_id or edge_id in expected
                    or edge_id in review["retired_ids_cumulative"]
                    or after["source"] not in uv.RESTORED and after["target"] not in uv.RESTORED):
                raise RuntimeError("Conflicting or unauthorized restoration ID")
            expected[edge_id] = after
            continue
        before = dict(change["before"])
        if isinstance(before["metadata"],str): before["metadata"] = json.loads(before["metadata"])
        if old.get(edge_id) != before: raise RuntimeError("Reviewed before record mismatch")
        after = change["after"]
        if after is None:
            del expected[edge_id]
        else:
            after = dict(after)
            if after["id"] != edge_id: raise RuntimeError("Changed persistent edge identity")
            if isinstance(after["metadata"],str): after["metadata"] = json.loads(after["metadata"])
            expected[edge_id] = after
    if expected != current or len(current) != review["expected_active_edges"]:
        raise RuntimeError("Undeclared edge change, ID shift, addition, retirement or metadata discrepancy")
    return sorted(declared)


def build(output: Path, *, update_from: Path | None = None) -> dict:
    if output.exists():
        raise FileExistsError("Choose a new output path; existing databases are not overwritten")

    index = read_json(INDEX)
    objects = read_json(ROOT / "registry" / "INTEGRATION_OBJECTS.json")
    dependencies = read_json(ROOT / "registry" / "INTEGRATION_DEPENDENCIES.json")["edges"]
    checkpoints = read_json(ROOT / "registry" / "CHECKPOINTS.json")
    maintained = read_json(DEFINITIONS)
    review = read_json(REVIEWED_EDGE_CHANGES)
    if hashlib.sha256(REVIEWED_EDGE_CHANGES.read_bytes()).hexdigest() != maintained.get("reviewed_edge_change_manifest_sha256"):
        raise ValueError("Reviewed edge-change manifest hash mismatch")
    expected_active_edges = review["expected_active_edges"]
    canonical_path = "api/GR_QMO_API_FULL_CURRENT/GR_QMO_API_CURRENT_CANONICAL.md"
    canonical_hash = hashlib.sha256(CANONICAL.read_bytes()).hexdigest()
    if maintained["canonical_source"] != canonical_path:
        raise ValueError("Definition index does not identify the maintained canonical source")
    if maintained["canonical_sha256"] != canonical_hash or index["canonical_sha256"] != canonical_hash:
        raise ValueError("Canonical, definition and dependency index hashes disagree")
    identity_path = ROOT / "registry" / "EDGE_IDENTITY_INDEX.json"
    if hashlib.sha256(identity_path.read_bytes()).hexdigest() != maintained.get("edge_identity_index_sha256"):
        raise ValueError("Stable edge-identity index hash mismatch")
    identity = read_json(identity_path)
    identity_rows = identity["records"]
    if len(identity_rows) != expected_active_edges:
        raise ValueError("Reviewed active-edge count and identity map disagree")
    if set(identity.get("retired_ids", [])) != set(review["retired_ids_cumulative"]):
        raise ValueError("Reviewed retirement history and identity map disagree")
    if 6918 not in review["retired_ids_cumulative"]:
        raise ValueError("Previously retired witness6918 is not retained as retired")
    edge_ids = {(r["source"],r["relation"],r["target"],r["origin"]):r["id"] for r in identity_rows}
    if len(edge_ids) != len(identity_rows) or len(set(edge_ids.values())) != len(identity_rows):
        raise ValueError("Duplicate stable edge identities")
    if set(edge_ids.values()) & set(review["retired_ids_cumulative"]):
        raise ValueError("Retired persistent edge identity reintroduced")
    used_edge_ids = set()
    def stable_id(source, relation, target, origin):
        edge_id = edge_ids[(source,relation,target,origin)]
        if edge_id in used_edge_ids: raise ValueError("Edge identity reused")
        used_edge_ids.add(edge_id)
        return edge_id
    base = set(index["handles"])
    new = {row["handle"] for row in objects}
    if base & new:
        raise ValueError("Integration records collide with inherited handles")
    universe = base | new
    current_rows = maintained["objects"]
    if len(current_rows) != len(universe) or {r["handle"] for r in current_rows} != universe:
        raise ValueError("Current definition index must cover each existing native object exactly once")
    native_rows = [row_values(row) for row in current_rows]
    current_by_handle = {row["handle"]: row for row in current_rows}
    for row in objects:
        native = current_by_handle[row["handle"]]
        native_hypotheses = json.loads(native["hypotheses"]) if isinstance(native["hypotheses"], str) else native["hypotheses"]
        if native["equation"] != row["equation"] or native_hypotheses != row["hypotheses"]:
            raise ValueError("Integration input and maintained native definition disagree: " + row["handle"])
    revisions = maintained["revision_definitions"]
    if len({r["handle"] for r in revisions}) != len(revisions) or any(r["handle"] not in universe for r in revisions):
        raise ValueError("Revision definitions have duplicate or unresolved native identities")
    for edge in dependencies:
        if edge["source"] not in universe or edge["target"] not in universe:
            raise ValueError("Unresolved integration dependency: " + repr(edge))
        if not edge.get("conditions"):
            raise ValueError("Integration dependency lacks exposed conditions: " + repr(edge))
    for edge in index["edge_records"]:
        if edge["source"] not in universe or edge["target"] not in universe:
            raise ValueError("Unresolved parent dependency: " + repr(edge))

    output.parent.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(output)
    connection.executescript(
        """
        CREATE TABLE objects(
          handle TEXT PRIMARY KEY,
          kind TEXT,
          title TEXT,
          status TEXT,
          equation TEXT,
          source TEXT,
          hypotheses TEXT
        );
        CREATE TABLE edges(
          id INTEGER PRIMARY KEY,
          source TEXT,
          relation TEXT,
          target TEXT,
          origin TEXT,
          metadata TEXT
        );
        CREATE INDEX edges_source ON edges(source);
        CREATE INDEX edges_target ON edges(target);
        CREATE INDEX edges_typed ON edges(source, relation, target);
        CREATE TABLE occurrences(handle TEXT, source TEXT, line INTEGER);
        CREATE INDEX occurrences_handle ON occurrences(handle);
        CREATE TABLE checkpoints(
          id TEXT PRIMARY KEY,
          activation TEXT,
          scope TEXT,
          archive TEXT,
          sha256 TEXT
        );
        CREATE TABLE meta(key TEXT PRIMARY KEY, value TEXT);
        CREATE TABLE revision_definitions(
          handle TEXT PRIMARY KEY REFERENCES objects(handle),
          correction_id TEXT NOT NULL,
          definition_json TEXT NOT NULL
        );
        """
    )

    connection.executemany("INSERT INTO objects VALUES(?,?,?,?,?,?,?)", native_rows)
    for row in revisions:
        definition = row["definition_json"]
        if isinstance(definition, str):
            definition = json.loads(definition)
        connection.execute("INSERT INTO revision_definitions VALUES(?,?,?)", (
            row["handle"], row["correction_id"], json.dumps(definition, ensure_ascii=False)
        ))

    for edge in index["edge_records"]:
        connection.execute(
            "INSERT INTO edges(id,source,relation,target,origin,metadata) VALUES(?,?,?,?,?,?)",
            (
                stable_id(edge["source"], edge["relation"], edge["target"], "GR_QMO_ACTIVE_GRAPH"),
                edge["source"],
                edge["relation"],
                edge["target"],
                "GR_QMO_ACTIVE_GRAPH",
                json.dumps(edge, ensure_ascii=False),
            ),
        )
    for edge in dependencies:
        connection.execute(
            "INSERT INTO edges(id,source,relation,target,origin,metadata) VALUES(?,?,?,?,?,?)",
            (
                stable_id(edge["source"], edge["relation"], edge["target"], "GR_QMO_INTEGRATION"),
                edge["source"],
                edge["relation"],
                edge["target"],
                "GR_QMO_INTEGRATION",
                json.dumps(
                    {
                        "scope": edge["scope"],
                        "conditions": edge["conditions"],
                        "source_record": edge["source_record"],
                    },
                    ensure_ascii=False,
                ),
            ),
        )

    if used_edge_ids != set(edge_ids.values()):
        raise ValueError("Stable edge-identity map and actual source rows differ")
    prefix_end = uv.read(ROOT, uv.MODULE)["before"]["last_line"]
    for line_number, line in enumerate(CANONICAL.read_text(encoding="utf8").splitlines(), 1):
        for handle in sorted(set(re.findall(r"@[A-Za-z0-9_]+", line)) & (base if line_number <= prefix_end else universe)):
            connection.execute(
                "INSERT INTO occurrences VALUES(?,?,?)",
                (handle, canonical_path, line_number),
            )
    for row in checkpoints:
        connection.execute(
            "INSERT INTO checkpoints VALUES(?,?,?,?,?)",
            (row["id"], row["activation"], row["scope"], row["archive"], row["sha256"]),
        )

    imported = sum(row.get("kind") == "imported_source_object" for row in objects)
    metadata = {
        "version": "1.0.0",
        "maintenance_revision": maintained["revision"],
        "current_definition_index_sha256": hashlib.sha256(DEFINITIONS.read_bytes()).hexdigest(),
        "native_revision_definition_count": len(revisions),
        "active_api": "GR_QMO",
        "canonical_sha256": canonical_hash,
        "native_handles": len(base),
        "integration_handles": len(objects) - imported,
        "imported_source_handles": imported,
        "object_count": len(base) + len(objects),
        "active_parent_edges": len(index["edge_records"]),
        "integration_edges": len(dependencies),
        "active_edge_count": len(index["edge_records"]) + len(dependencies),
        "parent_repair_counts_scope": "Inherited original COMPLETE graph-repair receipt; source-reviewed maintenance changes are recorded separately.",
        "unchanged_parent_edge_records": 75419,
        "corrected_parent_edge_records": 2,
        "retired_parent_edge_records": 3,
        "legacy_api_4_3_graph_loaded": False,
        "database_role": "complete active GR/QMO query object",
        "current_recovery_direction_corrections": review["cumulative_direction_corrections"],
        "this_revision_direction_corrections": review["direction_corrections_current"],
        "current_recovery_retired_witnesses": review["retired_ids_cumulative"],
        "this_revision_reviewed_edge_ids": sorted(x["edge_id"] for x in review["record_changes"]),
        "reviewed_edge_change_manifest_sha256": hashlib.sha256(REVIEWED_EDGE_CHANGES.read_bytes()).hexdigest(),
        "edge_identity_index_sha256": hashlib.sha256(identity_path.read_bytes()).hexdigest(),
    }
    uv.add_tables(ROOT, connection)
    metadata["uv_horizon"] = uv.validate(ROOT, connection, index, maintained)
    metadata["uv_horizon"]["installation_utc"] = uv.read(ROOT, uv.MODULE)["installation_utc"]
    metadata["uv_horizon"]["adoption_date"] = "2026-11-01"
    metadata["uv_horizon"]["source"] = uv.MODULE
    metadata["audit_records"] = list(uv.RECORDS)
    for key, value in metadata.items():
        connection.execute("INSERT INTO meta VALUES(?,?)", (key, json.dumps(value)))
    connection.commit()

    if connection.execute("PRAGMA integrity_check").fetchone()[0] != "ok":
        raise RuntimeError("SQLite integrity check failed")
    dangling = connection.execute(
        """
        SELECT COUNT(*)
        FROM edges e
        LEFT JOIN objects a ON a.handle=e.source
        LEFT JOIN objects b ON b.handle=e.target
        WHERE a.handle IS NULL OR b.handle IS NULL
        """
    ).fetchone()[0]
    if dangling:
        raise RuntimeError(f"Registry contains {dangling} dangling edge endpoints")
    actual = connection.execute("SELECT COUNT(*) FROM edges").fetchone()[0]
    if actual != expected_active_edges:
        raise RuntimeError(f"Expected {expected_active_edges} reviewed active edges; found {actual}")
    if connection.execute("PRAGMA foreign_key_check").fetchall():
        raise RuntimeError("Native revision definition foreign-key check failed")
    if update_from is not None:
        previous = sqlite3.connect(update_from.resolve().as_uri() + "?mode=ro", uri=True)
        try:
            # Allow precisely the six restored definitions, never deletion or replacement.
            prior = set(previous.execute("SELECT handle FROM objects"))
            fresh = set(connection.execute("SELECT handle FROM objects"))
            added = {(h,) for h in uv.RESTORED}
            if prior != fresh and (fresh - prior != added or prior - fresh):
                raise RuntimeError("Update changed persistent object identities")
            for table in ("objects", "revision_definitions", "occurrences"):
                before = set(previous.execute("SELECT * FROM " + table))
                after = set(connection.execute("SELECT * FROM " + table))
                if not before <= after:
                    raise RuntimeError("Changed predecessor rows in " + table)
            # Unaffected IDs stay fixed; every exact reviewed before/after record is enforced.
            verify_reviewed_edge_update(update_from,
                previous.execute("SELECT * FROM edges ORDER BY id").fetchall(),
                connection.execute("SELECT * FROM edges ORDER BY id").fetchall())
            if previous.execute("SELECT * FROM checkpoints ORDER BY id").fetchall() != connection.execute("SELECT * FROM checkpoints ORDER BY id").fetchall():
                raise RuntimeError("Update changed preserved checkpoints")
        finally:
            previous.close()
    connection.close()
    return metadata


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--output",
        type=Path,
        default=ROOT / "reruns" / "GR_QMO.sqlite",
    )
    parser.add_argument("--update-from", type=Path, help="Read-only previous checkpoint; verify preserved identities, edges and checkpoints")
    args = parser.parse_args()
    print(json.dumps(build(args.output, update_from=args.update_from), indent=2))
