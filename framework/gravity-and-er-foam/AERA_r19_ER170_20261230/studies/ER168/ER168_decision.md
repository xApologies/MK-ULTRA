# aera · ER168 · Terminal occurrence and source matching

29 December 2026 · Frozen r19 · Roadmap task 1 · Following ER167

The 14 sections correspond to the report pages. ER168_sources.tsv gives exact source lines and pinned links for each section. The status of each conditional calculation is limited to its stated hypotheses.

## 1. What must the next generator start from?

ER167 compared two proposed sources for a transfer to u. ER168 follows the proposed B step from b₁ to b₀ through re-resolution and closure, stopping before any transfer to u.

**Frozen r19 settles the rule for consecutive selected lifts. The next lift must start from the state the preceding lift actually reached, with its updated controls. The remaining issue is whether that state identifies the tracked occurrence at b₀.**

### Three questions, three answers

| Question | Result | Reason |
|---|---|---|
| Must the next lift use the attained state? | Yes, in the selected-lift model. | Equations (34.2052) and (34.2058) require the actual target, including the state chosen over the base step. |
| Does a B portal prove current occupancy at b₀? | Conditional. | R47 records the transport target. A current binding also needs the address and identity witness through closure. |
| Is b₀ required at this P1? | Unresolved. | The registered contact does not instantiate the B operation, its closed target and a tile-specific next source together. |

### The consequence for ER167

If the closed object is the tracked occurrence at b₀ and the next operation requires that same occurrence, the b₁ alternative fails the source test. This can happen even when both PairGate evaluations agree. An operation on a different carrier can remain available.

The strongest positive result puts the tile in the dependency context. Then a vertical closure preserves the address by definition. If the context is the whole host, that proof preserves only B. Pages 7–8 show exactly which extra information then matters.

**No P1 transfer, physical coefficient, preference or added chart is taken as given. The local P1 realization remains open on roadmap task 1.**

Frozen r19  /  GR QMO  /  Chirality Fabric  /  ER163–167. Each footer links to the evidence used on that page.

*Sources*  ·  34.2052  ·  34.2058  ·  17.9a–b  ·  Closure  ·  31.32  ·  PairGate

## 2. What has actually been supplied at P1?

Keep the original registered contact q = [A[01,0]] = [B[00,0]]. Its label N and both source tags remain intact. The primitive mark stays at u = A[01,1].

The filled lower positions are b₁ = B[10,0] and b₀ = B[01,0]. Let m denote the organization to be tracked. Write B for the proposed operation b₁ → b₀ and Iᵢ for the proposed continuation bᵢ → u. Naming this order does not produce either event.

| Source | What it supplies | Limit for this B operation |
|---|---|---|
| R01 and the byte | A null contact and two distinct filled B positions on one diagonal. | No assignment of m to either filled position follows from the pattern. |
| R17 square | Each elementary move changes one binary address coordinate. | The two B positions differ in both coordinates. Neither intermediate corner is occupied in the fixed seed. |
| R16 transfer | A scalar update on an already admissible directed edge. | Its output can change the next capacity. The scalar rule alone assigns no occupant identities. |
| R61 and R62 | An addressable tile with local relations and ordered provenance. | The candidate pipeline still needs an actual allowed path and a successful update. |

R62 records the tile object as current. Its occupied color domain has toy status and its phase is a candidate. The archive checks these fields directly, without using either as an identity token.

### Why the elementary route stops

The only two-step paths on that square go through B[00,0] or B[11,0]. Both positions are null. The partial Void map gives neither an intermediate realized state. Every nonempty side path starting at b₁ faces this same obstruction on the fixed lower support.

**This excludes an occupied side-by-side execution on the fixed square. A separately admitted diagonal, a change of support or a joint event requires its own witness.**

R17’s separate White-grid calculation gives all four positions scalar values. Its reversible transfers remain valid on that declared carrier. They do not populate this seed’s nulls.

*Sources*  ·  R01  ·  Seed lift  ·  Phase III  ·  Void  ·  R17  ·  R16  ·  R61 tiles  ·  R61 operation

## 3. The second occupant matters

A filled position already has an occupant in the assignment model of (6.67). If m moves into b₀, the fate of the earlier occupant is part of the problem.

| Assignment | b₁ | b₀ |
|---|---|---|
| Before B | m | n |
| After a conservative move | n | m |

Conditional two-site test. Letters m and n denote distinct conserved identities, not colors or weights. The address order b₁, b₀ stays fixed.

### What conservation would force

Assume the same two occupied sites, no exchange with the exterior and a bijection to the same two identities before and after closure. Write μ⁻ and μ⁺ for the assignments. The induced address map is a permutation.

$$
\sigma=(\mu^+)^{-1}\circ\mu^-,\qquad\sigma(b_1)=b_0\ \Longrightarrow\ \sigma(b_0)=b_1
$$

Only one site remains for n. On larger unchanged finite support, the same argument places b₁ → b₀ in a permutation cycle. A one-way overwrite cannot conserve two distinct occupants in this model. Equation (6.67) itself permits repeated identities, so the premise must be checked.

### A projection test using the R16 scalar

Grant a directed edge. If fixed scalar labels a and b travel with m and n, their exchange must satisfy (a − δ, b + δ) = (b, a). This forces δ = a − b, positive only if a > b. For labels in [0,1] with a > b it lies within the R16 bound min(a, 1 − b).

**On the exact R17 diagonal the two off-diagonal values are equal. A swap of identically labeled occupants would be invisible to this scalar. A scalar exchange alone cannot certify a swap of identities.**

*Sources*  ·  6.67  ·  Occurrence and occupancy  ·  R16.1–2  ·  R17 diagonal  ·  R34 scope  ·  Joint events

## 4. What R47 and R34 can prove together

For an admitted event, R47 describes the transaction. R34 describes its effect on admitted relations. Joining them requires evidence that they describe the same event in the same parent History.

### R47 records which transaction occurred

$$
p=(\mathrm{id}_p,x,\ell,y,h_p)
$$

For an operative portal, ℓ is the selected Bandwidth-available lift and y is its actual transport target. The token has a transaction identity and distinguishing provenance. It requires compatible chirality, invariant residue, sufficient Resolution and the required recursive closure. Its transaction ID alone does not certify m.

### R34 records which relations changed

$$
R_{ij}=(\mathrm{basin}_i,\mathrm{basin}_j,H_{ij},\mathrm{provenance}_{ij})
$$

Every admitted relation incident to a changed participating tile must refresh. For an admitted B relation, keep both endpoint roles, the before and after profiles, and their ordered update History. The seed lift preserves R[a,b] and R[b,a] with their histories. It does not itself realize an exchange.

Among the 36 ordered pairs of six basin labels, reversing the order changes 30 pairs and leaves six unchanged. Equal labels can hide a swap. Unequal labels can also exchange through local changes while the same occupants stay put. A signature can therefore flag a change without certifying who moved.

**To match the two records, check the transaction occurrence, its parent version, the ordered endpoint roles and a certified correspondence from those roles to the protected carrier. An incident refresh alone supplies no such correspondence.**

The R34 report distinguished all twenty forks in its stated finite test. Its claim concerns distinguishing the candidate classes tested there. R47 closes the type of the transaction. Neither count nor closure supplies a concrete P1 event.

*Sources*  ·  R47  ·  RR-010–011  ·  R34 test  ·  R34 network  ·  Profiles  ·  Ordered lift  ·  16.155–56  ·  10.1

## 5. Locate the endpoint after closure

The target named by a transport record and the state supplied to the next operation must be aligned. Equation (8.5) specifies where to make that comparison.

| Stage | Symbol | Role |
|---|---|---|
| Before B | z⁻ | Prior source |
| Transport | y | Actual target |
| Re-resolution | r | Upstream data |
| Closure | z⁺ | Next input |

$$
\begin{gathered}y=\operatorname{Transport}_B(z^-),\quad r=\operatorname{ReResolve}(y),\quad z^+=\operatorname{Close}(r)\\ H^+=H^-\star\omega\end{gathered}
$$

For one realized B operation, ω is its one-entry word. Include the updated controls and H⁺ in the next input. For several events use each update at its proper stage and append the ordered segment ω once in total. A single joint event keeps one entry and its internal path. An internal point of a joint path need not be a separate decision stage.

### Two valid ways to align the records

If an operative portal represents the complete closed update, its terminal state must agree with z⁺ in that representation. If its y describes raw transport, follow the witnessed re-resolution and closure to z⁺. An endofunctor assigning a closed state does not by itself give a permitted arrow into that state.

The QMO readout preserves exact lower-level data upstream. On that domain, adjoining a reading to y and its History has a left inverse by projection. A binding in those inputs can be recovered there. The argument neither invents one nor proves its survival as a current fact after closure.

Equation (34.2444) requires the actual intermediate portal state in the path witness and in the next map’s domain. Applying this rule here requires aligning that state with the closed B update.

**R09 can retain the word even when the visible carrier agrees. A reference into that word identifies a past event. To determine the present occupant, check the entire update through the current stage.**

*Sources*  ·  34.2444  ·  8.3–5  ·  QMO update  ·  Re-resolution  ·  Joint path  ·  R09 replay  ·  UTO-L3  ·  17.23  ·  Vertical factors

## 6. The next lift starts at the actual target

In §34.1355 the connection selects a lift of a dependency step f. Its target can differ from the result of applying the base transport alone.

$$
\lambda_B=(f,\alpha):(U,x)\to(V,y),\qquad\alpha:F(f)x\to y
$$

Use y here for the actual end of the selected lift. If B is the complete update, y is the closed state in its fiber. If additional stages intervene, first reach their actual terminal object. Call the resulting object Z⁺ = (V⁺, y⁺).

### Derivation at the next decision

Occupancy selects the realized context and state in (34.1834). Bandwidth supplies the available outgoing arrows from that object in (34.1833). By (34.2058), the next selected lift must begin at the preceding target, with the updated controls. For a candidate I the necessary test is

$$
I\in\operatorname{OutFamily}(Z^+)\Longrightarrow\operatorname{source}(I)=Z^+
$$

The arrow composition law also shows why. If the next arrow is (g, β) out of (V,y), its fiber map starts at F(g)y. Only then does the displayed composite have matching types.

$$
(g,\beta)\circ(f,\alpha)=(g\circ f,\beta\circ F(g)(\alpha))
$$

Replacing y by F(f)x discards the selected comparison α unless the required identification is certified. Apply the rule to consecutive lifts, with any intervening operations included at the proper stage. A physically operative family may restrict the formal arrows further.

**This is a genuine pre-transfer requirement. It can enforce a source through the domain of an arrow without a separate lookup of the last History entry. The type of Z⁺ now determines what that requirement protects.**

For a distributed state, Z⁺ may be an entire compatible family. The effect of this distinction is tested on page 7.

*Sources*  ·  34.1822–27  ·  34.1833–34  ·  34.2051–54  ·  34.2058  ·  31.4  ·  10.29–31  ·  17.9a–b

## 7. Does the endpoint include b₀?

The same source requirement has different consequences depending on where the tile address lives in the native state. The original contact does not choose among these realizations.

| Realized object | What vertical closure fixes | What must still be checked |
|---|---|---|
| Tile context | V₀, the distinct context for b₀. | The organization at V₀ is still m with the required lineage. |
| Host context | B, the whole host. | An internal location field must still identify b₀. |
| Distributed state | The base context of the family. | The b₀ restriction, its occupant and its compatible overlap witnesses. |

### Positive result when the tile is the context

Assume the selected transport really ends over V₀, the re-read keeps that context, and closure is vertical there. Let r be the fiber state after the read. Require the identity projection to classify the protected identity and the witness transport to connect back to m.

$$
\operatorname{Cl}(V_0,r)=(V_0,r'),\qquad q_{V_0}(r')=q_{V_0}(r)
$$

The first equality keeps the address and the second keeps the declared identity class. With the independent receiving witness and retained occurrence binding, the current source is over b₀. If V₁ is a distinct source context for b₁, an arrow starting there cannot be the next lift from this object. No unequal PairGate bits are needed.

**Vertical closure preserves the context that was actually supplied. An identity projection alone does not distinguish two occurrences of one identity. A horizontal closure may even change the context.**

For an operation on a whole host, I₀ and I₁ can have exactly the same global source. An additional domain condition must bind m to the indicated local occurrence. For a distributed state, use the actual restriction maps and compatible History at the overlap.

*Sources*  ·  Identity projection  ·  Occupancy and readout  ·  34.1842–44  ·  34.1649–50  ·  34.2109  ·  Ancestry  ·  6.67

## 8. What idempotence can guarantee

Here is an exact way to test a proposed set of protected fields. Apply it to closure after the intended B transport has already occurred.

Let d(z) collect the data guaranteed unchanged by closure. Let L(z) report the present binding of the tracked occurrence, distinguishing absence, ambiguity and a specific address. In the comparison class of all state maps C with C² = C and d ∘ C = d, the following are equivalent.

$$
\begin{gathered}L\circ C=L\quad\text{for every such } C\\ \Longleftrightarrow\quad d(z)=d(w)\Rightarrow L(z)=L(w)\quad\text{for all }z,w\end{gathered}
$$

### Proof

If the answer is constant for each d value, z and C(z) give the same answer. Conversely, take z and w with equal d but different answers. Send z to w and fix every other state. Applying this map twice has the same effect as applying it once. It preserves d and changes the answer at z.

### A two-state control with one common B host

Let z₀ and z₁ have the same protected carrier class, external mark and retained prefix. Their internal placements differ. This tests a contract that leaves current placement out of d and permits both states. Include no certified location in the common prefix that already decides the question.

| Closure on {z₀,z₁} | Images of z₀, z₁ | Preserves location? |
|---|---|---|
| Identity | z₀, z₁ | Yes for both. |
| Retract to z₀ | z₀, z₀ | Only at z₀. |
| Retract to z₁ | z₁, z₁ | Only at z₁. |

**These are the three idempotent maps on two states. They show the limit of the assumptions. For an actual restricted closure it suffices to check L(Cz) = L(z) on the attained inputs.**

The example also works as a vertical functor on a discrete two-object fiber over one context. That construction asserts no operative arrow between its objects. A stronger contract may exclude the retractions.

*Sources*  ·  Definition I2  ·  Closure functor  ·  10.24–25  ·  R11.6  ·  Distributed witness  ·  Question scope

## 9. Why a graph path can join the wrong source

The Prime construction retains occurrence addresses even when two occurrences share a realized vertex. This separates what a record preserves from what a graph comparison checks.

Let t be the terminal occurrence and sᵢ a proposed source. Write ν for the declared vertex realization. Definition D5 matches realized vertices. The full occurrence test can be finer.

$$
\text{Graph match}\quad\nu(t)=\nu(s_i)\qquad \text{Exact match}\quad t=s_i
$$

If t is the current b₀ occurrence and the two source tokens are b₀ and b₁ themselves, the vertex test rejects b₁ exactly when their vertices differ. If the vertices coincide, the projected B edge is a loop. It can follow itself in the graph although literal b₁ → b₀ cannot repeat immediately for the same occurrence.

### Exact criterion for a family of comparisons

At a vertex v, let Tᵥ be the set of attained targets and Sᵥ the set of candidate sources. Suppose all pairs there are compared. Write J for the accepted occurrence-level interface, including any justified changes of representative. Graph matching never admits a false source match exactly when

$$
T_v\times S_v\subseteq J\qquad\text{for every }v
$$

The left side lists exactly the pairs admitted by vertex matching. For literal equality, whenever both sets are nonempty they must be the same singleton. Fix one element of either side and compare it to every element of the other. If controls restrict the comparisons, test only the pairs actually compared.

**Lemma L5 permits expansion at a representative over the last vertex. Its new child can be attached to that vertex. Such a child needs a witnessed link to the actual arrival if it is to continue m. An inherited identity alone does not supply that link.**

This is a test of possible graph presentations. R01 itself identifies only the two nulls. The argument does not merge its occupied positions.

*Sources*  ·  P1A  ·  P6  ·  D4–5  ·  A4R  ·  L5–7  ·  Prime QMO  ·  QMO lemmas  ·  10.141–42

## 10. The closed representative must be the arrival

The corridor sector of r19 makes the strongest relevant demand. The same lift and inherited trajectory must supply the actual closed representative that passes the target test.

### A point is only part of an address

Section 34.235 keeps the projection domain, point, inherited state, chirality, residue, Resolution, Bandwidth and recursive order. A source lift projecting to the right point checks only one part. For a full request, §34.266 requires all eight comparisons and one witness meeting all nine corridor conditions.

Let p₁ and p₀ represent the two B occurrences in a declared point model. Let L select the starting representative, P transport it and Π project at the destination. The required end and point tests are

$$
r_{\mathrm{closed}}=P(L(p_1)),\qquad \Pi(r_{\mathrm{closed}})=p_0
$$

The first equality requires the model’s representative of the closed state to be the delivered boundary state. Section 34.262 then requires the next leg to start at that arrival, or at an admissible change of representative preserving the required data, History and onward transport.

**If the two addresses are distinct and every allowed change stays over p₀, a source over p₁ cannot substitute. A region containing both points cannot distinguish them by membership alone.**

### Applicability at P1

The Time-Space QMO candidate also matches full Address objects and composes chirality and identity witnesses. Its S³ address and the r19 corridor projection use different layouts. The local R47 token has its own type. None of these identifications follows from a matching subscript.

To invoke the corridor result, exhibit the tile-to-address realization, the transport and the common closure witness. In particular, no smooth corridor or extra chart is inferred from the two occupied B tiles.

*Sources*  ·  Address and lift  ·  Protection  ·  Target closure  ·  Join  ·  Existence  ·  Address  ·  Portal  ·  TR-1

## 11. Can the records answer the current question?

An identity certificate must join the same two states whose transfer is asserted. A statement that each endpoint has some valid identity is insufficient.

### Follow one occurrence through every required stage

Use a certificate for m at the source. Compose its witness transports along the actual B path and any required changes at re-resolution and closure. Match the intermediate witness fibers. Compare the result with the independent receiving witness at the current b₀ occurrence.

$$
\begin{gathered}T_{\rm Id}(w)=T_{\rm Id}(e_n)\cdots T_{\rm Id}(e_1)\\ T_{\rm Id}(w)W_{\rm start}\sim W_{\rm received}(b_0)\end{gathered}
$$

Equation (10.22) gives the product under its composition hypotheses. Induction preserves identity at each certified prefix. Protect the stipulated chirality, carried direction and invariant residue. Keep the primitive mark u fixed, the two source tags and N at q. A later return to the original identity class cannot repair a failed prefix.

### Test the view available before transfer

Let V contain the permitted data at the next decision, including any allowed parent lookups. Let F give the current binding verdict for m, with a missing comparison kept distinct from a rejection. An exact decoder exists on attained inputs just when

$$
V(z)=V(z')\Longrightarrow F(z)=F(z')
$$

A decoder gives the implication. Conversely, give each attained view the answer shared by all states producing it. A retained occurrence reference suffices if it resolves to the current version and the intervening updates are certified. Different provenance roots are unnecessary when a smaller witness already separates the answers.

**An occurrence-specific source can enforce the match directly. A restricted local reader needs the test above. Having sufficient information proves a read is possible. The declared generator domain determines whether the read is required.**

*Sources*  ·  10.21–23  ·  Witness chain  ·  QMO identity  ·  32.93–94  ·  17.6a–b  ·  Memory  ·  L24  ·  Witness separation

## 12. A smaller record can settle the source

Return to the two-site conservation hypothesis on page 3. It gives an exact way to use ordered records when we know how each step acts on the two identities.

Start with m at b₁ and n at b₀. At each certified change of assignment let ε = 0 for unchanged placement and ε = 1 for an exchange. Match the R47 transaction to its R34 effects by occurrence and version. Count each action once, however many relations it refreshes. Include any change of placement during closure.

$$
\begin{gathered}P(w)=\sum_j\varepsilon_j\bmod 2,\qquad P(v\star w)=P(v)\oplus P(w)\\ m\text{ ends at }b_0\Longleftrightarrow P(w)=1\end{gathered}
$$

There are just two permutations of these slots. An exchange toggles the current slot and doing it twice restores it. This proves the formula by induction. It also proves that parity suffices for this one location question when the initial binding and the certified interpretation are fixed.

| After arrival at b₀ | Terminal location | Stayed at b₀ throughout? |
|---|---|---|
| No further exchange | b₀ | Yes, at every certified stage. |
| Odd number | b₁ | No. |
| Positive even number | b₀ | No. A later return hides a departure. |

### What if the records leave some actions uncertain?

Take the nonempty family of complete compatible interpretations of the same record. The final location is determined exactly when every interpretation has the same parity. For example, two unknown actions constrained to be identical have even total parity. One freely switchable action defeats the inference.

**A portal count is not an exchange count. R47 and R34 supply no automatic exchange flag. The formula compresses a certified placement history for one question and leaves the original History and identity evidence intact.**

This result concerns the declared stages. A joint path needs its own internal witness before any claim about its intermediate placements. Repeated identities and changing support require a different test.

*Sources*  ·  6.67  ·  Joint path  ·  Prefix persistence  ·  17.6a–b  ·  Witness discrimination  ·  R34  ·  R09

## 13. How to check a candidate transfer

The first test asks which operation starts at the current object. The second asks whether that operation is admitted. Neither test uses the future result of a transfer to u.

### Require the same evidence throughout

Let Ω be all complete interpretations consistent with the permitted records of the prefix. For each interpretation ω, form M(ω), the set of B arms whose current source binding matches m, including any admitted representative changes. This is a test of evidence. All bindings must be evaluated before transfer.

$$
b_0\text{ alone required}\Longleftrightarrow\Omega\ne\varnothing\text{ and }M(\omega)=\{0\}\text{ for every }\omega\in\Omega
$$

This tests a unique matching arm among the two. It does not require a unique microstate. If the evidence allows a missing binding or another source, it cannot certify this answer. If Ω is empty, there is no consistent witness.

| Possible matched sets | Verdict | Reason |
|---|---|---|
| Only {0} | b₀ is required. | Every witness agrees. |
| {0} or {1} | Unresolved. | The view merges different sources. |
| Only {0, 1} | Both can match. | The binding fails to single out one arm. |
| Only the empty set | Neither matches. | The source test fails in each supported case. |

### Then apply the remaining native conditions

Check the requested incidence and lift at the current state. Require the event in the candidate family and the extended word H⁺ ⋆ I₀ in the updated Bandwidth language. Test the full family, including other competitors, under (8.4). A singleton class requires a justified representative or a result independent of that choice.

**A rule that accepts I₀ at one state and rejects it at another cannot faithfully use a representation that merges those two states. Even a one-step difference in availability is enough to prove that loss.**

*Sources*  ·  8.3–5  ·  17.22a  ·  17.33  ·  R43  ·  Future equivalence  ·  A9–18  ·  Fine state  ·  34.2444

## 14. Where the derivation stops

The source rule is established. The native realization of the B step remains unresolved. The missing fact is which occupied object the rule receives after closure.

| Claim | Status | Evidence needed or obtained |
|---|---|---|
| The next selected lift starts at the attained object. | Established within the model. | The connection uses the actual target and updated controls. |
| The B step carries m from b₁ to b₀. | Unresolved at P1. | Identify the operative lift and its source, destination and occupant records. |
| The binding survives closure. | Conditional. | Vertical closure over the tile keeps its context. Identity and lineage need witnesses. A host needs a local binding. |
| Only b₀ matches for m. | Conditional. | The source type or a proved requirement must distinguish b₀ from b₁. |
| The transfer to u occurs. | Unresolved. | Show positive compatibility, availability, realization and protected transport. |

### ER169  /  Identify the object selected by Occupancy

Derive whether the registered B seed and any admitted R34 boundary realize b₀ and b₁ as distinct dependency contexts, as internal occurrences in one B state, or as restrictions of a distributed state. Determine which assignment the operative lift uses and what it does to the prior occupant of b₀.

Use the inherited context map, occurrence endpoints and witness restrictions to test this. If a current tile assignment is supplied, follow the closed representative directly. If only a shared host is supplied, test its internal source requirement before invoking PairGate.

**Roadmap task 1 remains open. No coefficient, tie-break or physical transfer has been introduced. Frozen r19 is unchanged.**

Source baseline   /   xApologies/MK-ULTRA   /   075e32a6f5307dc493aa98c09cd217384c6545f4

*Sources*  ·  Realized object  ·  34.1840  ·  Actual target  ·  Restriction  ·  Occupancy gluing  ·  31.32  ·  R47 scope  ·  R61
