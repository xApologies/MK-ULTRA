# aera · ER176 · Receiving attachment and closure

[Research note](aera_ER176_Receiving_Attachment_and_Closure.pdf) · [Editable study](ER176_decision.md) · [Structural checks](results.txt) · [Numerical replay](replay_results.txt)

## Decision

A common generator with an independently witnessed receiver at s has yet to be established on the registered P1 data. The study follows ER175 and keeps frozen r19 unchanged. It identifies two useful conditional tests and a separate implementation result.

- Pages 2–4 trace the actual attachment, the updated controls and the common operation test. A generator and a port must occur together on each branch. Different branches may have distinct event tokens.
- Pages 5–7 test the ordered profile representation and two protected witnesses. A profile changing s at fixed t also changes the opposite upper record. Under the stronger three-chart pointwise agreement hypothesis, s and b₀ must change in the same resolved update. R01 does not itself supply the extra charts. A basin change alone cannot decide the identity question.
- Page 8 distinguishes changes in a frame connection from changes delivered in a fixed receiver convention. The unmarked QMO test slots have no proved identification with Genesis occupants.
- Pages 9–11 isolate two different stages in an archived reconstruction. A grid face diagonal can be reached by the T5 and T6 inventory operations. R2 mixes the ordered inventories at each individual index. The aggregate pair gate can be certified over the normalized context box with the existing pair channel. The version, static inputs and action on the fields matter.
- Page 12 gives the status at the first geometry task of the roadmap and a suggested ER177 question. The scope covers the cited material at the pinned revision. It makes no general nonexistence claim.

## Reproduce

Extract the archive and run these commands inside ER176 with assertions enabled. Use Python 3.11 or later with SQLite support. The second command needs NumPy. Packaging used Python 3.12.16 and NumPy 2.3.5.

    python -I -B -X utf8 verify.py
    python -I -B -X utf8 replay176.py

To check the source excerpts against a materialized checkout of xApologies/MK-ULTRA at revision 075e32a6f5307dc493aa98c09cd217384c6545f4, run the optional full check.

    python -I -B -X utf8 verify.py /path/to/MK-ULTRA

The three checks were repeated from a fresh extraction. Source scripts are retained as text files. The checks load the relevant archived code locally. The numerical replay skips the archive writer and uses the supplied records and arrays. Exact floating-point comparisons with the recorded ledger can depend on the numerical platform. The rational certificate uses the exact binary inputs on the machine that executes it.

## Structural checks

- verify.py checks sources, the three unmodified array payloads, R01 and the Closure, R62 and R47 databases in read-only mode. Only full mode compares the actual content of each excerpt with its original. SHA256SUMS.txt covers every other file in this archive.
- test176.py verifies the one-null seam, all 256 pairs of eligibility relations and 1,024 tests of backward versus forward composition with two assignments of the occupant roles. These finite relations are logic controls. They are not assigned to P1.
- profile_cases.py checks the two anchoring conventions separately. It compares all 36 × 36 lifted inputs and outputs and all 36 × 36 exact u proposals per convention. It also checks the joint comparison with additional charts X and Y. In this script 0, 1 stand for b₀, b₁. The extra symbols w, W, x, y are the fourth fills of A, B, X, Y. Boundary counts use one row per unordered endpoint pair with its ordered profile data. Explicitly separate directed records would have to be counted according to their actual incidence.
- frame176.py loads the unchanged GR QMO configuration modules and the three-site diagnostic definitions from their test. It checks all one-step extensions through four levels with exact fractions. Matched pre- and post-matrices determine the relative frame element only in matched frame conventions. The fixture has no presumed History access at P1.

## Numerical checks

- check176.py verifies the primary run against the 108 archived metric rows. It bounds the aggregate R5 margin for the real formulas at the fixed binary inputs. The bound also covers normalized memory fields that may never arise. It does not assert a machine-rounding theorem for every such memory. For the separate binary64 replay, both equal inputs remain equal across hosts. At the last pass 236 values in each differ from their own T7 input by at most 1.12 × 10⁻¹⁶. This is compatible with subtracting and adding the same flux in finite precision.
- The final control in check176.py leaves T7 and its returned environment intact and changes only the existing R-stage pair switch. This isolates an explicit input to the code, without treating both switch settings as physical continuations of an identical full state.
- face176.py verifies both positive two-side contributions to every ordered grid face diagonal in both settings. It checks the recorded T5 and T6 inventories and conductivities. The sum of contributions is a matrix entry under the stated conditions. Actual net flux may still be zero.
- timing176.py interchanges two inventory entries on copies of the calculation at T4 exit and at T7 exit. The flat indices are chosen by the first R2 flux extremes. The hook observes the pinned implementation at its line 308. The intervention isolates stage dependence and does not produce a new admissible Genesis input.
- surface176.py compares the two largest outgoing flux locations in separate swaps with the minimum, for each R prefix of length one to three. Here and in the timing and face tests, the pair-disabled comparison follows the archived control with the pair flag disabled at both T and R. This differs from the R-only control above.

## Source map

ER176_sources.tsv indexes the 118 linked references. ER176_passages.txt contains the 806 selected lines from 11 larger texts. bundled.json maps 21 complete source files to their original paths. github_blobs.json, sql_sources.tsv and array_sources.tsv record source identities. The 38 original payloads including the three databases and three arrays were checked against the pinned publication manifest. frozen_r19_pages.tsv maps the main equations to the PDF reader. The input receipt in the local companion ZIP records the separately held paper, roadmap, audits and prior studies. audit_map.tsv carries forward the reconciliation and updates the geometry and witness items.

This archive is specific to ER176. It does not replace prior studies or publish changes to the repository.
