# aera · ER170 · R47 and relational propagation

Read [the report](aera_ER170_R47_and_Relational_Propagation.pdf) or its [editable text](ER170_decision.md). Pages 1–4 separate the actual portal target from the independent receiving witness. Pages 5–7 derive an obstruction for a fixed ordered pair, a direction invariant under reconnection, the exact activation comparison and continuity restrictions. Pages 8–11 give the conditional proofs for retention, frame transport, event order and a receiver capable of distinguishing origins. Page 12 states the remaining P1 question.

R47 binds a transaction to its actual output. A shared relation can carry the change if its lift, receiving restriction and closure preserve the required records. Registration alone does not select that lift. The native r19 and QMO equations were left unchanged. No propensity, probability, sign preference or fitted parameter was introduced.

## Replay

From this study directory use Python 3.11 or later with the standard library including SQLite, without optimization. The first command works offline. The second also compares every full source payload, exact cited line and database against a materialized tree at Git revision 075e32a6f5307dc493aa98c09cd217384c6545f4.

    python -I -B -X utf8 verify.py
    python -I -B -X utf8 verify.py /path/to/MK-ULTRA

The expected offline log is results.txt. Run the R09 script only as packaged via the replay. Its distinct tokens are test data. The exact enumerations in test170.py check examples and failure controls. The symbolic proofs are in the report. The exercises do not create a P1 event.

## Evidence

- ER170_sources.tsv indexes 77 clickable line ranges on 12 pages. ER170_passages.txt preserves numbered excerpts from r19 and the GR QMO. The bundled.json map locates complete smaller originals in qmo/ and records/. github_blobs.json records Git blob identities of these text sources.
- sql_sources.tsv identifies the three additional source databases under data/. The replay reads their records in immutable mode. Closure and R62 inform page 2. R47 informs page 3.
- frozen_r19_pages.tsv locates equations by physical PDF page in the 3,516-page frozen reader. audit_map.tsv carries the task and scope register.
The original companion ZIP retains the external input receipt. The local manifest covers this published copy.
- SHA256SUMS.txt covers every other file in this study. The cumulative public copy has its own manifest.

The result concerns roadmap task 1 only. The R4 candidate, authorized receiver view and common event certificate remain open.
