# aera · ER166 · Fabric incidence and arrival History

29 December 2026 · Frozen r19 · Roadmap task 1 · Following ER165

**Question.** Can the Fabric admit $b_0u$ from the inherited data without introducing a chart by hand? If the arrival occurs, is its occurrence identifiable to the outgoing rule at u before departure?

**Decision.** At P1 the supplied geometry determines a common-null comparison. The original pair image and the cubical face relation contain no such mixed edge. The site-level compatibility law has a way to admit a new pair independently of those faces. The inputs that would evaluate it for this ordered pair have not been established. The full ordered History realization has a positive conditional answer for event identification. A completed arrival with an occurrence binding can be evaluated before O, without reading three A profiles. Establishing its current witness, accessibility under a restricted local view and effect on permission are further tests. The native P1 instance remains UNRESOLVED in (31.32).

ER166_sources.tsv links report pages to the repository at commit 075e32a6f5307dc493aa98c09cd217384c6545f4. Numbers below count finite representations or follow from exact incidence. No weight, rate, physical dimension, angular threshold, event preference or new connection is assigned.

## 1. The address-level construction

Keep the registered R01 contact with $q=[A[01,0]]=[B[00,0]]$, the external Fusion record, N and both tags. Use the complementary product byte from T458. The filled neighbors of q are

$$
A_q=(s,t,u)=(A[00,0],A[11,0],A[01,1]),
\qquad B_q=(b_0,b_1,v)=(B[01,0],B[10,0],B[00,1]).
$$

Let $D_H$ be the binary side incidence matrix from the four occupied to the four null addresses of host H. Label its column at the registered port $\alpha$ on A and $\beta$ on B. Let D be the corresponding matrix after identifying the two null columns. Because the other columns are disjoint,

$$
DD^\mathsf{T}=\begin{pmatrix}
D_A D_A^\mathsf{T}&\alpha\beta^\mathsf{T}\\
\beta\alpha^\mathsf{T}&D_B D_B^\mathsf{T}
\end{pmatrix}.
$$

For distinct rows, entries count shared nulls. Each pair of fills in one cube differs in two bits and has two distinct common nulls. Each contact column has three ones. Therefore 12 unordered pairs have count two, the nine mixed pairs in $A_q\times B_q$ have count one and the remaining seven have count zero. The b₀u entry is one. It arises with neither an extra chart nor an implicit state at the Void.

Taking pairs sharing a null inside each host before gluing and then projecting their union omits the entire cross block. R01 carries forward the image of its internal relations. No distinct filled sites are identified. Thus its relation image has no b₀u even if every within-host pair were initially present. Forming common-neighbor pairs after gluing is a different operation. The nine entries are evidence of common incidence only. Calling any such entry an available R34 boundary, an ER edge or a directed generator requires its own rule. A formal side path through q does not give q a payload or an executable intermediate state.

## 2. What is forced without a choice of frame?

In the cubical comparison the link of q has one vertex per incident side and an edge for each pair belonging to a square through q. The two cubes produce disjoint triangles on $A_q$ and $B_q$. The link has no mixed edge. A sufficiently small punctured neighborhood has two components. A mixed square joining the components would change this local topology. A relabeling or subdivision leaves the separation intact. Other point contacts at different nulls can supply remote paths without changing the local separation.

In the R07 lower mirror, row r is kept and column c is sent to $1-c$. Its product extension interchanges hosts and keeps layer. Thus $s\leftrightarrow b_0$, $t\leftrightarrow b_1$, $u\leftrightarrow v$. The two filled partners over the null are u and v. Mapping only s to $b_0$ in a comparison with u would require a further operation. The simultaneous mirror changes the mark if interpreted actively.

**Conditional completion theorem.** As a test of a stronger premise, take the link to be a simple triangulated two-sphere on just the six indicated vertices, containing both original triangles, with every degree at least four. Euler and double counting of triangle-edge incidences give $6-E+F=2$ and $3F=2E$. Hence $E=12$, $F=8$. Since the degree sum is 24, every degree must be four. Every vertex misses exactly one of the other five. The missing pairs must cross between the triangles, so they form a perfect matching. Each matching realizes the octahedral link, with a triangle for each choice of one vertex from each unmatched-in-the-graph pair.

There are six matchings. Two omit $ub_0$ from the link and four retain it. Certifying $uv$ as an opposite pair reduces the six to two, both of which contain $ub_0$ and $ub_1$. Requiring all three mirror pairs opposite leaves only one. These are logical counts over geometric completions. Neither regularity of the link nor the opposite-pair condition follows from the seed lift or the column identification. The inferred faces would still require operative authorization.

## 3. Obstruction to a common unit grid for the R10 square

The R10 checkerboard uses hosts $A=q_{11},B=q_{12},C=q_{22},D=q_{21}$. Its four seams are AB, DC, AD and BC. Each seed uses its two distinct null ports, keeping four null and eight occupied classes in the lower quotient. The three execution orders in the source give the same structural partition with distinct words.

Assume an injective realization of this quotient with each lower seed a unit square of the ordinary three-dimensional grid. The argument also applies if only injective side preservation into the unit grid is assumed, because a simple four-step unit cycle must use two axes in alternating order. Four steps all on one axis cannot form a simple cycle. For two axes, equal-axis consecutive steps either backtrack or preclude a simple return in the remaining steps.

Traverse the four hosts cyclically. In each host record the displacement $d_i$ from the entry null to the exit null. Opposite corners give a vector with precisely two nonzero entries in $\{-1,+1\}$. At each seam a necessary condition on each coordinate k is

$$
d_i[k]\,d_{i+1}[k]\ge 0 .
$$

Indeed, if both entries are nonzero with opposite signs, the occupied neighbor one step behind the seam along the incoming diagonal coincides with the occupied neighbor one step ahead along the outgoing diagonal. Those are separate filled occurrences under R10.

A closed sequence has sum zero in each coordinate. Thus each coordinate appears an even number of times. Four diagonals give eight nonzero entries distributed among three coordinates. At least one coordinate occurs in all four. Its sign cannot reverse by the seam condition, so its sum is $+4$ or $-4$. This contradicts closure. Equivalently every closed sequence fails at least two sign checks around that cyclic coordinate.

Exhaustive control over $12^4=20,736$ displacement words gives 540 closed sequences and 876 satisfying every local sign check, with empty intersection. Of the closed words, 324 satisfy no local check and 216 satisfy exactly two. The sign test is only necessary, which is sufficient for this exclusion. R10 as an abstract quotient is unaffected. The result excludes using this one grid to complete the four hosts while preserving only their registered seams. It gives no inference of physical curvature. Nontrivial transitions, other incidence carriers and maps identifying extra sites require separate evidence.

## 4. Native incidence from the state before arrival

There are distinct operations in the sources.

- Equations (7.3–4), (31.20–21) require cell states, orientation, local admissibility and gluing. An allowed whole-cell attachment supplies no automatic interior pair. R01 certifies a null contact.
- WL-v263 extracts the adjacency already declared in a layered configuration. Its UCM admission question is separate. AEL in §16.56 can be generated or declared. Equation (12.118) requires an actual topology construction.
- A History mask on a fixed candidate skeleton can enable existing candidates. Under (34.653–56) the used graph lies in the active graph, which lies in the generable graph. The revision (34.1103) includes History in the active graph. A mask on a fixed family cannot add a missing member to that family.
- The site-level GR QMO formula and (N.7a) allow direct evaluation of a potentially new edge. This is the relevant route without a new chart. The formula has a different type from R01 or a column comparison.

For sites i and j in the comparison domain, let $S_i=(\chi_i,\rho_i,\sigma_i,A_i)$ be the supplied state. At pre-arrival stage 0 one must evaluate

$$
(b_0,u)\in E_0 \iff \operatorname{PairGate}(S_{b_0},S_u,\rho_{b_0u})=1.
$$

This notation assumes a valid realization of the occurrences as such sites. The pairwise orientation is a required input. The printed mirror does not itself set it in that carrier. If an earlier update produces stage 0, supply its actual rule $S_i^+=U_i(S_i,N(S_i))$, neighborhoods, relative orientations and schedule. There is no separate old-edge test in the displayed successor formula. It permits change where the predicate can be evaluated on a pair. A locked sector retaining all incidence under (N.2c) is a separate restriction. If two B arms present identical complete arguments to the same deterministic predicate, substituting equal inputs forces equal verdicts. Distinct names used only by the analyst cannot select one arm.

Equations (16.120–22) accept a supplied admissibility structure or a derivation of one from a profile. The geometric alternatives of §§1–2 do not prove two *permitted* predicates disagree on an *available* generator. They do show why the comparison graph is insufficient to infer a positive verdict. A failure to instantiate the test is not its Boolean output zero. No contribution from the effect of I is used to put I into its own input. An independently admissible joint event would have a different internal path and no assumed factorization.

## 5. From a possible edge to an actual event

The ER activity law (32.183–85) is introduced on an already admissible ordered pair. Equation (32.194) forces zero continuity transfer below threshold. It asserts no nonzero transfer above threshold. A completed finite active run needs both boundaries under (32.186–88). At a prefix ending during activity the right boundary can remain unknown even though a particular transfer has already occurred.

The alphabet (32.195) distinguishes N for nucleation, P for persistence, X for transfer, R for reconnection, C for closure. A delivered organization can remain recoverable after the edge closes. The converse inference from an active edge to a particular earlier transfer lacks the occurrence record.

The reconnection $R_{ijk}$ takes $(i,j)$ to $(i,k)$. In transfer order $(b_0,u)$ and $(u,s)$ have distinct first entries, so no substitution gives this ordered handoff as one such reconnect. The u-centered form $R_{u,b_0,s}$ starts from $(u,b_0)$. Using it requires a justified orientation correspondence or separately available reverse relation. This is a typed restriction, not a ban on two admitted transfers.


## 6. Identification before departure

Assume a realized, admitted event I in the ordered-word realization of §17.8. Let $Y$ be the true receiving state after the required re-resolution and recursive closure in (8.5), with controls including updated Bandwidth $B_1$. Align this receiving state with the event-indexed update. Equations (17.9a–b), (17.22a), (17.23) and (17.32–33) then give

$$
\operatorname{EventAppend}_I(X,H_0)=(Y,H_0\star[I]),\qquad
G_1=\operatorname{BandHistGen}_{B_1}(Y,H_0\star[I]).
$$

Apply the last-entry projection to the new word. The result is I for every $H_0$. In particular distinct one-event records cannot give the same appended word at a fixed starting prefix. No inverse transport is used. This proves that the next full input contains an exact arrival query when the entry faithfully identifies the event. It requires no future O, no re-creation of a scalar value and no access to three A relation logs.

**Identity of the entry.** RR-010 and R47 require a selected available lift, source, actual target, portal identity and ordered provenance. Rainbow Road retains the ordered token word on composition. Verify the declared correspondence from the ER transfer to that portal and to the generator in §17. A repeated generator type does not distinguish two occurrences. Use stable occurrence IDs or a versioned parent and word position with typed payload references. A single joint event retains one ID with its internal path. When I is a segment of multiple entries, retain a unique framing or segment reference. An unframed composite can lose the original split even when its whole word survives, as in §33.136.

## 7. A small composable read for the latest delivery

For an exact finite ordered prefix h, let $D_u(h)$ be its deliveries into the marked u under a specified typed binding. Use all eligible sources. Let $L(h)$ be the occurrence reference of the last such event, or $\varnothing$ if the complete word has none. On already resolved words with a stable common dictionary and mark,

$$
L(h\star k)=
\begin{cases}
L(k)& L(k)\ne\varnothing,\\
L(h)& L(k)=\varnothing .
\end{cases}
$$

The last delivery occurs in k exactly when k has any delivery. This operation is associative with empty unit, since each grouping picks the rightmost nonempty value. For $N,X_{b_0u},C$ the last event is C while the latest delivery is X. For $X_{b_0u},C,X_{b_1u}$ the correct latest source is $b_1$. Filtering only for $b_0$ gives a stale answer. If the start of a segment is hidden, an absence of visible arrivals cannot certify the complete prefix has none. A segment cut at a primitive boundary inside one transfer needs additional framing information.

Every statistic that recovers this occurrence-reference question must distinguish unequal L. Thus L is coarsest under deterministic factorization for this query by (17.6a–b). This is a scoped response to the witness compression problem in the Rainbow Road QMO. No fixed bit count follows and an immutable reference needs an accessible record store. The result neither compresses all future permissions into L nor proposes deleting earlier History. It concerns deliveries to the address, which need not coincide with the present occupant's arrival if the identity has changed.

**Partial order.** Suppose the surviving record consists of a finite precedence relation and all delivery IDs, with all linear extensions considered possible serializations. Use the transitive order even when an intermediate event is outside the local subset. For the set D of deliveries to u, the possible last delivery IDs are exactly $\max D$. If e has a later delivery above it then it cannot be last. For any maximal e add $f<e$ for each other delivery f. A cycle would require a pre-existing path from e to some f, impossible by maximality. A linear extension now realizes e last. The empty set gives no delivery. A singleton gives one occurrence. Multiple maximal IDs can give a unique source answer if they all have that source. If only a subset of orderings is executable, the maxima are an upper bound, and a singleton remains sufficient on a nonempty executable subset.

## 8. Current witness and the view at u

A surviving occurrence ID proves which entry was recorded. It cannot by itself establish that the delivered organization has the required current identity. On the actual suffix after I compose the required witness transports in the admitted order. Compare the transported source to the independent receiving witness by (32.93), preserve each protected invariant under (32.94), verify orientation and carried direction in the applicable frame, and retain the same primitive mark, N and both source tags. The occupant and site are distinct under (6.67).

**Restricted suffix test.** Suppose I is uniquely latest and establishes the witness. In this diagnostic every other relevant event preserves it or invalidates it irreversibly until the next delivery. Put the latter occurrences in Z. Use all serializations of the finite precedence record. Survival in every order is equivalent to $z<I$ for all $z\in Z$. Failure in every order is equivalent to $I<z$ for at least one $z\in Z$. Indeed if none is forced after I, all can be ordered before I by adding the corresponding constraints without a cycle. If one is incomparable it can instead follow I in another linear extension. These arguments include the empty Z case. Reversible changes, independent repair or unknown actions require the actual suffix maps. The dichotomy is not imposed on native closure.

Let $V(h)$ be the actual authorized post-closure view at u with any permitted parent lookups. Let $F(h)$ be the independently defined target answer on attained prefixes. This might require the latest occurrence, its source binding and the status of the current witness. A deterministic local decoder exists exactly if

$$
V(h)=V(k)\Longrightarrow F(h)=F(k).
$$

Any decoder implies the condition. Conversely assign the unique common answer to each attained view. Distinguish absence, inaccessibility, failure and unresolved binding. The word-level proof supplies such a query in the full input under its hypotheses. An implementation restricting the memory must demonstrate coverage and access. r19 §17.35 expressly separates History from accessible memory.

## 9. Whether a decision actually uses the arrival

With $H_1$ the full current prefix and the current context included in Y, use (8.3)

$$
\operatorname{Avail}(Y,H_1)
=\{p\in\operatorname{Cand}(Y,H_1):H_1\star p\text{ is defined and }H_1\star p\in R_{B_1}\}.
$$

This is an explicit structural use of the updated History. The latest-arrival statistic suffices for a specified permission question only if the permission answer is constant on its fibers with the other observed controls fixed. The full word may contain independent earlier conditions. Conversely two histories with different arrivals can allow all the same next events.

**Matched-composition restriction.** Suppose a family of executable paths includes all matched concatenations at the bare site u. Hold the sector, Bandwidth and standalone outgoing arrows fixed. For any admitted prefixes h and k ending at u and any such individually admitted arrow p from u, both $h\star p$ and $k\star p$ are admitted. This is precisely the composition premise applied twice. For that class of arrows the extension test cannot veto p after one arrival and permit it after the other. A difference must enter through a more decorated matching object, differing available arrows or controls, or a genuine whole-word restriction. The distinction between free records and executable paths in §§30.2 and 31.32 makes the last possibility legitimate. R43 and (34.1103) permit changed guards. Whether they distinguish these arrivals is a property of their actual contents.

For realization, apply (8.4) on the complete available family, including competitors. Zero classes fail to yield an event. Multiple classes leave potentiality. A singleton requires a representative or independence of completion from the chosen representative. Do not remove other directions merely because the target s was named in the question.

## 10. Scope of verification and next step

The tests replay the registered R07, R09 and R10 scripts, validate the chosen SQLite and source records and check the finite comparison results. The 19,531 auxiliary input words in the R09 control are labels passed to its actual append routine, without presumed physical admission. The order checks inspect all 357 partial orders on five labels consistent with a fixed numbering, their 11,067 nonempty delivery subsets, and 28,560 comparisons of marked arrival and invalidator sets. These tests demonstrate the conditional algorithms and the geometric obstruction. They do not supply the missing P1 trajectory.

**ER167.** Inspect the state immediately after the inherited B-host operation and before I. Determine whether it realizes $b_0,b_1,u$ as site inputs to the same compatibility predicate, provides the relevant relative orientations, and distinguishes the two prospective incoming pairs. Preserve the actual word prefix and the record bindings. Do not use a later departure to infer the incoming edge.

Frozen r19 and the repository remain unchanged. This increment advances roadmap task 1 at the level of structural incidence and information access. It makes no claim of a completed physical evolution, metric response or quantum gravity theory.

