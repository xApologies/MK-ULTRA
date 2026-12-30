# aera · ER172 · LayerLog and repeated corridor visits

30 December 2026 · Frozen r19 · Roadmap task 1 · Following ER171

Each section corresponds to one page of the report. The linked source ranges are indexed in ER172_sources.tsv. Equations without source numbers are deductions or diagnostic notation used here.

## 1. Can u tell which B visit it received?

Suppose a corridor is used twice. The full parent History can tell the visits apart. ER172 asks what survives when the next operation reads that History at the marked address u.

**A full parent record can identify both visits by their positions and witnesses. R4 accepts ancestry History. The sources examined leave open whether that input carries this B occurrence and which visit the permitted read at u identifies.**

### Four questions with different answers

| Question | What the sources give | Decision for the P1 contact |
|---|---|---|
| Was B recorded? | Successful transport appends its path. A full LayerLog preserves the original order. | Conditional on an admitted, completed B event and its full record. |
| Did R4 inherit it? | R4 receives recoverable ancestry. Its candidate builder takes that register as an argument. | The mapping from this closed parent record into the register is unresolved. |
| Can u identify it? | HistRead acts on a persistent History class. The class and the right to read it must be supplied. | Two visits in one ledger may give the same local input. No identifying read is exhibited. |
| Does it change the next lift? | Equation (34.2075) can use the updated log alongside the new environment and Bandwidth. | The candidate rule leaves its response to the two visits unspecified. |

### A condition we can check

If the ancestry available at u contains every earlier visit of the same kind, the local visit number agrees with the parent number. Two authorized observations bracketing one new visit then identify that entry. To establish receipt we must also verify that u uses the entry and can recover its witness.

**This result follows from order alone. It introduces no clock, coefficient, priority rule or preferred B arm. The required observations at P1 remain open.**

*Sources*  ·  UTO-L3  ·  LayerLog  ·  R4  ·  N.22  ·  HistRead  ·  Connection  ·  Access

## 2. What counts as one B occurrence?

The registered Fusion contact fixes a shared null and two distinct B positions. It gives us a place to ask the question. We still need a transaction to follow.

    q = [A[01,0]] = [B[00,0]]       label(q) = N       u = A[01,1]
    b₀ = B[01,0]       b₁ = B[10,0]       p = (idₚ, x, ℓ, y, hₚ)

Keep both input tags at q. As in ER170–171, n at b₀ and m at b₁ name the two occupants under test. The filled labels alone do not supply identity witnesses. E016 in the Closure archive orders the two Resolution profiles. R62 leaves the specific tile closure open.

### Use the R47 portal test before counting

The token p records a transaction identity, a source, a selected lift, its target and ordered provenance. Check Bandwidth availability, adequate Resolution, compatible chirality, invariant residue, recursive closure and agreement of y with the actual transport output. The R47 database retains these requirements.

| Object | What identifies it | What repetition means |
|---|---|---|
| Corridor role c | The same directed relation, with its marked source role and scope fixed. | Two different transactions can use c. A return needs its own admissible continuation. |
| Transaction p | Its declared identity and provenance, including the selected lift. | If the ID is unique per use and survives, it can solve the matching problem directly. |
| Occurrence e | One completed use in a particular parent record, with its witness and any internal role. | Even repeated equal payloads have separate positions. A failed attempt may also be logged. |

A coordinated event contributes one append with its internal witness. Count a B role inside that event only when the witness identifies it. Never turn two constituent roles into two successive steps.

**We grant a completed B event for the information test. Neither the event nor a second use of its corridor follows from the registration.**

*Sources*  ·  R01  ·  Seed  ·  R47  ·  Attempts  ·  Joint paths  ·  34.2058  ·  Update  ·  Completion

## 3. The original positions carry information

Equation (34.1788) separates three kinds of record. Equation (34.1789) assembles them into LayerLog. The accompanying retention requirement is essential to recovering the actual order.

| Change at the chosen level | Record to inspect | Information needed for B |
|---|---|---|
| Same identity orbit | OrbitHist records development within that orbit. | Keep the hosting orbit. A fixed B occupant alone does not prove that the full state stayed in one orbit. |
| New orbit, same stratum | OrbitMoves includes an orbit change even if a coarser projection closes. | Use the original position and witness. The projected loop cannot identify the move. |
| New stratum | StrataMoves records the crossing. The orbit also changes in a fixed quotient tower. | Match both references to one parent occurrence. Counting the two lists independently can double the event. |

### How to reconstruct a particular visit

    e ↦ (parent record, original position, internal role, witness)
    L = (OrbitHist, OrbitMoves, StrataMoves)

Reunite references certified to belong to the same event. Sort by retained original position and inspect the internal role where required. Check that the witness resolves the actual R47 token. Equal payloads at different positions remain distinct. Three unindexed lists need not recover their interleaving.

The global update D in (34.1790) carries all three histories and the environment separately. Equations (34.1791–93) classify the change. They specify the type of the recursion and leave a particular law to be supplied.

**A return to a previous identity class occurs later in the recorded word. Readout closure can therefore coexist with full path provenance. A local reader still needs access to that provenance.**

*Sources*  ·  34.1788–89  ·  34.1790–93  ·  Return  ·  PathHist  ·  Path append  ·  One identity fiber

## 4. Which History reaches the candidate rule?

The strongest positive evidence comes from three descriptions of the same interface. All provide ancestry to candidate formation. Their agreement stops short of specifying the contents of this B record.

    UCM    PossibilitySet = R4(M, ER, χ, A, W, H)
    r19      Out₄ = CorrMove(In₃, χ_read, LocalAccess, RecoverAnc)

The Universal Coupling Mechanism defines H as ancestry History in ER and W as Bandwidth occupancy. Equation (N.22) requires recoverable ancestry and inherited chirality. R4 proposes candidates. A corridor formed on this pass cannot provide its own earlier completion record.

| Source | What the source supplies | What remains to be shown |
|---|---|---|
| Pipeline 2 | R3 prepares the ecological state. R4 receives an ancestry register and outputs an ancestry map. | Which positions and witnesses from the actual closed ledger populate this register? |
| Reference code | The candidate builder is passed state.ancestry with the manifold, chirality, adjacency and strain. | The pseudocode does not implement the builder or the conversion from LayerLog. |
| UCM event map | The input domain includes ancestry ledgers. The dynamic transaction can be undefined. | An admitted state and a successful evaluation using that specific event are still needed. |

In the archived R3 and R4 example, the lineage list grows from 12 to 13 stage names. The added item is R4. This records a stage change and supplies no B transaction position.

    closed parent record  →  actual R3 input to R4  →  usable B reference

The arrows state proof obligations. A witnessed occurrence might survive verbatim or through a recoverable encoding. A dependence of the candidate set on that occurrence would be a further result. The equations give no basis for equating every History variable.

**Given the full parent record, the first unresolved step is entry into R4’s ancestry register. There is no observed deletion at this boundary.**

*Sources*  ·  H and W  ·  Candidates  ·  R4 inputs  ·  N.22  ·  R3  ·  R4  ·  Builder  ·  UCM transaction  ·  Domain  ·  R3 record  ·  R4 record

## 5. How much ancestry is enough?

A successful identity check can coexist with uncertainty about a visit. The answer depends on which distinctions the operation is required to preserve.

### The minimum identity comparison in (34.459)

    L_A = (continuation orbit, transported chirality organization, invariant residue)

Two uses can agree on this triple. The recovery in (N.32) tests the required source identity and chirality ancestry. It expressly allows some microscopic distinctions to be lost. Neither passage establishes that the whole R4 register is just this triple.

### The stronger condition for this investigation

Compare admitted executions X and Y in a fixed parent scope. Write H₄(X) for exactly the ancestry data available to R4. Let F(X) identify the B visit that supplies the operation, where such a binding is defined independently. Include a distinct outcome for a known absence.

    (∃ decoder d with F = d ∘ H₄)   ⇔
    for all admitted X, Y,   H₄(X) = H₄(Y)  ⇒  F(X) = F(Y).

Necessity follows by applying the same reader to equal data. Conversely, assign each attained input the common answer of all its preimages. This defines a unique answer on the image. It proves information sufficiency. Permission and a usable implementation require separate evidence.

In the QMO traversal model, Hist_R(e) collects complete valid traversals containing a relation e. A traversal Γ can retain both visits in order. The membership statement Γ ∈ Hist_R(e) is the same for either visit. Passing from (Γ, position) to Γ alone forgets the requested position unless the role can be inferred.

**The handoff condition in §34.378 applies directly. If the required answer is only whether B participated, a coarser record may suffice. To identify which use supplied u, test that stronger question.**

*Sources*  ·  34.459  ·  N.31–32  ·  Handoff  ·  34.334  ·  HistoryStep  ·  V30  ·  Quotients  ·  L24

## 6. When a local visit number is trustworthy

There is a way to identify a visit without inventing a timestamp. Use the order already present in the parent word. The key is to check which earlier visits the ancestry retains.

### Fix a parent lineage and one witnessed corridor role c

Write e₁, …, eₘ for the completed uses of c in parent order. Count one use per qualifying event here. If several internal uses occur in one joint event, resolve them by its witness before applying the argument. Write A for an order-preserving restriction of these occurrences, with no duplicates or insertions.

    parent rank of eⱼ = j        local rank = 1 + # earlier retained c visits
    j − local rank = # earlier c visits missing from A

Proof. Of the j − 1 earlier visits, each is either retained or missing. Separate them into these two groups and add the current visit. Thus the local index equals the parent index exactly when no earlier visit of c is omitted. Missing unrelated events have no effect.

### Why this can survive independent reorderings

In §§33.141–142, the same event type cannot be independent of itself. Its occurrences form a chain in the dependence order. An allowed adjacent swap cannot reverse two members of that chain. Repeated swaps therefore preserve their relative order even if positions in a serialized word move.

If c combines distinct types, certify their order separately. A restriction containing all predecessors of every included event is an order ideal. Its intersection with a chain of c visits is a prefix. Hence it preserves their ranks. Only the prefix property on this chain is needed for that conclusion.

Apply the same check after re-resolution and after closure. If either step drops an earlier visit, rank alone can fail even when the current entry survives. A retained parent position or unique transaction ID can still recover it.

**Parent, role and rank locate a unique entry when the matching record and witness are available. The result does not identify a role by itself. The raw ordered History remains authoritative.**

*Sources*  ·  §§33.140–142  ·  Raw order  ·  Exchange  ·  Positions  ·  Joint witness  ·  Traversal

## 7. What a skipped visit does to the answer

Suppose the parent contains two successful uses of the same role. A local record shows one. If all distinguishing fields have been lost, which visit is it?

| Evidence available | Possible parent visits | Reason |
|---|---|---|
| One unindexed use | First or second | Either visit can be the sole survivor of an order-preserving deletion. |
| One use, known prefix | First only | Keeping the second would require keeping the first. |
| Two uses, no binding | Both are present | The ordered list distinguishes the entries. No evidence has said which one u received. |
| One then two, both prefixes | Second is newly visible | The new position is fixed. A receipt follows if the operation uses that newly exposed entry. |

### Exact ambiguity with arbitrary omissions

Let m be the number of parent visits and k the number retained. Suppose every increasing choice of k visits is allowed and the retained payloads are indistinguishable. A local visit of rank r can have parent rank j precisely in the range below. C counts combinations.

    r ≤ j ≤ m − k + r        possible ranks = m − k + 1
    embeddings with rank j = C(j − 1, r − 1) × C(m − j, k − r)

Choose the r − 1 earlier entries to the left of j and the k − r later entries to the right. These choices determine one embedding. Inherited IDs, causal links or witnesses can reduce the possibilities. The counts are logical alternatives with no assigned probabilities.

**For two authorized, nested prefix observations in the same lineage, a count increase of one identifies the unique new visit. A larger increase leaves several new visits. An unchanged count reveals no new visit. Newly visible need not mean newly executed.**

*Sources*  ·  Occurrence order  ·  Parent positions  ·  Access  ·  Recovery  ·  Sufficiency

## 8. What HistRead at u actually means

The primitive address u must be related to an admitted persistent boundary representative b. Equation (30.38) includes a chosen History and its Identity class. A matching persistent History assignment must be justified.

    u  →  b  →  [h_b]        at the admitted Resolution R
    v = HistRead_R([h_b])          o = HistLabel_R([h_b])

The arrows denote required assignments. Verify permission, availability before the next decision, and that both outputs are defined on the slice. If the assignment permits several choices without a selector, both the label and the reading must agree across those choices.

| Access at u | What can be learned | What can still be hidden |
|---|---|---|
| Reading v only | Two specified cases are separated exactly when their defined values differ. | Two successive classes can have distinct labels with equal readings. |
| Indexed pair (o, v) | A separately accessible ordering label may separate equal readings. | Labels can tie. The label need not be the original position of a B event. |
| HistView at o | Equation (30.44) gives the set of readings at that label. | Equal values occur once. Even unequal values need a link back to their source to identify a particular receipt. |

### Test every allowed completion of the evidence

For each proposed event binding j, collect the permitted observations at u over all admitted executions having that binding. For reliable identification require defined access in every case and disjoint observation sets for different answers. An overlap makes one observation ambiguous. An unassigned boundary leaves the test unevaluated.

**An increase in Resolution can refine the comparison under (30.45–46) only with compatible quotient readings on a common underlying slice. It cannot supply a missing boundary assignment.**

*Sources*  ·  10.28  ·  30.38  ·  30.41–44  ·  30.45–46  ·  §30.64  ·  Permission

## 9. Two visits inside the same closed word

Use the formal example in r19 §34.1741. The selected generator g exchanges two marks. Both marks have the same operative reading. Every finite word is admitted and retained in order.

    start 0       g⁴ gives  0 → 1 → 0 → 1 → 0
    lift at slot 1 = (g, 0, 1) = lift at slot 3

| Slot | Lift | Visit of 0 → 1 | Evidence after this step |
|---|---|---|---|
| 1 | 0 → 1 | First | The mark has changed. |
| 2 | 1 → 0 | No new visit | The first circuit closes. |
| 3 | 0 → 1 | Second | The same directed lift recurs. |
| 4 | 1 → 0 | No new visit | Both circuits have closed. |

### Compare two completed prefixes

After g² and g⁴ the endpoint, available arrows and terminal witness class agree. The recorded words differ. A permitted read of the ordered word or the relevant visit count separates these prefixes. The common endpoint reading does not. This is a test of information content, without assigning a HistRead law.

### Now hold the final ledger fixed

Ask whether slot 1 or slot 3 supplies the next operation. Suppose both assignments are compatible and the permitted inputs forget the assignment. The reader gets the same final ledger in both cases. Any function of those inputs returns the same answer. It can list both slots and still fail to identify the intended one.

**This obstruction disappears if a retained role, a permitted query or a verified pair of observations singles out one slot. The example changes the mark in intermediate steps. It cannot certify P1 identity preservation through every prefix.**

*Sources*  ·  §34.1741  ·  Observation  ·  34.1535–37  ·  Prefixes  ·  Words  ·  Labels

## 10. What the repository preserves in practice

I replayed two comparisons with the archived finite frame model. Each step uses an actual enumerated successor as the input to the next step. The model retains its original kernel and admission rules.

    P = (a, b, a)        Q = (a, c, a)        each is a composite path

### Restricted sector • take P twice

The supplied initial state already contains one record of P under an earlier protocol. In the restricted sector P is the only enumerated event from the marked state. The first and second new records are equal in every field. Their positions in the resulting History are 2 and 3.

| Comparison | What differed | What agreed |
|---|---|---|
| Initial, P, then PP | History lengths 1, 2, 3. Each prior word is retained as a prefix. | Endpoint including connections, event list, next numerical row and endpoint marginal. |
| PQP versus QPP from the same initial state | Order of the two earlier new records and the fully decorated successor states. | Record multiset, final record, endpoint, event list, next numerical row and marginal. |

### What this rules out in the replay

In the second comparison, the first new P is at slot 2 on one path and slot 3 on the other. The last record, record counts and endpoint together cannot recover that distinction. Inspecting the ordered record can. The same next numerical row can therefore accompany distinct retained histories.

The canonical GR QMO permits this behavior for fixed endpoint rules and warns that additional history-dependent guards require their own check. This is an exact calculation in the stated diagnostic sector.

**The fixture’s site named u is local to that example. It provides no identification with A[01,1], no P1 access rule and no simulation of HistRead or ConnStep.**

*Sources*  ·  History  ·  Iteration  ·  Scope  ·  Records  ·  Checks  ·  Append  ·  Outputs  ·  Fixture  ·  Restriction  ·  Evaluator

## 11. Can the next lift reveal the visit?

For a completed event, equation (8.5) applies transport, re-resolution and recursive closure, with the completed path appended to History. Test the next operation on that attained state and its updated controls.

    X⁺ = Close(ReRead(Tℓ X))        H⁺ = H ⋆ e
    ActiveConn⁺ = ConnStep(ActiveConn, HistLog⁺, E⁺, B⁺)

The second line is the candidate in (34.2075). B⁺ denotes updated Bandwidth. HistLog⁺ needs its own correspondence to the completed record. Neither HistRead nor R4’s ancestry register is a named argument. The equations leave open how the three descriptions are related.

### Compare two admitted cases at the same decision

Let V be the authorized HistRead value and G the operative lift family for the marked role after ConnStep. Compare the same declared action with the same previous connection, updated environment and Bandwidth wherever this is possible. Hold other admission controls fixed.

| V values | G families | What this pair establishes |
|---|---|---|
| Equal | Equal | Neither comparison identifies the visit. The log could still contain it. |
| Different | Equal | The local reading separates the cases. The lift family gives no distinction here. |
| Equal | Different | The reading alone cannot determine the family. HistLog⁺ may retain more than V. |
| Different | Different | Both separate this pair. Dependence on the reading itself requires further evidence. |

For a fixed deterministic rule, identical complete arguments give the same output. In the single-ledger comparison on page 9, ConnStep cannot infer an omitted binding from identical arguments. Conversely a changed log may leave the operative restriction unchanged.

**V predicts G exactly if equal V always implies equal G, including definedness. An empty family differs from an undefined evaluation. If other controls must change, a joint response alone cannot isolate a History effect.**

*Sources*  ·  8.3–5  ·  Attained state  ·  34.2071–75  ·  Closure  ·  History  ·  Incidence test  ·  L24

## 12. Where the P1 derivation stops

ER172 establishes a way to match repeated uses under an explicit order condition. The next step is to locate the actual ancestry and access operations that would make this match at P1.

| Stage | What passes conditionally | Evidence still needed |
|---|---|---|
| Completed parent | A positioned, witnessed LayerLog recovers the B entry even after return. | An admitted R47 use tied to that parent, including the internal B role if joint. |
| R3 to R4 | An unchanged transaction reference or a verified prefix with a recoverable witness can identify a use. | The actual post-closure input and the correspondence to the R4 ancestry register. |
| Read at u | An authorized reading can separate all bindings when its answer is constant on each observation class. | The boundary, History assignment and access rule at u before the next choice. |
| Next generator | The updated ledger can influence the operative lift family. | The realized ConnStep and its action on two permitted repeated-visit cases. |

### Keep both occupants through the test

At every required prefix compare n at b₀ and m at b₁ by their own witnesses. Verify the transported chirality, residue, both tags at q, the null label and the marked address u. Retain the ordered word and its reference. Slot recovery works under the component guards of §§34.326–328. Closure alone does not supply them.

### ER173  /  Test the actual ancestry restriction

Derive whether the R3 memory and ancestry map feeding R4 preserve the parent transaction reference or all earlier uses of the same B role. Determine whether the persistent boundary at u exposes the relevant change under an inherited read rule before departure.

**No witnessed transfer at P1 or metric response follows yet. The missing correspondence leaves erasure and the admissibility of traversal undecided. Frozen r19 is unchanged.**

*Sources*  ·  T02  ·  Receiver  ·  Prefixes  ·  Closure  ·  Recovery  ·  R3–R4  ·  Handoff  ·  Status
