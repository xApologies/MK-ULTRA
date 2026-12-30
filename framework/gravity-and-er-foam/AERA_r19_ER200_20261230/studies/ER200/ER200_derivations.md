# aera · ER200 · Proofs, assumptions and replay guide

30 December 2026 · Frozen r19 · Roadmap task 1 · Following ER199

The attached ER199 report and the saved ER199 edition agree in extracted text and rendered appearance on all twelve pages. The page index for ER200 links to the frozen chapter sources and supporting QMO records at the pinned project revision. All new notation denotes comparisons, sets of proposals or deductions inside the specified comparison models.

## 1. What the two cited rules give

Fix the occurrence marked u at P1. Keep the source state z, retained ordered prefix h, active address, domain, environment, Resolution, Bandwidth, operator versions, chirality, invariant residue and the parent and stage records required at this decision. Write A(z) for the ordered pair of roles (s,t). The letter A_D in (16.117) denotes the domain predicate. The B seed and Bandwidth are separate objects.

### The environmental rule

Equations (16.117–120) give the family of available generators passing the supplied domain test. Equation (16.76) includes that test in the domain data when primitive. Sections 16.619–620 also permit an intrinsically derived rule. Fixing only the profile and Bandwidth can leave the test unspecified. Equality of two filtered generator families at fixed input is equivalent to predicate agreement on the available generators by (16.122). The no-go in §16.621 requires two actual permitted predicates that disagree. It cannot by itself show that the P1 instance has two rules.

The environmental predicate, the source check of (28.5), the History test of (8.3) and the realization in (17.22a) must refer to the same candidate type and decision. The derivation uses their common domain when that correspondence exists. No identity between unrelated filter implementations is asserted.

### A two-event relation at the parent

By (16.165), a surviving lift proposal still faces connection selection and a witness gate. For an admitted event a, (17.9a) defines its update. For the hypothetical evaluation of a proposal, keep each justified receiving realization c separate. Write y for its receiving state and hₐ for the ordered extension of h by a. The prospective row includes the proposal, its occurrence, this receiving realization, the first ordered value and its next-value set.

    Row(a,c) = (a,c,A(y),P(a,c))
    P(a,c) = { A(w) | (w,hₐ·d) belongs to NextPairs at (y,hₐ)
                         and d is a permitted nonidentity primitive }.

Use a set only on a declared set-sized domain, or read the definition as a membership predicate. This is (17.22a) applied at the event-indexed successor. Equation (17.9b) supplies the ordered word, including both events. Equation (17.5) requires compatible stage witnesses. Exclude any extra steps when the query calls for primitives. Whether an identity event is separately recorded remains a History question. A nonidentity B move can still have the same A value.

No append is committed during this comparison. For an unselected proposal there may be no defined receiving realization yet. Report an open input, a proved inadmissible branch, an admitted terminal row and a defined row with permitted moves separately. In particular an empty answer set for nonidentity follow-ups is meaningful by (17.42). Omitting the row would lose its association.

Use each branch's actual controls at the required stage. Equations (17.23), (17.33) and (34.2051–58) prevent restarting every continuation at the old state or the bare image of the base arrow. In R61, the first actual post-update family may be available only after re-resolution, closure and update of History. The input to (34.2075) then includes the new environment, Bandwidth and History. A preselection implementation would have to evaluate or constrain those possible inputs lawfully at the incoming prefix. The equation supplies no such backward access by itself.

### The answer at the marked occurrence

Let O be all data available to u before selection, including any available candidate reference. On a nonempty fiber C of O first check the status and definedness of the question. If all relevant rows are defined, compare

    L = intersection over c in C of P(a,c)
    U = union over c in C of P(a,c).

The exact set descends to O if and only if L=U on every such fiber. Each row is between L and U. Conversely, if any value lies in U outside L, two equal observations require different answers. This is deterministic factorization on attained observations, following (17.6a–b). If a candidate reference is coarsened, compare all candidate occurrences it conflates. If it is absent, a separate identification or proof of interchangeability is required.

For each ordered value v the test is constancy of the statement that some admitted d produces v. The generator family can vary while that answer is fixed. Conversely two histories with a common carrier can differ on the only d producing v, as in the history-sensitive example of (17.5). Even full agreement about every v need not identify one common producing d. Existence in each description permits different witnesses in different descriptions.

This gives a direct independence argument. Keep the same admitted parent graph with two different next-value sets. A reader retaining the keyed rows determines the answers. A reader retaining only the common carrier loses the distinguishing information. Equations (16.117–120) and (17.22a) still hold upstairs in both cases. The latter reader is compatible with the separation in §16.331 and the forgetting allowed in (34.1835–36). Neither comparison asserts which reader P1 realizes. Equations (30.43–44) use assigned persistent History classes and form an image set. They do not give each potential future a persistent representative. Section 34.1738 explicitly distinguishes access to the History record from its existence.

## 2. The four-slot numerical test

The R16 White comparison is a working realization under R34. R01's filled and null tags are never converted to numbers by the test. The larger square and the availability of the mixed edges are conditional. The sign convention follows ER198 and ER199. A is s to t, B is b₁ to b₀, X is s to b₁ and Y is t to b₀. No transport direction is chosen by this convention.

For signed amounts p,r,x,y the four-slot incidence gives

    (Δs,Δt,Δb₀,Δb₁) = (−p−x,p−y,r+y,x−r)
    W = p+r+x+y = Δ(b₀−s)
    k = Δ(s+b₁) = −W−Δs−Δt.

The ordered A response to a single nonzero primitive identifies the directed amount whenever A changes. Only B leaves both A values unchanged in this simple graph. Parallel occurrences, jointly acting edges, boundary flux and unrelated actions with identical projections require separate treatment.

For a visible value i and mixed partner j, complete positive and reverse capacities are min(i,1−j) and min(j,1−i). Both subtract the same positive excess max(0,i+j−1) from their donor. Reverse minus forward therefore gives j−i. Classifying single-coordinate changes in the projected outcomes recovers d_X=b₁−s and d_Y=b₀−t. Taking differences from source to raw target yields

    W = Δ(t−s) + Δd_Y
    k = 2Δs + Δd_X.

The last relation in the incidence formula uses the closed four-slot sum. Source and target observations must be made at the correct stages. If e is the correction from raw to closed target, the closed observation shifts (Δs,Δt,W) by (e_s,e_t,e₀−e_s). Without compensation a closed row can measure a different transfer. A retained raw record, a justified correction map or equality of the required effect would resolve that stage problem.

## 3. Exactly how pooling can manufacture a transfer

Use grid numerators with upper bound M=7, fixed A=(s,t) and B total H. The symbol H in the grid calculations is the sum b₀+b₁, distinct from the ordered History h. A hidden value j means b₁=j and b₀=H−j. Let a group of B alternatives have smallest and largest j equal to l and r. Write clip(v) for v limited to [l,r].

Every direction has a contiguous range of nonzero amplitudes up to its maximum, possibly empty. Pooling the ordered A outcomes over the group takes the maximum of each range independently. The apparent X partner is

    j_X = s + min(r,M−s) − min(s,M−l)
        = clip(M−s).

To prove the last equality, if M−s lies below l the two minima return M−s and M−l. If above r they return r and s. Inside the interval they return M−s and s. Applying the same calculation to the Y partner and subtracting it from H gives

    j_Y = clip(H−M+t).

The proposed source and the candidate have the same A. The estimate of W in grid units is source j minus the inferred j. If j_X=j_Y, the pooled projected set equals the full set of the inferred state. The A-only moves are common. The two mixed directions at each partner reproduce exactly the pooled maxima and all smaller moves. A group with at least two different feasible j values has an available B move at every member, so the unchanged A outcome is present as well.

A common inferred j outside the group must lie strictly between its extrema. Both unclipped arguments must then be identical. Consequently s+t+H=2M is necessary for this particular false agreement. It does not by itself imply it. At (5,5,2,2) the two targets with b₁ equal to 1 and 3 yield the absent j=2, hence false zero. From (5,5,0,4) the same pooled rows suggest +2/7 from a pair of moves +1/7 and +3/7.

The exhaustive check groups subsets of two or more nonzero first B moves separately for each fixed source. It compares the exact union of ordered A outcomes to the formula. The 4,088 absent inferences among 141,952 groups include 1,128 false zeros. These are combinatorial counts. A proof that a real reader actually pools alternatives would be an additional premise.

## 4. Reading W by order in a complete B family

Assume a square with exactly the R17 nonzero first B transfers, once each. Restrict attention to the unchanged-A proposals and include the marked source as a comparison, without creating a new identity event. Then their b₁ numerators run exactly once through

    J(H) = {max(0,H−M), ..., min(M,H)}.

An increase or decrease within this interval is achieved by the unique corresponding B transfer. Assume next mixed moves in all rows, including the source, are obtained by intersecting feasible directed amounts with one common allowed set. This is a hypothesis about the same directed amount on different occurrences. Sharing an incoming prefix alone does not imply it.

As j increases, reverse X and forward Y possibilities grow by inclusion. Forward X and reverse Y possibilities shrink. The only labels that change on crossing from j=k−1 to k are listed below. A plus sign means the forward direction.

| Edge | Condition | Label changing |
|---|---|---|
| X | k ≤ M−s | Gain reverse k |
| X | k > M−s | Lose forward M+1−k |
| Y | M−H+k ≤ t | Gain forward M−H+k |
| Y | M−H+k > t | Lose reverse H−k+1 |

These follow by subtracting the neighboring feasible maxima. All indicated amounts are positive for internal gaps in J. A label changes at most once, so no later change cancels an earlier distinction. Exactly one X and one Y label change before filtering. Retaining either distinguishes the neighbors. More generally two rows coincide on the mixed response exactly when all intervening gaps lose both labels.

Count s-only rises and t-only drops, then subtract the counts of s-only drops and t-only rises. Count distinct ordered values, without path multiplicity. This integer increases by the number of retained separating labels per gap. It supplies an order. Its differences need not measure transfer. If every gap is distinguished, sorted rank increases by one per grid position, giving

    7W(a) = rank(source) − rank(a).

The 7 is the denominator of R17's existing grid. For tied rows keep the entire block of possible ranks. A common filter, complete first coverage and the designated source are material hypotheses. In the ER199 example with (s,t,H)=(6,2,4), the gap between j=1 and 2 loses exactly a forward X move of six and a reverse Y move of three.

The check compares all 3,136 gaps in 960 charts directly to the move generator. It also checks 24,448 patterns recording which gaps keep any separating label. Those are equivalence patterns for visibility. They do not enumerate every operational mask or weight a mask by probability.

## 5. Exact assignment test when filters may differ

Keep the assumption of distinct nonzero B amounts, and allow mixed feasibility to be restricted independently in each row. We use just the ordered A value, the row association and the observed mixed movements. Write f_X,r_X,f_Y,r_Y for the largest observed forward and reverse magnitudes, in grid numerators. For necessity an empty direction contributes lower bound zero. If the list is missing it does not certify inactivity. Check f_X≤s, r_X≤M−s and the analogous bounds at t.

Fix H. Feasibility of every observed mixed amount is equivalent to j in J(H) and

    max(r_X, H−M+f_Y) ≤ j ≤ min(M−f_X, H−r_Y).

For example, giving f_X to b₁ requires available space M−j≥f_X. Giving r_Y from b₀ requires H−j≥r_Y. The two other bounds follow by reversing those directions. Every value satisfying these inequalities can realize the observed mixed amounts by retaining those moves and deleting other feasible mixed moves. This converse concerns arbitrary row-specific deletion. Shared constraints or another observable must be added if supplied.

With complete coverage, assign each row one distinct j using every member of J(H). Include the source as a marked row. If H is unknown, try exactly the totals in the carrier satisfying the row count. Keep all perfect assignments, including the source assignment. If the source values are known, constrain them directly. For incomplete coverage use injections into J(H) instead. If several decorated operations can realize the same amount, the one-row-per-amount premise fails and a different multiplicity model is needed.

For each retained assignment take the vector of source j minus each proposed j, divided by M. A specified W is determined exactly when this component is constant across the nonempty set of assignments. One empty assignment family for a proposed H eliminates that H. An empty family for every H means incompatibility with the hypotheses. Additional restrictions could collapse an ambiguity in this relaxed problem.

### A short uniqueness proof

For fixed H and complete coverage suppose one perfect assignment is known. Number target positions in increasing order and index rows by the positions they receive in this assignment. Each row allows an interval containing its own position.

If two rows can exchange positions, uniqueness fails. Conversely take another assignment, represented by a nonidentity permutation π. Let j be the smallest index with π(j)<j. For every index i with π(j)≤i<j, one has π(i)≥i. The distinct images of these indices cannot all remain in that interval because its first position is already used by row j. Therefore some i in it has π(i)≥j. Row i then allows j by interval convexity, and row j allows i for the same reason. They can exchange. This proves the test for uniqueness of the whole assignment. To decide just one row, use all compatible assignments or test each of its proposed positions. A single initial swap check restricted to that one row need not resolve its status.

For a fixed finite J, equal signed differences for every candidate in two full assignments would translate all assigned values by one common shift. Only zero preserves the entire finite interval. Thus uniqueness of the full W vector is equivalent to assignment uniqueness at fixed H. When H varies compare the vectors themselves.

The replay compares the swap criterion to the presence of an alternating cycle in all 533,417 systems of one through six contiguous row intervals containing a specified perfect assignment. In each directed graph, a nontrivial edge i to j means row i also admits position j. A directed cycle rotates its positions into a second assignment. Conversely the cycles of any alternative permutation give such a cycle.

### Five-row example

Page 8 uses A=(6,2) and exactly the stated signed changes. They were chosen as a logical feasibility check inside the R17 graph. The complete family of first B moves implies five positions including the marked source. Since the number of positions is 1+min(H,14−H), H can be 4 or 10. The observed drop of five in s rules out H=10. At H=4 the only assignment in the stated row order is (3,0,1,2,4). This gives W=(3,2,1,−1)/7. Four rows alone permit several values.

Deleting just the s drop of five in γ leaves four assignments. Two remain even if the source j=3 is given. With all observations restored but only an injection required, the counts from H=4 through 10 are 1, 8, 44, 132, 72, 0, 0. These sum to 257. This example isolates the contribution of coverage, separated occurrences and ordered observations. No observed subset is prescribed as a physical filter.

## 6. Why a symmetric read can fail indefinitely

Let τ(s,t,b₀,b₁)=(t,s,b₁,b₀). The graph with full reversible R17 steps is invariant under this permutation. The A sum is unchanged. An induction on depth pairs every rooted unlabelled tree of midpoint observations with that of its reflected state. This is a property of the comparison graph. The transformation is not a physical permission to exchange marked residents.

The numerical replay starts with the A sum, equivalent to the midpoint. Refine by the current class and the set of classes of all successors. This is a deliberately unlabelled set observation, distinct from the deterministic letter test in §§33.168–172. At each depth, the candidate groups keep the full source and ordered first A target, plus the target's current class. Stabilization follows from equality of two successive finite partitions. The counts are 15, 446 and 2,024 state classes, then unchanged. At stability 800 groups each contain two different W values. With the initial edge and sign supplied, 352 such groups remain.

Every ambiguous pair has s=t and reflected B targets with unequal hidden partners. The reverse-minus-forward X capacity equals j−s, so at least one X maximum differs. Ask if the larger magnitude in that direction is available at this particular proposed target. One binary answer separates the pair under full feasibility. The question depends on the alternatives and needs an authorized ordered read. A single universal permission is not assumed.

## 7. A route from the parent and a test for both original witnesses

For a declared map f from the marked context U to the parent context V suppose the adjunction in (34.1930) exists, the source is f!x and the arrows in question have the required fiber types. The unit formula in §34.1294 gives

    Φ_y(a) = f* a composed after η_x
    Φ_v(d composed after a) = f* d composed after Φ_y(a).

Thus a family with known targets and identified successor actions can be compared with its local restrictions. Recovering exactly the local continuation answers also needs the designated alphabet, a correspondence of admitted domains and an authorized reading at the required stage. A bijection for each y does not imply separation across y. For example take V with initial object z and two distinct outgoing targets, U the category with one object and only its identity, f! selecting z and f* the unique functor. The adjunction holds since every Hom from z is a singleton. Without target tags both proposed local arrows are the same. Equations (34.1944–48) explicitly leave operational availability and chirality obligations to the concrete instance.

The original reference and its transport have distinct roles. The registered R01 record retains the B matrix, two filled loci and one tagged shared null. Under the static port-injective weak-network hypotheses of (34.77), the complete witness and provenance record recovers the original source records on its valid image. That supplies reference data. It does not turn those data into active dynamic witness maps. Section 34.92 limits fixed-diagram reasoning when an interface changes.

For each candidate use a common space of realizations meeting the other typing and preservation tests. Within it let C₀,C₁ retain the realizations satisfying the two original identity contracts. Let C_v retain those allowing outcome v. A joint witness for v exists precisely in C₀ intersect C₁ intersect C_v. If the specified v itself must preserve the residents through a second event, include its instance and all its stage witnesses in that common space. Projecting first can give a false positive. Among the 64 triples of subsets of a two-element realization space, 27 have all three sets nonempty and 15 have a nonempty common intersection. The difference is 12. These are logical controls.

For an exact whole row require the same receiving realization, its complete admissible follow-ups and the proper comparison of both original certificates. Carry the original classes through every step using (34.2403) and the joint witness requirement of (34.1798). Check extraction after transport, the independent receiver and the original class as in (32.93–94). Use one ordered History, compatible projections, the marked primitive address, preserved null label, ancestry, chirality and invariant residue. A common realization for one outcome need not work for another. A certificate of actual preservation must cover the selected realization or all compatible realizations. If an essential map is missing, the verdict stays unresolved.

The preselection reader, the actual P1 generator assignment and the two dynamic witness chains remain open. Neither maximal coverage nor any of the illustrative masks was assumed of native Genesis.
