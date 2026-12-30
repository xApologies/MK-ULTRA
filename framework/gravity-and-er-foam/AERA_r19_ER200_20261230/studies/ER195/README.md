# aera · ER195 · Conservation and joint response

30 December 2026 · Frozen r19 · Roadmap task 1 · Following ER194

[Report](aera_ER195_Conservation_and_Joint_Response.pdf) · [Editable text](ER195_decision.md) · [Technical derivations](ER195_derivations.md) · [Verification results](results.txt)

The R16 balance holds at every complete internal redistribution. For a subset, the deciding quantity is the net transfer across its boundary. A separate theorem shows why the sum of four R36 half-open sector weights cannot stay constant pointwise while a sector label changes. R61 can represent a joint event. Its protected realization at P1 remains unresolved.

## Reproduce the checks

Extract the ZIP. From its ER195 folder run the following command with Python 3.11 or later and SQLite. The offline mode uses only the standard library and included data.

    python -I -B -X utf8 verify.py

An optional mode compares all cited source files with an original-line-ending checkout of the [pinned project revision](https://github.com/xApologies/MK-ULTRA/tree/075e32a6f5307dc493aa98c09cd217384c6545f4).

    python -I -B -X utf8 verify.py /path/to/MK-ULTRA

To verify the extracted archive files with GNU coreutils use

    sha256sum --check --quiet SHA256SUMS.txt

## Evidence and scope

ER195_sources.tsv indexes 97 references. ER195_passages.txt has numbered extracts from ten longer files. The qmo and records folders retain 21 source originals. bundled.json, github_blobs.json and sql_sources.tsv identify the full files, including ten additional QMO databases. The PDF links point to the pinned source revision.

The verification scripts check article references, selected SQL records, original data, arithmetic comparisons, graph properties and conditional tests. They do not grant a mixed incidence, identify White values with native colors, calibrate a coefficient or simulate a physical transfer. The label changes and boundary cases are exact finite comparisons. The proof for continuous paths is in the technical derivations.

## Data dictionary

Slot order is s, t, b₀, b₁. Pair order is A = (s,t), B = (b₀,b₁), X = (b₁,s), Y = (b₀,t). Comma-separated lists preserve order. The changing mixed roles may belong to a larger support. A dash in an inherited endpoint column means that the directed trial would leave the named range.

| File | Purpose |
|---|---|
| registration.tsv | Common side neighbors in the complementary-byte comparison inherited from ER194. |
| same_input.tsv | The 30 ER194 starts. J is the balanced endpoint and C is the connector exchange. X and Y are distinct proposals. |
| two_crossings.tsv | Both shortest serial orders for the 50 named mixed proposals from ER194. |
| cut_balance.tsv | Ordered pairs of abstract incidence columns for four or five vertices. The alternatives check the cut identity and confer no native edges. |
| sector_boundary.tsv | Counts weighted by the actual number of predecessor choices at each size, including the first nontrivial six-slot case. |
| four_slot_offsets.tsv | Direct enumeration of all nonempty four-slot predecessor choices by signed change of total. |
| mixed_proposals.tsv | Separate cyclic and nonwrapping comparisons. The named flag distinguishes in-range moves. at_tie reads both phases at the exact half-open crossing. |
| difference_pairs.tsv | Indices of the two adjacent weight gaps used by each named transfer, aggregated by multiplicity. |
| intermediates.tsv | Candidate first-crossing readouts and their sum defects compared to the common start. |
| ambiguous_sums.tsv | X and Y outcomes on the 20 common starts with their identical exact pair sums and truncated readouts. |
| ordered_contrast.tsv | Effect on b₀ minus b₁. Direction +1 means s is the higher endpoint. A tied unordered pair loses the distinction between X and Y. |
| sum_fibers.tsv | Number of exact pair-sum observations with a given number of four-slot preimages. |
| recursive_cube.tsv | Full six-level grid comparison of direct and recursively truncated seed groupings. |

The audit map tracks the limited roadmap contribution. frozen_r19_pages.tsv retains inherited pointers and adds the relevant paper locators. The external receipt in the original local check ZIP identifies external predecessor files. SHA256SUMS.txt is the integrity list for this individual study. Frozen r19, the repository, earlier studies and _organize remain unchanged.
