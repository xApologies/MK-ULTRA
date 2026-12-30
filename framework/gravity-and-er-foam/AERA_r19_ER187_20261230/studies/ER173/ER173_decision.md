# aera · ER173 · R3 memory and R4 ancestry

30 December 2026 · Frozen r19 · Roadmap task 1 · Following ER172

Each section corresponds to one page of the report. The linked source ranges are indexed in ER173_sources.tsv. Equations without source numbers are deductions or diagnostic notation used here.

## 1. Which B visit can reach the decision at u?

ER172 showed how to number visits in a retained sequence. ER173 asks whether the native rules preserve the sequence or a direct transaction reference, and whether u can use either one before leaving.

**R4 is required to preserve incoming ancestry. The specified minimum protects the source manifold and its chirality. The records examined do not show that the particular B transaction reaches that register or that u can read it before departure.**

### The strongest result follows from the full History

When an update consumes the witnessed parent word, its provenance must include that input. Following the actual append records back to the beginning then recovers every earlier B visit. This proof does not require a second list of visits in R3.

| Question | What follows | What remains open at P1 |
|---|---|---|
| R3 memory | R3 retains recurring interaction context and a recoverable reference to the source. | The exchange record has to identify a completed B visit or lead back to its witness. |
| R4 ancestry | A verified recovery of the incoming register carries every distinction protected by that recovery. | The contract does not identify the register with the full ordered parent word. |
| Before departure | A full authorized History view can preserve details lost in a shell projection. | The actual boundary incidence, History assignment and permission to use that evidence at u. |

### A check against the archived runs

In the control with the pair input disabled, R3 memory is positive in all three cycles. R4 produces no pair candidate. This is direct evidence against using positive memory as a certificate of a completed visit in that model.

**Roadmap task 1 remains open. This study introduces no coefficient, clock, threshold or preference for one B arm. The frozen r19 paper is unchanged.**

*Sources*  ·  R3  ·  N.22  ·  R4 register  ·  Provenance  ·  Append  ·  Incidence  ·  Pair control

## 2. Fix the transaction and the decision first

The marked primitive address and the two filled B positions come from the inherited contact. A source manifold can persist through several visits, so its name is only part of the evidence.

    q = [A[01,0]] = [B[00,0]]       label(q) = N       u = A[01,1]
    b₀ = B[01,0]       b₁ = B[10,0]       p = (idₚ, x, ℓ, y, hₚ)

Keep both registered tags at q and the Fusion witness. As in ER170–172, follow the resident n at b₀ and m at b₁ conditionally on their identity witnesses. The shared null does not supply those identities. The Closure database gives ordered Resolution profiles. R62 leaves the specific tile closure open.

### What qualifies for the count

Fix a parent lineage and one directed B role c, including its marked source. Admit a use only with the selected Bandwidth-available lift, sufficient Resolution, compatible chirality, preserved residue, recursive closure and actual transport target. Check completion separately. A recorded attempt may have failed.

| Evidence sought | Direct reference | Ordered visits |
|---|---|---|
| What to recover | A reference that resolves to the exact parent use, its R47 token and role. | All completed earlier uses of c in their original order, with recoverable witnesses. |
| What to guard | Reusing an ID, applying the same event twice, or losing the internal role of a joint path. | Skipping a visit, duplicating a crossing recorded in two layers, or counting both B arms as one role. |

Evaluate the decision on the state reached after re-resolution and closure of the incoming event, before the outgoing generator acts. The current departure cannot supply its own prior record.

**A single joint path gets one append. A B role inside it is recovered from the joint witness. No b₀-to-u path or repeated use is assumed to be physically realized.**

*Sources*  ·  R01  ·  Seed  ·  R47  ·  Joint event  ·  Completion  ·  Event identity  ·  8.5  ·  Attempts  ·  LayerLog

## 3. What R3 is required to remember

R2 records controlled exchange. R3 checks whether interaction recurs coherently and whether the source remains recoverable. The active Pipeline 2 specification gives a concrete way to test the scope of this memory.

| Record | Fields relevant to ER173 | Limit of the inference |
|---|---|---|
| Coupling class | Pair identity, topology classes, symmetry, persistence and cycle count. | A pair can recur in more than one role. A cycle can contain no completed use of c. |
| Continuity transfer | Exchange direction, symmetry, occupancy transfer and closure integrity. | Direction can distinguish arms if the input resolves them. Repeated uses can share direction. |
| Corridor and shell memory | The corridor record includes multi-cycle retention. Shell sharing records saturation and overlap. | The two are scoped to different topology classes. Neither field has a declared decoder for B visits. |
| Composite candidate | Candidate identity and a map of substructure identities. | R5 writes this separate record. It cannot be presumed available to R3 in the same pass. |

### What changed between the two documented versions

The six Phase 3 register definitions, including environmental arbitration, match across versions 0.3 and 0.4. The comparison covers all 35 named fields. The five original R3 actions also match. The R4 role changes from a preliminary probe to explicit corridor formation. This study uses version 0.4 for R4. Version 0.4 adds explicit ordering requirements and a pre-R4 ecology state.

R3 may write coupling memory while guarding source identity. The added state may carry richer evidence. Its name and the field lists alone specify no link from a particular R47 use to a retrievable transaction or to an ordered list of every use.

**R3 must preserve a reference to the source. The test for a specific visit is whether that reference resolves to its actual transaction.**

*Sources*  ·  R2–3  ·  v0.3 registers  ·  v0.3 roles  ·  v0.4 registers  ·  R2–3 actions  ·  Exposure  ·  Recovery

## 4. Ancestry enters R4 and must survive

The R4 domain sheet names the incoming manifold ancestry register and explicitly requires a preserved register on output. The operator description ties ancestry to original manifold identity.

    CorridorOut = CorrMove(In₃, χ_read, LocalAccess, RecoverAnc)
    UCM      PossibilitySet = R4(M, ER, χ, A, W, H)

Equation (N.22) and the Universal Coupling Mechanism both provide an ancestry input. H is ancestry History. The incoming R3 state and recoverable ancestry are separate arguments in r19. The ancestry register can therefore be checked separately from the R3 memory fields.

### Six specified products and five explicit outputs

The phase specification requires an ancestry map alongside candidates, alignment, strain, overlap and Bandwidth preload. The reference code passes state.ancestry to the candidate builder. Its output call names the other five products. R5 and R6 consult state.ancestry again.

Implicit forwarding is consistent with these calls. The reference functions do not implement the state update that would prove it. The ordered transformation trace is an R5 product. To use an earlier pass’s trace, verify its retention across the return to R0.

### What a verified preservation rule would prove

    A₃ = incoming register       A₄ = retained ancestry output
    D(A₄) ≈ A₃       and       F constant on ≈    ⇒    F(D(A₄)) = F(A₃)

Here A₃ labels the register at R4 entry, regardless of where it was written. D is its verified recovery and F the question asked. This equation follows by substitution. It transmits a transaction reference if that reference is recoverable and protected. If the comparison preserves only source identity, two visits with the same identity can still agree.

**The specification is stronger than the explicit return fields in the pseudocode. An omitted keyword establishes neither deletion nor automatic forwarding.**

*Sources*  ·  N.22  ·  H  ·  UCM  ·  Domain  ·  Products  ·  Phase 4  ·  R4  ·  Calls  ·  R5 trace  ·  Recovery

## 5. When the parent record carries every visit

Frozen r19 supplies a route that does not depend on measuring recurrence strength. Use the actual provenance of the History input and the ordered append operation.

### Start with the full record

The Unified Transduction Object separates ordered History, provenance, capacity, classifier and identity witnesses. Under UTO-L1 an admitted view retains a reference to its History state. UTO-L2 and L3 preserve earlier provenance and append the successfully transported path.

    Hᵢ = Hᵢ₋₁ ⋆ aᵢ       for each admitted completed append
    Premises(Hᵢ) include Hᵢ₋₁ and the witnessed occurrence aᵢ.

The second line means the actual construction can be followed back through its inputs. One may instead decode a lossless parent word directly. Assume in either case that the scope, order, completion status and internal role of each use are recoverable.

### Follow the input, one append at a time

Let Y be an R3 or R4 update that consumes Hₖ. Section 10.78 requires its provenance to include this input. In the finite premise model, closing the premises of Y therefore reaches Hₖ. The final append yields aₖ and Hₖ₋₁. Repeating reaches every aᵢ down to the start of this recorded segment.

Read the occurrences in original order and retain exactly the completed B roles. This recovers all earlier visits within the segment. If H₀ contains earlier uses, its record must be decoded as well. The construction follows the actual data dependencies. Chronology alone supplies no such links.

**This proves retention in the full resolvable provenance under the stated hypotheses. If only an identity summary is consumed, the immediate obligation concerns that summary. Its own derivation may still lead to the parent, subject to the same checks.**

Recovery of a list and choosing which entry supplied u are separate. A binding to the incoming action is still required even with a complete list.

*Sources*  ·  A10–A18  ·  10.20  ·  10.147  ·  10.148  ·  17.9a–b  ·  27.83–84  ·  UTO-L1–3  ·  Genesis

## 6. Exactly when earlier visits are compulsory

A restriction may retain an event and all its required premises. Does it then have to contain the earlier B visits too? For fixed dependencies, the answer reduces to adjacent pairs of visits.

Let e₁, …, eₘ be distinct completed occurrences of the same B role in one ordered lineage. In the finite premise model of (10.147), let C(S) add every required premise repeatedly until no new premise appears. A record set A is closed when C(A) = A.

    For every closed A, its intersection with the B visits is a prefix
    ⇔    eᵢ ∈ C({eᵢ₊₁})   for every i from 1 to m − 1.

### Proof in both directions

Suppose the right side holds. Any closed A containing eⱼ contains every premise of eⱼ, including eⱼ₋₁ when j exceeds one. Repeat to reach the first visit. Thus the intersection with the B visits is an initial segment, possibly empty.

Conversely, if the test fails at i, take A = C({eᵢ₊₁}). This closed set contains the later visit and omits its predecessor. Its B visits cannot be a prefix. This proves necessity for the family of all closed sets.

For example, suppose two visits each require only the same host record h. Then {h, e₂} is closed even though it omits e₁. If e₂ also requires the completed append of e₁, the omission is impossible.

| Application | What must be verified | What follows |
|---|---|---|
| Actual register | It is closed under those dependencies and retains the target use. | It contains the earlier uses if the adjacent tests pass. Recovering order still requires their order records. |
| Only some closed sets are realizable | Test the actual allowed sets or derive that the least closures are realizable. | A failed universal test alone supplies no physical counterexample at P1. |

**Chronological succession is insufficient. Even a correctly closed register can skip an earlier visit if the later event needs only a common source. For alternative witnesses test each admitted choice unless least closure is justified.**

*Sources*  ·  Finite closure  ·  Typed paths  ·  12.296  ·  D10  ·  34.702  ·  Trace order  ·  Premises

## 7. Can a cycle count supply the missing order?

The coupling-class register has a cycle count. Even if it counts completed passes exactly, a pass and a completed visit to one particular B role have different definitions.

### A necessary and sufficient test for the raw count

Index successive observation points by k in one lineage. Write Cₖ for a candidate counter and Nₖ for the cumulative number of completed uses of c. Let vᵢ count the witnessed uses since the preceding observation. These symbols describe a comparison of records. They add no counter to the theory.

    Nₖ = N₀ + v₁ + ⋯ + vₖ
    Cₖ = Nₖ at every observation   ⇔   C₀ = N₀ and Cᵢ − Cᵢ₋₁ = vᵢ for all i.

Subtract consecutive equalities for necessity. Sum the increments for sufficiency. If the counter advances once per pass, it agrees at every pass precisely when each pass contains one completed visit of the designated role and the starting values agree.

| Logical example | Uses per pass | Totals after each pass | Count 1 then 2 |
|---|---|---|---|
| One each time | 1, 1 | 1, 2 | Matches both |
| Delayed uses | 0, 2 | 0, 2 | Final match only |
| No use | 0, 0 | 0, 0 | Matches neither |

These are counting examples. They make no assertion about how many transfers P1 admits per pass. R2 allows a stable noninteracting branch in r19. The more specific nonzero exchange metric in the pipeline would still have to be linked to this role and to R47 completion.

The GR QMO checkpoint on complete History makes the same point for edge coverage. Recording that a directed edge was used need not preserve how often it was used or in which context.

**Even a correct total recovers no transaction by itself. For the two-observation route, check the lineage, the single increment, the witness and the rule binding the new entry to the decision. A direct reference can bypass the counter.**

*Sources*  ·  Cycle count  ·  R2 metric  ·  Exposure depth  ·  No exchange  ·  Parallel uses  ·  Walks  ·  Edge sets  ·  Memory

## 8. What the R3 memory update can encode

Two repository implementations expose the same R3 assignment. We can determine its explicit inputs algebraically without assigning any physical strength or tuning the model.

    M′ = (1 − λ) M + λ S       recorded scalar = mean(M′)
    M = incoming corridor memory       S = R1 surface

Here λ names the existing T3 corridor-memory setting in the reconstructed runner and E050. The runner calls its Pipeline 1 configuration P1. That variable is unrelated to the Genesis contact named P1 in this investigation.

### A field can retain information without naming an event

At fixed S and λ, subtract two evaluations. Given the updated field, surface and λ different from one, inversion in exact arithmetic recovers the incoming field.

    ΔM′ = (1 − λ) ΔM        M = (M′ − λ S) / (1 − λ)   when λ ≠ 1

This inversion concerns the field. It does not invert the recorded mean to obtain the full field. At equal incoming M and S, changing only an unconsumed transaction reference leaves M′ unchanged for every λ. The formula can distinguish references only through differences encoded in its inputs.

### Trace the R4 read

R1 computes S before R2 exchange. R3 writes memory before the candidate gate. R4 uses the pair source, S and a context formed from environmental admissibility and the normalized sum of adjacency and corridor memory. The candidate calculation does not query the separate cycle ledger.

Later survival can imprint the environment and R7 can relax it. Two different decisions can therefore change the next cycle. Equal fields at the R3 write need not stay equal in the next cycle.

**This establishes a limit on the explicit field calculation. It leaves room for a separately preserved ancestry register or History witness.**

*Sources*  ·  Surface  ·  R2–4  ·  Output  ·  E050 R1  ·  Memory  ·  Gate  ·  Later write  ·  Runtime scope

## 9. Memory, survival and depth can disagree

Two comparisons use the archived outputs directly. The first checks whether positive memory certifies a corridor. The second asks how precisely a later observer can recover the number of prior writes.

### Three cycles with and without the hydrogen pair input

| Run | R3 mean positive | R4 candidate mean positive | R6 survival | R7 B identity flag |
|---|---|---|---|---|
| Primary | 3 of 3 | 3 of 3 | 3 of 3 | 3 of 3 |
| Pair disabled | 3 of 3 | 0 of 3 | 0 of 3 | 3 of 3 |

Both runs record gross exchange in both directions. With the pair input disabled, the R3 mean is higher in every cycle even though the R4 pair candidate is zero. The R7 identity indicators are written as constants in the runner. They carry no visit index. The control changes the input during T. Earlier fields may differ.

The separate reverse audit recovers the two hydrogen sources using retained ancestry, ordered records and an earlier state. That is useful evidence for source recovery with those inputs. It does not reconstruct a B visit from R3 memory alone.

### Seventeen environment states in E043–E046

One write uses a fresh pair, one T traversal and three R cycles, passing the environment forward. In the archived topographic classification, depths 6 through 16 share a class. This merges 55 of the 136 distinct depth pairs.

The second test uses seven probe readings at each depth. Comparing all 119 printed normalized distances to the final reference E₁₆ separates all 136 pairs, even across the seven views. This comparison uses a late reference. Earlier access to that reference at u is unproved.

**These controls separate three quantities that could otherwise be confused. A write depth, a surviving corridor and a particular completed use of B each require their own evidence.**

*Sources*  ·  Primary  ·  Control  ·  Gates  ·  Ablation  ·  Reverse  ·  E043  ·  E044  ·  Classes  ·  Metric  ·  Probes

## 10. Does the marked address reach a boundary?

Calling u a primitive address does not establish an observer there. The first boundary question is whether the persistent state carrying that mark is related to an admitted boundary representative.

    Xᵤ ∈ PersLocus       b ∈ PersBoundary       (Xᵤ, b) ∈ I_R
    I_R denotes the Resolution-dependent incidence in (34.31).

The relation is between a persistent state and a boundary point. The mark u identifies part of the state under study. Equation (34.31) does not require the marked state itself to be the boundary point, or give it a unique representative.

### Test the topology before using a readout

In the relative-topology construction, every neighborhood of a boundary point must meet both the persistent locus and its complement. If all states persist, the complement is empty. If the ambient topology is discrete, singleton neighborhoods make every boundary empty. Neither assumption is made for P1.

The GR QMO boundary model assumes a smooth boundary and a projection onto a target manifold. Surjectivity gives a preimage for a specified target point. It supplies no identification of this Genesis mark with that point and no choice of its History.

### Separate the two possible readings

    ShellRead_R(b) = ResRead_R(ShellProj(b))
    History value = HistRead_R([h_b])

A fixed ShellProj that merges two visits gives identical shell readings at every downstream Resolution using that projection. A separately authorized History value can distinguish them if the assigned classes and readout preserve the difference. Where the class assignment permits several choices, check choice independence.

**The candidate local shell record in (34.982) includes ancestry. The associated environment readout presupposes persistence. Neither construction specifies the P1 transaction at u.**

*Sources*  ·  34.31  ·  Incidence  ·  Locus  ·  Boundary  ·  GR QMO  ·  Projection  ·  1.67–70  ·  30.44  ·  34.982  ·  34.994  ·  Address

## 11. What the next generator may use

Use the attained state after closure. In the extended shell proposal, (34.1042) passes the preceding output pair to the next step, even when the received record differs from the resident one.

    incoming result at u = (LocalShellRecᵒᵘᵗ, HistLogᵒᵘᵗ)
    next event ∈ HistPresGen(X⁺, HistKeep⁺)     when admitted

Equation (17.33) permits the updated History to constrain the next event. Equation (34.2075) can also use the updated log, environment and Bandwidth. A correspondence is needed between these ledgers. An operation may depend on data beyond the local observer’s permission.

### A test confined to the decision at u

Let V be the data actually readable before the choice, F the visit bound to this decision, and G the admitted departure family under the same scope. Compare only admissible cases X and Y. Include definedness when comparing answers.

    Visit recoverable from V     ⇔   V(X) = V(Y)  ⇒  F(X) = F(Y)
    Permission determined by V  ⇔   V(X) = V(Y)  ⇒  G(X) = G(Y)

For each question, a reader must give equal answers to equal inputs. Conversely, the implication lets us use the common answer for each attained input. A permission is distinct from selecting a lift. An unresolved assignment leaves the test open. An empty departure family is a definite answer.

If the inherited law permits additional local observations, compare what can be read while still at u. On a finite deterministic model, §33.156 refines observation classes by enabledness and successor class for such reads when those outcomes are visible. No new probe is assumed here.

**A later departure that reveals the visit cannot justify its own earlier selection. If both visits give the same permitted departures, the family may be known even while the visit remains unidentified.**

*Sources*  ·  34.1040–44  ·  17.33  ·  34.2075  ·  Attained state  ·  10.146  ·  17.26  ·  Local reads  ·  Domains  ·  Authority

## 12. Where to look for the first usable reference

There are two possible routes through the inherited framework. Either would settle the occurrence question if the relevant evidence becomes available before the outgoing action.

| Route | What would establish it | What the audit found |
|---|---|---|
| Direct parent transaction | The source reference resolves to the completed use of c, its internal role and its witness. R4 preserves that reference. | The domain contract requires ancestry preservation. Its stated identity test can pass for different uses of the same role. |
| All earlier B visits | A recoverable ordered word or closed dependency record contains the use and its required predecessors. | The full append chain is sufficient. The R3 register definitions do not establish those dependencies at P1. |
| Access at u | A boundary assignment and permitted read recover the bound visit before departure. | The candidate shell update forwards a History component. The actual binding and legal local read remain open. |

In the separate R3 and R4 archive the ancestry list grows from 12 to 13 stage names. The new entry names R4. This records a stage change without identifying a B transaction.

### Test these conditions on the same realization

Keep n at b₀ and m at b₁ identifiable through the required prefixes. Compare transported chirality and invariant residue with the receiving witnesses. Preserve the null, Fusion tags, primitive mark and parent order. A later match of host names alone would miss a change in the bound visit.

### ER174  /  Follow the source reference from R0

Derive whether R0’s pre-exposure reference and the R2 exchange record retain an occurrence-level link to the completed parent append. Check whether R3 and R4 inherit that link and whether the corresponding History-bearing view at u is admitted before departure.

**The first missing input is the actual reference used in this pass. Neither a physical transfer through P1 nor a metric response has been derived. No preferred path or numerical coefficient was introduced.**

*Sources*  ·  R0–1  ·  R0 reference  ·  R2–3  ·  R4  ·  View  ·  Receiver  ·  Prefixes  ·  GR QMO  ·  Recovery  ·  R3 archive  ·  R4 archive
