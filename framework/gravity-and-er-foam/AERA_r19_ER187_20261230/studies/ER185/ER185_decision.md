# aera · ER185 · Fixed endpoints and departure at u

30 December 2026 · Frozen r19 · Roadmap task 1 · Following ER184

Each section corresponds to one page of the report. The linked source ranges are indexed in ER185_sources.tsv. Equations without source numbers are deductions or diagnostic notation used here.

## 1. Can X change while both endpoints stay fixed?

No nontrivial step in the checked basin-transition families does this. A separate action on the relation’s own History remains possible in principle, but R34 supplies no such generator at P1.

**R34 requires X to update when an incident tile changes. With both tiles fixed, that rule says nothing about whether X can act on its own.**

ER184 showed how an independent X write could appear in a parent History. ER185 asks what could produce that write and whether it can change the next marked departure from u. The first result comes from the Genesis Field Resolution × Bandwidth database.

| Test | Finding |
|---|---|
| Ordered basin pair | All 360 structural substitutions and all 144 cyclic crossings change a slot. Every Bandwidth subset inherits this exclusion. |
| Original b₁ witness | A fixed state is insufficient. The two inherited restrictions must track the original witness at every required stage. |
| Effect at u | If all inputs used at u factor through the unchanged endpoints and other fixed data, the permission cannot change. |
| Timing | A completed write can enter (34.2075) before a later selection. It cannot authorize its own earlier selection. |

### The remaining case

A distinct relation record would have to survive the endpoint restrictions, pass the actual Bandwidth test and reach a control used by u. The checked sources have yet to establish that chain for the registered Genesis contact.

**Roadmap task 1 remains open. The exclusion is exact within the named families. It does not rule out every richer realization of the relation.**

*Sources*  ·  R34  ·  16.155–56  ·  Genesis API  ·  R37  ·  17.22a  ·  30.15  ·  34.2073–75  ·  Status

## 2. What must remain fixed?

Keep ER184’s marked address u, the original B resident b₁ and the proposed ordered relation X. The letter d denotes a basin label when that reading is defined.

    q = [A[01,0]] = [B[00,0]]             u = A[01,1]
    b₁ = B[10,0]       b₀ = B[01,0]        s = A[00,0]
    X = (b₁, s)          ordered view R[d,a]          reverse view R[a,d]

The registered Fusion contact identifies q with null label N and retains both origins. Neither host byte alone contains both endpoints of X. The mixed attachment, the active boundary and the reverse read at u remain conditions of this investigation.

### Three tests of increasing strength

| Test | What it rules out |
|---|---|
| Same final labels | A different final basin pair. A return after an excursion can pass. |
| Fixed at every stage | Any intermediate change in either specified endpoint record, including during re-resolution and closure. |
| Identity action on both | Any nontrivial restricted action under the declared comparison. An endomorphism can fix a state and still act on its evidence. |

I use fixed restrictions at each required stage. I also test the weaker endpoint-only reading. If the stored records include History, an unchanged color alone cannot satisfy the stronger test.

R61 includes adjacency, Resolution, Bandwidth, ordered provenance and persistence in the working tile state. It leaves open how much of the incident edge record each tile inherits.

**Preserve the other B occupant, the marked address, chirality and invariant residue. Assigning the two slots of X cannot by itself establish those facts.**

*Sources*  ·  R01 contact  ·  Fusion  ·  Byte  ·  E016  ·  LEFT  ·  Ambient  ·  Tile  ·  Origin and chirality  ·  Witness

## 3. The 360 transitions give an exact exclusion

The published Genesis Field database contains six basin codes and 36 ordered profiles. An ordered profile has one row for each pair of endpoint codes.

Fix a profile x = (d,a). Each listed move changes the first entry to one of the five other codes or changes the second entry to one of the five other codes. Let C denote the six codes and G(x) the complete set of possible next profiles in this catalogue.

    G(x) = ((C ∖ {d}) × {a}) ∪ ({d} × (C ∖ {a}))
    G(x) ∩ {x} = ∅                    36 × (5 + 5) = 360

### Why the result survives every Bandwidth rule here

At any inherited History H, write A(x,H) for the subset currently admitted by the basin interfaces and domain. The database filter law gives A(x,H) ⊆ G(x). Intersect both sides with the unchanged pair.

    A(x,H) ∩ {x} ⊆ G(x) ∩ {x} = ∅

The proof needs no decision about which of the ten moves survive. The database itself marks the operative rule as open. Even a History-dependent filter can only remove members of this family.

| Database check | Observed count | Fixed-pair moves |
|---|---|---|
| Left side changes | 180 | 0 |
| Right side changes | 180 | 0 |
| All local subsets | 36 × 1,024 = 36,864 | 0 |

**The current profile is fully determined by its slots. Ordered History and provenance can contain more information. They require a separate action if they are to change alone.**

*Sources*  ·  36 profiles  ·  Filter law  ·  API queries  ·  R35  ·  Anchors  ·  16.118  ·  16.120  ·  Reachability

## 4. A changed network can leave one pair untouched

R34 reports that the shared Resolution network distinguishes the two candidate classes in all 20 irreducible R29 forks. Its signature includes before and after basin pairs and ordered updates.

The R29 source prints eight representative forks. I checked each of the 64 listed transfers against each of the four square edges. The source fixes the transfer amounts in these examples. I assigned none.

| Relation to watched edge | Comparisons | Changed watched values |
|---|---|---|
| Selected edge itself | 64 | Both |
| Adjacent edge | 128 | One |
| Opposite edge | 64 | Neither |

### One inherited example

Use R29’s order (q00, q01, q10, q11) and watch the first two entries. Each of the following moves belongs to a different surviving class for the same initial state.

    Initial                   (1, 3, 3, 1)         observed pair (1, 3)
    q11 → q10           (1, 3, 4, 0)         observed pair (1, 3)
    q10 → q11           (1, 3, 2, 2)         observed pair (1, 3)

For every one of the eight forks and four choices of watched edge, each class contains exactly one transfer disjoint from the watched pair. Their directions are opposite. The resulting global states differ.

**The pair values alone miss a change elsewhere. They also fail to show that the watched edge itself received a write. These square addresses are test data with no assignment to P1.**

*Sources*  ·  R29 domain  ·  Printed forks  ·  First move  ·  Second move  ·  R31  ·  20 forks  ·  Signature  ·  Choice  ·  16.156

## 5. Why returning to the pair does not suffice

The R37 continuity model narrows the catalogue to neighboring cyclic crossings. It retains all 36 cells. Each has four directed moves, one step in either direction on either factor.

    T² = S¹ × S¹              36 × 4 = 144 directed crossings
    Each primitive crossing changes exactly one basin slot.

All 144 moves are already in the larger structural graph. Across 36 cells and 16 local subsets per cell, including the empty subset, there is no primitive with both slots fixed.

### Can a longer path evade this?

For any nonempty word of these moves, the first letter changes a slot. Therefore no such word fixes both slots at every prefix. With final equality alone, the unfiltered graph permits returns. R41 gives a forward and backward turn on either factor, both with zero net winding and different words.

At finer Resolution an arc can remain inside one basin. But if both full phase paths are constant, their product in the bare torus is constant. Additional History data still require their own operation.

### Two other restricted mechanisms

| Family | Consequence of exact fixation |
|---|---|
| R16 redistribution | The update (d − δ, a + δ) equals (d,a) only for δ = 0. This statement uses the full midpoint coordinates. |
| Frame update | In (32.380b) fixed endpoint frames force both group multipliers to be identities. The corresponding edge transport remains fixed. |

**Equation (34.1086) allows a History change within an identity class. An actual word is still needed, together with evidence tying it to X.**

*Sources*  ·  Crossings  ·  Masks  ·  Returns  ·  Torus  ·  R62  ·  16.157–60  ·  R16.1  ·  32.380b  ·  34.1086

## 6. Can X write while the two tile records stay fixed?

R34 decorates a shared edge with basin values, ordered History and provenance. A fixed ordered pair determines only the first two entries.

    X before = (d, a, Hₓ, Pₓ)             X after = (d, a, H′ₓ, P′ₓ)

Suppose the candidate append e is retained as a genuine occurrence on X. If either endpoint must record it by a nonempty append w to its exact finite History, that endpoint changes.

    length(H′) = length(H) + length(w) > length(H)

This contradicts a fixed full restriction. The same argument applies if a required tile record contains the whole current X row. It suffices that one endpoint can distinguish the proposed write from no write.

### When neither tile records the difference

If the two restrictions omit that field or an earned equivalence identifies its values, the obstruction disappears at that precision. The pair could then carry more information than both endpoints together. This condition alone provides no admissible operation.

For example, suppose a tile stores each incident relation’s latest version. A fresh version on X then changes that tile. If the tile stores only the unchanged basin pair, the same version change could remain local to the relation. R34 leaves this choice open.

Pure Resolution refinement also leaves the underlying relational state fixed. And (17.9a–b) permits a declared identity event to be logged. Its entry can be real evidence without supplying the nonidentity generator required for continuation in (17.22a).

**The decisive question is whether the actual R61 restrictions carry the specific R34 update. The source lists both kinds of record and leaves the assignment of shared History open.**

*Sources*  ·  Row  ·  Access  ·  Tile  ·  Depth  ·  16.155–56  ·  17.9a–b  ·  17.22a  ·  Retention  ·  LayerLog  ·  Refinement

## 7. A relation can change below a coarse reading

R63 supplies the closest explicit example. Its pair object includes shared Resolution, Bandwidth and History. In the archived finite model, the portal p01 carries r0 to r1.

| Comparison | Before | After | Distinguished? |
|---|---|---|---|
| Coarse pair reading | 0 | 0 | No |
| Fine pair reading | 0 | 1 | Yes |
| Route from r0 | Empty word | p01 | Yes |

Five of the eight listed portal edges keep the coarse readout. All eight change the fine pair state. Appending p10 after p01 returns to r0 with a different word. The file lists possible routes and leaves the operative subset to shared Bandwidth.

These are pair readings. They do not tell us how either vertex record changes. Using p01 as the requested X action would require both restriction maps, a P1 assignment and a current admission witness.

### Do the later section models settle this?

R65’s transport sample has two permitted targets with matching vertex symbols and different relation flags. They differ on two edges. The sample does not give an arrow from one of those targets to the other.

R66 explicitly includes change on one pair relation as a candidate. It also explains why agreement on a triangle boundary can leave a filled interior undetermined. The allowed parent extension has to be checked.

**An X action is still worth testing in the richer family. The R63 quotient establishes a mechanism for hidden pair change. Exact preservation of b₁ and s is a stronger requirement.**

*Sources*  ·  R63 pair  ·  Bus  ·  Readout  ·  Carrier  ·  Finite data  ·  Sections  ·  R65 T6  ·  Coverage  ·  Pair action  ·  R66 T2  ·  R47

## 8. The test for a genuine X action

Start from the actual decorated parent at step n. Let e be a proposed event there. Restrict e to X, the original b₁ and s using the inherited maps.

    r(X,e) differs from no write        r(b₁,e) ≃ 1        r(s,e) ≃ 1

Here 1 means the unchanged action at the declared precision. Require evidence that the write belongs to X. For an independent operation, distinguish its cause from an incident update, a closure response or a component of a joint event.

### Test admission before selecting the event

    e ∈ Cand(Ξₙ)                 Hₙ ⋆ e ∈ R(Bₙ)                 A_D(e) = 1

In the common domain of the two rules, the first tests come from the native update law. The last applies the environmental test of (16.118) to an available Bandwidth generator. Use the witnessed translation between the rules. If the domain condition is already included, count it once.

A change over an unchanged dependency is vertical when its base arrow is the identity. Equation (34.2223) admits the diagonal pair. It neither supplies nor forbids another vertical target. The horizontal filter (34.2069) cannot establish a vertical action.

### What counts as completion?

Under the QMO’s unique-class rule, compare the whole surviving family. A unique event among candidates with fixed endpoints need not be unique among all candidates. R31 shows why an unresolved isolated fork cannot append its own solution to History.

**The inherited controls have yet to establish a nontrivial X action in the parent. The absence of an explicit candidate list cannot establish that it is empty.**

*Sources*  ·  Update law  ·  16.118  ·  16.120–22  ·  34.2056  ·  34.2222–26  ·  34.2069  ·  34.2324  ·  R30  ·  R31  ·  R43  ·  Support

## 9. Follow the original b₁ through both restrictions

Start with the actual identity witness w₀ at b₁. Compare the resident obtained through the B host with the resident obtained through X. Require both to carry the same original reference.

Write Tᴮ and Tˣ for the two witness transports and θ for the authorized comparison between them at each cut. With matching intermediate records, require the following square on the tracked witness.

    θᵢ Tᴮᵢ(wᵢ₋₁) ≃ Tˣᵢ(θᵢ₋₁ wᵢ₋₁)               wᵢ = Tᴮᵢ(wᵢ₋₁)

The comparison at the start binds both views to w₀. At each step the square carries their agreement forward. Require a valid joining witness from the original resident at every prefix. By (30.8–10), the joining witnesses then compose wherever their interfaces match.

| Case | Consequence |
|---|---|
| Empty local paths | If the witness action preserves the unit and both routes refer to the same occurrence, they retain w₀. |
| Recorded self-step | Check its actual action on w₀. Coincident endpoint values alone cannot certify that action. |
| Return after a change | Final recovery may hold while an intermediate prefix fails. Equation (30.15) tests every required cut. |

Re-resolution and closure are part of this check. Context changes require their own comparisons. Preserve chirality under the declared transport, the marked u and b₀’s separate lineage.

**This is a sufficient preservation proof for the original resident once the inherited maps and stage evidence are supplied. No universal identity action on all witnesses is needed.**

*Sources*  ·  17.5  ·  30.6–10  ·  30.15  ·  30.21  ·  Mark test  ·  Origin  ·  34.1909  ·  Closure  ·  34.1871  ·  34.1879

## 10. When can the effect reach u?

Equation (34.2075) takes the current connection and the updated History, environment and Bandwidth. The distinction between the two input stages fixes the earliest possible use.

    Cₙ₊₁ = ConnStep(Cₙ, HistLogₙ₊₁, Eₙ₊₁, Bₙ₊₁)

| Order of operations | Required evidence |
|---|---|
| 1   Authorize e | The old decorated source must already permit e. A potential event contributes no completed append. |
| 2   Complete the step | Retain the stage witnesses for transport, re-resolution and recursive closure. Verify both endpoint restrictions. |
| 3   Update the controls | Append the admitted event and determine the actual support data supplied to the next connection. |
| 4   Select at u | Use the new decorated source and the controls available before the marked departure is chosen. |

If e is completed at step n, it can affect selection at n + 1 provided the connection uses the changed input. If departure was already chosen in that same transaction, its eventual History cannot be used to justify the earlier choice.

### A joint operation needs its own evidence

A parent update may contain both the X effect and a movement from u. For a causal claim inside it, exhibit an intermediate stage with the updated controls available before the departure selection. A serial order inferred from the final state would be insufficient.

**A parent History read is one route. Updated environment or Bandwidth could also carry a consequence of X even if u cannot recover the write itself.**

*Sources*  ·  Coupling  ·  Update order  ·  Completion  ·  Append  ·  17.23  ·  34.2058  ·  34.2071–75  ·  34.1898  ·  30.44  ·  Joint  ·  Local data

## 11. Which change would actually matter at u?

Compare two admissible cases with the same prior connection, mark and unrelated inputs. Let D be the common set of formal marked departures. M₀ and Mₑ are the corresponding updated permission sets without and with the X effect.

    Allowed₀ = D ∩ M₀                  Allowedₑ = D ∩ Mₑ
    Allowedₑ △ Allowed₀ = D ∩ (Mₑ △ M₀)

The triangle denotes symmetric difference. A lift changes permission exactly when it belongs to D and to just one permission set. To open a previously blocked departure the first allowed set must be empty and the second nonempty. Exchanging two permitted routes is a different result.

### An obstruction when the endpoint records are fixed

Suppose all controls used at u are determined by the two unchanged records and other fixed data. Substitution gives identical inputs to the same local rule, hence identical permissions. The conclusion persists for successive stages as long as this dependence is maintained.

For a genuine difference, some input must carry information beyond those fixed records. A distinct parent History entry is enough only if the rule responds to it. A change in the global connection elsewhere would not suffice.

### An archived comparison

The E033 diagnostic changes only corridor availability among four directions. A target requiring corridor can distinguish its two cases. A target using only the other three cannot. E033 explicitly uses a diagnostic gate. No such gate is assigned to P1 here.

**The formula tests permissions on comparable lifts. If the formal family changes too, compare the actual marked sets with a declared identification. Selection and completion remain separate.**

*Sources*  ·  Controls  ·  34.2067–71  ·  34.2075  ·  34.2106  ·  L24  ·  E033 directions  ·  Scope  ·  Selection  ·  7.18  ·  7.21

## 12. Where the derivation stops

ER185 excludes a direct fixed-pair substitution in the available catalogues. The open case is an event on X whose effect is absent from both exact tile restrictions yet available to the next connection at u.

### A concrete test using the directed relations

If X carries a transport g from b₁ to s and the relation from s to u carries J, a permitted comparison at u can examine J after g. With J fixed, it distinguishes g and g′ only if the two composites differ at an accessible input or in a readable domain condition.

    Same input z at b₁                   J(g(z)) ≁ J(g′(z))

At the original input, if g and g′ both deliver exactly the same s record and J reads only that record, the two answers are equal. Any difference here needs a richer input or a change in J. This test requires evidence already available before departure. No inverse portal or later loop is assumed.

### Verification

The checks cover the 360 database transitions, 144 cyclic crossings, 64 archived transfers, eight R63 portal edges and the stage and permission comparisons. The finite tests check the deductions within their stated domains.

### Proposed ER186

Derive exactly what the R61 tile records at b₁ and s inherit from X. Determine whether the R63 pair record can change independently of those restrictions and which input of (34.2075) can first detect it at u.

**P1 remains unresolved under (31.32). No arbitrary coefficient, new attachment, transition or selector has been supplied. Frozen r19 is unchanged.**

*Sources*  ·  Composition  ·  34.2063–65  ·  Loop scope  ·  Descent  ·  Directed Road  ·  R34  ·  Tile  ·  R63  ·  Connection  ·  31.32  ·  GR QMO
