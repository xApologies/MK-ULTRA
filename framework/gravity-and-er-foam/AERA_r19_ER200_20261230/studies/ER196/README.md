# aera · ER196 · Candidate reads and identity witnesses

30 December 2026 · Following ER195 · Frozen r19 · Roadmap task 1

[Report](aera_ER196_Candidate_Reads_and_Identity_Witnesses.pdf) · [Editable text](ER196_decision.md) · [Technical derivations](ER196_derivations.md) · [Verification log](results.txt)

Ordered R34 proposals can distinguish the two isolated mixed effects. R47 packages a selected local lift that may precede a later route decision. The specific preselection access at u and the two original identity chains on one P1 completion remain unproved.

## Repeat the verification

Extract the ZIP. From its ER196 directory run the following command with Python 3.11 or later and SQLite. The default mode uses the standard library and bundled inputs. It requires no network or earlier archive.

    python -I -B -X utf8 verify.py

With an original-line-ending checkout of the [pinned project revision](https://github.com/xApologies/MK-ULTRA/tree/075e32a6f5307dc493aa98c09cd217384c6545f4), this optional command also compares the complete source files and numbered extracts.

    python -I -B -X utf8 verify.py /path/to/MK-ULTRA

The archive has an internal integrity manifest. With GNU coreutils run

    sha256sum --check --quiet SHA256SUMS.txt

## Conventions and inputs

Slot order is s, t, b₀, b₁. Lower row order in this report is A = (s,t), B = (b₀,b₁), X = (b₁,s), Y = (b₀,t). The upper display of X reverses its lower order. The source ER193 table retains its original columns.

The support comparison takes H as the higher of s and b₀ and L as the other. The four entries in inherited_flow are H→t, t→L, H→b₁ and b₁→L. ABXY_flow reorders them by relation. Directed orientation reverses together when b₀ is the higher endpoint. Numbers refer to the inherited grid only. Ordered operands, permissions, path witnesses and Identity must be checked separately.

| Table | Interpretation |
|---|---|
| same_input.tsv, ordered_contrast.tsv, registration.tsv | ER195 comparison inputs. A dash indicates an endpoint outside the six named levels. |
| supports.tsv | ER193 support census retained in ER194. All 480 rows are reconstructed, and 368 in-range support records enter the comparisons. |
| conditional_charts.tsv | The conditional ER177 chart geometry. No mixed chart is added to the registration. |
| proposal_tests.tsv | Ordered changes and exact identities at each in-range candidate. The flags compare operand values only. |
| reader_summary.tsv | Each group has one incoming start and one value for the specified observation. Mixed groups admit more than one signed B change. A support rival is a different tested support at the same observation. |
| mixed_rivals.tsv | Every X-only and Y-only case for selected views. Alternative flows use the inherited order and are separated by slashes. |
| rounded_ambiguities.tsv | Ordered A and four truncated means leave multiple B contrasts. An additional proposed X parity resolves them under the stated conditions. |
| same_target.tsv | Balanced routes through different connectors with the same four-slot endpoint. |
| reverse_detours.tsv | All 300 permutations of the complementary path for 50 isolated effects. Only the six-level bounds are tested. |
| joint_witness_logic.tsv, prefix_example.tsv | Abstract checks for a common realization and for prefix versus endpoint preservation. The marks model logic and carry no claim about actual B residents. |

## Evidence and scope

The PDF has 100 references in ER196_sources.tsv. ER196_passages.txt preserves the indexed excerpts from 13 longer files. The qmo and records directories contain 16 pinned source originals. bundled.json, github_blobs.json and sql_sources.tsv record their provenance and ten QMO databases. The offline checks verify bundled files and index coverage. Complete source comparison additionally verifies the excerpts against the project revision.

The uploaded ER195 and prior working PDF have identical page text and rendered pixels. They have different file hashes. Both are listed in the external receipt in the original local check ZIP, an external predecessor ledger. The tables in this ZIP are sufficient for offline verification. The frozen paper locators and audit map retain the previous roadmap context. This individual study leaves frozen r19, earlier reports, the repository and _organize unchanged.
