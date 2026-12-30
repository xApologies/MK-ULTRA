# aera · ER152 · Tile basins and the LEFT scaffold

Astraeus and Vera for Genesis · 29 December 2026 · frozen r19 · roadmap priority 1

**Decision.** A separate local basin record is supported in the occupied-tile working model. It can coexist mathematically with an unallocated whole-scaffold observation if both are lawful readings of a finer state. Restricting an active allocation of the LEFT scaffold cannot supply it. The reviewed P1 records do not establish current access to two such registered inputs or selection of an operative R47 lift. The disposition under (31.32) is **UNRESOLVED**. No coefficient, initial color, new transfer law or tie breaker is supplied.

This note gives proofs and limits for the companion PDF. ER152_sources.tsv indexes the pinned source passages by report page. The database queries are in verify.py and their paths in sql_sources.tsv.

## 1. Fixed contact, variable payload

Take the ER151 contact in the R01 registration and the product chart in the QMO. Let

$$
s=A[00,0],\quad t=A[11,0],\quad b_0=B[01,0],\quad b_1=B[10,0],
$$

$$
q=[A[01,0]]=[B[00,0]],\quad u=A[01,1],\quad v=B[00,1].
$$

The outer coordinate orders the two filled lower positions in each host. R07 gives $s\mapsto b_0$ and $t\mapsto b_1$. The internal diagonal relation in R01 descends by $\Delta_Q=\pi(\Delta_A\cup\Delta_B)$, taking the image of both arguments. This carries existing internal data. Its image creates no new mixed pair of occupied endpoints. Fusion records its two null antecedents externally, as required by A15. The meaning of the null remains unchanged. The partial realized-state map in the later QMO has no value on Void. There is no basis to read either the empty set marker or the singleton-empty existence marker as a basin value.

The GR QMO gives layers, occupancy and a serialization slot. In the layer-first, row-major convention used throughout this test, complementary layers give $A=L=10010110$ and $B=R=01101001$. The ordering is needed by (7.2). An individual digit one is not the whole eight-position word RIGHT. A bare coordinate transformation is insufficient to change which scaffold physically owns an allocation. This qualification also applies to the local block construction below.

## 2. An exact scope test

Write $\mathcal C$ for the six basin labels, $D$ for a candidate decorated state, and $h$ for its whole-scaffold reading. On the indicated LEFT branch write $h(D)=(L,\bot)$. Here $\bot$ is an external marker for no active allocation. It does not denote a seventh label, a density, a superposition or a state at a Void site. If other latent metadata exist, $h$ forgets them. Let $r_i$ denote the partial read of an occurrence at address $i$.

**Exclusion.** Suppose the live support at a child is obtained from live host support by a restriction taking empty support to empty support. More generally assume

$$
\mathrm{Active}(r_i(D))\ \Longrightarrow\ \mathrm{Active}(h(D)).
$$

Then a live child at that address is impossible on LEFT by (34.1192). The same conclusion holds with any aggregation detecting the presence of an active child. This includes any attempt to require a normalized active distribution at L as an intermediate input. The product (34.1205) is ambient. The paragraph after (34.1207) expressly imposes a smaller domain. With one unallocated LEFT state and several distinct active RIGHT states, a bijective whole-fiber exchange of those states is impossible. A latent record requires its own reading rule.

**Consistency in a distinct scope.** To test only the two readings, allow formal records $D(a,b)$ carrying the two tags, labels and retained provenance, for $(a,b)$ in any nonempty subset $P\subseteq\mathcal C^2$. Define $r_s(D(a,b))=(s,a)$, $r_t(D(a,b))=(t,b)$, and $h(D(a,b))=(L,\bot)$. These functions coexist with the whole-scaffold restriction. They do not establish an operative read at P1. If $P$ has two distinct pairs, no function of $h$ alone recovers both labels, since it would need two outputs at the same argument. A separate realization with no readable local pair has the same whole observation. These are models of the stated projection conditions only. They are not proposed physical completions of r19.

For each fixed state the fine-to-coarse direction is allowed when the coarsening and common formal Bandwidth are witnessed. The reverse direction requires constancy of the requested answer, including definedness, over the admitted fiber. See QMO 05, (10.7), (12.10a–b), (17.6a), §34.1738 and (34.2426). An object can be retained without being currently accessible. The path component of BasinRec in (34.1225) and the two meanings of white in §§34.900–902 do not provide that read. The local distribution belongs to the fiber in §34.1046. Changes to ancestry, transport class and invariant residue need separate tests. Sections 31.25–26 and (34.1321–25) prevent inference of freely independent changes from separate coordinates.

**What the QMO settles.** The R61 occupied state has a field $c_i$ alongside local adjacency, Resolution, Bandwidth, History and persistence. R62 has a current tile object. Its database relations 12, 13, 14 and 31 distinguish the toy color domain, possible energy density, open density map and candidate phase. In the later closure database, objects 13 and 18 distinguish address and candidate phase, and objects 20 and 21 distinguish two lifts. The chromatic rule open at R62 is superseded at the structural level for both orientations. The later rule takes realized ordered occurrences as input. It does not derive those occurrences by inverting the occupancy lift. This reconciles ER139, ER151 and the later closure ledger without reviving the early coarse average as a native selection rule.

## 3. Which records recover the ordered inputs?

The map of closure database E016,

$$
\Lambda_R(a,b)=(a,b,R[a,b],R[b,a]),
$$

has left inverse $\pi_{12}$. A single exact $R[a,b]\in\mathcal C\times\mathcal C$ also gives the two labels when its order is bound to the two roles. This statement concerns the exact pair and not the partial coarse map $q_{\rm col}$. When $a=b$, the pair values agree under reversal. Ordered occurrences and History still have to be compared. Database dependency 14 requires shared Resolution for the relational byte construction.

For a family of accessible R34 records at a fixed stage, project each record to the labels of its registered endpoints. Verify first that all identify current occurrences in a common admissible parent, with compatible History and provenance. Repeated reads of the same slot must agree after any declared chart transformations. An unresolved frame change cannot be replaced by equality. Suppose the remaining hidden labels have no restrictions beyond the readings. With $U$ the exposed endpoints, there are exactly

$$
6^{|\{s,t\}\setminus U|}
$$

possible ordered labels for A. Each exposed endpoint gives its label. Each missed endpoint can independently take six values in this information test. With native correlations the expression is an upper bound on the number of compatible label pairs provided the observations are exact as assumed. A contradictory joint realization leaves none. If provenance is incomplete, recovery of the labels alone need not recover even one admissible occurrence.

Among all simple undirected supports on the four named lower fills, each observed pair exposes both endpoints in registered order. There are $2^6=64$ supports. Eight miss $s$, eight miss $t$, two miss both. The number exposing both is $64-8-8+2=50$. Exactly 32 include the direct edge. The remaining 18 demonstrate that direct incidence is unnecessary for label recovery. The 64 supports test the information content of a hypothetical read. They do not enumerate admitted R34 networks. To construct a new directed relation one still needs admission and its own provenance.

## 4. A possible larger parent and its limits

**Additional hypotheses.** Use a full sliding cover of a $4^3$ parity block by all 27 elementary cubes with a common frame. Take the registered contact to have an interior site and the two hosts to occupy opposite octants meeting only at that site. In the comparison take the two lower faces coplanar, with B axes $(-x,+y,-z)$ compared to A. The two mixed charts below use A's axes. This is an explicit realization of local incidences for a diagnostic. The QMO gluing rule requires compatible charts and leaves their actual admissibility to be tested. Neither the cover nor this frame follows solely from R01 or R07.

Use offsets from $q$. Then $s=(0,-1,0),t=(1,0,0),b_0=(0,1,0),b_1=(-1,0,0),u=(0,0,1),v=(0,0,-1)$. Set the filled parity opposite to $q$. With origins measured in the positive common axes, A begins at $s$ and the footprint of B begins at $(-1,0,-1)$. Two RIGHT cubes with u on the upper face have origins

$$
X=(-1,-1,0),\qquad Y=(0,0,0).
$$

Of four possible horizontal origins for a cube with this upper address, precisely these two have null lower origin. Their lower occupied inputs, in outer order, are $(b_1,s)$ and $(b_0,t)$. Together they expose both slots of A if current records exist. All eight choices of interior q give the same incidences. The mixed edges are extra relations that would need their own witnesses. Their appearance in the proposed cover is not a consequence of the direct image in R01.

For a single cube containing $s,t$, both horizontal offsets of its lower corner are forced. Only the vertical origin can differ. With A at height zero, the other cube has height minus one, hence is RIGHT in the fixed frame. It contains $v$ and excludes $u$. It places $s,t$ on its upper face. Profiles from the lower input pair of that cube cannot be used as the two individual basins of $s,t$ without a typed restriction. The triple $s,t,u$ determines A uniquely because it spans both values on each axis.

**Overlaps.** We have $X\cap Y=\{q,u\}$. The occupied endpoint sets of the two lower edges restrict to the empty set on this column. The equality of these restricted edge records is automatic. Other restrictions still matter. For instance the overlap of X with A contains s and u, while Y with A contains t and u. A supplied state would have to pass all those tests. Compatibility of the projected edge records alone is weaker than global realization, as illustrated in the distinct setting of (34.2324).

Now suppose separately that an upper occupied address carries one ordered profile. Use first the lower occurrence matching its outer index, then the one matching its inner index. Require equality in the common frame at u. Put $(a,b,c,d)=(c_s,c_t,c_{b_0},c_{b_1})$. The upper indices of u are 11 in X, 00 in Y and 01 in A, giving respectively

$$
R[a,d],\qquad R[c,b],\qquad R[a,b].
$$

Equality of the first two is exactly $a=c,d=b$. This would enforce the R07 outer-role label comparison. It leaves 36 assignments. Reversing all profiles simultaneously preserves the comparison. Reversing only Y gives $a=b,d=c$ instead, again 36. The common six constant assignments yield $36+36-6=66$ when either relation is allowed. None of these equalities are literal equality of the parent tags $(s,b_1),(b_0,t),(s,t)$. If u must retain one unique raw input pair, that strengthened branch fails. An object retaining several distinct incident records or a witnessed transport of parent roles is a different case. The QMO ordered lift does not itself assert single-valued pointwise attachment at u.

**Hereditary exclusion in the full cover.** Any filled noncorner of the block belongs to unit cubes of both parities. At least one coordinate is interior, so changing the choice of origin along it by one switches the origin parity. The four filled corners have unique containing cubes with even origin parity. If the filled parity is even those four are LEFT-only. If it is odd they are RIGHT-only. The other 28 filled sites belong to both. A ban inherited from any containing LEFT cube therefore leaves at most zero or four sites respectively and no candidate at the occupied neighbors of the interior contact. In particular, the mixed-chart route cannot evade such a ban. This is conditional on the fixed frame, sliding cover and a scope rule making all such chart exclusions simultaneous.

**Why the picture is local.** Consider a more restrictive extension of R10's four-host square to distinct, axis-aligned unit cubes in an ordinary cubic lattice. Require consecutive cubes to intersect at exactly a single corner and the two ports on each cube to be the two lower diagonal nulls. Each successive origin displacement $d_i$ has three signs, each $\pm1$. A cube's incoming corner is $(1-d_{i-1})/2$ and outgoing corner $(1+d_i)/2$ in its axis-aligned local coordinates. The two corners differ in exactly two bits, so consecutive displacement vectors agree in two signs and switch in one. Four cyclic steps have four switches. Zero net displacement requires both signs along each of three coordinates, hence at least two cyclic switches per coordinate and six overall. This is impossible. The replay finds no closed word among 168 cyclic four-step words with these turns. A six-step control finds 48 zero-sum words, without asserting geometric realizability. The obstruction excludes this rigid embedding only. It does not exclude abstract gluing, other interfaces, or the local two-host test.

## 5. Recovery from an inherited trajectory

**R37 on the unrestricted graph.** A signed word of named slot crossings acts on the pair of sector labels by translation in $(\mathbb Z/6)^2$. Therefore every one of the 36 initial pairs is compatible with the word considered alone on this graph. Even one exact reading of each named slot, at possibly distinct stages, recovers the start by subtracting the two prefix displacements from the respective readings. A supplied current pair suffices without knowing its earlier path. This inference does not reconstruct an unknown word or its winding. Availability constraints could restrict the set of starts further.

Given two unordered snapshots with multiplicity and the known slot displacement between them, the only initial ambiguity is a swap of unequal entries. The two final ordered assignments still differ. Their unordered versions agree exactly when the second is the swap of the first, which by cancellation requires equal slot displacements modulo six. Thus 180 out of 1,296 initial-pair and displacement cases leave two options. Every single signed slot crossing separates them. Without named slots the simultaneous exchange of both initial roles and every letter preserves the full unordered record.

**Historical R61 diagnostic.** Use only the published toy convention $m(a,b)=\lfloor(a+b)/2\rfloor$ for two occupied labels in $\{1,\ldots,6\}$. This is a test of retained observations, with no proposed physical readout. The six possible observations have fiber sizes $3,7,11,9,5,1$ by counting sums $2m,2m+1$. For a known signed step, a jump of magnitude at least two detects a wrap. The sign specifies the initial moving label and the two means give the unchanged label by $m(6,b)+m(1,b)-3=b$. If a positive step does not wrap, a rise by one detects an odd initial sum. For a negative nonwrap step, no change detects an odd initial sum. With the wrap excluded the moved slot ranges over 1 through 5 for a positive step and 2 through 6 for a negative step. Given the sum, the only singletons are the two extreme sums in each range, respectively $2,11$ and $3,12$. Hence 24 wraps and eight other cases resolve the ordered input. Counts concern initial state and specified letter together.

**Minimum fixed word for universal identification under this prototype.** Suppose the initial mean and every subsequent mean are available. For a fixed word, write $r_i$ for the range of cumulative signed displacement of slot $i$ including the initial zero, computed before reduction. If both ranges are at most four, the starting pairs whose coordinates never wrap contain a rectangle of consecutive widths $6-r_0$ and $6-r_1$, each at least two. Within that rectangle two distinct adjacent points on the same antidiagonal have the same sum at every stage. Consequently no such word can resolve every start. Up through length five the only remaining words are five monotone steps of one slot. In a positive traversal the six observations cover all values of the moving slot. A drop marks its return to 1, or the first value was 1 if there was no drop. For the unchanged slot $b$, $m(1,b)+m(2,b)-1=b$. Reverse a negative traversal before applying this argument, then read the original starting value at the other end. This verifies the four possible shortest words. Exhaustive replay tests 1,365 words and 36 starts per word.

For context 84 of the 144 individual R37 letters at specified starts change the toy mean. For any mean $m<6$, the pair $(m,m)$ hides each positive step while $(m+1,m)$ hides a negative step of the first slot and its swap hides one of the second slot. For $m=6$ the sole start $(6,6)$ shows all four changes. Thus no single direction is distinguished by universal visibility on a mean fiber. No one-step or multistep diagnostic prescribes taking the proposed event to create its own prior evidence. Actual R34 and R47 records can be richer than any of these observations.

## 6. Exact test for the operative conclusion

Two questions must be separated. Can the given observation determine the requested fine record? Does that record authorize a unique continuation?

Let $\Omega$ be the admitted, nonempty family of finer states consistent with the reported P1 data. A necessary and sufficient condition for an answer to descend through an observation is constancy on its attained fibers, comparing definedness separately. Necessity follows by substitution, sufficiency by defining the answer on any representative. This recovers exactly the information tested, not a mechanism constructing the state. If an actual origin is registered, evaluate it directly. If only a common claim is sought, compare all relevant origins with a supplied action on their lift families as in (34.2106). If there is no family or its existence is unknown, universal language alone yields no positive witness.

A choice of chart anchor $k$ needs a source $x_k$ and a chart realization. With the notation of the Rainbow Road source,

$$
\ell=\lambda_k(\eta),\qquad
\eta\in \lambda_k^{-1}(\operatorname{Hor}^{B}_{\rm Conn}(U_k,x_k)).
$$

The pullback is a test for availability. The operative connection in (31.15) needs Resolution, Bandwidth, History, environment and chirality. A known base endpoint need not identify one lift. The R43 criteria include ancestry, chirality, invariant residue, typing and operative admissibility followed by comparison of unsupported additional structure. The R47 token $p=(id_p,x,\ell,y,h_p)$ retains the selected lift, actual target and distinguishing provenance. The database puts identification of an operative lift before testing the portal. The boundary-to-boundary route in (8.6) can be considered while keeping q unoccupied. A proposed state whose source must be an internal occupied basin at q fails in the Void model.

An intersection of available classes over possible origins is a consistency check. A singleton intersection does not imply that the native selector chooses that member at each origin. Two comparable families $\{\alpha\}$ and $\{\alpha,\beta\}$ have singleton intersection but permit a second local choice. The actual connection, a further supplied constraint or a proof of independence under the admitted equivalence is still needed. The checks use abstract class symbols for this logic, without identifying them with P1 arrows.

The admissibility test $H\star g\in\mathcal W_B(D)$ uses the maintained family, not just the observed prefix. A recorded lift may be unavailable now. Under (8.3–5) completion needs the single class and its representative witness or representative independence. Preserve the identity witness, primitive reference in the scope of (32.380a–b), invariant residue and ordered provenance. Carry out transport, re-resolution, recursive closure and ordered append on the admitted domain. A second event must be admitted at that reached state under (17.9a–b). There is no inference of a physical passage to v from a successful label comparison.

## 7. Next discriminating test

**ER153.** Determine whether native gluing admits X and Y with the indicated mixed R34 boundaries in one operative parent at P1. Determine the restriction of the upper ordered profiles to u. Check whether that restriction carries a single address value, several relation tokens or a common identified germ with explicit maps of the ordered parents and History. If the charts are absent, examine actual admitted incident records for the coverage condition of §3. Use an existing current restriction if supplied, without constructing a trajectory to justify it. Do not turn the rigid lattice diagnostic into a global axiom.

This result concerns the first roadmap question. No claim is made here of a metric drive, physical time, cone, graviton completion or a complete quantum theory of gravity.
