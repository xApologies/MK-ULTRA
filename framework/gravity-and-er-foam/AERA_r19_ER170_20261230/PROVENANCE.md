# ER170 source versions and citation guide

The 39 PDFs preserve the study reports byte for byte. The [source table](sources/ER170_sources.tsv) retains 313 citation occurrences for ER132–134 at [97b4b6c](https://github.com/xApologies/MK-ULTRA/tree/97b4b6cc9476ea427347312d66c4a4512e3d8772) and 3,088 for ER135–170 at [075e32a](https://github.com/xApologies/MK-ULTRA/tree/075e32a6f5307dc493aa98c09cd217384c6545f4). Compare the [inventory](sources/source_inventory.tsv) of 247 distinct linked files against the latter revision. The separate SQL ledgers list 8 additional SQLite sources. Materialized-source mode checks both sets.

### Reproducibility

ER156–158 are also preserved as individual archives in the ER159–161 research bundle. The handoff keeps both research bundles. The three separate ER159–161 ZIPs in the handoff package their original study directories without changing any file. Their archive hashes identify these wrappers. Their original internal manifests verify the study files.

The ER162 lineage excerpts accompany that study and have separate provenance from the repository links. ER163 clarifies the scope of the result on ER162 page 8. The ER162 and ER166 working PDFs differ in raw bytes from the indexed check-archive versions. A comparison on all 24 pages found matching text, default RGB pixels and per-page URI multisets. The same checks agreed across the eight pages of the two roadmap files. The retained roadmap is the ER120 copy. These comparisons do not establish structural PDF identity.

The public studies omit external working-input receipts and replace the corresponding README line with an archive notice. Local manifests cover the resulting public copies. Report bytes, decisions, cited evidence and study computations are otherwise unchanged. The original archives retain their own manifests. The SQLite label E016 denotes the shared-Resolution lift, which the written ledger labels E019. SQL E025 and written E028 both denote the connection on maintained History. In ER142 the update and append are E022 and E023 in SQL and E025 and E026 in the written ledger. Match expressions and handles when comparing them.

Uploaded working copies of ER131, ER133, ER135, ER137, ER140, ER146, ER148, ER151 and ER153 have different PDF bytes. For each pair the page count, extracted text and default RGB page render matched in PyMuPDF on review. That comparison does not prove structural PDF identity. The prefixes below distinguish source versions, and the cumulative index gives the full retained digests.

| Study | Working SHA-256 prefix | Retained SHA-256 prefix |
| --- | --- | --- |
| ER131 | cdaa30632d7a3d69 | d0dbe92e1c4c7932 |
| ER133 | 5bfab4e0220f8f7e | 36e04bae9c65cdd7 |
| ER135 | ed2f434bb1b6e5dd | ad2363c5edd325f0 |
| ER137 | 811a841a976e1e57 | 0c22628efdaa8079 |
| ER140 | 2b88df50e0b2cf2a | a5c83e891a3829a5 |
| ER146 | 4cecdefc2f0bfbae | b6f136a943209d9e |
| ER148 | 56c8e8e6f95f9314 | ac31edc23605521d |
| ER151 | 4b2db2ebdb4677a0 | c4fedd50a8826166 |
| ER153 | 6d02652207aa73cd | e48b57f4e7453458 |
| ER162 | 8bde328c9bd9f44b | d8a634e6c9c65a9c |
| ER166 | f2b557b912551f54 | c50b487d5d9a9244 |
| Roadmap | 8178214a26be325f | 0c456c6f6234069f |

Preserve the [ER131 notes](../AERA_r19_ER131_20261229/PROVENANCE.md), [ER120 qualifications](../AERA_r19_ER120_20261229/PROVENANCE.md) and [ER96 corrections](../AERA_r19_ER96_20261228/CORRECTIONS.md). The historical ER97 working-input digest discrepancy remains unresolved. The earlier external ER57 citation remains unverified. The publication preserves these qualifications. The frozen reader and upstream QMO sources are unchanged.
