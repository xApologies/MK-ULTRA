# aera · ER190 · Parent positions and closure

30 December 2026 · Frozen r19 · Roadmap task 1 · Following ER189

Each section corresponds to one page of the report. The linked source ranges are indexed in ER190_sources.tsv. Equations without source numbers are deductions or diagnostic notation used here.

## 1. Do the two refreshes share one event?

At the registered Genesis contact P1, a tile can keep its label while both of its incident relations change. The question is whether their records identify the same parent event in time for the next decision at u.

**An intact parent History keeps the event position and witness. The rules examined do not require t or b₁ to keep a separate local copy. They also leave the predeparture read at u unproved.**

| Question | ER190 finding |
|---|---|
| What must persist? | When the distinction matters to the retained identity or to a later guard, the witnesses must collectively recover it. An occurrence reference can do this without a second event counter. |
| What can u infer? | In the finite comparison, the two matched updates need only be ordered as earlier, same entry or later. A and Y can supply this comparison without a B chart at u, if the parent authorizes the read. |
| What does it decide? | Different primitive entries exclude one joint event for those two effects. A shared entry still needs its internal path and the stages that produced the effects. The same entry alone cannot force coordination. |

### A stronger test of ER189

Grouping changes as well as ordering them gives 520 descriptions. The separate lists of pair changes reduce them to 350 readings. One comparison of the correct two positions resolves all 85 three-way ambiguities. Comparing the latest entries can miss a later overwrite.

**Roadmap task 1 remains open. P1 is unresolved under (31.32). The result introduces no new generator, clock, selector or numerical coefficient.**

*Sources*  ·  P1  ·  Distributed History  ·  R34  ·  LayerLog  ·  Gate  ·  31.32  ·  Joint event

## 2. What changes at a fixed tile?

Use the four ordered pairs inherited from ER189. The letters a, b, c and d below stand for basin labels at the four distinct addresses. B names a pair here. Bandwidth is written out.

**Lower pair records**  ·  A joins s and t, X joins b₁ and s, Y joins b₀ and t, and B joins b₀ and b₁. X and Y are conditional relations. Lines in the PDF indicate pair membership only.

In the conditional four-relation network, changing s refreshes A and X. Changing b₀ refreshes Y and B. At t the relevant rows are A and Y. At b₁ they are X and B. Each connector can therefore encounter two refreshed rows without changing its own label.

    A = (s,t)      X = (b₁,s)      Y = (b₀,t)      B = (b₀,b₁)

R01 identifies the shared null q and keeps N, both source tags, the mirror relation and the Fusion witness. The fills at b₀ and b₁ remain distinct. The contact supplies no unique numerical basin assignment. The mixed relations must themselves be active at the comparison depth.

R61 stores the color, Resolution context, available Bandwidth, ordered provenance and closure context separately. A constant color does not freeze the remaining fields or prove that the same occupant stayed present.

**R34 makes the forward implication precise. A change refreshes the participating incident relations. A refresh does not identify its cause without a witness.**

*Sources*  ·  Contact  ·  Residue  ·  16.155–6  ·  Star  ·  Definition 52.1  ·  Tile  ·  Fixed component  ·  Lift  ·  Gluing  ·  Profiles

## 3. Where the position has to survive

Fix one parent occurrence, one version of its ordered word and one depth. Let j count completed parent entries along that word. It is an ordinal, with no conversion to a physical time.

### The parent and the local records serve different purposes

The full LayerLog in (34.1788–89) retains each event’s witness and original position across orbit and stratum levels. These levels do not label the rows A, X, Y and B. A further restriction must associate an incident refresh with the event that produced it.

| Record | What follows from the source |
|---|---|
| Parent LayerLog | An event can be located within the parent word. The update signature (34.1790) leaves the particular update law to the realization. |
| R34 and R63 | Each live relation has ordered History. The first entry of one local word and the first entry of another can come from different parent positions. |
| R11.9 and A16 | The derivation must preserve the required provenance. Compatible witness fragments can jointly recover a distinction that neither tile alone contains. |

### A constructive test of necessity

Give each row its own ordered refresh references. Keep the correspondence from those references to parent positions and stages in the parent witness. A reader of the complete witness can recover the grouping even though neither connector holds a parent index. This is a possible representation of the required evidence.

**Thus a duplicate local position is unnecessary for global recovery. If the contract requires the distinction, erasing the last recoverable correspondence would fail that contract.**

*Sources*  ·  A16  ·  16.155  ·  Access  ·  R11.6  ·  R11.7–9  ·  Road word  ·  34.1788–9  ·  34.1790  ·  GraphHist  ·  Recovery

## 4. Which two entries should u compare?

Write S for the specified change at s and C for the specified change at b₀. Match the changed argument, its incoming version and its actual role in the operation. Comparing timestamps on the latest rows loses these distinctions.

    At t       compare j(A from S)  with j(Y from C)
    At b₁    compare j(X from S)  with j(B from C)

Here j refers to the parent entry producing the indicated effect. In a faithful restriction of the same two changes, A and X resolve to the same S entry, and Y and B to the same C entry. The two comparisons must then agree. The rows may have different local ordinals.

| Observation | Conclusion at the specified parent resolution |
|---|---|
| j(S) < j(C) | The s effect belongs to an earlier entry. Two distinct primitive entries cannot be the same joint event. |
| j(S) = j(C) | Both effects belong to one entry. Inspect the selected transport, internal path, re-resolution and closure before attributing the two effects to one joint action. |
| j(S) > j(C) | The b₀ effect belongs to an earlier entry. The same exclusion for that pair of primitive entries applies. |
| Unmatched | Absent, ambiguous or inconsistent references give no positive comparison. Verified absence of a required effect defeats that specific claim. |

For a merge, first verify occurrence identities, version, scope and compatible payloads. Identify equal entries and combine the strict orders. Opposite strict orders on the same two events create a cycle. No ordered parent can satisfy them.

**An acyclic merge admits an ordering of the recorded constraints. It does not prove that the references are genuine or that only one ordering was possible.**

*Sources*  ·  Merge  ·  Typed order  ·  17.5  ·  17.9a–b  ·  Positions  ·  GR QMO  ·  Portal  ·  Witnesses

## 5. From 275 serial orders to 520 groupings

Repeat the six-label comparison of ER189 with one extension. Allow several changes to appear in the same reported parent entry. Each changed role moves once. No independent refresh, return, hidden entry or further label change is included.

    Q(i,j) = floor((i+j)/2)       Q(A) = Q(X) = Q(Y) = k
    S changes s       T changes t       C changes b₀       b₁ stays fixed

Use ER189’s 60 eligible starts and 190 start and target pairs. The prescribed X change sends a to its adjacent label r while keeping d fixed. At the start b = d and c equals a or r. Test the three means at every reported boundary. Retain the two ordered slots of each pair.

| Changes | Pairs | Per pair | Permitted groupings |
|---|---|---|---|
| S | 60 | 1 | S |
| S and C | 60 | 3 | SC, S·C, C·S |
| S and T | 25 | 2 | ST, S·T |
| S, T, C with c = a | 25 | 6 | STC, SC·T, S·TC, C·ST, S·C·T, C·S·T |
| S, T, C with c = r | 20 | 4 | STC, ST·C, S·TC, S·T·C |

A dot separates parent entries. Letters together share an entry and specify no internal order. In particular, SC describes one observed grouping. A coordinated path, a compound operation and a closure response can require different witnesses under that description.

    60 + 60 × 3 + 25 × 2 + 25 × 6 + 20 × 4 = 520

**These are possible descriptions under a label test. They carry no probabilities or claim of physical admissibility. The number of actual generators at P1 remains unknown.**

*Sources*  ·  Label mean  ·  Crossings  ·  Available subset  ·  Anchors  ·  Rows  ·  Network  ·  Word  ·  Episode

## 6. One extra comparison resolves every tie

Keep each initial assignment and the four separate sequences of ordered pair changes. A row records the two resulting arguments whenever either changed. Delete the parent indices from these lists.

| Information retained | Views | Ambiguity left |
|---|---|---|
| Four separate lists | 350 | 85 groups of three |
| Lists and same-entry answer for S,C | 435 | 85 groups of two serial orders |
| Lists and latest A,Y order when C occurs | 470 | 25 groups of three |
| Lists and matched S,C order | 520 | None in this comparison |

### Why the comparison suffices

A tells whether S and T are earlier, together or later relative to one another. Y does the same for T and C. No row sees both S and C. Add their three-way comparison. All pairs of changing roles are then ordered, which determines the ordered groups exactly.

The first 60 ties compare SC, S·C and C·S. The other 25 have the same alternatives followed by T. Within each triple the local lists coincide. Any extra reading that separates all three must admit at least three answers within that triple.

    265 unique lists + 85 ambiguous lists = 350 views
    265 single descriptions + 85 × 3 alternatives = 520

**For the question “same entry or separate?” one equality answer suffices once the two causes are matched. Recovering the ordered word also needs the direction of separation.**

*Sources*  ·  Sufficiency  ·  Recovery  ·  L24  ·  Local lists  ·  Words  ·  Append  ·  Interleaving

## 7. How a later t change hides the order

Take the initial tuple (s,t,b₀,b₁) = (1,3,1,3). End at (2,2,2,3). All three relevant means round down to 2 at every displayed cut. The b₁ label stays fixed throughout. The t label stays fixed until the last entry.

| Grouping | Intermediate tuples | Matched S,C | Latest A,Y |
|---|---|---|---|
| SC·T | (2,3,2,3) | Same entry | Same entry |
| S·C·T | (2,3,1,3), (2,3,2,3) | S earlier | Same entry |
| C·S·T | (1,3,2,3), (2,3,2,3) | C earlier | Same entry |

Each description produces exactly these four local sequences, including the initial values. T changes the second argument of both A and Y. Those two latest entries therefore identify T in all three descriptions.

    A    (1,3) → (2,3) → (2,2)        X    (3,1) → (3,2)
    Y    (1,3) → (2,3) → (2,2)        B    (1,3) → (2,3)

Of 410 descriptions containing both S and C, 250 end with matching latest A and Y positions. In 120 of those, S and C occurred in different entries. The matched comparison avoids every such error.

### Why b₁ appears to do better

X and B see only S and C in this test. Their last changes are the designated ones. A later independent refresh, an excursion or a change at b₁ invalidates that shortcut unless a further witness identifies the original effects.

**In the 60 pairs where t and b₁ both stay fixed throughout and S,C occur once, either aligned pair works. Local entry numbers alone still fail.**

*Sources*  ·  Readout  ·  Incident rows  ·  Paths  ·  Match  ·  Stages  ·  LayerLog  ·  Read criterion

## 8. Can u see enough before it chooses?

Fix the incoming History h and current parent. Only information already authorized at the decision can influence that departure. A later output can answer a retrospective question.

### A sufficient read with no fourth chart at u

Under the ER177 chart convention, u belongs to A, X and Y. The B chart does not contain u. If the active section at u exposes A and Y with the two required parent references, compare their s and b₀ changes there. The same comparison can use X and Y. This bypasses any need to assume a local copy of B at u.

The R09 extension supplies a route History class. It suffices only if the class, together with the other permitted inputs, resolves the question. A position in a route need not be a position in this parent word. A certified map or an adequate equivalent observation is needed.

    Oᵤ(h) = Oᵤ(h′)   implies   answer(h) = answer(h′)

This must hold for all admitted possibilities at the same decision scope, keeping an undefined answer distinct. Necessity follows because a decoder gives one value per input. For sufficiency, assign each attained observation its common answer. Authority to perform the read is a separate check.

### The limit at P1

A shared face or a globally recoverable witness alone does not establish the Bandwidth-available section, HistRead assignment or GuardPick input. If an update consumes History, its provenance must include that input. No such matched P1 input follows from the registered contact.

**For a proposed action, its declared path can be inspected if supplied. Its own completed append cannot be used to justify its prior selection. Equation (34.2075) concerns the next connection.**

*Sources*  ·  R08  ·  R09  ·  Verifier  ·  Overlap  ·  Sections  ·  Boundary  ·  34.877  ·  Access  ·  30.44  ·  L24  ·  Input  ·  GuardPick  ·  Timing  ·  34.2075

## 9. Can conservation force the exchange?

R16 gives a sharper test within its own closed redistribution model. It assumes internal transfers preserve the sum of exact coordinates. The registered P1 contact does not impose that assumption.

    Δxₛ + Δxₜ + Δx(b₀) + Δx(b₁) = 0
    If both connector coordinates return,   Δx(b₀) = −Δxₛ.

This forces an opposite net change when s changes and the two connectors are restored. It leaves the order and route undecided. If the original and final states also have the exact R17 diagonal form with s and b₀ opposite, their changes must be equal. Both then vanish.

### A controlled comparison with the 190 targets

As a separate test, put each of the six labels at its existing R16 grid anchor and allow both directions on all four square edges. Work in grid units. Only 55 targets preserve the sum. Of these, 25 change s and t along A. The remaining 30 exchange the s and b₀ values. All 30 have two-step routes through either connector.

| Via t | Start | Intermediate | Finish |
|---|---|---|---|
| s first | (1,3,2,3) | (2,2,2,3) | (2,3,1,3) |
| b₀ first | (1,3,2,3) | (1,4,1,3) | (2,3,1,3) |

Both examples keep b₁ fixed, restore t and keep all four rounded pair means at 2. Across the 30 exchanges there are 100 shortest two-transfer routes. Requiring both connectors to remain exactly fixed after every individual transfer removes all of these routes.

**No R16 rule here identifies a joint event. Boundary exchange, a different coordinate realization or a merely unchanged color removes the basis for the conservation inference.**

*Sources*  ·  R16 grid  ·  Conservation  ·  Boundary  ·  Incidence  ·  R17  ·  Returns  ·  Scope  ·  Labels  ·  Joint paths

## 10. A shared entry is only the first test

The QMO definition requires one coordinated path over a finite connected region of the operative dependency graph. It retains that path inside the joint History entry. A common position gives no such path by itself.

    J = [Γ]       Γ maps [0,1] into the constrained states on the support.

| Evidence | What it establishes |
|---|---|
| Two primitive entries | Exclude one joint entry for those two particular effects. A longer coordinated process could still contain both. |
| One parent entry | Locate both effects in one transaction. Verify whether each belongs to the selected transport, to a response during closure, or to a coarser report of several substeps. |
| One coordinated path | Verify connected support and the dependency preventing factorization into independent actions. A stationary component is allowed in R61. Its actual participation needs evidence. |

### Every finite grouping admits a serial refinement

Whenever T changes, S must occur by T. For triples starting at c = a, C must also occur by T. For triples starting at c = r, T must occur by C. These constraints have no cycle. Break a tie in any order respecting them. All inserted cuts pass the three label tests.

Exactly 410 groupings have one such refinement and 110 have two. This proves the rounded labels never force an indivisible event. It does not supply an available intermediate lift or license splitting a witnessed joint action.

**R62 leaves the response of an unchanged neighbor to the coupling law. The separate semantic closure of the joint-event definition does not decide that response at P1.**

*Sources*  ·  Joint path  ·  R62 alternatives  ·  Support  ·  Cases  ·  Operator  ·  34.487–90  ·  Graph  ·  Append  ·  Episode  ·  Typed swaps

## 11. What the successful action must carry

All alternatives start at the same incoming parent and History. Recheck a later serial step against its own updated prefix. A successful test on one branch cannot supply a missing witness on another.

| Stage | Evidence on this very operation |
|---|---|
| Before departure | Inventory the generators under (28.5). Filter each candidate using the same retained prefix under (8.3). Compare every surviving class under (8.4), including choices with a different X result. |
| Selected transport | Bind the actual R47 token, source, lift, target and History to the marked u and receiving s. Verify the support and distinguish direct participation from a later response. |
| Re-resolution | Recover the versions and causes of the affected A, X, Y and B updates where present. Retain the correspondence through the seed, byte and block reads. Check the stage interfaces in (17.5). |
| Recursive closure | Follow the incoming b₀ identity through Y and B and b₁ through X and B. Check chirality, invariant residue, N at q, both source tags, Fusion witness and the marked primitive address. |
| Completed append | Retain the chosen event once under (8.5) and its internal witnesses. Preserve the actual order for successive events. Renew History, environment and Bandwidth for the next connection. |

A unique class still requires an admitted representative or proof that completion is independent of the representative. To claim forced coordination, the required property must also survive the allowed choice within that class.

The fixed-frame construction (32.380a–c) appends GraphHist at its mark. With u as mark, an edge whose ends are both elsewhere is unchanged by that frame action. This construction alone supplies no lower s,b₀ exchange.

**The sources examined do not certify a complete P1 action meeting all these conditions. They also do not show that every candidate fails.**

*Sources*  ·  28.5  ·  8.3–5  ·  R47  ·  17.5  ·  Pipeline  ·  GR QMO  ·  30.10  ·  30.15  ·  32.380a–c  ·  Guards  ·  34.2075

## 12. The remaining test is at the incoming state

ER190 separates what the parent can preserve, what a local reader can recover and what the physical update requires. These questions have different answers at P1.

| Finding | Disposition |
|---|---|
| Two row refreshes | Required when their respective role changes participate in the admitted R34 relations. The connector’s own label may remain fixed. |
| Common parent position | Necessary for restrictions of the same primitive entry. Neither equal local ordinals nor a shared endpoint proves this. No compulsory local duplicate follows. |
| Predeparture read | An authorized comparison of the appropriate A and Y entries would suffice in the finite test. The actual restriction from parent History to the inputs at u remains unestablished. |
| Coordinated update | Different verified primitive entries exclude one event for those effects. A common entry alone neither forces nor excludes a nonfactorized path through closure. |

### ER191  /  Proposed next investigation

At the same incoming P1 History, derive the admissible intermediate states for S before C and C before S. Compare those two serial possibilities with a single joint path. Determine whether Bandwidth, identity or recursive closure excludes both intermediate states while still admitting the joint path.

An excluded intermediate state can rule out a serial route. Even the failure of both serial routes would require a separate existence proof for a joint path. Include all other candidates at the realization gate.

**The physical continuation remains unresolved. No change to frozen r19, no arbitrary coefficient and no promotion to a physical metric or quantum-gravity result.**

*Sources*  ·  16.155–6  ·  Fragments  ·  Ledger  ·  Read  ·  Gate  ·  Update  ·  Joint  ·  Frontier  ·  31.32  ·  GR QMO
