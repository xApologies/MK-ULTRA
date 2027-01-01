# Can re-resolution preserve the three individual occurrences?

## One set and three identities

At update 2 the opening shares at site 2 split into a group of three whose two earlier actions were both waits and a group of two that moved then waited. If a label-blind deterministic transfer must take three opening shares and treat identical two-action histories alike, it must take the first group. This only identifies a subset. The same assumption leaves every permutation within that group invisible.

The saved labels 12, 22 and 32 all begin at site 2, wait twice, and then move to site 1. Their complete available action, address, phase-increment and displacement records agree through that receipt. At update 3 label 32 moves and the other two wait. At update 8 label 22 moves and 12 waits. Thus **the next individual distinction is already required at the very next update**.

Hold every record through receipt fixed. Permute the three remaining tails among the three initial occurrences. All six results are continuous and distinct, because the tails differ and the incoming states match. Each has the same site totals, edge transfers, multisets of phase and displacement data at every update, and the same single spatial and phase winding for every label. These are six extensions of the same projected record. They differ as labeled Histories. Only one is the given labeled matching. This demonstrates a loss of information in the projection, without assuming that the native generator allows these alternatives or that a physical exchange of indistinguishable shares took place.

If the origin occurrences and corresponding destination slots are unrelated three-element sets with independently interchangeable slots, no bijection is invariant under even a transposition acting only on the destination. In contrast, suppose native ancestry already identifies the two triples as copies of one occurrence set and the assignment is deterministic and equivariant under every simultaneous relabeling. In that common identification its permutation must commute with all of $S_3$. Its center is trivial, so only the identity is possible. This useful conditional implication requires a common correspondence. A set of three anonymous arrivals supplies none.

## A shorter test when past motion is available

Let $a_t$ be an individual occurrence's recorded move M or wait W in update $t$. Test the two readings $(a_{n-8},a_{n-7})$ on the five original shares at each relay with residue $j-n=0$ modulo three. After receipt, also read $a_n$ to distinguish the three incoming items from the five residents. All entries are actions of the same occurrence.

| Update on the 2 to 1 relay | MM | MW | WW | Evidence |
|---|---:|---:|---:|---|
| 2 | 12 | 22 | 32 | Only under periodic extension to updates −6 and −5 |
| 8 | 0 | 11 | 21 | Recorded updates 0 and 1 |
| 14 | 24 | 34 | 9 | Recorded updates 6 and 7 |

Both original stayers have WM. The three arrivals therefore have unique codes MMM, MWM and WWM after appending the current M. All five preexisting recipients end in W. An earlier arrival from site 3 is outside the five opening shares and must remain distinguishable if incoming events happen first.

[The check](check_identity.py) verifies this property at all 36 relay triples on the periodic comparison, including 20 with no wrap. No single binary sample can distinguish three arrivals. No pair of raw action samples within the period distinguishes them from each other and every resident at receipt, by enumeration of all 153 pairs. The shortest contiguous windows ending just before and just after the action are respectively eight and nine. These counts describe this particular matching, excluding any other data such as native ancestry, immutable tags or a readable earlier prefix. The two sparse samples give a local decoding test, not a cause for the decision. They require readings bound to each occurrence and carried forward on that same path. At update 2 the preceding cycle has not been supplied. Importing its values would assume part of the answer.

## Native test at the actual prefix

For the selected transfer, use the three stages Transport, ReReadMap and PathClosure in (8.5). At each prefix let $w$ be the full recoverable evidence for an occurrence, including the retained context. A decoder of the origin on that evidence exists exactly if equal evidence always implies the same origin class. Necessity follows by applying the decoder. For sufficiency assign each evidence value its unique origin class. This is a finite test on the proposed witness data. A physical implementation also requires its admitted recovery map and actual valid segment witnesses. Check that all three origins are represented once at the recipient, separately from residents, with the same origin assignment before and after each stage. Compose those witnesses on matched intermediate fibers by (30.8–10). If only the visible readout merges them but retained History separates them, recovery can still succeed. If the entire available evidence merges them, no subsequent operation on that evidence alone can decode the missing correspondence.

The prior frame replay stores a marked site, primitive path, frame word and protocol. It has no demonstrated binding from a share occurrence to its receiving occurrence. A CSV containing the supplied matching can answer a lookup by label. Feeding that lookup back as native proof would assume the required witness. A failed decoding test for this projection leaves open preservation on richer microdata.

## Pinned source locations

All lines refer to MK-ULTRA revision b64366b63976aba49dfb657ad3d87b3bd4ddfe14. Chapter paths are relative to framework/aera/r19/edition/chapters.

- 0008-DarkEnergy.md, lines 46–85, (8.3–5). Completion requires a single admitted class and representative evidence or representative independence. Re-reading and closure precede the next availability test.
- 0012-FormalFoundations.md, lines 3553–3565, (12.255). Preserved, modified and unresolved data have separate roles.
- 0027-C12.md, lines 382–392 and 952–982. Joint separation and the limits of presentation-based identity.
- 0030-C15.md, lines 76–156, 182–206 and 422–478. Formal and observed identity, composition and prefix witnesses, conditional closure.
- N-Nature.md, lines 619–651, 672–686, 755–764 and 775–794. R0–R2 requires a recoverable exchange record. R4–R7 retains ancestry and checks corridor survival. The corridor inclusion in (N.26) alone does not track individual payloads.
- api/gr-qmo/api/GR_QMO_API_FULL_CURRENT/GR_QMO_API_CURRENT_CANONICAL.md, lines 65804–65831 and 65928–65944. Distinct source microdata must be retained. Context-dependent projection needs justification.
- api/gr-qmo/mk43_integration/native_configuration_correspondence.py, lines 36–65, 90–99, 125–147. Actual replay fields, validation and append.

## How to decide an actual receipt

Suppose the source has already proved that three disjoint occurrences, each carried once, survive without loss, merger or substitution, separately from the other residents. Represent the allowed ancestry match at each stage by a relation between the three incoming and the three outgoing positions. A valid match is a bijection in that relation. This is a test of witnesses, independent of how positions happen to be numbered. If these premises are missing, the bijection test alone cannot establish them.

With all three positions anonymous there are six assignments. One verified origin-to-slot pair leaves two. Two distinct verified pairs force the third under the bijection premise. For the recorded matching, knowing who moves at update 3 distinguishes the first future slot. Knowing who separates at update 8 distinguishes the remaining two. Those are tests of a supplied record, not causal inputs at update 2.

Use the same admitted record through Transport, ReReadMap and PathClosure. Compose only triples of matches allowed jointly. With independent unrestricted matches there are $6^3=216$ paths, 36 for each endpoint assignment. Thus even a known endpoint match can hide a swap and its inverse. A single unconstrained middle match leaves six endpoint assignments when the other two are already fixed. The [finite test](check_binding.py) enumerates all 512 three-by-three relations and these comparison cases. It assigns no physical prior to them.

Recovery at every prefix requires that the retained evidence there decode all three origins consistently. A unique endpoint is weaker. A native identity quotient that deliberately identifies all such permutations can preserve the group while making individual names unobservable. A quotient that keeps them distinct needs actual evidence distinguishing the selected continuation. Neither convention permits an inference of three separately preserved occurrences from group data alone.
