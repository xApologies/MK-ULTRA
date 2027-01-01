# Which record can distinguish two opposite weak bridges?

**Two conclusions have different scopes.** In the saved 36-strand comparison a retained order of individual site advances can distinguish opposite weak edges even when their complete synchronized paths agree up to a half-turn. A particular way of trying to read that order directly as a varying field fails. For the signed phase projection below, every six-snapshot sequence passing the necessary D2 tests with one to six advances between snapshots is a phase of the undisturbed wave. This leaves a concrete question for native activation. Do its independently supplied inputs read the distinction before clipping and convert it into a physical change?

## 1. The synchronized record has an exact symmetry

Number sites 0 through 5 and edges j from j to j+1, modulo six. On the [site record](../input/joint_history.csv) a shift by three preserves every scalar, phase, stored amount, signed current, field gap and bond label at each of the 18 cuts. On the [strand record](../input/strand_history.csv) pair the labels $2k$ and $2k+1$ for $0\le k<18$. They occupy opposite sites before and after every step. Their movement words, signed angle increments, accumulated angles, accumulated displacements and the earlier three-way classes $(k+n)\bmod 3$ coincide exactly. The certificates use 108 site rows and 648 strand rows. They use no backwards extension of the record.

Thus even the full ordered **path of each strand**, including membership in the three reconstructed classes, does not by itself break the half-turn. A deterministic rule respecting rotation and renaming of audit labels returns equal scalar outputs on the two weak edges when these are its only inputs. This remains true if it uses all earlier anchored cuts. Actual source-distinct microdata, an independently fixed external frame, distinct initial bridge data or an order between different strands' events can invalidate the symmetry premise. There is no license to promote the even or odd spelling of a label into physical chirality.

## 2. A precedence test before the weak cut

Use the [108 allowed advances](../input/all_steps.csv) of the earlier 63-profile R2 comparison. A mark at j advances that site's phase by one negative sixth-turn. Depending on the profile, its stock transfer to j−1 is zero or 3 units of 36. These are pre-existing comparison rules. At a synchronized opening n write $z_j=(j-n)\bmod 3$. The next opening n+1 has weak edges at $a=n+2$ and $b=a+3$ modulo six. The question is what the **just completed** layer can supply there, without inspecting any future motion.

Require one mark per site between the two synchronized openings. The admitted words in the projected graph are exactly the shuffles of two chains

$$
 (a+2,\ a+1,\ a),\qquad (a-1,\ a-2,\ a-3).
$$

The first two marks in each chain carry stock and the third is silent. The checker tests all $6!$ permutations against the archive at every opening. The resulting $\binom{6}{3}=20$ words all reproduce the same endpoint assignments even if the original mover sets are retained. This last check supplies those sets from the archive. It is no derivation of which occurrences the gate selects.

Restrict either word to marks at the two endpoints of the future weak edge. Relative to its first endpoint, the order is always $(1,0)$. Including the mark at the next site whose transfer can touch those endpoints still gives $(2,1,0)$ at both weak edges. This statement concerns order without the global ranks or other stored context.

The four-site neighborhood from $a-1$ through $a+2$ permits a different test. Let $p(j)$ denote a mark's position in the *completed* layer and read

$$
 T_a=\mathbf 1_{\{p(a-1)<p(a+2)\}}.
$$

The outer addresses exchange places when a is replaced by b. Hence $T_b=1-T_a$ in **all 20** words. Each value occurs in ten words because of the bijection exchanging the two chains. There is no probability assignment. The direction is that of the previously labeled ring. Reversing its convention exchanges the two labels and leaves distinguishability unchanged. The two outer marks are positive transfers, so even their relative ordering suffices if their addresses and layer are recoverable.

For example, before $a=2$ the words $(1,4,0,3,2,5)$ and $(4,1,0,3,2,5)$ differ only by exchanging two disjoint initial marks. All sites and all retained strand endpoints agree. $T_2$ reverses. This gives a controlled pair of inputs for testing the native rule. A rule that quotients away swaps of independent events cannot see this distinction. A chronology retained for provenance may still be unavailable to a local propensity. In particular, a common link activation with the same actual propensity and forcing inputs gives equal outputs from equal initial activations. No formula setting activation to this Boolean or assigning it a gain follows from the comparison.

## 3. Signed phases between synchronized cuts

The next test deliberately gives the event order more opportunities to produce a varying field. Let $m_j$ count actual advances at site j. Continue the recorded signs on intermediate states by

$$
 Q_j=(-2j-m_j)\bmod6,\qquad
 z_j=Q_j\bmod3,\qquad F_j=2\cos(\pi Q_j/3).
$$

The six field entries in phase order are $2,1,-1,-2,-1,1$. This extension agrees with the 18 synchronized snapshots. It is a specified projection, not an identification of the recorded phase with native three-dimensional site orientation or an assertion that an event mark is a physical clock tick.

Starting from $(0,4,2,0,4,2)$, use each permitted mark in the archive and decrement the corresponding entry of Q modulo six. Exhaustion gives 126 reachable signed states and 216 directed advances. The signed field vectors are all distinct. Of these states 108 break the half-turn in their field and relative phase, including 12 with symmetric holdings. The numbers with zero, one, and two zero field gaps are 60, 60, and 6. Exactly the last six are synchronized phases. A zero gap at an intermediate state is not independently certified to be a weak bridge.

One example starts with the common prefix $(1,4,0,3)$. A silent advance at site 2 or site 5 leaves holdings $(5,5,8,5,5,8)$ in either case. The respective fields under this projection are $(1,-2,1,1,-2,-1)$ and $(1,-2,-1,1,-2,1)$. The zero gap has switched between edges 2 and 5. The next mark at site 2 transfers three in the first case and is silent in the second. The projected history has actual predictive information about the next mark. It remains necessary to check the field equation before using such variation to identify D2.

## 4. Six snapshots exclude this direct conversion of event order

Allow **any** of those 126 states as the starting point and, separately at each successive observation, any path of one through six allowed marks. Six is the length of a complete synchronized layer. These paths permit overlaps and changes of order and do not require a synchronized start or end. The calculation counts distinct signed field windows, merging multiple paths to the same observed states. A physical history can impose further restrictions.

Let $R_j^2=3c_A^2 r_j^2$, $g_j=F_j-F_{j+1}$ and $Z_j=3(2F_j-F_j^- -F_j^+)$. D2 on the fixed undriven ring requires

$$
 Z_j=\Phi_j-\Phi_{j-1},\qquad \Phi_j=g_jR_j^2,\qquad R_j^2\ge0.
$$

For each triple, reject a nonzero sum of Z. Otherwise put $d_j=\sum_{i=0}^j Z_i$. The possible forces are $\Phi_j=t+d_j$ for a common t. Every positive gap gives the lower bound $t\ge-d_j$, every negative gap an upper bound $t\le-d_j$, and every zero gap an equality $t=-d_j$. Intersect those intervals without dividing by zero. If t is forced, all nonzero gaps give exact squared amplitudes. An unfixed amplitude is left unknown.

| Mark spacing | Three fields | Four | Five | Six |
|---|---:|---:|---:|---:|
| 1 | 72 | 0 | 0 | 0 |
| 2 | 30 | 12 | 0 | 0 |
| 3 | 0 | 0 | 0 | 0 |
| 4 | 24 | 0 | 0 | 0 |
| 5 | 0 | 0 | 0 | 0 |
| 6 | 54 | 54 | 54 | 54 |
| Any 1–6 at each interval | 786 | 378 | 342 | 366 |

These are counts after the field test alone. One prefix may have multiple extensions. Each six-field window has four interior centers. The bridge law at edge j has the form

$$
 R_j^++R_j^-=(A_j-B_jR_j^2-C_jg_j^2)R_j,\qquad
 C_j=c_A^2h^2/I_j>0 .
$$

Only time constancy on each individual edge is used here. Different edges need not share the same parameters. The other ratios are $A_j=2+\nu_jr_{j,*}^2/I_j$ and $B_j=\nu_j/(3c_A^2 I_j)$. The reference field unit h is common. No bridge sign is chosen.

1. At $R_j=0$ its previous and following squared amplitudes must be equal. **348 of 366** violate this test on known values.
2. Of the remaining 18, **12** force $R_j^2=(0,3,3,0)$ on some edge, with $g_j^2=9,4$ at its two middle centers. At these centers the two bridge factors must be mutual reciprocals. Since both nonzero amplitudes have the same magnitude, both factors are the same sign, $+1$ or $-1$. Yet the factors differ by $5C_j$ in magnitude of their difference. This is impossible.
3. Precisely **six** windows survive. They are the six starting phases of the synchronized wave, verified as an equality of sets of field sequences. With fixed six-mark spacing, the corresponding eliminations are 36, 12 and six survivors.

Thus this route cannot give a varied six-cut field for the passive D2 forecast. Any longer window in this sampling class has the same limitation by restriction to successive six-cut windows. Passing a necessary test does not alone establish admission or identify a physical bridge law. The result does not constrain other orientation-to-field maps, independently changing edge data, larger or skipped intervals, external events, other allowed graphs, or an independent response of the native propensity to $T_a$.

## 5. Sources and reproduction

The [checker](check_history.py) uses standard Python, exact integers and fractions. It verifies the three data digests before running. The included CSVs are byte copies of the source directory of aera_D4_Witness.zip (SHA-256 6db2d275ab0e8b7ccdfa8d6c7c08a6d9d2fb686983e1d6b7776fc136395d3567). The 63-state graph is the earlier R2 History comparison. Its 108 edges are allowable alternatives in that comparison, not a measurement of 108 native transitions or a new selection rule.

At MK-ULTRA revision b64366b63976aba49dfb657ad3d87b3bd4ddfe14 the pertinent sources are these.

- r19 chapters 0010-Transduction.md lines 838–865 and 0012-FormalFoundations.md lines 2646–2664 distinguish an ordered path, its admitted prefixes and recoverable individual references. Chapter 0032-C17.md lines 2573–2602 gives the activation dependencies and the distinct condition for flux.
- GR_QMO_API_CURRENT_CANONICAL.md lines 65788–65833 gives one fixed-frame proposal with retained marks and context. Its schedule and admissibility are supplied. Lines 66152–66197 distinguish site orientation and pair data from successor geometry. N-Nature.md lines 251–290 distinguishes Boolean incidence, historical affinity and weight.
- The ER–Time Shell integration REPORT.md lines 236–265 gives D1–D2. GR_QMO_API_CURRENT_CANONICAL.md lines 63307–63319 scopes this development as exploratory. No assumption of native equivalence is made.
