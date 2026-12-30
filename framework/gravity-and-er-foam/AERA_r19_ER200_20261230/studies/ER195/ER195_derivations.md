# aera · ER195 · Conservation and joint response

30 December 2026 · Following ER194 · Frozen r19 · Roadmap task 1

## 1. The comparison that must commute

Write $S=(s,t,b_0,b_1)$, with $u$ the marked primitive address and $q$ the shared null of the Fusion contact. The four ordered pairs are $A=(s,t)$, $B=(b_0,b_1)$, $X=(b_1,s)$ and $Y=(b_0,t)$. The last two are conditional incidences. Distinguish the support of an operation from the slots whose visible labels change.

In the two complementary product bytes joined only at $q$, all four slots are neighbors of $q$. They belong to the same occupied parity class on their respective hosts. None of the four pairs is a product side. The two seeds have their original internal pair structure. The bare side graph has $15$ vertices and $24$ undirected edges. Deleting $q$ leaves two seven-vertex components. Thus a connected support for either mixed pair in that graph must include $q$. The topological statement supplies neither an occupied scalar at $q$ nor a rule of transport through it. If the selected domain uses other incidences or supports, the calculation must use that graph. The tagged label N, Void and an assigned numerical zero cannot be interchanged without a map.

Let $z_j$ be the actual decorated parent at a declared stage and $p_j$ its authorized restriction to the four roles on a specified carrier. Use $I_j=Q_j\circ p_j$. Frozen (12.147) asks for

$$I_{j+1}\circ T_{j+1}=c_j\circ I_j.$$

Here $c_j$ is the specified comparison of diagnostics. Ordinary numerical conservation requires the same scale and the identity comparison, or a conversion justified separately. Equation (12.148) applies step by step only to the maps actually composed. One cannot infer from this criterion that every change of a displayed label is a separate completed generator. If $p_j$ ceases to exist after a quotient, its missing value is not zero.

## 2. Balance law on a subsystem

Within the R16 White-coordinate realization suppose the full parent has an update $x'=x+Df$. A directed edge column of $D$ is receiver minus donor, $e_v-e_w$ for $w\to v$. The entries of $f$ are actual transferred amounts. For a fixed subset $S$ with indicator $\mathbf 1_S$, define $Q_S=\mathbf 1_S^{T}x$. Then

$$Q_S(x')-Q_S(x)=\mathbf 1_S^{T}Df
=\sum_{w\notin S,v\in S} f_{wv}-\sum_{w\in S,v\notin S} f_{wv}.$$

The equality follows column by column. The $+1$ and $-1$ entries encode incidence. A complete internal transfer conserves at every step. A coupled vector can also conserve when some individual columns cross the boundary. If the family of allowed vectors at $z$ is $\mathcal F_z$, conservation for every one is equivalent to $\mathbf 1_S^{T}D$ vanishing on $\operatorname{span}(\mathcal F_z)$. This equivalence does not authorize a linear combination of actions. It uses linearity of the diagnostic. If every enabled edge can act by itself by a nonzero amount, all enabled edges must lie wholly inside or wholly outside $S$ for universal conservation. Coupled permissions can evade this last implication.

For a sequence of incidence steps on the same carrier let $\phi_j$ denote net inflow across the cut at step $j$. The change through prefix $m$ is $\sum_{j\le m}\phi_j$. All prefixes preserve exactly when every $\phi_j=0$. The terminal value alone is preserved exactly when the full sum vanishes. One admissible outgoing transfer $\delta$ and its later return demonstrate the difference. The return is conditional on its own permission. The four-slot presentation is not an isolated subsystem merely because the larger parent is closed.

If re-resolution or recursive closure is a further comparable map, its contribution is the measured difference of $Q_S$ across that map. Add such differences to the incidence balance by telescoping. No correction term is chosen. Where the same diagnostic cannot be read on both sides, this comparison is undefined. The witnessed recovery contract in (16.49a–50) alone supplies no equality of White-coordinate sums.

## 3. The simultaneous two-slot construction

Restrict to an admitted mixed pair with donor $a$ and receiver $b$ in $[0,1]$. The acted-pair midpoint hypothesis of R16.A1 yields $a'+b'=a+b$. Therefore

$$a'=a-\delta,\quad b'=b+\delta,\qquad 0\le\delta\le\min(a,1-b).$$

The transfer variable $\delta$ is determined by the endpoints, not inferred from an interpolation rate. The line of feasible coordinate states $(a-r,b+r)$ for $0\le r\le\delta$ is connected and remains inside the admissible coordinate box. Under a constant pair sum, changing one coordinate while fixing the other is impossible. Every point along that line has a compensating change at the other coordinate. This proves a possible coordinated mathematical response under the model hypothesis. It does not prove that the decorated carrier contains this line, that the mixed edge is authorized or that the path is inseparable in the native History language.

Keep the spectators fixed. In slot order, the forward changes on X and Y are

$$v_X=(-\delta,0,0,\delta),\qquad v_Y=(0,-\delta,\delta,0).$$

Both preserve total and acted midpoint. Each changes two coordinates on its own row, so ER194's premise of at most one changed coordinate per row at the same conserved step fails. Each also changes the seed sums by $(-\delta,+\delta)$. Demanding both seed sums stay individually fixed would eliminate these two proposals. R16.10 expressly allows changes at incident rows.

## 4. Sector crossings versus complete updates

R34 distinguishes the White model from the six formal basin states. Consider a separate test using R36's cyclic half-open sectors and the R61 integer weights $1,\ldots,6$. No phase angle is identified with a White amount. At a nonwrapping tie between a descending donor and an ascending receiver the donor has its old label and the receiver its new one at the exact common boundary. Their one-sided net changes cancel, but the exact label sum exceeds both one-sided sums by one. At distinct crossing parameters there is a one-unit excursion between them. No physical timing is assigned.

**Pointwise obstruction.** On a connected parameter interval let $m<6$ continuous phase coordinates take labels from the fixed half-open cyclic partition. If the label sum is constant even modulo six at every parameter, all labels are constant.

Fix any parameter $t$. Continuity gives a common neighborhood in which each phase lies in its current sector or, for a phase at a boundary, in its cyclic predecessor. The possible nearby differences relative to $t$ are $0,-1,+5$. Every changed coordinate contributes $-1$ modulo six. If $k$ coordinates change, conservation implies $k=0\bmod 6$. As $0\le k\le m<6$, all labels are locally constant. Connectedness makes them globally constant. This proof includes wraps, repeated visits and arbitrarily complicated continuous paths. Discontinuous updates, a distinct boundary state, changes in occupancy or conservation only at specified cuts are outside its hypotheses.

For $m=4$, there are $6^4(2^4-1)=19{,}440$ nonempty formal local predecessor comparisons. None preserves even the residue modulo six. At six slots all six may cross together, and exact conservation is possible with one wrap and five ordinary predecessors. There are $6\cdot5^5=18{,}750$ such comparisons. A path moving from exact boundaries $(1,2,2,2,2,2)$ slightly backward reaches $(6,1,1,1,1,1)$ with constant sum eleven. The sharpness example is in the unconstrained phase product only.

## 5. Can changing the weights restore an endpoint law?

This is an algebraic test of a proposed common real label function $w$. It is independent of the pointwise obstruction. The 30 inherited starts in same_input.tsv produce 50 nonwrapping X or Y comparisons. For donor $i+1$ and receiver $j$ with $1\le i,j\le5$, conservation of a common additive label function imposes

$$w(i+1)-w(i)=w(j+1)-w(j).$$

The gap table verifies that each of the 25 ordered index pairs occurs twice. Hence $w(k)=w(1)+(k-1)d$ for a common gap $d$ if all 50 comparisons must conserve. No value is chosen for $d$ or for the origin. One extra single-seam comparison would equate the gap $w(1)-w(6)$ to $d$. Their cyclic sum gives $6d=0$, so only a constant real function remains. For the actual integer labels the ten extrapolated cyclic endpoint changes are six increases by six and four decreases by six. All are outside the nonwrapping trial. There is no requirement that all 60 candidates be available.

## 6. Why even the exact sums can misidentify a leg

With $x=(a,b,c,d)$ in slot order define the observation

$$P x=(a+b,c+d,d+a,c+b).$$

These are row sums in order A, B, X, Y. Solving $P v=0$ gives $v=(r,-r,r,-r)$. The first, third and second equations successively fix the other entries from the first. The fourth then follows. In particular $P v_X=P v_Y=(-\delta,\delta,0,0)$ and the fourth equation cannot identify the acting pair. Any one addressed slot value together with all exact sums fixes the numerical ambiguity. This reconstruction fails in general if the sums are first truncated.

For the two specific actions at a common prefix let $D_B=x_{b_0}-x_{b_1}$. Then

$$\Delta_X D_B=-\delta,\qquad \Delta_Y D_B=+\delta$$

in the forward direction. Reversing the direction reverses both signs. Sign suffices for these two alternatives with known direction and positive amount. It is neither a general classifier of arbitrary additional changes nor a resident identity. On the 20 starts allowing both named legs, the unordered final B pairs coincide in four cases. For instance $(3,2,2,2)$ gives X target $(2,2,2,3)$ and Y target $(3,1,3,2)$. Both have unordered B content $\{2,3\}$, with different addressed occupants affected. A proposed signed change must be readable **before** selection to select anything. A post-event record alone only distinguishes outcomes.

## 7. Truncation and visibility

The inherited starts have connector level $d$ at both $t,b_1$ and endpoint levels $L,L+1$ with $L+d=2k$. Each initial row sum is $2k$ or $2k+1$. Each mixed proposal changes the high seed sum from odd to even, and the low seed sum from even to odd. The acting mixed sum stays fixed and so does the opposite mixed row. Hence all four truncated pair means stay $k$. Each seed also reads $k$ after either individual component crossing, because a seed has then either completed its only change or remained untouched. The direct truncated total is $k$ at both $4k$ and $4k+2$, the two possible intermediate totals. Exactly 50 of the 100 intermediates hide the excursion on all four rows. Of the others, 26 raise the acted readout and 24 lower it.

On the full grid of $6^4$ labeled inputs there are $4\cdot5^2\cdot6^2=3{,}600$ nonwrapping directed mixed unit comparisons. The direct four-slot floor is preserved. The recursively truncated A and B grouping changes on 896 cases, equally divided between increases and decreases. Recursing by the X and Y pairs preserves the result because each of those sums stays fixed. Neither grouping is assigned as a native parent algorithm. Under R63, equality at a quotient is compatible with distinguished internal records.

## 8. What would establish the protected event

The later QMO closure record 9 settles how to represent a joint event on a connected constrained support. Earlier R61 and R62 entries supply candidate phase and coupling structures. The ledger and the report concern different levels of the argument. A valid P1 realization needs all of the following for one and the same parent occurrence.

1. Identify the legal operand domains, mixed dependency support and constrained path with its shared positions. Two local projections alone need not glue to a single admissible state. An invented serial intermediate must not be used to reject a genuinely joint event.
2. At the incoming decorated state $z$, show $g\in\mathrm{NextOptions}(z)$ and $h\star g\in\mathrm{WordFamily}_{W}$ under (8.3). Supply the selected lift or the permitted class-independent completion. Check R47's required distinctions at the active Resolution. A coarse reader seeing only four unchanged truncated means cannot establish a required difference between those outputs.
3. Transport separate identity witnesses for the original $b_0$ and $b_1$ roles. Each witness must compose through all required actual stages with the correct intermediate fibers. By (10.22) and (30.10), induction preserves each identity if the class of its transports is closed under composition. A joint event has a single transaction identity and still requires both resident witnesses. Fixed occupancy alone checks neither.
4. Under (31.48) compare the inherited chirality class with the selected target and preserve invariant residue. Where a change of basin is also a change of portal color, (34.2440) requires an explicit admitted transformation. A change of presentation alone need not destroy chirality. Preserve the mark $u$ under the actual restrictions, $q=N$ with both origins, and any claimed receiving attachment at $s$.
5. Re-resolve and close as in (8.5). Verify both witnesses and the address on the closed restrictions. Keep the actual transaction and internal path at their original position in the History ledger. Update the future connection against the new environment, History and Bandwidth under the candidate (34.2075).

None of the finite tests constructs this missing joint occurrence or its permissions. The obstruction for pointwise sector weights applies only to the declared comparator. There is no unconditional positive or negative verdict for a native P1 joint lift.
