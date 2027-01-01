# Which three shares move?

The distinction here is between permissions of a whole configuration and the information a local witness must retain. The recorded transfers have a striking local identification. A deterministic rule for all the recorded identities needs a longer history, even though the aggregate amount is known before each update.

## 1. Same History, with no newly assigned identity

Let M mean a backward move and W a wait. Read [the saved strands](../source/strand_history.csv) in chronological order. At the opening of update 2, site 2 has exactly the following partition.

| Prior actions | Labels at site 2 | Recorded action now |
|---|---|---|
| WW | 12, 22, 32 | M |
| MW | 17, 27 | W |

Both groups waited on the previous step. The previous two actions distinguish the groups. For a label-blind selector treating identical histories alike, only the WW class has size three and the other class has size two. At every occurrence of position zero in the recorded realization with two prior readings the same rule works. If the transfer from site 3 has already occurred, exclude this round's arrivals before applying the test. This is an **eligibility condition** on a candidate generator. Its success does not prove that the generator exists.

More generally, if the symmetry considered by a deterministic selector freely permutes the labels in each history class, then an invariant departing subset is a union of whole classes. Indeed, a permutation swapping a selected and an unselected label would otherwise change the result on indistinguishable data. No such selector using only the five identical present site phases can emit three indivisible labels. A divisible continuum, a physical identity comparator or a stochastic event need not obey this argument.

## 2. What is minimally sufficient for the existing matching?

Restrict the test to a common deterministic rule of the current residue $s=(j-n)\bmod3$ and the last k actions of the **individual** share, oldest first. It sees neither identity numbers nor future steps. At residue 1, two shares at a single site can have the identical eight-action suffix WW M WWWW M (spaces only group actions) yet take opposite next actions. This occurs within the recorded window and is not an artifact of wrapping. A ninth action separates every conflicting pair. [The exact contexts](saved_contexts.csv) contain all 18 occurring classes. The same table is obtained using only updates 9 to 17, then tested over the periodic extension. It describes the present matching and does not infer unrecorded prehistory for the first nine updates.

For the whole 18-step period, a deterministic internal state used together with s must distinguish at least eight future behaviors at a single position in this **particular** repeated realization. At position 1 the eight distinct nine-action histories at each site are rotations of one primitive periodic action string, hence also have distinct infinite futures. Replaying those same distinctions requires eight internal states there. Conversely each residue has at most eight cyclic word positions, so those positions indexed within residue suffice when initialized. The bound on hidden states differs from the length of a raw window. Neither is a postulated native capacity.

## 3. Other one-turn matchings can use less memory

This is a separate enumeration, keeping the original matching unchanged. Assume a temporally periodic return of each action word, one backward circuit in 18 updates, and the same residue-dependent support and stocks. From position 1 the possible first returns are $A=WM$, $B=MW$, $C=WWW$. A closed 18-step word has six moving returns A or B and two C. Each such nonstationary word visits 1. There are 1,792 rooted strings over the three returns. Up to rotation there are 228 classes. Only the half-rotation can fix a string besides the identity, and it fixes 32.

For a candidate word, evaluate every cyclic context $(s,\text{last } k\text{ actions})$ and reject it if the next action is ever ambiguous. Two words can coexist only if their assigned actions agree on every common context. The required mean number of A returns per label is three because the recorded outflow from position zero is six units per update across the ring, integrated over 18 updates and divided by 36. Thus a matching needs either a word with exactly three A returns or compatible words with counts on opposite sides of three.

The exhaustive [checker](check_memory.py) finds neither possibility with at most three prior actions. With four actions the only single tours meeting the count are AACABCBB, AACBBABC and AACBBCAB, up to cyclic shift. No compatible pair straddles three. The three tours disagree pairwise on four shared decisions, so they cannot be mixed under one such rule. Each realizes the required table by taking all 18 cyclic starts, with one equal share at each of the two antipodal sites for every starting position. This places 36 equal shares. The counts of moves and waits from positions 0, 1, 2 are respectively $(3,3,0)$ and $(2,5,5)$ on each copy. Every label returns after one circuit.

If reflection combined with reversal is imposed on the tour family, the operation reverses the return string and interchanges A and B. Only AACABCBB maps back to its own rotation class. This is a classification under extra requirements, **not** a replacement of the saved History or a new selection principle. It shows why the earlier equal-current and equal-winding tests alone cannot identify the individual transfer.
