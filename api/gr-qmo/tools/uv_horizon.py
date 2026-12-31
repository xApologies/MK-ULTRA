"""Source checks for the November adoption and its historically distinct rulings."""
import hashlib
import json
from pathlib import Path

MODULE = "registry/constructions/UV_HORIZON_RESTORATION.json"
RECORDS = ("first", "amended", "assessment", "promotions", "parameters", "prediction", "comparators", "evidence")
U = "@native_uv_completion"
B = "@black_hole_information_closure_v2"
AXIOMS = ("@planck_horizon_er_bound", "@finite_native_bandwidth",
          "@uv_admissible_interaction_algebra", "@uv_spectral_readout_compatibility")
RESTORED = frozenset((*AXIOMS, U, B))


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read(root, path):
    return json.loads((root / path).read_bytes())


def require(predicate, label):
    if not predicate:
        raise ValueError("UV / horizon restoration: " + label)


def records(root):
    return {name: read(root, "registry/gravity_audit/" + name + ".json") for name in RECORDS}


def add_tables(root, conn):
    """Called only while generating a new database."""
    module = read(root, MODULE)
    conn.executescript("""
        CREATE TABLE gravity_audit_records (
            id TEXT PRIMARY KEY, decision_date TEXT NOT NULL, record_json TEXT NOT NULL
        );
        CREATE TABLE unresolved_references (
            handle TEXT PRIMARY KEY, disposition_json TEXT NOT NULL
        );
        CREATE TABLE proof_supersessions (
            source TEXT REFERENCES objects(handle), relation TEXT, historical_proof TEXT,
            PRIMARY KEY (source,relation,historical_proof)
        );
    """)
    for key, row in records(root).items():
        conn.execute("INSERT INTO gravity_audit_records VALUES (?,?,?)",
                     (key, row["date"], json.dumps(row, ensure_ascii=False)))
    for key, row in module["restricted_references"].items():
        conn.execute("INSERT INTO unresolved_references VALUES (?,?)",
                     (key, json.dumps(row, ensure_ascii=False)))
    for edge in module["supersession"]:
        conn.execute("INSERT INTO proof_supersessions VALUES (?,?,?)",
                     (edge["source"], edge["relation"], edge["target"]))


def validate(root, conn, index, maintained):
    data = read(root, MODULE)
    require(digest(root / MODULE) == maintained["restoration_sha256"], "construction digest")
    for name, sha in data["source_hashes"].items():
        require(digest(root / name) == sha, name)
    require(data["adoption_date"] == "2026-11-01", "adoption")
    old = data["before"]
    require(old["counts"] == dict(objects=2397, edges=74191, revision_definitions=116,
                                    occurrences=12355, checkpoints=14), "predecessor population")
    base = read(root, "registry/ENTRYPOINTS.json")
    text = (root / base["canonical"]).read_bytes()
    prefix = text[:old["canonical_bytes"]]
    require(hashlib.sha256(prefix).hexdigest() == old["canonical_sha256"], "canonical prefix")
    lines = text.decode("utf-8-sig").splitlines()
    require(len(prefix.decode("utf-8-sig").splitlines()) == old["last_line"], "line boundary")
    prior = conn.execute("SELECT count(*) FROM occurrences WHERE line<=?", (old["last_line"],)).fetchone()[0]
    require(prior == old["counts"]["occurrences"], "prior occurrences")
    old_review = read(root, "registry/REVIEWED_EDGE_CHANGES.json")
    ids = [a["id"] for a in data["edges"]]
    require(old_review["previous_review"]["expected_active_edges"] == old["counts"]["edges"],
            "preserved prior edge population")
    require(len(ids) == len(set(ids)) and min(ids) > old["highest_edge_id"], "edge ID reuse")
    require(len(set(index["handles"]) - RESTORED) == 2384, "legacy native handles")
    require(set(data["handles"]) == RESTORED and RESTORED <= set(index["handles"]), "six adopted objects")
    require(len(maintained["revision_definitions"]) == old["counts"]["revision_definitions"] + len(RESTORED),
            "revision total")
    for handle in RESTORED:
        owner = data["handles"][handle]
        lo, hi = owner["canonical_lines"]
        body = (root / owner["definition"]).read_text(encoding="utf8").strip()
        require(body == "\n".join(lines[lo-1:hi]), handle + " source span")
        query = conn.execute("SELECT equation,source,hypotheses FROM objects WHERE handle=?", (handle,)).fetchone()
        detail = conn.execute("SELECT definition_json FROM revision_definitions WHERE handle=?", (handle,)).fetchone()
        require(detail and query and query[0] and json.loads(query[2]), handle + " definition")
        definition = json.loads(detail[0])
        require(definition["mathematics"] == body and definition["equation"] == query[0]
                and definition["hypotheses"] == json.loads(query[2]) and definition["sources"]
                and definition["domain"] and definition["scope"], handle + " mathematical binding")
        require(conn.execute("SELECT 1 FROM occurrences WHERE handle=?", (handle,)).fetchone(), handle + " occurrence")
    for edge in data["edges"]:
        q = conn.execute("SELECT source,relation,target,metadata FROM edges WHERE id=?", (edge["id"],)).fetchone()
        require(q and list(q[:3]) == [edge[n] for n in ("source","relation","target")], "edge identity")
        payload = json.loads(q[3])
        require(payload["conditions"] and payload["conditions"] == edge["condition"], "edge condition")
        require(payload in index["edge_records_out"][edge["source"]] and
                payload in index["edge_records_in"][edge["target"]], "lookup")
        require(lines[payload["canonical_line"]-1] == " ".join(q[:3]), "canonical relation")
    direct = {(a["source"], a["relation"], a["target"]) for a in data["edges"] if "inverse_of" not in a}
    for row in data["uv_patch"]:
        target = row["target"]
        for name in data["restricted_references"].get(target, {"targets":[target]})["targets"]:
            require((U,row["relation"],name) in direct, target)
    for s, rel, targets in [(U,"FORMALLY_DEPENDS_ON",AXIOMS),
                            (B,"FORMALLY_DEPENDS_ON",data["horizon_depends_on"]),
                            (B,"USED_BY",data["horizon_used_by"])]:
        require({x for a,b,x in direct if (a,b)==(s,rel)} == set(targets), s + " " + rel)
    for s,rel,t in direct:
        if rel == "FORMALLY_DEPENDS_ON":
            require(conn.execute("SELECT count(*) FROM edges WHERE source=? AND relation='FORMALLY_SUPPORTS' AND target=?", (t,s)).fetchone()[0] == 1, "inverse")
    unresolved = {n:json.loads(t) for n,t in conn.execute("SELECT * FROM unresolved_references")}
    require(unresolved == data["restricted_references"] == index["unresolved_references"]
            and set(unresolved) == {"@genesis_gr_equivalence","@canonical_quantum_field_handoff"},
            "restricted references")
    for key, item in unresolved.items():
        require(item["open"] and not conn.execute("SELECT 1 FROM objects WHERE handle=?", (key,)).fetchone(),
                "no unconditional alias")
    require(set(conn.execute("SELECT * FROM proof_supersessions")) ==
            {(U,"SUPERSEDES_AS_UV_PROOF","historical:"+x) for x in (
             "chapter_87_geometric_uv_completion","appendix_k_unconditional_uv_completion")}, "proof boundary")
    audit = records(root)
    require({i:(dt,json.loads(s)) for i,dt,s in conn.execute("SELECT * FROM gravity_audit_records")} ==
            {i:(o["date"],o) for i,o in audit.items()}, "decision ledger")
    first, amended, assessment = [audit[n]["items"] for n in RECORDS[:3]]
    for group in (first, amended, assessment):
        require([z["item"] for z in group] == list(range(1,36)), "35 ordered requirements")
    require({z["item"] for z in first if not z["status"].startswith("PASS")} == {30,32,33,35}
            and all(x["status"].startswith("PASS") for x in amended), "historical decisions")
    require(assessment[11]["status"] == "COMPATIBLE" and assessment[34]["status"] == "PARTIAL",
            "independent assessment")
    require(audit["prediction"]["prediction_id"] == "MK43-P32-BH-AREA-001", "prediction")
    return {"checked_handles": sorted(RESTORED), "checked_edges": len(ids),
            "historical_rows_each": 35, "open_references": sorted(unresolved)}
