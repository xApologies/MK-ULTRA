# What the ER selector can decide

The chronological location matters. At update 2, site 2 has five old shares, and site 1 also has five. Receiving from site 3 first changes the pair to eight and five. Use one unit for 1/36 of the conserved total in the existing comparison. A positive move of three units represents 1/12. These units do not postulate physical discreteness.

## Which selector applies?

In r19 Nature lines 628–657, controlled exchange is R2. Its output includes the redistribution history. R3 prepares a recurring context, R4 supplies corridors, R5 orders them and R6 tests survival. R5 cannot be assumed to generate the earlier exchange. Invoking a feedback pass requires the actual admissible return at the given History. See also Nature 701–728 and 741–764. Canonical GR QMO lines 66107–66120 separate the external corridor graph from retained local geometry and leave the general selector unspecified.

The most specific directly applicable candidate for **ER/Time-Shell corridor selection**, where this representation exists, is r19 (12.92a,b), lines 1215–1240, and Atlas 128 lines 19–217. The R4 family must pass chirality, Bandwidth, ancestry and recovery. Minimize the supplied boundary mismatch and local penalties over that family, retaining every tie. Read the recorded redistribution paths of the minimizers. Intersect the resulting flows with the energy–gravity class. Do not re-optimize over a prefiltered family if the first intersection is empty. The separate maximal efficiency rule (34.295–296) does not evaluate individual crossings. Atlas 151 lines 39–46 and 61–130 distinguishes persistent support selection from a supremum over feasible runtime flows.

**Consequence.** Group admissible candidates by their complete boundary score inputs, including weights, projected bulk and penalty data. If one member of a group minimizes the score, every member does. This holds for every supplied coefficient because equal arguments give equal values term by term. Fixed local geometry alone does not imply equal external inputs. If the candidates differ in boundary data, the actual comparison must be made.

For example, among the original five shares, 31 nonempty subsets meet the continuous R16 amount bound at the eight-to-five prefix. Ten contain exactly three. If new arrivals are also eligible there are 56 triples. These are capacity examples only. If two such triples pass all guards, differ only in identity allocation, have the same boundary inputs and the same scalar flow, this selector and any filter of that flow alone retain both or neither. A singleton flow therefore need not determine a singleton identity assignment. A label-sensitive recovery or ancestry test can remove that ambiguity only if its actual inputs distinguish those continuations.

For a finite supplied candidate family the test is exact. Keep every surviving ledger, including ties and distinct lifts of the same flow. Demand a nonempty result. The amount is forced exactly when the projection onto the ordered transfer at this prefix is the singleton $\{1/12\}$. The triple is forced only if every surviving lift selects the same three origins. A missing operation in an otherwise valid competing history must also be recorded as a different outcome. A missing field in an incomplete ledger is unknown. Coincidence of the triple alone still requires a recoverable origin-to-arrival map through re-resolution.

R19 (28.5), (28.8–12) demands actual available generators and their admitted compositions. Equations (32.183–196) forbid a below-threshold crossing and require balance. They supply no converse. Neither a positive effective weight nor the name of the transfer operation specifies the generator or the amount.

## Two signs and a competing flow with the same endpoint stocks

Use $B$ with columns $e_{j+1}-e_j$ on the six-cycle. Atlas 156 lines 14–34, 63–70 and 84–90 describes the candidate $w_{ij}(C_j-C_i)$ as directed from $i$ to $j$ with nonnegative response. Combining that **literal outgoing** convention with (32.193) gives $d=+BWB^T C$. Then
$$
 \|C+d\|^2-\|C\|^2=2\sum_e w_e (B^T C)_e^2+\|d\|^2.
$$
A closed sequence of such updates on the same sites with no other forcing cannot return to its initial norm after any nonzero change. In particular the ordered 2 to 1 term at eight and five would be nonpositive. This sign test concerns this particular combination of conventions.

Atlas 165 lines 41–71 and 93–138 instead specifies $d=-BWB^T C$. QMO lines 65956–65975 put the historical $\Phi_{ij}$ **into** $i$ from $j$, consistent with that dissipative sign when symmetric. Reversing an incidence column leaves $BWB^T$ unchanged. One must translate the meaning of the flux index before identifying the two formulas.

Take that second convention and evaluate all edges on opening stocks. The signed forward currents giving the required endpoint stocks have the form
$$
 f_j=(-3,0,-3)_{s_j}+t,\qquad s_j=(j-n)\bmod 3.
$$
The constant follows from the one-dimensional kernel of the cycle incidence matrix. At residue 2 the opening pair is five and five. Every finite gradient response gives zero there, forcing $t=3$. Thus the **only** simultaneous gradient current with those endpoint stocks is $(0,3,0)$ in residue order. It would require effective response one on the positive-gap bonds and zero on the opposing nonzero gaps. Its availability is unverified. It runs forward over the low bonds and transfers nothing on the target bond. If those low bonds are disabled this simultaneous branch fails outright.

The currents differ by three units around the whole ring. Total signed displacement per update is $+6$ instead of $-12$ in displayed units. Atlas 162 lines 106–132 shows why a direct gravity readout of divergence alone cannot separate them on a common admitted branch. This is a test of endpoint data. The intermediate histories, direction and windings distinguish them. A fuller energy–gravity filter may see additional data.

## The reachable serial branch

Use the previous phase test, independently of any R5 score. Set $z_j=(j-m_j)\bmod 3$ where $m_j$ counts advances of mark $j$. Counts begin equal, adjacent counts differ by at most one and an eligible mark is a weak local minimum of count. The saved stock at $j$ is the entry with row $z_j$ and column $z_{j+1}$ in
$$
 \begin{pmatrix}8&5&5\\5&8&8\\5&2&8\end{pmatrix}.
$$
Residues 0 and 1 debit three units to the predecessor, residue 2 changes phase only. Here impose the historical isolated symmetric pair response on each **positive** event, with both endpoints evaluated at the actual prefix. Silent marks need no material operation in this comparison. Let $\beta$ denote the historical product of coupling and affinity. Its value is tested and never fitted.

Starting from five and eight as the only holdings, every compatible positive response must take eight to five and five to eight. Indeed the incoming gap must be strictly positive for a finite nonnegative multiplier to deliver three. The sole such gap is three, forcing $\beta=1$. The resulting numeric swap preserves the set of possible holdings. Induction excludes every site reading two, even when rounds overlap. The apparent gap-six alternative requiring $\beta=1/2$ cannot be reached along these prefixes.

The [exact checker](check_selector.py) constructs the finite graph by decoding each adjacent count difference as the unique representative of $1+z_j-z_{j+1}$ in $\{-1,0,1\}$ and demanding zero sum around the ring. Any such profile integrates to integer counts up to a common offset. Decrement the eligible site's residue and recompute stocks. Retain positive moves only at a strictly positive gap. A directed search from the synchronized seed, checked also for return, gives exactly the **183** profiles out of 423 with no holding of two. All 183 communicate in this reduced comparison. Its 456 advances consist of 240 possible positive exchanges and 216 phase-only moves. This is a possibility graph conditional on the forced response and the permitted choice of marks. It does not authenticate any native transition or establish nonlinear stability.

There is a further timing check. Of 720 mark orders in a synchronized round, 180 support the positive scalar events. Requiring a nonzero pair response on every silent mark as well forces its gap to vanish. Only 26 orders meet that stronger condition. None of those 26 meets the earlier live-angle timing of donor, relay, final receiver in both three-site chains. In that timing the final receiver has already received three and holds eight, while its own predecessor can only hold five once that predecessor has sent, or eight before it sends. For both silent gaps to vanish, each receiver would need to move before the other chain's donor, impossible in both chains. A live-angle realization under those premises therefore needs at least one silent mark per round to lack a nonzero pair response, through an absent interaction or an actual zero affinity or coupling. This condition cannot be imposed by silently changing a coefficient.
