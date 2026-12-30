# aera · ER167 · B-host update and PairGate

29 December 2026 · Frozen r19 · Roadmap task 1 · Following ER166

The 13 sections correspond to the report pages. ER167_sources.tsv gives exact source lines and pinned links for each section. The status of each conditional calculation is limited to its stated hypotheses.

## 1. Can PairGate tell the two B arms apart?

At P1, compare b₀ → u and b₁ → u immediately after the proposed B-host update. Both questions must use the same closed state, before either transfer.

**At the original seed scale, no. Both filled positions name the same source seed. With one comparison per ordered seed pair, PairGate gets exactly the same arguments twice.**

### What B can establish

ER163 proposed an ordered segment from b₁ to b₀. If it actually completes and leaves a single tracked organization at b₀, only b₀ matches the next source of that organization. This can distinguish the two continuations even if the compatibility verdicts agree.

| Question | Result | Reason |
|---|---|---|
| Can the addresses differ? | Yes. They are distinct lower tiles. | R01 identifies only the two null occurrences. |
| Can one seed gate split them? | No, while both bindings stay on that seed. | The two calls reduce to one ordered seed pair. |
| Can tile records differ? | Yes, in a refined realization. | Resolution and History can retain distinct roles. |
| Is either transfer licensed? | Unresolved at this P1. | The updated inputs, predicate evaluation and admission still need witnesses. |

### The distinction that changes the search

The gate tests compatibility. The path also has to start where the previous step actually ended. A source match can remove a competing arm without forcing the gate to veto it. The remaining arm still needs a positive result.

**ER167 closes the seed-level discrimination question under its explicit binding. It leaves the finer physical realization open. No coefficient, new chart, direction or gate value is chosen.**

Roadmap task 1  /  Frozen r19, GR QMO and the registered P1 contact. The linked source ranges below use the repository version identified on page 13.

*Sources*  ·  Phase III.1–3  ·  7.10  ·  N.7a  ·  GR QMO  ·  17.9a–b  ·  31.32

## 2. Two addresses occupy one diagonal

The Phase III master defines a seed by occupancy on four quadrants. The quadrant is an argument of the occupancy function. The seed carries the primitive state.

| Host and layer | 00 | 01 | 10 | 11 |
|---|---|---|---|---|
| A lower | s | q | N | t |
| B lower | q | b₀ | b₁ | N |
| A upper | N | u | w | N |

R01 and the complementary byte lift. Rows and columns start at zero. The two q entries denote the same registered null. N marks other nulls. Here w labels A[10,1].

Write b₀ = B[01,0], b₁ = B[10,0], u = A[01,1]. The shared port is q = [A[01,0]] = [B[00,0]]. The attachment retains N and its two source tags. No extra occupied site is placed at q.

Use the full-diagonal branch fixed by the R01 matrices. The alternative one-site-per-diagonal reading has different counts and is incompatible with this instance. The cube still has eight occupancy addresses.

### The occupancy result survives a seed update

Equation (7.10) gives the main diagonal to lower A and the other diagonal to lower B. Upper A complements lower A. Thus lower B and upper A initially have the same pattern, χ₋, on distinct layers of distinct hosts. This uses the matrices directly and avoids provisional left and right names.

$$
\chi\in\{\chi_+,\chi_-\}\ \Longrightarrow\ E_\chi(01)=E_\chi(10)=\mathbf1_{\{\chi=\chi_-\}}
$$

At every update that returns one of these two patterns in this fixed chart, the two B positions are either both occupied or both empty. If b₀ remains filled, b₁ remains filled as well. A move modeled as emptying just b₁ while retaining b₀ cannot be this occupancy update.

**A tracked organization could still move between filled tiles. Occupancy alone cannot say which tile now carries it. Changing the chart or the binding requires an explicit map.**

*Sources*  ·  R01  ·  Seed lift  ·  Primitive basis  ·  7.3–4  ·  Layer sign  ·  6.67  ·  6.72–73  ·  Eight sites  ·  Two readings

## 3. Evaluate both arms at one stage

Let z⁻ precede the proposed B segment. If its word is admitted and realized, write ω for that word and z⁺ for the result after transport, re-resolution and closure, with its updated controls.

$$
\begin{gathered}H^+=H^-\star\omega,\quad z^+=\operatorname{Update}_\omega(z^-)\\ S_j^+=U_j(S_j,N(S_j)),\quad S_j=(\chi_j,\rho_j,\sigma_j,A_j)\end{gathered}
$$

The first line summarizes the ordered segment. The second gives the local form for each applicable update. Use its actual prior neighborhood and schedule. Repeat at the successive states for a word. A joint event retains its own internal path. Neither proposed incoming transfer is part of this word.

### Substitution in the native rule

Let π assign occurrences to the sites used at this stage. Let P be the supplied PairOrient value for an ordered site pair. For i = 0, 1, abbreviate jᵢ = π(bᵢ), k = π(u). Both calls must be defined in the same comparison domain.

$$
\begin{gathered}T_i=(S_{j_i}^+,S_k^+,P_{j_i k}^+),\quad g_i=\operatorname{PairGate}(T_i)\\j_0=j_1\Longrightarrow T_0=T_1\Longrightarrow(g_0,g_1)\in\{(0,0),(1,1)\}\end{gathered}
$$

For this binding j₀ and j₁ both name lower B, and k names upper A. Any change to that seed changes the argument used by both calls. This holds for every realized prefix preserving this binding, even if its History distinguishes the quadrants. It requires one P per ordered pair and a common deterministic predicate.

**This proves equality without determining the common bit. The projection of b₁ → b₀ has one seed index at both ends. A change of decoration there remains possible. A self-transition still requires permission.**

The History-dependent graph in (34.1103) can change the candidates or the state. History has no independent argument in (N.7a). A common updated seed value still enters both calls.

If a role is excluded before evaluation, a call is undefined or an orientation is missing, record that fact separately. None of these gives a computed zero. A role-specific P or different site binding belongs to the finer case.

*Sources*  ·  N.7a  ·  34.290–94  ·  Local state  ·  Successor graph  ·  8.3–5  ·  17.9a–b  ·  17.23  ·  34.1103

## 4. What the tile records actually supply

The QMO gives the quadrants more structure than an occupancy bit. A valid tile path can change a relation while leaving the other tile’s color unchanged.

The occupancy schema (6.73) allows a site label, a sign and an occupancy bit. The cube record gives eight addresses and an orientation class. These data leave the four-field update and the pair comparisons to be constructed.

R61 describes an occupied tile with its address, occupancy, color, adjacency, Resolution, Bandwidth, History and closure context. R62 retains the tile as a current object. Its color model has a narrower status. The ordered lift on two realized basin occurrences a and b is

$$
\Lambda_R(a,b)=(a,b,R[a,b],R[b,a])
$$

With the histories retained, the roles may remain distinguishable even when a coarse read agrees. R34 requires each participating boundary to update. These are useful locations to look for a difference between b₀ and b₁.

| PairGate input | Inherited evidence | Still needed at the closed state |
|---|---|---|
| Sign χ | The seed has a definite diagonal. | A current sign at each site in the chosen realization. |
| Frame ρ | An oriented chart and possibly a cyclic tile phase. | An embedding and its actual update. A phase does not specify a full frame. |
| Depth σ | The product chart has a binary layer coordinate. | Its correspondence to the integer depth of each site. |
| Activation A | Filled tiles and a registered contact are known. | The current Boolean flag. Occupancy and activation have different definitions. |
| PairOrient P | R01 retains the lower contact placement. | Both comparison values from the B sources to the same u. |

**The finer branch can represent a difference. To affect PairGate, an inherited rule must turn that difference into distinct arguments and the predicate must respond to it.**

The Closure ledger records E016 as a structural lift. The checks include the R62 and Closure databases and distinguish their status fields. A role index kept only in a separate log cannot alter a literal gate call.

*Sources*  ·  6.73  ·  Cube  ·  R61 tiles  ·  Tile change  ·  R61 operator  ·  Shared Resolution  ·  Ordered lift  ·  R34  ·  Input types

## 5. Where a directional distinction can live

Both B arms share just q with u in the two-host comparison. Each is a lower filled neighbor of the port. What additional information distinguishes their roles?

### A symmetry of the occupancy data

Use local coordinates (row, column, layer). On the main-diagonal lower hosts A and C, use the first map below. On B and D, use the second. Keep host labels and layer fixed.

$$
\tau_A(r,c,z)=(1-c,1-r,z),\qquad \tau_B(r,c,z)=(c,r,z)
$$

Each map fixes both lower nulls and the partners over them. It preserves occupancy and sides, swaps s with t and b₀ with b₁, and commutes across the R07 column mirror. Every R10 seam keeps its port labels. Thus a rule invariant under these relabelings of the bare data gives no preference.

**This exchange is a reflection. It swaps the endpoints of the ordered B segment. Once an orientation or directed History matters, the symmetry relates two different runs. It cannot prove equal verdicts within one such run.**

### An exact conditional distinction

In the displayed B chart put the origin at its registered port. Let d = (1,1,0) point to its other lower null, v = (0,0,1) to its upper partner, and e₀ = (0,1,0), e₁ = (1,0,0) to b₀ and b₁. Compute the determinants with these ordered columns.

$$
\det[v,e_0,d]=-1,\qquad \det[v,e_1,d]=+1
$$

A proper rotation preserves each sign. Reversing chart handedness exchanges them. The ordered frame can therefore distinguish the roles geometrically. This calculation supplies neither a pair orientation at u nor a physical preference for one sign.

The R01 witness concerns a mirror attachment at two lower nulls. Both proposed pairs have filled endpoints. Applying the null attachment test to those endpoints would change its domain.

*Sources*  ·  R01  ·  R07  ·  R10  ·  Product lift  ·  31.19–21  ·  Physical directions

## 6. B transport needs a receiver reference

Grant more than the registration gives. Suppose the refined sites have frame spaces, B carries a frame by H, and the pair comparisons act as isometries.

| Map | From | To |
|---|---|---|
| H | b₁⁻ | b₀⁺ |
| J | b₁⁻ | b₁⁺ |
| P₀ | b₀⁺ | u⁺ |
| P₁ | b₁⁺ | u⁺ |

H carries the tracked frame through B. J would identify the earlier b₁ frame with the current b₁ frame. P₀ and P₁ are comparisons at the later stage. The arrows do not assert that either transfer has happened.

H ends at b₀⁺ and starts at b₁⁻. It does not start at b₁⁺. Reusing the old b₁ frame requires a retained identification J, or some other independently supplied comparison T from current b₁ to current b₀.

$$
T=HJ^{-1},\qquad P_1J=P_0H\ \Longleftrightarrow\ P_1=P_0T
$$

Even grant exact route agreement as an extra hypothesis. All solutions are (P₀,P₁) = (K, K T), for K an allowed comparison from b₀⁺ to u⁺ satisfying the other requirements. Substituting proves sufficiency. Taking K = P₀ proves necessity. B alone fixes no particular K in this equation.

**If d₀ = T d₁, then P₀ d₀ = P₁ d₁. Perfect transport can make the arriving directions agree even when the two comparison matrices look different.**

In particular, the older mixed transports toward s and t end at different addresses from u. Their agreement on a protected direction would still require a comparison at u at this stage.

These inverses are frame-map inverses. A reverse physical event is a separate question. If b₁ no longer has a current site, or no comparison at u exists, this two-call analysis stops there.

*Sources*  ·  7.9  ·  Ordered paths  ·  Extra structure  ·  32.162–63  ·  32.167–68  ·  Pair orientation

## 7. What survives a change of frame?

This test applies only where PairOrient acts as a connection map and the stated local changes of frame preserve the required invariants. Suppress the common + superscript.

### A complete single-pair test in that sector

Allow independent proper changes hᵢ and hᵤ of the two endpoint frames. Write ρᵢ and ρᵤ for the full orientation matrices. Transform the comparison with both endpoints.

$$
\begin{gathered}\rho_i'=h_i\rho_i,\quad \rho_u'=h_u\rho_u,\quad P_i'=h_uP_i h_i^{-1}\\ M_i=\rho_u^{-1}P_i\rho_i\Longrightarrow M_i'=M_i\end{gathered}
$$

The factors cancel. Conversely, taking each h equal to the inverse of its endpoint frame puts both frames at the identity and leaves precisely Mᵢ. With equal nonorientation entries, two calls are equivalent under this action exactly when M₀ = M₁. Every invariant gate then ties. An unequal M merely allows a distinction.

### Test the two routes

Let R be the earlier b₁ frame. If H and J carry it to ρ₀ = H R and ρ₁ = J R, respectively, multiplication gives

$$
M_1^{-1}M_0=R^{-1}(P_1J)^{-1}(P_0H)R
$$

Agreement on the whole frame therefore removes this source of separation. A single transported vector can agree even if the frame maps differ by a rotation fixing that vector. If only one common laboratory rotation is allowed, the independent normalization above need not be available.

**The adopted fixed-frame construction changes the primitive decoration at the mark and updates connections on retained edges. With the mark at u, it neither moves an organization from b₁ to b₀ nor adds an absent bᵢu connection.**

The included code checks the synchronized implementation on a diagnostic graph. The wider pre-lock theory permits incidence change. Its comparison inputs still have to be supplied.

*Sources*  ·  Phase III.7  ·  32.380a–c  ·  Adopted scope  ·  Validator  ·  Edge set  ·  Frame replay  ·  Scope

## 8. An isolated B pair cannot split the flips

Give the two tiles distinct sites for this test. Use only the historical component in (N.7b), evaluated simultaneously on the incoming state. Its signs are binary.

Let Cᵢ denote continuity, aᵢⱼ the historical affinity, κ the inherited flux factor and L the inherited flip threshold. Use a previously allowed internal pair with equal affinities a₀₁ = a₁₀ = h. Write Eᵢ for the sum of all other admitted stress terms at bᵢ.

$$
\begin{gathered}a_{ij}=\tfrac12(1+\chi_i\chi_j\cos\theta_{ij}),\qquad S_i=\sum_j a_{ij}|C_j-C_i|\\D=h|C_1-C_0|,\quad S_i=D+E_i,\quad f_i=\mathbf1_{\{S_i>L\}}\\f_0\ne f_1\iff\min(E_0,E_1)\le L-D<\max(E_0,E_1)\end{gathered}
$$

The internal fluxes have opposite signs. Their stress contributions have the same magnitude. Subtract D from both threshold tests. Exactly one remaining stress must exceed the shifted threshold. Equality is on the no-flip side.

| Stress comparison | Flip pattern | Effect on equal initial signs |
|---|---|---|
| Both at or below L | Neither flips | The signs remain equal. |
| Both above L | Both flip | The signs remain equal. |
| Only one above L | Exactly one flips | The signs differ. A protected-sign requirement must still be checked. |

### The isolated case has E₀ = E₁ = 0

$$
C_0^++C_1^+=C_0+C_1,\qquad C_0^+-C_1^+=(1-2\kappa h)(C_0-C_1)
$$

Adding and subtracting the two simultaneous updates gives these identities. Even a nonzero directed net flux cannot make the flip decisions differ in this case. Continuity itself is absent from the four direct site fields.

ER164 provides a second check. With additional equal spokes of affinity 1 − r to u, no other B flux and Δ = C₀ − C₁, subtraction gives Δ⁺ = [1 − κ(1 − r + 2h)]Δ. An initial tie survives every such simultaneous step.

**A differential flip needs additional asymmetry under this schedule. Neither prospective bᵢ → u may be counted as prior flux merely to make its own admission possible.**

*Sources*  ·  N.7b–c  ·  Historical rule  ·  Admitted flux  ·  34.290–94  ·  Gate type

## 9. When the schedule could matter

An ordered B path specifies the sequence of its events. It does not automatically specify how a local stress calculation samples the two endpoints inside an event.

### A successive evaluation, conditional on that schedule

In the isolated model let d = |C₁ − C₀|. First update only b₁, holding b₀ fixed. If the pair remains available, recompute its affinity at fixed mismatch before updating b₀. The first flux changes the signed difference by the factor 1 − κh. Only the first sign can have flipped so far.

$$
\begin{gathered}D=hd,\quad f=\mathbf1_{\{D>L\}},\quad h'=\begin{cases}h & f=0\\1-h&f=1\end{cases}\\D'=h'|1-\kappa h|d,\qquad f'=\mathbf1_{\{D'>L\}}\end{gathered}
$$

The endpoint flips now differ exactly when min(D,D′) ≤ L < max(D,D′). Reversing which site acts first preserves those two stress values and interchanges the attribution. Equal incoming continuities leave both stresses zero. Nothing here chooses a schedule or assigns κ or L.

### What an unequal flip can transmit

Suppose the two initial historical affinities to u are independently defined and equal to a. Keep both mismatch angles fixed through the sign changes. Let fᵢ and fᵤ record the flip parities for bᵢ and u. Each ε is +1 for even parity and −1 for odd. The inherited parity formula gives

$$
\begin{gathered}a_{iu}^+=\tfrac12+\varepsilon_i\varepsilon_u(a-\tfrac12)\\ |a_{0u}^+-a_{1u}^+|=|1-2a|\mathbf1_{\{f_0\ne f_1\}}\end{gathered}
$$

A common receiver flip cannot change the magnitude of this gap. At a = ½ even a one-sided flip leaves it zero. For unequal flips the two outputs are a and 1 − a, so their positive supports differ only at a = 0 or a = 1.

**This is a statement about a historical affinity. The source does not equate its positive support to PairGate. It supplies no updated orientation or protected transport by itself.**

*Sources*  ·  Stress and parity  ·  Schedule and scope  ·  Chirality transport  ·  32.93–94

## 10. A stronger test of the earlier opening

In the ER161 comparison, two A flips opened both mixed affinities together. Can that opening split B on the next simultaneous evaluation? This trial requires those relations to be independently admitted.

Use A contrasts p, q′ > 0. On this page D = p + q′. The initial continuities at s and t are M − p and M + q′. Both B arms and u start at M. A has internal affinity one. Its spokes to u have affinity r in [0,1], the B spokes 1 − r. The mixed affinities start at zero.

Keep the ER161 opening conditions, including a threshold L ≥ D, fixed mismatches and unchanged B and u signs. After the A flips, the mixed affinities b₀t and b₁s become one. Assume these values and the updated continuities survive closure. Direct substitution gives

$$
\begin{gathered}X(x)=x-\kappa(D+rx),\quad C_s^+=M-X(p),\quad C_t^+=M+X(q')\\ C_u^+=M+\kappa r(q'-p),\qquad C_0^+=C_1^+=M\end{gathered}
$$

The internal B term still vanishes. The equal spoke contribution is W. On precisely this graph the new B stresses and a useful difference of squares are

$$
\begin{gathered}W=(1-r)|\kappa r(q'-p)|,\quad S_0^+=W+|X(q')|,\quad S_1^+=W+|X(p)|\\ X(q')^2-X(p)^2=(q'-p)D(1-\kappa r)[1-\kappa(2+r)]\end{gathered}
$$

### A bound without fitted values

Suppose κ ≥ 0 and κ[1 + r(1 − r)] ≤ 1. Then κ ≤ 1, so X increases weakly on [0,D] and lies between −κD and (1 − κ)D. Also W ≤ κr(1 − r)D. Adding this bound to either κD or (1 − κ)D gives at most D. Both stresses are therefore at most L.

**Even unequal contrasts cannot split the next B flips in this region. Outside it the exact threshold test on page 8 still applies. No value is assigned to κ, r or L.**

These are conditional successive evaluations of a comparison model. The ER161 opening is unavailable if every participating sign must be preserved. It cannot certify its own mixed incidence.

*Sources*  ·  N.7b–c  ·  Partial action  ·  R34  ·  8.5  ·  Protected data

## 11. Can another native rule decide the pair?

Two tempting shortcuts are to turn a rotation into an alignment score, or to infer a direct transition from a two-step route. Each has a precise limit.

### Even a known relative turn need not select an arm

Return to (K, K T) on page 6. Suppose the comparisons lie in SO(3), the remaining inputs agree and the gate reads a comparison only through its conjugacy class. This is a conditional angle test. Hold T fixed and change the receiver reference as follows.

$$
K'=(KT)^{-1},\qquad K'T=T^{-1}K^{-1}T
$$

A proper three-dimensional rotation has the same angle as its inverse. Conjugation preserves that angle. Thus the two angles exchange places. If both references are allowed, any split verdict reverses. If all references are allowed, a rotation through half the angle of T in the reverse sense makes the two angles equal. No particular reference is chosen for P1.

### Two steps cannot be substituted for one

The Phase II transition kernel multiplies continuity, orientation and topology factors. Even if a particular realization equates its positive support with PairGate, the two source rows are separate normalization tests.

$$
\begin{gathered}A_{ij}=\alpha_{ij}\theta_{ij}\gamma_{ij},\qquad\sum_j A_{ij}=1\\(A^2)_{b_1u}\ge A_{b_1 b_0} A_{b_0u}\quad\text{for a common nonnegative kernel}\end{gathered}
$$

The inequality follows by keeping one term of the sum in (32.511). A positive term proves a two-step contribution. It makes no assertion that the direct entry is positive or zero. A changed state would instead require compatible successive kernels and a matched intermediate object.

**A direct preference under a proved support interpretation would require a positive product for b₀u and a vanishing factor for b₁u. The B-host word supplies neither product. No equality of the kernel and PairGate is assumed.**

*Sources*  ·  Phase II algebra  ·  32.511–13  ·  Kernel validator  ·  Distinct types  ·  Composition  ·  Orientation scope

## 12. A source match can remove one arm

Assume an admitted serial B word actually leaves the same tracked organization at b₀ after closure. Suppose the two current source addresses are distinct and matter to the type of the next event.

For this one carrier the terminal binding must match the proposed source. The location tests are then m₀ = 1 and m₁ = 0. The table intersects those tests with the two compatibility bits. It does not presume that either arm has been admitted.

| (g₀, g₁) | Pass both tests | Interpretation |
|---|---|---|
| (0, 0) | Neither | The matched source fails compatibility. |
| (0, 1) | Neither | Only the unmatched source passes the gate. |
| (1, 0) | b₀ → u | Both tests distinguish the same arm. |
| (1, 1) | b₀ → u | Source matching alone removes b₁ for this carrier. |

**Even in the last row there is no automatic transfer. A compatible seed pair still needs a realized lift to the specified tile operation.**

### What makes the premise meaningful

R47 requires an available lift, the actual source and produced target, a transaction identity and ordered provenance. Check the received identity independently, preserve chirality, direction and protected residue, and keep the marked primitive address u with both tags at q.

The address test does not apply to a word ending at a bare seed, to two different carriers, or automatically to two operations on one global state. In a global state both operations might start at that state. One must prove that each operation binds the same tracked carrier to its own source tile.

Finally test the full History extension against updated Bandwidth, then take the available identity classes. A matched source can fail admission. Other events can remain. A singleton class still needs a justified completion.

*Sources*  ·  16.46–48  ·  17.9a–b  ·  17.22a  ·  R47  ·  32.93–94  ·  Native update  ·  8.3–5  ·  32.183  ·  32.194

## 13. What ER167 settles for the roadmap

The lower B seed cannot encode an exclusive vacancy move by switching its diagonal. A single seed-pair comparison cannot choose between its two occupied positions.

| Question at P1 | Disposition | Reason |
|---|---|---|
| A split in one seed call | Excluded | Substitution gives identical arguments at every stage retaining this binding. |
| A split with tile inputs | Unresolved | A current construction for the three states, both comparisons and the Boolean evaluation is missing. |
| A source match at b₀ | Conditional | It follows if B really ends there with the one tracked identity and the next event requires that address. |
| A witnessed transfer | Unresolved | The current comparison, lift, availability and protected closure must hold together. |

### ER168  /  Follow the terminal occurrence

Derive whether the native B-host operation and its R47 and R34 records leave a current, identity-bound occurrence at b₀ after re-resolution and closure. Test whether the next generator reads that occurrence as its source before evaluating b₀ → u.

If so, test the positive comparison and its lift for that source. No negative verdict for b₁ is required to continue this carrier. If closure retains only the seed or a past event, locate precisely where the current binding is lost. Keep the mark at u throughout.

**Roadmap task 1 remains open. The result narrows a local admission problem. It establishes no physical propagation, metric response or quantum-gravity completion.**

Evidence  /  Frozen r19 and GR QMO, ER161–166 and the three-audit crosswalk. The companion archive contains the editable derivation, source index, SQL records and exact checks. Finite controls illustrate scoped proofs and do not simulate a P1 history.

xApologies/MK-ULTRA   /   075e32a6f5307dc493aa98c09cd217384c6545f4

*Sources*  ·  31.32  ·  16.120–22  ·  34.1103  ·  17.32–33  ·  R34  ·  R47  ·  GR QMO
