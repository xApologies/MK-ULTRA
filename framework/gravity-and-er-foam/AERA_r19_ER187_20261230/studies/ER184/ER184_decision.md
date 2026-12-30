# aera · ER184 · LayerLog and the independent X refresh

30 December 2026 · Frozen r19 · Roadmap task 1 · Following ER183

Each section corresponds to one page of the report. The linked source ranges are indexed in ER184_sources.tsv. Equations without source numbers are deductions or diagnostic notation used here.

## 1. Where the X refresh survives

A parent LayerLog can preserve an X refresh even when b₁ stays in its original identity orbit. Whether u can read that refresh depends on how the parent record reaches the local relations.

**Recover the ordered parent events first. Restrict each event to b₁ and X with its original position and witnesses. Only then decide which events belong to the local OrbitHist.**

The decisive source is (34.1840). It derives several ledgers from one composable path. A change elsewhere in the parent may put an event in the parent’s OrbitMoves even when its b₁ component stays inside the original orbit. Reading the parent’s OrbitHist alone can therefore omit a local event.

| ER184 question | Result |
|---|---|
| Original b₁ | The local History follows the original occupant if the B and X restrictions agree on that witness through every required prefix. |
| Independent X write | A genuine relation-only update can have no b₁ effect. It remains on X if the restriction retains that occurrence. A local identity step may instead be recorded explicitly. |
| Positions and stages | The original parent and Road positions can survive. To identify the stage, the restriction must preserve the actual composite witness or a recoverable reference. |
| Local access at u | The two incident relations alone can miss X. The registered P1 evidence does not yet supply the needed authorized read. |

### A precise limit

A gap in the parent positions of two portal visits shows that something occurred between them. Identifying it as an independent X refresh requires its support or a proof excluding every other possibility.

**Roadmap task 1 remains open at P1. The derivation introduces no coefficients, physical generators or new attachments. Frozen r19 is unchanged.**

*Sources*  ·  34.1788–89  ·  34.1790–93  ·  34.1840  ·  17.5  ·  30.15  ·  R34  ·  L24  ·  Status

## 2. Which record belongs to whom?

The registered P1 contact identifies the single null q. Retain its label N, both source tags, the mirror relationship and the Fusion witness. The marked primitive address is u.

    q = [A[01,0]] = [B[00,0]]              u = A[01,1]
    s = A[00,0]              b₀ = B[01,0]              b₁ = B[10,0]

X denotes the proposed lower relation between b₁ and s. It requires an admitted mixed attachment. Neither original byte alone contains the pair. The active whole LEFT scaffold cannot supply the missing local basin assignment.

In the ER183 convention X has ordered labels (d,a) and presents R[a,d] at u when that read is assigned. E016 lifts both orders with History. R34 gives each admitted row its own ordered History and provenance.

### What does “without crossing” mean?

| Condition | Consequence | What remains possible |
|---|---|---|
| Same visible value | The readout does not distinguish the endpoints. | A different underlying state, identity or History. |
| Same stratum | No transition to a different stratum at this cut. | A change of orbit within that stratum, recorded as an orbit move. |
| Same identity orbit | The step is internal for that identity comparison. | An internal change and a nonempty History entry. |
| Same context | The source and target use the same context. | An internal identity change or a nontrivial base loop. |

**The strongest case below fixes the original b₁ orbit at every checked cut. Parent, relation and resident can have different identity tests. Equal final labels establish none of them.**

*Sources*  ·  R01  ·  Fusion  ·  Byte  ·  LEFT  ·  Ambient  ·  E016  ·  R34  ·  34.1777  ·  Context  ·  Readout  ·  34.1791–93

## 3. How to recover one parent sequence

At a fixed level of detail, each event either stays within the same orbit or changes orbit. Every change of stratum also changes orbit when the stratum is a fixed function of that orbit.

    F = positions inside an orbit           M = positions changing orbit
    S = positions changing stratum         S ⊆ M        F ∩ M = ∅

Equations (34.1788–89) require the full record to keep each witness and its original position, including the orbit of a within-orbit event. Compare projected entries by the same parent occurrence and version. Reconcile their evidence before counting them once.

| Parent list | Operation on the complete record |
|---|---|
| OrbitHist | Read the ordered events inside the parent orbits. Keep the orbit and original position of each one. |
| OrbitMoves | Merge these events with OrbitHist by the original positions. Check coverage and compatibility of successive endpoints. |
| StrataMoves | Match each crossing to the corresponding orbit change. Keep its additional evidence. Counting it as another event would duplicate that occurrence. |

### Why the merge is unique

For a complete finite interval, F and M partition the positions. Each position therefore selects a single parent occurrence. Sorting by the retained order gives the unique sequence. This recovers the evidence actually recorded, with no reconstruction of omitted fields.

Equation (34.1790) gives the inputs and outputs of an admitted update. It leaves the choice of update law open.

Equation (34.1840) keeps the arrows of one total path. Across contexts, labels require explicit comparisons. At a joint event retain its internal path. The three ledger lists do not create a serial order among its components.

**A parent position identifies an occurrence within the chosen parent. It is distinct from its rank in the Road, its local row number and its internal stage.**

*Sources*  ·  LayerLog  ·  34.1790–93  ·  34.1777  ·  34.1783  ·  Total path  ·  Order  ·  Restrictions  ·  Joint path  ·  A13C

## 4. When a parent step has a unique local action

Frozen (34.1871) gives a sufficient construction. Use the actual inclusion of the local context into its parent, at both ends of a witnessed step.

Let α take the parent from Y₀ to Y₁. The arrows κ₀ and κ₁ connect the inherited local states to their parents. Their direction in the diagram follows the cartesian lift convention. Reading back a state goes from parent to local.

    Local effect β from L₀ to L₁, parent step α from Y₀ to Y₁.
    κ₀ and κ₁ point from the restricted objects to their parents.
    κ₁ ∘ β = α ∘ κ₀.

Require the underlying context paths to agree. If κ₁ is cartesian in the operative family, the arrow α after κ₀ factors uniquely through κ₁ over the chosen local context arrow. The factor is β. This is the defining property of a cartesian lift.

### Why the stepwise result composes

    κ₂ β₂ β₁ = α₂ κ₁ β₁ = α₂ α₁ κ₀

The composed local action solves the same restriction equation as the parent composite. Uniqueness makes them agree. Apply the construction to each stage at its own actual source with the controls required for that join.

For a particular path it is enough to establish those factorizations and their compatibility. No universal lift for every possible domain is needed. If multiple factors survive, compare the answers they give.

**Equation (34.1879) supports the restriction architecture. It leaves the actual pullback domain-specific. A unique state action need not determine an occurrence or a proof.**

*Sources*  ·  34.1871  ·  34.1878–79  ·  Operative lifts  ·  34.1909  ·  34.1979  ·  31.34  ·  Stages  ·  Intertwining

## 5. Why the local orbit must be tested again

Apply the restriction to the b₁ occurrence via B and via X. The two routes must reach the same original occupant at the same cut. Equality of the displayed d values is insufficient.

When the two inclusions into the parent compose to the same base map, (34.1909) compares the iterated restrictions. Verify that the comparison respects the original provenance, the role of b₁, its chirality and the identity witness. Preserve b₀ separately.

    F(b₁) = local b₁ positions staying in one orbit
    A(b₁) = parent positions contributing a b₁ entry

Compare one event per contributing position for this test. Restricting only the parent’s within-orbit list selects A(b₁) ∩ F. Starting from the whole parent and testing the local orbit instead gives F(b₁), a subset of A(b₁).

### Exact criterion for the shortcut

    Filtering first succeeds    ⇔    A(b₁) ∩ F = F(b₁)
    Under strong b₁ persistence this reduces to    A(b₁) ∩ M = ∅.

Proof. Both lists are in the same original order, with the same restricted evidence at each retained position. They agree exactly when they retain the same positions. When the protected identity defines the local orbit and persists at every prefix, every contributing b₁ step is internal.

If there are no parent orbit changes and b₁ persists, the shortcut is exact for b₁. This does not reconstruct the writes on X.

For example, another component may change the parent orbit during a coordinated event that also affects b₁ internally. The parent files it under OrbitMoves. The original b₁ must keep its local contribution in OrbitHist.

**The resident can retain its identity and have a nonempty internal History. Its own orbit-change and stratum-change lists are empty at those checked cuts.**

*Sources*  ·  34.1909  ·  Origin and chirality  ·  30.6–10  ·  30.15  ·  D44  ·  LayerLog  ·  Orbit  ·  Gluing  ·  Faces  ·  Identity

## 6. One X event between two portal visits

Assume a complete three-position parent interval. The Road under observation has a portal at the first and last positions. The intervening event is separate from that Road.

| Position | Parent record | Original b₁ | X relation |
|---|---|---|---|
| 1 | P, first visit inside the parent orbit | Internal effect at 1 | Incident update at 1 |
| 2 | E, independent X refresh with no crossing | Certified empty contribution | Separate write at 2 |
| 3 | C, second visit. Another component changes stratum. | Internal effect at 3 | Incident update at 3 |

    Parent OrbitHist = (1,2)       OrbitMoves = (3)       StrataMoves = (3)
    Local b₁ OrbitHist = (1,3)                 X positions = (1,2,3)
    Road ranks = (1,2)                          Parent positions of visits = (1,3)

The original b₁ remains in the same orbit throughout this comparison. The crossing at 3 belongs to a different component of the parent. Replacing C by another internal visit gives the same X and b₁ position lists with no crossing anywhere.

### What if the middle event occurred elsewhere?

Replace E by an unrelated internal write O with no X contribution. The parent positions of the portal visits, the local b₁ entries and the crossing lists are unchanged. Only the actual parent payload or a sufficient restriction distinguishes E from O in this comparison.

This comparison fixes the portal labels and positions. A full R47 token whose History reaches the parent payload could distinguish the two cases.

The empty b₁ entry at 2 is an assumption about the local record. If the contract logs an identity step, retain that step. If E changes a b₁ context or witness, inspect that local effect.

**The examples compare observations. They neither assign an independent X generator to P1 nor establish that both histories are physically available.**

*Sources*  ·  RR-010  ·  RR-011  ·  R47  ·  R09  ·  R34  ·  17.9a–b  ·  Layers  ·  Crossings  ·  L24

## 7. When the gaps identify X writes

Consider one complete parent interval with N positions. Suppose the recorded Road identifies n distinct portal visits at parent positions j₁ through jₙ in order.

    j₀ = 0                 jₙ₊₁ = N + 1
    gap after visit i = jᵢ₊₁ − jᵢ − 1                 0 ≤ i ≤ n

Include the gaps before the first visit and after the last. If the only other events are standalone X writes, one per remaining position, the gaps recover all their locations. This conclusion needs a complete interval and proof that the event types are disjoint and exhaustive.

For example, visits at 1 and 3 force exactly one intervening event. It is an X write if the event types above exhaust the interval. Allowing an unrelated event restores the ambiguity.

With k ordered X writes and N − n available positions, the largest possible number of placements is the binomial coefficient C(N − n, k). Choose their positions, then place the writes in order. Actual controls or provenance can exclude placements.

### Which stage caused a change?

R47 requires the selected lift, the actual transported target, compatible chirality and invariant residue, Bandwidth and required closure. A Road can repeat a portal. Keep the occurrence within that Road even if the local list skips earlier visits.

Suppose an X change is inside one portal transaction. A write during transport and a write during the following closure can share a parent position, portal rank and final X value. In that case even an empty gap leaves the stage undecided.

Under (17.5) a lawful composite carries the witnesses for its stages and their compatibility. Keep the corresponding parent occurrence, the actual input and output versions and the witnessed joins. For a joint event retain its supplied internal order.

**R47 identifies a portal at its declared scope. A separate X write needs its own evidence. Do not insert an additional crossing to give that write a place.**

*Sources*  ·  LayerLog  ·  17.5  ·  8.5  ·  Update  ·  Portal  ·  Road  ·  A21C  ·  Archive  ·  Order  ·  Joint

## 8. What u can learn from two incident edges

Test the R65 triangle as a candidate incidence model, with vertices b₁, s and u. The observed pair D consists of su and b₁u. Their restrictions must agree at u.

The third edge X joins b₁ to s. It has no face map down to u in this triangle. Even granting u the complete pair D, one can use incidence alone to determine only the required restrictions of X at b₁ and s.

    D = (su, b₁u)                        X = (b₁, s)
    x at b₁ = b₁u at b₁                 x at s = su at s

### A necessary and sufficient test

Form the set of candidate X records x satisfying these conditions for which (x,D) has an admitted witnessed extension. Include every required comparison of identity, History, stage and Bandwidth. If u has an authorized parent read, condition on that evidence too.

| Compatible extensions | Conclusion for the requested answer |
|---|---|
| None | There is no witnessed realization for this observation. |
| All give the same answer | That answer is determined on this observation. A native read still requires permission and a way to compute it. |
| Two answers differ | These observations cannot determine the answer. Any reader sees the same input in both cases. |

Proof. A function of the observation must be constant on every set of realizations with that observation. Conversely, assigning the common value defines such a function on the realized observations.

**More than one parent extension can give the same X record. A state restriction alone does not recover the stage witnesses in that record.**

*Sources*  ·  Restrictions  ·  Gluing  ·  Correction  ·  History  ·  34.2313–14  ·  17.6a–b  ·  30.44  ·  L24  ·  34.1975

## 9. What the archived edge tests establish

R65 tests compatibility and transport on a finite example. Its T2 result gives 64 compatible edge families. The T6 sample supplies two admissible targets with identical endpoint symbols.

| T6 move | Permitted | Three edge flags | Endpoint pair per edge |
|---|---|---|---|
| 12 | Yes | (0, 1, 0) | (b, b) |
| 23 | Yes | (1, 0, 0) | (b, b) |
| 31 | No | No target | No target |

Both targets also have the same final field, 1. The targets differ in their relation flags. The symbol b here is a test label. The sample gives no identification of these edges with X and establishes no fixed-endpoint transition between those two targets.

### R66 corrects the coverage argument

All three edges cover the triangle boundary. They need not specify its filled interior. R66 also allows an operation on one pair relation in its candidate model, subject to availability. Neither statement supplies an admitted P1 operation.

### Independent finite comparison

Give each vertex and each edge two possible labels. Each edge records its endpoints and its own label. Matching endpoints yields 64 boundary triples. The two edges at u reveal three vertex labels and two edge labels, giving 32 observations. Every observation leaves two possible X labels.

**This comparison isolates the missing information. The actual inherited rules could remove one or both alternatives. That must be tested on the operative domain.**

*Sources*  ·  R65 tests  ·  R66 tests  ·  Bandwidth  ·  Road  ·  Boundary  ·  Availability  ·  Pair change  ·  H12  ·  Portal word

## 10. Which changes can leave endpoints fixed?

Three conditions must be distinguished. Staying in an identity orbit allows more changes than fixing exact endpoint states. Observing equal labels alone is weaker still.

### R16 ordered midpoint redistribution

    (d, a)  ↦  (d − δ, a + δ)              (d − δ, a + δ) = (d, a)  ⇒  δ = 0

Here d and a stand for the full ordered R16 values, if this kernel applies. Subtract the first output from its input. Exact equality forces the transfer to vanish. The kernel has no additional pair coordinate in which to store an independent change.

### The admitted frame family of (32.380b)

    ρ′(v) = h(v) ρ(v)           G′(b₁,s) = h(s) G(b₁,s) h(b₁)⁻¹

Fixing both endpoint frames exactly forces both multipliers to be the group identity by cancellation. The edge transport is then unchanged. Under the broader admitted frame equivalence, (34.1086) permits a nonempty word to extend History while preserving identity. That append needs an explicit link to X.

### What R34 requires of X

An incident update can require a relation refresh. The converse does not follow. A separate X operation at fixed endpoints requires a permitted action on extra relation data or a witnessed event returning to the same state. R66 gives a candidate setting for this question.

If the two endpoint restrictions together distinguish every allowed X action, an X action indistinguishable from doing nothing at both endpoints must itself be the identity. This test must include History when the question concerns a write.

**Independence also requires a cause or a verified separation from other updates. An unchanged b₁ label cannot rule out a response to closure, shared controls or activity at s.**

*Sources*  ·  R16  ·  R16.1  ·  32.380b  ·  34.1086  ·  R34  ·  Pair  ·  Section  ·  Coupling  ·  Generators  ·  R62  ·  Independence

## 11. Can the next generator at u tell?

Resolution retains lower History in the upstream description. At u the operative question is what the next generator is permitted to inspect after re-resolution and closure.

Vertical closure keeps a dependency context fixed. By (34.1842–43), preserving its identity projection requires a further condition. Even a closure that stabilizes up to isomorphism can lose a local distinction. Check the original b₁ at each required cut, including any new context.

    ActiveConn′ = ConnStep(ActiveConn, HistLog′, E′, B′)

In the candidate (34.2075), E′ is the updated environment and B′ is the updated Bandwidth. An X write that leaves b₁ motionless could still affect this input. A retained parent record alone gives no rule requiring such a change.

| Question at u | Evidence needed |
|---|---|
| Did X refresh? | Occurrence and support, or a proof that all compatible histories give the same answer. |
| Was it independent? | The stage, its input version and the reason the write was authorized. Distinguish a later closure response. |
| Can u depart? | The permitted read and updated controls must decide whether the marked generator is enabled and preserve the required occupants and witnesses. |

If local closure is also defined, compare the two paths. Closing the parent and then restricting must agree with restricting first and closing locally on the answers claimed to survive.

If the connection gives the same permission in every case, the departure decision may be recoverable even while the exact History is unresolved. That would solve a weaker question.

**For ER184, a shortcut that drops an event must preserve the requested occurrence and stage answers too. A missing read is not evidence that no event occurred.**

*Sources*  ·  Retention  ·  34.1842–43  ·  Access  ·  34.1898  ·  34.2075  ·  17.26  ·  17.23  ·  Visibility  ·  L24  ·  30.44  ·  Persistence  ·  Provenance

## 12. What ER184 settles

A complete parent LayerLog can locate a separate X event without a crossing. At P1 the operative restriction to the original b₁ and to X, with a permitted read at u, remains unproved.

| Result | Scope |
|---|---|
| Parent order | Recoverable from a complete witnessed ledger with positions and compatible orbit comparisons. |
| Local records | Recoverable if the stage restrictions exist, agree on b₁ and preserve the required evidence. Reclassify each local event. |
| No crossing | Compatible with a change in History. It neither creates an X event nor determines its stage. |
| Physical transition | No native independent X generator or resulting permission for marked departure follows from the tested sources. |

### Checks supplied with this report

The verifier examined 19,608 short parent words. Every complete word was recovered. Filtering for the parent orbit first missed a b₁ contribution in 15,702 words. This count describes the chosen test alphabet only. The checks also cover restriction composition, gap counts and the two-edge observation.

### Proposed ER185

Derive whether the operative R34 relation X admits a Bandwidth-available action with fixed restrictions to b₁ and s. Trace its witness through the two restrictions to the original b₁ and determine whether (34.2075) exposes its effect at u before departure.

**Keep roadmap task 1 open until the inherited P1 data supply that operation or exclude it. No fitted coefficient or new physical rule was used.**

*Sources*  ·  34.1840  ·  34.1871  ·  34.1879  ·  34.1909  ·  34.2075  ·  Access  ·  Pair  ·  R47  ·  Status  ·  GR QMO
