# aera · ER148 · T1, T2 and the shared null

Astraeus and Vera for Genesis · 29 December 2026 · frozen r19 · roadmap priority 1

**Decision.** The inherited P1 data examined do not select a directed R16 event or a joint event with a verified continuation of the marked origin. A conditional joint construction yields one shortest sequence of pairs and two possible origin assignments for every realization of that sequence by directed edge sets. This is an insufficiency result for the tested inputs. It establishes neither the existence of two physical lifts nor a general prohibition on transfer.

## 1. The selection problem

Use the registered null $q=A[01,0]\sim B[00,0]$, the filled partners $u=A[01,1]$, $v=B[00,1]$, and their opposite filled corners $u^*=A[10,1]$, $v^*=B[11,1]$. Retain both tagged occurrences at $q$. Their common label $N$ supplies no White value. Registration on the auxiliary chart gives incidence. R34 describes relations on occupied tiles. R61 requires a current state for an occupied tile. An event mediated by a relation across the null may have a different domain from two tile updates sharing a middle coordinate.

Freeze one actual decorated state $S$, including the primitive mark $m$, Resolution relations, Bandwidth, identity and residue witnesses, and ordered History. Give T1 its strongest reading as a directed preference. The statement $w_1(S,S')>w_1(S',S)$ leaves $w_1(S,S'')$ unconstrained. T2 may remove an arrow, but a graph giving an incoming edge and two outgoing edges need not specify which outgoing edge a particular incoming parent can use. The graph could encode this information by lifting its vertices to decorated states. That requires exhibiting the actual lifted incidence and its selector.

R33 separates candidate lifts, availability and connection choice. R30 proposes A19 as a completion check on witnessed classes. A quotient is appropriate only when every required readout, including the marked parent, descends to it. If two candidates have the same quotient image and distinct required readouts, no function on the quotient can give both answers. This elementary test applies independently of whether a unique representative is needed.

## 2. What changes when one corner is protected

Use the R17–R31 finite comparison, with all square edges available, in grid units $0,\ldots,n$. The archived experiment uses $n=7$. In the order $00,01,10,11$ take $x=(a,b,b,a)$, $a\ne b$. Reconstruct the sign away from exact equality as the sign of the main diagonal sum minus the other sum. Compare nonzero moves lexicographically by diagonal defect, change of the initial sign, and amount. This convention reproduces the archived counts and examples. The records do not prove it is the unique possible extension.

Each edge joins different diagonals. After one move of size $r$, the defect is $2r$. At least one direction is feasible with $r=1$, so that is the minimizing size. A transfer from smaller to larger preserves the sign. A transfer from larger to smaller preserves it exactly when the gap exceeds one. Both directions tie precisely when both values are interior and the gap exceeds one. For $n\ge3$ the number of such ordered pairs is $(n-1)(n-2)-2(n-2)=(n-2)(n-3)$. The continuous analogue on a nonempty interval of positive amounts has no minimizer because halving any move improves the first score.

Each direction family has four moves. The state automorphisms exchange endpoints independently within each diagonal. The group $S_2\times S_2$ acts freely and transitively on the four moves of a family. Fixing one corner leaves a subgroup of order two, hence two orbits per family. Fixing an adjacent corner as well leaves four. Requiring incidence at the first corner separately removes half the moves, a condition that cannot be inferred from the mark alone. At $n=7$, the 36 formerly single-class seeds have two classes and the other 20 have four. The counts refer to the square test, conditional on a corner representing the mark.

After $i\to j$ of size $r$, exact immediate repair needs the opposite defect on each diagonal. Changing one corner of each with opposite signs leaves precisely $j\to i$ and $i^*\to j^*$ of the same size. Only the reverse starts at $j$. The parallel repair keeps the initial sign if $x_i<x_j$ or $x_i-x_j>2r$. Among 304 first winners, 64 have only the reverse as best repair, 240 have both. This says nothing against a path whose identity contract allows later recovery.

For a separate, stronger comparison, lock two occupied White values to the six interior anchors at both ends. At $(i,j)$ the nonzero conservative successors number $\min(i-1,6-j)+\min(j-1,6-i)$. Summing gives 110 directed changes. They change both coordinates, while each of the 144 elementary R37 crossings changes one. This obstruction relies on the exact identification and the single-crossing restriction.

## 3. A pair, a relay and a joint operation

On the R16 interval the midpoint-preserving forward move satisfies $0\le\delta\le\min(a,1-b)$. If an independent realization supplies $(a,b,c)$ on $(u,q,v)$, two transfers $\alpha,\beta$ give

$$
(a-\alpha,\ b+\alpha-\beta,\ c+\beta).
$$

The net changes of the two incident midpoints are $-\beta/2$ and $\alpha/2$. Protecting both old midpoints throughout the composite forces zero. Protecting the active pair at its own step is weaker. Restoring $b$ gives $\alpha=\beta=\delta$. Write $D=\min(a,1-c)$. The maximum is $\min(D,1-b)$ for arrival first and $\min(D,b)$ for departure first. Testing both edges on the old state gives $\min(D,b,1-b)$. Testing only the joint endpoint gives $D$. Every serial prefix needs its own admissible state, including any required null-label constraint. A joint endpoint does not authorize a serial execution.

On a closed six-arm star with a single coordinate per chart point, let $z_j$ be the change of the midpoint on arm $j$. Summing $2z_j=\Delta q+\Delta x_j$ and using conservation gives $5\Delta q=2\sum_j z_j$. This identifies all net changes. On the connected bipartite square chart the kernel of all midpoint readings alternates with equal magnitude between the two vertex parts. A difference supported on at most four of the 28 positions cannot have this form unless it is zero. Thus single directed edge changes can be distinguished after the event. This is a statement about readout.

## 4. Equal-pair constraints and support

Impose, as a diagnostic, opposite-corner equality on each layer at the tested boundaries. Each coordinate must change by the same amount as its mate. In the seven-point closed star the mates of $u,v$ and both lower mates of $q$ are outside. Thus $\Delta u=\Delta v=\Delta q=0$. Conservation leaves only equal losses on the two A lower filled corners balanced by equal gains on the two B lower filled corners, or the reverse. After $u\to q$ three equalities fail. A single repair must restore $q$, since changing both lower mates would leave the upper defect. It must then restore $u$. The exhaustive test permits any positive ratio of the second amount to the first.

For an upper transfer, the minimal required endpoint pattern is $(-d,-d,+d,+d)$ on $(u,u^*,v,v^*)$, all others fixed. Use signed incidence for the comparison, without storing a number in a null. Distances from the two sources to the two destinations are

$$
\begin{pmatrix}2&4\\4&6\end{pmatrix}.
$$

A connected support needs at least six edges. At equality it contains a shortest path from $u^*$ to $v^*$ containing both $u$ and $v$. There are four such paths. Cut balance successively gives multiples $1,1,2,2,1,1$ of $d$. Disconnected supports must balance components and require at least eight edges. Prescribing exactly $d$ on each marked leg instead allows subtraction of the path $u\to q\to v$. The residual flow needs at least six further edges between the mates. There are 16 shortest residual paths through $q$ avoiding both marked legs and four avoiding $q$ on the whole square.

Now restrict attention to events with the fewest active edges that make a nonzero net change, leaving each null fixed at each event boundary. Each changed filled pair contributes two endpoints. At least two pairs must change. Each chart edge touches one filled point. Four edges therefore suffice only for one donor pair and one receiver pair. The two members at each end must match through common nulls. Within one host there are two bijections and two choices of null per matched pair, giving eight distinct supports. Between adjacent hosts both lower members can use the common seam. Only one upper member touches it. This gives one middle support with two assignments. The resulting graph has the lower square with one upper leaf attached per host.

Consequently the unique shortest pair sequence from A upper to B upper goes via A lower and B lower. It differs from the literal word through $q$ on the two marked arms. If the successive initial values are $U,L,K,V$, the three events with equal per-member amount require $0<d\le\min(U,1-L,1-K,1-V)$ at their boundaries. The first receipt supplies the next debit. Neither minimum support nor minimum sequence length is a native dynamical postulate here.

## 5. What the ordered record can miss

Even if a scalar value at the null is supplied, a deposit followed by a withdrawal need not transport the deposited occurrence. Grant a refinement that records origin without identifying White with physical substance. If $b$ was present and $\delta>0$ arrives before the same amount leaves, let $z$ of the departure come from the new input. The remaining $\delta-z$ must fit inside $b$, hence $\max(0,\delta-b)\le z\le\delta$. Conversely every such $z$ is feasible in this accounting. Only $b=0$ forces $z=\delta$. The registered label supplies no such condition.

There is a stronger two-arrival example. Let two distinguishable inputs arrive at $q$ before either departs. In the 16 disjoint-arm comparisons both possible orders of assigning the two parents to the two fixed departures give identical scalar snapshots after every letter. A parent-aware History distinguishes them. This example requires capacity for both deposits and fully admissible prefixes to be physically executable. The four-edge joint comparison needs only net balance at the seam and has the same origin ambiguity.

Write $X,Y,Z$ for the successive bijections of the pairs on the shortest three-event route. There are $8\cdot1\cdot8=64$ ordered support triples. For each, exactly one of the two middle assignments obeys

$$
Y(X(u))=Z^{-1}(v).
$$

This is a test of the answer, not authority to choose it. Extend R07 as the comparing reflection $F$ from A to B and back. Reversing and reflecting the middle action requires $(FY)^2=I$, true for both permutations of two elements. Setting $Y=F$ alone sends $u$ to $v$ in 32 of the 64 triples. Requiring additionally that the last support be the reversed reflection of the first leaves eight support triples with $Z=FX^{-1}F$. Then $ZYX=F$ on both origins. This proves sufficiency. Other couplings are possible. The eight triples still need not describe one History. A fixed primitive address remains fixed throughout this comparison.

## 6. Criterion for an individually forced parent link

In a proposed origin accounting with two equal sources and equal demands $d>0$, order the rows and columns so the desired matching is diagonal. Every nonnegative matrix with the required totals has the form

$$
T(z)=\begin{pmatrix}z&d-z\\ d-z&z\end{pmatrix},
\qquad 0\le z\le d.
$$

Changing $z$ produces a multiple of the QMO E090 contrast matrix, invisible in both sets of totals. The endpoints are the unsplit pairings. If admissibility is exactly a list of allowed turns, both diagonal cells must be allowed for direct passage. Excluding either crossed cell then forces it. The reverse statement forces crossing. If neither complete matching remains, no allocation exists. A support test cannot express arbitrary coupled constraints.

**General test.** Fix a feasible nonnegative assignment with prescribed margins and a fixed list of allowed cells, with no extra capacities. Build a directed bipartite graph. Give every allowed cell an arrow from row to column, and every positive cell an arrow from column back to row. An entry varies over feasible assignments exactly when its cell occurs on a directed simple cycle of length at least four.

**Proof.** Along such a cycle increase row-to-column entries and decrease column-to-row entries by the same positive amount no larger than the smallest decreased entry. Each margin stays fixed, every decreased entry was positive, and the cell values on the cycle change. Conversely, subtract the given assignment from any other feasible one. Orient positive differences forward and negative differences backward with weights equal to their magnitudes. Every vertex balances by the margin constraints. The finite balanced flow decomposes into directed simple cycles by repeatedly subtracting a smallest cycle weight. Each subtraction exhausts an edge and leaves balance intact. A changed cell must therefore occur on a cycle. The difference uses at most one direction per cell, so two-edge reversals cannot occur. This proves the criterion.

The whole assignment is unique if no such cycle exists. A particular entry may be fixed even while a disjoint cycle survives. To prove the desired parent contribution is complete, check its value in a feasible assignment **and** its invariance. Forbidding every cycle is unnecessarily strong. The script checks all 20,493 allowed and positive patterns on $2\times2$, $2\times3$ and $3\times3$ arrays against independent enumeration of balanced signed changes. The proof covers arbitrary finite dimensions. For arbitrary unsplit or coupled rules, test their actual feasible witnesses directly.

## 7. Return to the native gate

The operative test is on one common pre-event state. For a given pair of outer paths, form the two candidate middle matchings only where corresponding lifts exist. Require that the lifts jointly compose, preserve chirality, identity witness and residue, fix the protected address under its own contract, and carry the parent link through the actual re-resolution, closure and ordered append. If a law acts on whole matchings, edge-by-edge eligibility is only a necessary test. Distinguish the following outcomes.

| Verified surviving matchings | Consequence for the specified outer paths |
|---|---|
| Direct alone | The requested origin reaches the target conditionally on these outer paths. Other complete histories may still differ. |
| Crossed alone | The marked target condition fails in this branch. |
| Both | No unique assignment follows from this filter. A native selection rule would have to decide it. |
| Neither | This specified construction fails. |
| Eligibility unknown | No count of physical alternatives is justified. This is where the inherited P1 test stops. |

For a serial candidate the second source is the first attained decorated output, or its witnessed connector. For a joint candidate the actual joint lift must supply the order and parents it claims. Under (32.380a–b) the primitive mark is a site at which the frame changes. If every White value is solely site-local to that frame and the closed sum is conserved, only one scalar could change, and conservation fixes it. This conditional obstruction allows relation-dependent readouts.

**ER149.** Determine whether the pre-event R34 shared Resolution record and the R47 portal lift restrict the turn relation at $q$, or supply a coupled matching rule, before the relevant History append. Track the same parent, mark and residue through the realized output. Use the conditional two-by-two test only when its domain is established. No metric perturbation, physical clock, propagation cone or quantum completion follows from the comparisons here.

