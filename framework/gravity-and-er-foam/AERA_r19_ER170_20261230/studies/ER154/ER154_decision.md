# aera · ER154 · Fabric incidence and readable History

Astraeus and Vera for Genesis · 29 December 2026 · Roadmap priority 1 · Frozen r19

**Decision.** The registered product graph cannot supply either proposed mixed square. A larger parity Fabric in the specified frame can supply both cubes geometrically. The P1 registration and the structural rules checked here do not identify that larger realization, two admitted mixed R34 records or an operative read of their common History at u. An accessible parent could in principle settle these questions. The limitation is specific to the available evidence and declared observation models.

The attached ER153 defines the contact, the comparison frame and the open question. ER154_sources.tsv indexes the source passages by report page. For database dependencies see sql_sources.tsv. The current state in every comparison below means one common pre-actualization state, including its History and admissibility context.

## 1. Geometric incidence

Use $q=[A[01,0]]=[B[00,0]]$, $s=A[00,0]$, $t=A[11,0]$, $b_0=B[01,0]$, $b_1=B[10,0]$, $u=A[01,1]$ and $v=B[00,1]$. R01 glues one tagged null pair. The contact retains an external witness and the image of the input relations. Lift the registered square sides to complementary byte products. This is a structural incidence model, with no active basin inside the shared null. In the two-host and R10 four-host replays,

$$
N(s)\cap N(b_1)=N(t)\cap N(b_0)=\{q\}.
$$

Any embedding of the proposed lower faces needs another null for each intersection. Both tests fail. A direct check of the new upper faces is also necessary when an ambient extension is proposed.

### Fixed-frame extension

Use offsets $s=(0,-1,0)$, $t=(1,0,0)$, $u=(0,0,1)$, $(b_0,b_1,v)=(-s,-t,-u)$ at q. A unit cube of minimum corner d is $d+\{0,1\}^3$. The minima of A, B, X, Y are respectively $s,(-1,0,-1),(-1,-1,0),0$. In the comparison chart, odd offset parity is occupied. This fixes the labels relative to q without imposing a preferred origin on a native block.

Let $a=s+t$, $b=b_0+b_1$, $h_s=s+u$, $h_t=t+u$, $k_i=b_i+v$. The new nulls and new far fills are

$$
(n_X,m_X,f_X)=(s+b_1,b_1+u,s+b_1+u),\qquad
(n_Y,m_Y,f_Y)=(t+b_0,b_0+u,t+b_0+u).
$$

| Center | Inside the old union | Minimum additional neighbors |
|---|---|---|
| $s$ | $q,a,h_s$ | $n_X$ |
| $t$ | $q,a,h_t$ | $n_Y$ |
| $b_0$ | $q,b,k_0$ | $n_Y,m_Y$ |
| $b_1$ | $q,b,k_1$ | $n_X,m_X$ |
| $u$ | $q,h_s,h_t$ | $m_X,m_Y$ |
| $f_X$ | outside | $n_X,m_X,h_s$ |
| $f_Y$ | outside | $n_Y,m_Y,h_t$ |

Each additional edge is listed at its filled endpoint exactly once. The old union has 15 vertices, 8 occupied, and 24 sides. Adding 4 nulls, 2 fills and 14 sides yields 21 vertices, 10 occupied, and 38 sides. The table gives requirements for this extension. An ambient site may have other neighbors.

### A test on an arbitrary supplied bipartite side graph

Fix the old vertices and their incidences. Seek distinct external nulls in the common neighborhoods of $(s,b_1),(b_1,u),(t,b_0),(b_0,u)$ respectively. For each simultaneous choice form the external filled triple intersections

$$
F_X=N(n_X)\cap N(m_X)\cap N(h_s)\cap E_{\rm new},\qquad
F_Y=N(n_Y)\cap N(m_Y)\cap N(h_t)\cap E_{\rm new}.
$$

Here $E_{\rm new}$ is the set of eligible filled occurrences outside the old union. Both charts with the given overlap embed as labels and sides if and only if at least one null choice has both sets nonempty and their union of size at least two. Necessity follows from the four distinct new nulls and two distinct new fills. Sufficiency follows by reserving a singleton first if needed and choosing distinct representatives. The table exhausts the remaining required sides. Exact induced restrictions, further type constraints and admissibility are separate. In the fixed six-site extension the replay deletes arbitrary subsets of the 14 sides. Exactly one of the 16,384 resulting masks passes.

### Observation bounds

When all unit sides between present vertices are forced, checking the four additional nulls amounts to meeting every pair of the path on $s,b_1,u,b_0,t$ in that order. Two centers suffice. A two-center cover must cover the two disjoint end pairs and both central pairs, so it is exactly $\{b_1,b_0\}$. If each arm side varies independently, deleting a side at any uninspected arm need not affect the other lists. All five arm lists are necessary in that model. In both cases these lists cannot see the final six sides. If the availability of the two far fills is free, their four subsets give identical five-arm views with the same four new nulls.

Count graph distance in unit sides only. In the full patch the two-step vertex views at q and u together see all six additions. The union of their separately induced edge lists misses $n_X f_X,n_Y f_Y$. Inferring these sides from vertex positions requires the induced-grid premise. With direct two-step edge reports from the five arms, each cube needs two of its three arms. An arm misses the null opposite to it in the cube, and an arm from the other branch cannot see the missing far side in two steps. Two arms of a cube miss different nonadjacent vertices and together see every side. Thus the four minimum triples consist of u and one member of each mixed pair. This is the positive visibility test on the full patch. The replay checks all 32 center subsets.

### Geometry versus the selected chart cover

For an auxiliary model take all 27 unit cubes in the open four-by-four-by-four grid as candidates. Select a point cover containing A and B and use the union of its cube sides as the observed graph. Each block corner forces its unique incident cube. Those eight alone cover all sites. Even full-grid arm lists never force both X and Y as members of the cover.

For a proposed mixed cube, let k count the boundary coordinates of its far fill. A side belongs to that cube alone if its two transverse coordinates are exterior. Each such choice gives one exclusive side at the far corner, for $\binom{k}{2}$ in total. None touches one of the five arms. Corner coverage forces that cube if $k=3$. If a tested cube is optional and has no exclusive required side, taking every other cube suffices. The only common side of X and Y also belongs to A, so simultaneous omission works whenever each is independently optional. Across eight absolute q placements, witnessing all fourteen added sides in this generating-cover model forces neither, one or both charts in 2, 4 or 2 placements respectively. A chart as a possible subgraph and a chart as a selected constituent are different claims.

## 2. Orientation and occupancy

Fix the positive A frame and assume B occupies the opposite octant. Among the six assignments to the three opposite axes, X requires $b_1=-t$ since it must meet both s and u in unit faces. Y requires $b_0=-s$. One assignment supports both, one X alone, one Y alone and three neither. R07 on the lower labels alone does not specify this ambient frame.

In the both-chart assignment the rigid extension of the R07 arm exchange also taking u to v is central inversion. The three independent arm images fix this map. It carries $(b_1,s)$ to $(t,b_0)$ and $(b_0,t)$ to $(s,b_1)$. The requested opposite order in each case needs a role-aware record. The old union is invariant. The enlarged graph is not invariant, as its paired degrees differ. The smallest inversion-stable union contains the patch and its image and has 25 sites and 48 sides. Even in the full open grid, an interior q has three neighbors of degree five and three of degree six. Exchanging the two triples would give bijections between their degree classes, impossible with odd totals. This leaves maps between restricted contexts available for separate tests.

### Two different 64-site presentations

A full parity grid, with q null and nearest-neighbor sides, has six fills at q. Its label convention can be written $O(p)=\pi(p)\oplus\pi(q)$ where $\pi$ is parity of the coordinate sum. With an absolute parity convention already fixed, use only the placements for which q is null. CRD v0.2 instead alternates complementary bytes. Write $p=2j+r$ for bits in each coordinate. With the even-index A byte even-filled, $C(p)=1\oplus\pi(j)\oplus\pi(r)$. Of 144 primitive sides, 96 internal sides toggle the label and 48 seam sides preserve it. The latter split into 24 null pairs and 24 filled pairs. Each interior site is null with three filled neighbors. The control fails P1 before any extra face test. Two distinct registered hosts sharing q also cannot both be disjoint members of the canonical eight-byte partition. Overlapping charts need their own interpretation.

For a diagnostic only, suppose a reorientation flag complements all labels in byte j. Let $J(T)$ index the bytes touched by required positions T and $j_0$ contain q. Then

$$
C(p)\oplus x_j=O(p)\text{ on }T
\quad\Longleftrightarrow\quad
x_j=\pi(j)\oplus\pi(j_0)\quad(j\in J(T)).
$$

This follows by cancellation using $\pi(r)=\pi(p)$ and $\pi(q)=1\oplus\pi(j_0)$ at an interior q. There are $2^{8-|J(T)|}$ solutions when untouched flags are free. Each tested T is connected through primitive sides, hence its byte image is connected. In an exact sector with $\delta x=f$ this condition is equivalent to $x_{j_0}=0$ and f equal to one on all adjacency edges internal to those touched bytes. This equivalence assumes an existing globally consistent x. It cannot establish that a supplied f is exact.

| Absolute q | 111 | 112 | 121 | 122 | 211 | 212 | 221 | 222 |
|---|---|---|---|---|---|---|---|---|
| Bytes touched by A and B | 5 | 5 | 8 | 5 | 5 | 8 | 5 | 5 |
| With all four extra nulls | 7 | 6 | 8 | 5 | 7 | 8 | 7 | 6 |
| With both complete cubes | 8 | 6 | 8 | 5 | 7 | 8 | 8 | 6 |

The first and third rows coincide for 121, 122 and 212. At 111 and 221 a whole unresolved byte still matters after the second row. A global parity block needs $f=1$ on all twelve interfaces. Both complementary solutions flip four bytes. Requiring q null picks one. These are comparisons of possible labelings in a fixed geometry. Neither the seam registration nor the minimal binary diagnostic makes complementation into an actual physical update.


## 3. What the Fabric and R34 establish

In r19 (31.20–21) the domain, fibers, carriers, relative attachment tests and gluing matter. AEL can be generated or declared. The WL-v263 extractor reads a configuration with structural incidence. It addresses the earlier circularity only where the configuration is available. The current multiscale law takes a decorated input including adjacency. Structured occupancy (7.18) uses the neighborhood. Equation (7.21) does not supply the missing joint update. The actual site updates and comparative orientation enter the successor construction (N.7a). In the C01 control insertion of the registered seam causes zero neighboring reorientations. Section 34.11 describes the additional backreaction contract.

If the old carrier with this incidence is complete and retained, (N.2a–c) forbids the enlargement as a fixed-sector step. Even if only occupied support defines the carrier, changing eight occupied sites to ten changes that carrier. If the old registration is a restriction of an already existing parent, a larger realization is logically possible. It needs an actual scope and compatible embeddings with shared History. The law for gluing compatible tuples $(E_i,V_i,\rho_i,H_i)$ is structural. It does not choose the tuples or certify a particular cover.

The two desired R34 records bind $e_X=(b_1,s)$ and $e_Y=(b_0,t)$ with both endpoint basins, History and provenance. Record the boundary key, ordered roles, current domain and depth, identity witness and relevant primitive mark. Require matching copies including all opposite-face restrictions where the cover demands them. The later QMO lift $\Lambda_R(a,b)=(a,b,R[a,b],R[b,a])$ resolves the ordered profile question on realized inputs. It cannot certify that a pair exists. In the SQL closure ledger the lift and gluing are E016 and E018. In the written ledger they are E019 and E021.

At an admitted edge an endpoint change requires an incident refresh. This statement does not imply an edge from an endpoint change, a unique causal attribution from a refresh, or the availability of the refresh log at a third address. R34's finite discrimination of twenty forks concerns the tested realization. Section 52 and (16.155–56) preserve that distinction between discrimination and event selection. Geometric incidence, admitted Resolution boundary, active transfer and current readability require distinct evidence.

**Conditional incidence theorem.** Suppose every endpoint has an accurate and exhaustive current list of all incident records including external endpoints and role tags. With free membership flags, deciding all requested memberships from a set of these lists is possible if and only if the inspected endpoints cover the requested pairs. Missing a pair allows a change invisible to every list. Covering it gives its membership directly. Both mixed boundaries need one endpoint per pair, four minimum two-site choices. Adding the two host pairs reduces those choices to $\{s,b_0\}$ and $\{t,b_1\}$. The single star at u misses both mixed pairs. Under a directed outgoing-only schema require $b_1$ and $b_0$ instead. A positive authoritative entry can certify presence without a complete inventory. A missing entry proves absence only for a complete relevant scope.

**Induced scope at u.** In the proposed side graph all four lower endpoints are two steps from u. If a query returns all current records supported on the observed sites and record support consists of the two endpoints, radius two suffices and radius one fails. For a record requiring the whole face, both opposite nulls are at distance three. Radius three is necessary and sufficient for the geometric scope of both faces and also contains both proposed cubes. These are coverage thresholds under specific support conventions. A supplied pointer might expose distant data at once, while restricted Bandwidth might exclude a nearby record. No physical propagation radius is inferred.

## 4. Common History, exact word and readable class

Start with valid origin tags and matching IDs and payloads. For finite causal inputs retain original orders and occurrence inclusions, then combine the strict orders. A cycle precludes a common strict order. An acyclic union has a minimal element at every nonempty stage and thus a linear extension. Under exact local subword semantics, check the occurrence sets of the supplied logs as well. Every pair in each local word then has the correct comparison in the extension. This proves a common order exists. Checking the states, maps, admissibility and actual provenance is additional work. A native joint event is one event with its internal coordinated path. The calculation below does not split it.

### Counting the information missing from exact subwords

Here every event changes one of the five named sites. Its ID distinguishes repeated visits but carries no extra ordering data. Each edge log is the complete time-ordered restriction to its two endpoint sites. The two endpoints and the sites and roles of events are known. All total orders consistent with those observations are tested, before dynamical exclusions. This is a diagnostic stronger than the bare refresh requirement in one respect and deliberately omits any extra cross-edge clocks or causal data.

Every u event occurs on all four spokes. Those shared IDs separate all other events into gaps g with fixed per-site subwords. Write $n_{ig}$ for the event count at arm i in gap g and $N_g$ for its sum over the four arms. With only spokes, each gap can interleave all four site lists arbitrarily. The number of words is

$$
\prod_g \frac{N_g!}{\prod_i n_{ig}!}.
$$

With X and Y also observed, each gap instead has two ordered lists of lengths $x_g=n_{b_1g}+n_{sg}$ and $y_g=n_{b_0g}+n_{tg}$. Their internal order is fixed. The full set of words compatible with these six logs is in bijection with the choices of positions for the X lists. Its cardinality is

$$
\prod_g\binom{x_g+y_g}{x_g}.
$$

Indeed one can reconstruct the word by reading the X or Y tag at each position and consuming the next ID on that list, restoring the u separators. Conversely every resulting word gives exactly those branch tags. Thus a retained sequence of branch tags within each gap is sufficient. Any uniform exact decoder must distinguish the possible interleavings on the allowed domain. If each gap contains at most one nonempty branch, no tag ambiguity remains. No tag is assigned as a new decision rule.

For instance, the words $(s,t,u,b_1,b_0)$ and $(t,s,u,b_1,b_0)$ give the same six logs. A mixed edge's argument order fixes no temporal precedence. For the first word the two gaps each have one X and one Y event, giving four possible words. At the other extreme $(s,b_1,u,t,b_0)$ gives a unique word under the six logs. The three observations $b_1<s$, $s<u$, $u<b_1$ instead admit no word.

Adding the A and B logs gives the complete bipartite graph between $\{s,b_0\}$ and $\{t,b_1\}$ in each gap. Maximal runs of events from one part have fixed membership. To see this, count for each event how many events of the other part precede it. All those comparisons are observed, and this count identifies its run within the part. Each run can freely interleave the two site lists within it. Multiply the binomial counts for those runs. No elementary unit cube can compare opposite arms, since they differ by two coordinate units. Conversely all eight observed pairs occur in some elementary cube and every pair within any cube is covered by these eight logs. Consequently subwords from the entire 27-chart cover add no order distinction for these five sites. This argument holds for repeated visits with correctly matched IDs.

More generally an attained word is unique under complete subword observations if and only if every pair of consecutive events occurs together in some observed log, assuming complete event coverage and unrestricted order otherwise. If a pair is missed, swapping its adjacent entries leaves every log fixed. If all are seen, transitivity determines the whole word. Extra dynamical restrictions can shrink these classes.

| Logs | Independent five-event reports | Inconsistent | Attainable | Unique | Maximum words |
|---|---:|---:|---:|---:|---:|
| Four spokes | 16 | 0 | 16 | 0 | 24 |
| Also X and Y | 64 | 28 | 36 | 8 | 6 |
| Also A and B | 256 | 178 | 78 | 48 | 4 |
| All ten pairs, algebraic control | 1,024 | 904 | 120 | 120 | 1 |

The six logs form two triangles joined only at u. Thus there are six acyclic orders per triangle and 36 compatible reports. Uniqueness requires the two X events entirely before u and both Y events after it or vice versa. Two orderings within each pair give $2\cdot 2\cdot 2=8$ unique reports. In the eight-log test the only unobserved pairs are the two opposite pairs. Exactly $120-2\cdot 2\cdot24+4\cdot6=48$ words avoid adjacent opposite pairs. A word with one or two adjacent opposite pairs has respectively two or four realizations. There are 24 words with both adjacent and 48 with just one, producing $48+24+6=78$ attained reports. The replay checks these counts independently by subword grouping and by counting linear extensions. It repeats the attained tests for 5,040 words with two visits each at s and u.

### When a partial order suffices

A History class can be adequate without unique serialization. If the operational question is the result of a composite, r19 §§33.63–64 allow an explicit test over adjacent incomparable swaps with equal typed composites, including domains. Finite linear extensions are connected by these swaps. One may move the target first element over incomparable predecessors and repeat on the remaining order. Therefore equal evaluations along all such steps give the same composite on the whole class. This criterion does not equate raw words or preserve a mark unless the comparison actually includes the mark and identity data. For state-dependent certificates check the reached state and the scope of the certified component. No commutativity assumption is used in the counts.

R09 D9-15 supplies a stronger possible reader, $\mathrm{Read}_{R_H}(F,h)=(\mathrm{Read}_{R3}(F),[h]_H)$. R3 full construction ancestry need not include the route word. The History class is potentially useful only if its record and comparison are supplied. Equation (30.44) forms an image set at an ordering address. An ordering address has not been identified with the primitive u by that equation. The identification of Resolution with maintained History fixes which organizational domain matters, while allowing a path family.

For the actual pre-event observation $O_u(z)$ require that any two admitted parents z and z' with equal observations give equal answers to the operationally relevant question J, including definedness, both ordered boundary IDs, identity, mark and required History class. Necessity is substitution. Sufficiency follows by evaluating J on any representative of each attained observation. This is the decision criterion of (17.6a) and L24. An actual access map is still needed. If J asks for an exact word the replay gives conditional obstructions. If J asks for a coarser class the relevant test is constancy on that class, including every distinction needed for future admission.

## 5. Continuation

The missing common object is a pre-event parent with an admissible chart restriction at u, current mixed relations and a History read sufficient for the marked next step. Once such evidence is supplied, test actual candidate membership $H_n\star a\in R_{B_n}$, the identity quotient, selected Bandwidth-available lift, actual target, chirality and residue, and recursive closure. For a valid step retain the update and recompute the available family. The R47 token is not identified merely by its endpoints. The candidate count in a finite observation test cannot be substituted for the native number of available continuation classes.

**ER155.** Does the inherited Bandwidth give u an authorized restriction of the R09 History-sensitive parent, carrying both ordered R34 entries and preserving every distinction needed for the marked continuation after re-resolution and closure? First test the exact parent and the class-valued read. A failed exact-word test alone would not rule out an operationally sufficient class.

No alteration of r19, fitted coefficient, auxiliary physical clock or arbitrary tie-break is used. This note leaves the native geometry realization and the later quantum-gravity roadmap tasks open.

