# aera · ER181 · Shared boundaries and closure

30 December 2026 · Frozen r19 · Roadmap task 1 · Following ER180

Each section corresponds to one page of the report. The linked source ranges are indexed in ER181_sources.tsv. Equations without source numbers are deductions or diagnostic notation used here.

## 1. Which changes belong to one operation?

ER181 asks whether three relation records describe the same completed parent operation and whether the marked address u can tell when b₁ acted.

**The local boundaries of a particular s operation can be recoverable even when the order of the entire History is ambiguous. Knowing those boundaries still leaves room for b₁ to have acted during transport or later during closure.**

Let X be the lower relation (b₁,s) of the proposed mixed byte. The other two relations, su and b₁u, meet at u. A boundary is a position in the ordered History immediately before or after an operation. The three local records can advance by different amounts across the same parent operation.

| Question | What ER181 establishes | What remains to verify at P1 |
|---|---|---|
| Same boundaries? | A shared parent with compatible restrictions gives matching snapshots. Three complete records of active roles also recover the local cuts at s. | The live relations, their common source and the information each actually retains. |
| When did b₁ act? | A sufficiently detailed composite witness separates joint transport, later closure and a separate X write. | The selected path and the stage that produced each actual effect. |
| Can u tell? | Yes if its authorized observations distinguish those alternatives. Even identical labels then pose no obstacle. | The concrete History assignment, accessible records and retained occupant identity. |

### What changes after ER180

ER180 used counts at already identified boundaries. Here the three local lists can themselves identify those boundaries under explicit coverage conditions. No clock, fitted coefficient or additional physical interaction is required for the inference.

**Registered P1 remains UNRESOLVED under (31.32). This is a conditional reconstruction result for roadmap task 1. It establishes no physical transition.**

*Sources*  ·  16.155–6  ·  R34  ·  R65  ·  17.5  ·  L24  ·  Status

## 2. What the contact actually supplies

R01 identifies one null q in the two Genesis seeds. Preserve its label N, the two origin tags, mirror orientation and Fusion witness. Neither filled partner is identified with the other.

    q = [A[01,0]] = [B[00,0]]             u = A[01,1]
    s = A[00,0]      t = A[11,0]      b₀ = B[01,0]      b₁ = B[10,0]

Under the inherited byte placement the two hosts intersect only at q. Neither contains b₁ together with s or u. ER178’s enlarged chart can contain all three fills. It needs an admitted parent or attachment and live Resolution relations. The LEFT scaffold alone supplies no active whole-scaffold allocation.

### The strongest inherited information

| Source | What it supplies | Limit for this question |
|---|---|---|
| R34 and (16.155) | Shared relations retain ordered History. A change at a tile refreshes each active incident relation. | A refresh can occur with the other endpoint fixed. The converse of the refresh rule needs proof. |
| Chromatic set lift | The lift of (d,a) retains both R[d,a] and R[a,d] with History. Here d and a are the b₁ and s labels. | The upper comparison at u can use the reverse profile if authorized. The lift alone gives no stage read there. |
| Block gluing | Compatible overlapping byte charts agree on common data and have compatible History restrictions. | Agreement on a face does not identify every event or its internal stages outside the face. |

The QMO closure ledger marks joint-event semantics, the multiscale update and recursive closure integration structurally closed. The Closure database distinguishes the ordered profile lift, joint path type and actual choice of event.

**From here on, X, su and b₁u are assumed active at a common depth for the interval under test. A missing relation cannot be counted as an unchanged relation.**

*Sources*  ·  R01  ·  Fusion  ·  Byte  ·  Block  ·  Gluing  ·  LEFT  ·  Ambient  ·  Refresh  ·  16.155  ·  Profiles  ·  Lift  ·  Ledger  ·  34.2262

## 3. The common cuts a parent can supply

Suppose one successful parent operation p has a decorated source z⁻ and a completed target z⁺. Apply the same declared restrictions to each of these states, retaining the parent occurrence at both ends.

    e ∈ {X, su, b₁u}           zₑ⁻ = ρₑ(z⁻)           zₑ⁺ = ρₑ(z⁺)
    For any shared vertex v and either boundary,
    ρᵉᵥ(ρₑ(z)) = ρᵥ(z) = ρᶠᵥ(ρᶠ(z))      when v belongs to e and f.

This is the R65 restriction law applied twice. It gives agreement at s through X and su, at b₁ through X and b₁u, and at u through both incident relations. Start with a supplied parent and no uniqueness theorem for gluing is needed. R65 is a finite triangle model. Applying its maps to P1 requires an actual correspondence.

### When is the operation itself restricted?

For an independently defined local update Pₑ, require compatible inputs and a witnessed comparison with the restriction of the completed parent P. Here ρₑ⁻ and ρₑ⁺ allow for a documented change in representation.

    ρₑ⁺(P(z))  ∼ₑ  Pₑ(ρₑ⁻(z))

The local comparison must retain the occurrence, ordered effect and distinctions being claimed. If the local update needs an inherited control, include it in the local input. If two equal local inputs require different restricted results, no deterministic update on those inputs alone suffices.

The R47 token identifies the selected lift and its actual transport target. Check the correspondence to the closed target explicitly. When these are different stages, treating them as the same cut loses the closure response.

**State restriction gives two aligned observations. A local generator, its permission and the restriction of its witness each require additional evidence.**

*Sources*  ·  Restrictions  ·  Nonuniqueness  ·  Portal  ·  Gluing  ·  Intertwining  ·  TR-3  ·  R47  ·  34.2313–14  ·  Origin  ·  UTO

## 4. When do three records have the same cut?

Two lists can have different lengths at one and the same parent boundary. A change confined to s can advance X and su while b₁u has nothing to record.

Fix the parent lineage, starting version, comparison depth and ordered sequence of completed operations. For each relation e, let Hₑ(i) be its History after the first i parent operations. For raw words test the following at every cut.

    Hₑ(i) = Hₑ(i−1) ‖ Δₑ(i)          kₑ(i) = length of Hₑ(i)
    K(i) = (kₓ(i), kₛᵤ(i), k at b₁u after i)

The symbol ‖ joins ordered words. The pair K(i−1), K(i) gives the three local intervals for parent operation i. Delete the verified prefix to obtain each unique increment. A zero increment is valid only with evidence that this projection has no entry for that operation.

### Two ways to establish alignment

| Route | Sufficient evidence | What it rules out |
|---|---|---|
| Parent positions | Retain the original parent position, version and role links, or one delimited block per row per parent including certified empty blocks. | Repeated use of one generator cannot masquerade as the same occurrence. |
| Local roles | Keep one entry per affected relation per parent and name the active endpoints. Use the reconstruction on page 5. | An entry touching s on X must correspond to the same s occurrence on su. |

A21C recovers a stored split when records are properly delimited. It does not assign a common origin to three independent lists. Section 17.18 requires the relation organizing separate Histories to be earned.

**Each row must refer to the same parent occurrence and its two boundaries. Requiring equal local lengths would incorrectly discard cases where one row is unchanged.**

*Sources*  ·  17.9a–b  ·  17.18–19  ·  A21C  ·  LayerLog  ·  Local order  ·  Interface  ·  31.34  ·  34.2058  ·  34.2444–7

## 5. Three relation lists can recover the order

Assume each parent block activates a nonempty subset of s, b₁ and u. On each relation record exactly the active endpoints it contains. Omit empty entries. Keep repeated occurrences and activity invisible to the displayed labels.

The lists cover the same interval on the same stable keys. An entry can contain both roles. Inside each block retain any finer effects separately. No independent relation-only writes are allowed until page 6.

### Read the first unused entry of each list

A role belongs to the next parent block exactly when it appears in the first unused entries of both relations meeting it. An exhausted list has an empty first entry. Check that the recovered block projects to each required entry, then consume those entries and repeat.

    s requires X and su         b₁ requires X and b₁u
    u requires su and b₁u      Reject if entries remain but no role qualifies.

Every active role must appear on both of its incident relations. Conversely, any inactive role shares a relation with an active role, because the three pairs form a triangle. That relation already has its next entry and omits the inactive role. It cannot pass both tests. This determines the first block uniquely. Induction gives the rest.

| Parent block | X entry | su entry | b₁u entry | Counts after |
|---|---|---|---|---|
| s and b₁ | s, b₁ | s | b₁ | (1,1,1) |
| u only | Empty | u | u | (1,2,2) |
| s only | s | s | Empty | (2,3,2) |

A successful scan proves that the three lists admit this unique grouping in the specified model. Check occurrence identities, witnesses and common origin separately. Pairwise counts alone can accept a cycle such as s before b₁ before u before s.

**The check recovered all 137,257 role sequences through six parent blocks. The argument applies at any finite length. Shared membership still leaves the internal stages open.**

*Sources*  ·  Incident rule  ·  Network  ·  Order  ·  A13B–C  ·  Compatibility  ·  Positions  ·  Joint scope

## 6. Find the s boundaries directly

Allow an identifiable X-only entry E with neither s nor b₁ active. A u-only change U appears on su and b₁u. Allow E and U to share a parent block. The third row b₁u must still identify at least one active endpoint in every entry.

### A local calculation within a compatible triple

Match the i-th s occurrence in X to the i-th in su. These two entries already give their own boundaries. At each boundary count the b₁ occurrences so far in X and the u occurrences so far in su. Find that same pair of counts in the prefixes of b₁u.

    P(j) = (number of b₁ roles, number of u roles) in the first j entries of b₁u
    P(j⁻) = counts before s             P(j⁺) = counts through s

Every b₁u entry increases at least one count and decreases neither. Therefore each pair locates at most one prefix. A compatible parent supplies both. The difference j⁺ − j⁻ must be zero or one. This gives all three local cuts at s without solving every other ordering question.

### Which part of the order can still be lost?

E and U have no common observing relation. They can occur in either order, or together if permitted. The table gives counts of entries in the order X, su, b₁u. Each history ends with the same s-only operation.

| Order before s | Local lists before s | Before s | After s |
|---|---|---|---|
| E then U | E on X, U on both others | (1,1,1) | (2,2,1) |
| U then E | Same | (1,1,1) | (2,2,1) |
| E with U | Same | (1,1,1) | (2,2,1) |

**The local cuts agree even if the absolute parent position differs. An unreported endpoint change breaks the count. An independent b₁u write can repeat a count pair and make the third cut ambiguous.**

*Sources*  ·  Forward rule  ·  Open scope  ·  Sufficiency  ·  Framing  ·  Order  ·  Retained change

## 7. When did b₁ participate?

Equation (8.5) orders transport, re-resolution and recursive closure. The successful parent update appends the selected event. That append need not list three independent portal events.

    z₀  = actual input                    z₁ = Transportₐ(z₀)
    z₂  = ReResolve(z₁)                z₃ = Closure(z₂)
    H⁺ = H ‖ [a]   for the retained word realization

Section 17.3 requires stage witnesses and interface compatibility for an admitted composite. This is the strongest direct route. Identify each effect by its occurrence and stage, including a role that moves and returns within a stage.

| Question | Positive evidence | Insufficient evidence |
|---|---|---|
| Joint transport | The selected a contains a connected, nonfactorized path with active s and b₁ components under one joint witness. | Both roles appear somewhere between z₀ and z₃, or b₁ is a fixed component on the path. |
| Closure response | A b₁ effect is attached to z₂ → z₃. To call it compensation, show which earlier condition required it. | b₁ differs at the end. A later effect alone gives no causal explanation. |
| Independent X refresh | A distinct change of X is identified, without endpoint activity at that level. Its operative premises must establish any claimed independence. | Identical labels or an unexplained additional row. Both can hide earlier activity. |

A single transaction can contain several of these effects. A recorded shared path must also identify the active b₁ occupant. An unchanged coordinate can appear in the support. Test them separately. A transport that moves both roles in ordered substeps needs its actual path classification.

**R62 leaves the partner response to the operative law. If the full typed joint event is retained, its internal path is already evidence. Whether that evidence reaches u is a further question.**

*Sources*  ·  8.3–5  ·  Update  ·  Coupling  ·  Stages  ·  Alternatives  ·  R62 frontier  ·  Path  ·  17.5  ·  Composition  ·  Certificate  ·  Token

## 8. The same closure can hide a correction

A pure Resolution transition in (16.82–85) fixes the underlying relational state. If b₁ is part of that state, a pure re-read cannot move it. Check that the actual re-resolution qualifies before using this result.

### One counterexample at the inherited comparison labels

Use ER180’s conditional six-label test. Let (a,d) be the labels at (s,b₁), and fix t at 4 and b₀ at 2. All displayed pairs meet the same three truncated-mean conditions. The mark u keeps label 3.

    ⌊(a+4)/2⌋ = ⌊(a+d)/2⌋ = ⌊(2+4)/2⌋ = 3

For this diagnostic only, take a single closure C that sends (3,4) to (3,3) and fixes every other allowed pair. Then C² = C. Let re-resolution be pure. Compare two possible transports from the same source.

| Candidate history | Input | Transport | Re-read | Closed |
|---|---|---|---|---|
| Both active in transport | (2,4) | (3,3) | (3,3) | (3,3) |
| s first, b₁ in closure | (2,4) | (3,4) | (3,4) | (3,3) |

The three relations have identical outer endpoint readings in the two histories. Their aggregate active roles are also identical. The b₁ entry just before closure distinguishes them immediately. The prior and final labels alone leave the stage ambiguous.

This comparison intentionally forgets intermediate writes and the lift witness. A complete R34 history may preserve them. The first row qualifies as joint only with a separately admitted coordinated path. An X-only write can occur without changing any of the pairs if only its History changes.

**The closure used here tests what follows from idempotence alone. Neither its action nor the two proposed histories have been assigned to P1.**

*Sources*  ·  16.82–85  ·  No motion  ·  Resolution  ·  Toy readout  ·  34.184–86  ·  I2  ·  Intermediate data  ·  Joint test

## 9. Why the final state can lose the answer

Suppose the closure used in this step realizes the idempotent operator of (34.184–85). Write y for its input and d(y) for the protected b₁ datum at that stage.

    C(C(y)) = C(y)          Δ(y) = 1 if d(y) differs from d(C(y)), else 0

Hold fixed any other information the reader can use. Compare only attained pre-closure states with that information. Suppose both y and C(y) are possible inputs in this comparison and the first requires a correction of d.

    Input y          closed output C(y)          Δ(y) = 1
    Input C(y)      closed output C(y)          Δ(C(y)) = 0

The second input is already fixed by C. One identical closed output would have to give two different answers. Therefore no function of that output alone can decide whether the correction happened in this pair.

### An exact consequence on a domain closed under C

If every eligible y in this comparison also admits C(y) as a pre-closure input, the net correction flag is recoverable from the closed state alone exactly when it is always zero. The forward direction follows from the pair above. The reverse direction uses the constant zero answer.

On a smaller attained set, or with additional evidence, test each group of indistinguishable histories directly. A witness that records the incoming b₁ datum can separate the two cases. A change followed by a return requires more than a net comparison.

### Locating an effect from a partial order

With ordered stage boundaries, a documented effect lies in a forced stage when the retained order places it after that stage’s start and before its end. The supplement proves the exact test and checks every ordering of two internal effects relative to three stages.

**This proves a limit on reading the closure output alone. It does not assert that the upstream witness has been erased or that P1 admits both alternatives.**

*Sources*  ·  34.184–86  ·  I2  ·  No erasure  ·  17.6a–b  ·  Finite order  ·  Reconstruction  ·  Archive  ·  Reachability scope

## 10. A concrete read from the two incident edges

The fixed-geometry family in (32.380a–c) gives a useful exact example. Use the three addresses as roles in a graph with invertible directed connection values. These values describe frames. They are distinct from the R34 records.

    L = G(s → u)         R = G(b₁ → u)          F = G(b₁ → s)
    L′ = hᵤ L hₛ⁻¹         R′ = hᵤ R hᵦ⁻¹          F′ = hₛ F hᵦ⁻¹

Here hᵦ denotes the frame action at b₁. If u knows its own action and reads the exact incident connections across matched cuts, multiplication by the inverses gives the remote net actions.

    hₛ = (L′)⁻¹ hᵤ L                     hᵦ = (R′)⁻¹ hᵤ R

The identity follows in any group with this covariance rule. It needs no flatness assumption. In the synchronized branch, G(v → w) equals the frame at w times the inverse frame at v. Cancellation then also gives F = L⁻¹R at each cut.

### What the archived QMO example actually tests

The proposed replay holds one marked site fixed through a path. At mark u alone the other two actions are identities. Both incident connections can change while F stays fixed. A single primitive of this family cannot make s and b₁ act jointly.

Using the archived fixture’s u, v and w for the roles u, s and b₁, the nine two-step words give three final pairs. Each pair has three histories. All 18 primitive transitions can be reconstructed backwards from the retained frame words. This is algebraic replay, with no physical inverse assumed.

**Stage-by-stage connection readings could reveal net frame actions at each stage. The example supplies no identification with a P1 basin change, R34 refresh or physical closure response.**

*Sources*  ·  32.380a–c  ·  34.1086  ·  GR QMO  ·  Scope  ·  Replay  ·  Validation  ·  Assembly  ·  Status  ·  Fixture  ·  Nine words

## 11. What can u decide after closure?

The lower relation X has endpoints b₁ and s. It does not occur in a list limited to relations incident on u. The distinction matters even if the parent has stored the whole History.

| Authorized observation at u | What can be recovered | Remaining uncertainty |
|---|---|---|
| Two unaligned lists | The separate role histories, if complete. | s then b₁, b₁ then s and one shared block can give the same two lists. |
| Three complete role lists | The before and after cuts at s under pages 5–6. A marked E is visible on X. | The stage of an effect within a block and its operative cause. |
| Two incident rows at matched stage boundaries | The net b₁ change across each stage if its exact datum is exposed. The same applies to s. | Returning excursions, path coupling and an X-only write invisible to both. |
| Accessible composite witness | Actual stage membership, joint path and X effects when all are identified in the same record. | Authority, coverage and occupant continuity still require validation. |

### Test the question on the permitted observations

    Oᵤ(h) = Oᵤ(h′)   ⇒   T(h) = T(h′)      for all admitted h and h′

Let T report local cuts, active joint roles, closure effects and separate X writes. Include witness status and distinguish an unknown answer from a certified absence. Equality of Oᵤ must preserve every requested answer. Conversely assign each attained observation its common answer. This proves the exact information test.

L24 requires assignment and access to the relevant History class. In (30.44) repeated readings collapse in a set. The successor connection in (34.2075) can use updated History, but it does not itself identify or authorize these particular readings.

**Read the completed event before the next departure. Its own successful append cannot serve as prior evidence for selecting it.**

*Sources*  ·  Network  ·  Access  ·  17.6a–b  ·  30.44  ·  L24  ·  34.2359–60  ·  34.2075  ·  UTO  ·  A17B

## 12. What would settle P1?

The missing evidence can be sought at a single completed s operation. The whole parent chronology need not be reconstructed when all admissible alignments give that operation the same local boundaries.

### How to test an actual occurrence

Locate the parent lineage and position. Resolve X, su and b₁u to that version. Compare the three shared vertices at the source and the closed target. Retain the ordered X effects and the stage interfaces. Verify any empty restriction instead of inferring it from repeated labels.

For b₁, identify the original occupant in B and in the X restriction through each required prefix. Keep b₀ independently, together with the marked u, chirality, residue and both null tags. A correct reconstruction of role order alone cannot certify any of those invariants.

| Independent finite checks | Result |
|---|---|
| All triples with up to three local entries per relation | 532 of 64,000 have a consistent parent role word. Each accepted triple has one. |
| Allow E and U to share, through five units counting a shared E and U as two | 39,731 words yield 35,217 views. All 141,348 tested s or b₁ block boundaries agree with direct replay. |
| Idempotent maps on four points with a binary b₁ observation | All 656 cases satisfy the closure theorem. These cases carry no physical weights. |

### ER182  /  Proposed investigation

Derive whether the History lifted with the reverse profile R[a,d] at u retains the same X occurrence and its stage witnesses before and after closure. Test whether the authorized read distinguishes a returning b₁ excursion from a separate X update.

**The structural QMO results stand within their stated scope. The P1 attachment and authorized stage read remain unverified. No generator, closure response or physical coefficient was chosen.**

*Sources*  ·  10.1  ·  Lift  ·  Stages  ·  30.15  ·  32.93–4  ·  TR-1  ·  Portal  ·  Restriction  ·  Status  ·  Attachment  ·  16.165
