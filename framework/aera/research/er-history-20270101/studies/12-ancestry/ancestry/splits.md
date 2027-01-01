# The difference between a net transfer and the paths of the three shares

## One amount admits distinct ancestry assignments

Work in the recorded six-site comparison with units of $1/36$. At update 2 site 3 first supplies site 2, so now sites 2 and 1 have eight and five. The projected positive step sends three and leaves five and eight. On the same two endpoints write the nonnegative table with source rows and destination columns in order 2, 1. Given only the two before and after totals, every solution has the form
$$
 M(r)=
 \begin{pmatrix}
 5-r&3+r\\
 r&5-r
 \end{pmatrix},\qquad 0\le r\le5 .
$$
Here $r$ is the amount that actually returns from 1 to 2. This free variable describes information lost in the totals. It is not an added coefficient. The bounds follow from nonnegative entries, and substitution proves sufficiency. In the 36-share record there are six integral possibilities. A finer material description need not be discrete.

The supplied strand paths impose no immediate reverse moves and at most one move per share per update. Hence $r=0$. The five retained at 2 are 17 and 27 from its opening inventory, plus 3, 7 and 35 newly received from 3. All five older residents at site 1 stay there. The three forward shares are 12, 22 and 32.

**An obstruction to a simple lift of the scalar law.** For the isolated symmetric historical response of unit gain, the scalar pair update swaps the two amounts. If the same linear map is applied separately to each origin component, each component at 2 moves entirely to 1 and each at 1 moves entirely to 2. This forces $r=5$. It contradicts both the observed lack of return movement and the lack of a second hop for the three newly received shares. The historical equation for net continuity alone does not require such a per-origin map. It leaves the choice of lift open. In particular, matching the signed debit does not establish even the gross paths, let alone matching through re-resolution.

## Where prior motion first fails to select the saved individuals

Group the opening shares at each site by their entire observed histories **before** each decision. Include the initial address, all past moves, site and phase readings, displacements and the current site context. Withhold the printed share number as a deciding field. A common global event word can be retained. It is shared by co-located shares absent an occurrence-specific association. This tests the public motion data of the comparison. A richer native History may distinguish the occurrences.

A deterministic rule using only these data and respecting relabelings must take all or none of each group. Otherwise, exchanging a selected with an unselected member leaves the input unchanged and changes the output. This is a necessary condition for that class of rules. It does not demand that a native rule be deterministic. A realization using other data must retain the actual choices if recovery is required.

| At synchronized update 2 | Full prior motion classes at the sending site | Recorded forward subset | Consequence |
|---|---|---|---|
| 3 to 2 | {3,7,11}, {15,25,35}, {21,31} | {3,7,35} | Splits two classes |
| 2 to 1, original residents | {12,22,32}, {17,27} | {12,22,32} | Takes a whole class |

The first row matters. The target group can be picked from the five opening residents by taking a whole class of size three. The receipt that makes this target debit possible already needs more than those observed histories to pick the recorded three upstream. This tests the saved labeled path. It does not prove that the three units cannot be supplied by a different assignment. In the second row newly arrived shares are excluded by the recorded one-hop restriction. The [join test](ancestry.md) begins where selection of the group ends.

## All 18 updates

The [offline check](check_splits.py) reproduces the [full list](splits.csv) from the saved [motions](../source/strand_history.csv) and [site readings](../source/joint_history.csv). These 72 positive group movements over 18 synchronized layers are a different enumeration from the 72 positive **options** in the 63-profile graph. No one-to-one identification of the two lists is required.

| Prior classes split at one sending site | Recorded transfers |
|---|---:|
| None | 50 |
| One | 14 |
| Two | 8 |

A group with a common prefix has only two next possibilities, move or wait. It gains exactly one additional distinguishable class when split. Keeping complete prefixes prevents any later merger of distinct classes. At entry there are six classes by address. Through the end of updates 0 to 8 the counts are 10, 16, 20, 24, 28, 30, 32, 34 and 36. All 36 motion prefixes are then distinct. There are $14+2(8)=30$ refinements at 22 decisions. Four already occur at update 0.

If additional occurrence data are fixed at entry, no fresh distinctions can arrive, and propagation is deterministic and equivariant, the initial observation must distinguish all 36 within their initial addresses to reproduce all recorded tracks. The proof is by induction on equal inputs. An initially indistinguishable pair exposed to the same events remains indistinguishable until a new source distinction occurs. Each initial pair at one site eventually takes different actions. This is a lower bound under these assumptions. It neither prescribes a 36-state physical carrier nor rules out inherited earlier paths, ordered substructure, relational selectors or certified later choices. The 30 refinements do not count independent physical bits.

The relevant source distinctions are the signed scalar flux in Nature (N.7b) and GR QMO 65956–65975, the transfer and ancestry rules in Nature §§N.15–17, the path and witness requirements in [the companion proof](ancestry.md), and the declared transport composition in r19 (8.5). The comparison is conditional on shares being individually protected by that equivalence.
