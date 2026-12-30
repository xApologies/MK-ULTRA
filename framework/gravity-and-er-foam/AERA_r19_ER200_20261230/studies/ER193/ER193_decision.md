# aera · ER193 · Ordered transfer at the shared interface

30 December 2026 · Frozen r19 · Roadmap task 1 · Following ER192

Each section corresponds to one page of the report. The linked source ranges are indexed in ER193_sources.tsv. Equations without source numbers are deductions or diagnostic notation used here.

## 1. What does the shared interface require?

At t or b₁, an incoming transfer and an outgoing transfer can leave the connector unchanged. ER193 asks whether Genesis requires them to occur together and checks that requirement before admitting either leg.

**Genesis requires ordered records on shared relations. It also requires an interface certificate when two events compose. Neither requirement alone obliges the first event to include the second.**

| Question | Finding at the P1 contact |
|---|---|
| Is there evidence of activity? | Yes. On the active square, either isolated leg changes the connector and refreshes both incident relations. A paired exchange also refreshes both. Counting those records cannot exclude the isolated legs. |
| Can one leg match the exchange? | No, if the test requires a common transfer amount across both boundaries with the connector restored. That condition still allows the same endpoint exchange through the opposite connector. |
| When does Genesis test? | The proposed History extension is tested before selection. The completed event is recorded later. No examined P1 rule shows that the earlier test requires the two transfers together. |
| Can the route be recovered? | A sufficiently detailed proposed action or a supplied continuity law on fixed support can identify it. The ordered endpoint values alone cannot. |

### What this establishes

We can specify evidence that would separate an exchange from either single leg, and evidence that would attribute it to a particular connector. Whether the active P1 generator uses either distinction remains open.

**No coefficient, preferred direction, extra gate or physical identification has been supplied by hand. Frozen r19 is unchanged.**

*Sources*  ·  16.155–56  ·  10.141–42  ·  8.3–5  ·  16.165  ·  R34  ·  P1  ·  31.32

## 2. The two rows meeting at each connector

Write H for the proposed donor and L for the proposed receiver. These are s and b₀ in either order. Call the connector under test m and the other one n. The comparison includes both routes from the same parent and retained History.

**Lower pair records**  ·  A joins s and t, X joins b₁ and s, Y joins b₀ and t, and B joins b₀ and b₁. X and Y are conditional relations. Lines in the PDF indicate pair membership only.

At t the active rows would be A = (s,t) and Y = (b₀,t). At b₁ they would be X = (b₁,s) and B = (b₀,b₁). Keep the original order of the operands. Comparing them in route order requires the corresponding address maps.

### Which interface is inherited?

R01 and R05 record a different interface. The Fusion seam identifies one pair of null occurrences at q, whose label remains N. Its external witness retains the two origins. Neither that seam nor the shared address supplies a transfer amount on either occupied route.

On each admitted Resolution relation, (16.155) supplies distinctions and ordered update History. R34 requires incident records to change when a slot changes. Its own color can stay fixed while both incident relations acquire new records.

**The order of the two slots, the direction of a proposed transfer and the order of completed events are three separate facts.**

*Sources*  ·  R01  ·  Fusion witness  ·  A15–16  ·  Interfaces  ·  §16.567  ·  16.155–56  ·  Rows  ·  Partner  ·  Relation

## 3. What can be tested before the event?

Let z be the full incoming parent, h its retained History and a a proposed event. Compare the pair and every isolated alternative at the same z. A proposed extension can be examined before it becomes a fact.

    Available(z) = { a in NextOptions(z)  |  h ⋆ a in WordFamily(B) }

| Stage | What the sources supply |
|---|---|
| Propose | Genesis (16.165) starts with History-decorated candidate lifts. A candidate can distinguish its intended support if the representation actually carries that information. |
| Filter | Equation (8.3) tests the extension against the current Bandwidth language. The earlier History h alone is common to all the candidates. The different proposed events can yield different verdicts. |
| Select and witness | A supplied connection may select a surviving lift. The completion gate then tests the selected event. Under (8.4) multiple inequivalent classes remain potential. Neither formula supplies a tie breaker. |
| Complete and renew | In (8.5) the realized event is transported, re-read and closed, and its History is appended. Equation (34.2075) can then use renewed inputs for the next connection. |

The Genesis sequence and the decorated-state gate have distinct stated inputs. Applying both to P1 requires the identification of their candidates and tests. An unresolved event cannot supply its own completed History to break a tie.

**A test may use predicted consequences if a declared rule computes them. A record first created on completion cannot decide its own admission.**

*Sources*  ·  16.165  ·  10.7  ·  8.3–5  ·  Update  ·  A19  ·  Selection  ·  34.2075  ·  16.120–22

## 4. When must two actions agree?

A serial composition and a single joint event ask different questions of the shared interface. A valid answer for one cannot be transferred automatically to the other.

### Two completed stages

    Dom(g ∘ f) = { z in Dom(f)  |  f(z) in Dom(g) }

For the serial path, (10.142) and (17.5) require the first output to satisfy the second input, with both stage witnesses and the interface certificate. If g requires the particular occurrence produced by f, a different occurrence with the same labels can fail. This requirement concerns the composite. It leaves the separate domain of f intact.

### One coordinated event

The QMO permits one connected, nonfactorized path with one parent entry and an internal witness. A2 gives no converse factorization. A3 compares two presentations of the same dependency arrow. The two different arrows H → m and m → L do not acquire a common action from A3.

    Evolution on an admitted overlap      gᵢⱼ Eⱼ  ∼  Eᵢ gᵢⱼ

Equation (34.2101) tests agreement in a specified comparison. Equation (34.2106) separately requires an action on families of available lifts, at fixed History and environment. Occupancy gluing supplies neither that action nor access to a common event record.

**An isolated leg still requires the passive side to refresh. Forcing that side to keep its old row would rule out a response R34 actually requires.**

*Sources*  ·  10.142  ·  17.5  ·  §25.3  ·  E019  ·  A1–2  ·  A3  ·  34.2101–3  ·  34.2106–9  ·  34.2314  ·  R34  ·  Scope

## 5. A transfer leaves two boundary changes

Use the conservative R16 carrier as a conditional calculation. For two adjacent slots, an internal transfer preserves their sum. A change of that sum measures net exchange across the boundary of those two slots.

At one common comparison, write δH, δm and δL for the changes of the indicated slot values. Measure the loss from the first pair and the gain of the second. Positive Δ denotes the proposed transfer amount.

    P = −(δH + δm)                   Q = δm + δL

| Proposed action | Changes (H, m, L) | P | Q | Rows at m refreshed |
|---|---|---|---|---|
| No change or event | (0, 0, 0) | 0 | 0 | Neither |
| H → m only | (−Δ, +Δ, 0) | 0 | Δ | Both |
| m → L only | (0, −Δ, +Δ) | Δ | 0 | Both |
| Balanced via m | (−Δ, 0, +Δ) | Δ | Δ | Both |
| Balanced via n | (−Δ, 0, +Δ) | Δ | Δ | Both |

For the balanced result, each pair taken alone has a nonzero sum change. Neither restriction can be a closed, standalone transfer on that pair. The other side of its boundary must account for the difference. The table also shows why merely requiring both records to refresh would admit either leg.

**P = Q = Δ excludes both isolated legs and inactivity on this test. It measures two boundary exchanges. It does not identify where the transferred amount passed.**

*Sources*  ·  Pair law  ·  Boundary  ·  Incidence  ·  Midpoints  ·  Rows  ·  Scope  ·  Response  ·  Idle

## 6. Why the other route looks identical

Let a and b be the net transfers H → m and m → L. Let c and d be the corresponding transfers through n. For the forward comparison take all four amounts nonnegative. The square is closed to other exchanges.

    (δH, δm, δL, δn) = (−a−c, a−b, b+d, c−d)
    P = b+c                         Q = a+d

If P = Q = Δ, then c = Δ − b and d = Δ − a. Put r = a − b. Substitution gives the entire family of changes consistent with the two readings.

    (δH, δm, δL, δn) = (−Δ−r, r, Δ−r, r)

The connectors can drift together. Checking δm = 0 removes that possibility and fixes the endpoint exchange exactly. The remaining transfers satisfy

    (a, b, c, d) = (λ, λ, Δ−λ, Δ−λ)       with 0 ≤ λ ≤ Δ

Here λ names the remaining unknown amount. The difference between two solutions is a multiple of (1, 1, −1, −1). This circulation changes no slot. The ambiguity survives even if every ordered before-and-after pair is retained.

### What would suffice?

An independent reading of a fixes b = a − δm, c = −δH − a and d = δL − b. At one indivisible grid unit there are only two forward splits. A verified record of whether H → m actually carried that unit resolves them.

**This determines net amounts in the stated model. It still cannot recover canceled movements, transaction boundaries or temporal order.**

*Sources*  ·  Incidence  ·  Route  ·  4.12  ·  History signature  ·  Transaction  ·  17.6a–b

## 7. What survives the two boundary tests?

Take the 30 conservative starts from ER191. Fix m = t and n = b₁ for the table, with both donor directions included. Each of the four proposed edges carries zero or one inherited grid unit. This gives 16 choices per start.

| Condition | Full grid 0 to 7 | Named range 1 to 6 |
|---|---|---|
| All resulting slot values fit | 480 | 368 |
| Exactly one edge acts | 120 | 100 |
| Single edges passing P = Q = 1 | 0 | 0 |
| Any support passing P = Q = 1 | 120 | 100 |
| Also require δm = 0 | 60 | 60 |
| Also require transport on H → t | 30 | 30 |

The 120 full-grid matches consist of four patterns at each start. Send one unit through t, send it through b₁, send one into each connector, or send one out of each. The last two patterns move both connectors. The additional value check removes them.

### One example in slot order (s, t, b₀, b₁)

    Start                 (2, 3, 1, 3)
    Via t or via b₁       (1, 3, 2, 3)
    Both receive          (0, 4, 1, 4)     Both send   (2, 2, 3, 2)

Every displayed outcome gives P = Q = 1. The zero in the third line belongs only to the full grid. The final test in the table asks for a specified route. Reversing the requested connector gives the same count.

**The counts are exact comparisons of proposed net changes. The grid bounds say nothing about P1 permission, likelihood or closure.**

*Sources*  ·  R17 grid  ·  Anchors  ·  Capacity  ·  Incidence  ·  Bandwidth  ·  Scope

## 8. Can the native stress reveal activity?

Equation (N.7b) provides a separate test on continuity values. Use precisely two incident contributions at m evaluated together. Call them p and q, each the corresponding historical affinity times the neighbor’s continuity difference from m.

    U = p + q                S = |p| + |q|
    δCₘ = FluxPair · U       S = CtyStress at m

S measures the magnitudes before multiplication by the declared coupling. With nonzero coupling, the following conclusions require no numerical choice for it.

| Comparison | What follows from the two terms |
|---|---|
| U = 0 and S = 0 | Both terms vanish. This is zero continuity flow. There could still be an event of another kind. |
| U = 0 and S > 0 | p = −q ≠ 0. The connector receives and releases equal amounts. An isolated nonzero contribution cannot satisfy these conditions. |
| S > ∣U∣ | The two terms have opposite signs. The smaller magnitude is (S − ∣U∣) / 2. A residual change can remain. |
| S = ∣U∣ > 0 | One leg alone is possible. So are two nonzero terms with the same sign. |

A specific direction requires the labeled signs of the actual fluxes. Swapping the two contributions preserves U and S. Other neighbors, sources or sequential reevaluation require a fresh calculation.

**This tests simultaneous flow. In (N.7b) stress enters the sign-flip test. The formula does not make positive stress a Genesis requirement for admitting an event.**

*Sources*  ·  N.7a  ·  N.7b  ·  N.7c and limits  ·  Sector balance  ·  Carrier scope  ·  Chirality

## 9. When the flow law fixes the route

Use the QMO’s unsaturated linear continuity law on a selected support with fixed response weights. First assume free stationary connectors without other sources. These potentials are separate from the R16 grid labels.

Write A and B here for the two positive edge weights on branch j. For endpoint continuities x and y, absence of storage at the connector forces the two directed edge flows to agree.

    A(x − zⱼ) = B(zⱼ − y)
    zⱼ = (Ax + By)/(A + B)         Kⱼ = AB/(A + B)
    Fⱼ = Kⱼ(x − y)

A missing link gives no through-flow on that branch. For two parallel branches and a nonzero total F, division by their combined conductance fixes the split.

    F(t) = F K(t) / [K(t) + K(b₁)]
    F(b₁) = F K(b₁) / [K(t) + K(b₁)]

If both conductances are positive, both routes must carry flow. A free connector with only one link equilibrates to its neighbor and carries zero stationary flow.

### A stronger exclusion on the full square

Even without stationarity, one nonzero edge is impossible when all four weights are positive. Zero flow along the three remaining edges forces equal potentials at the ends of the first. Likewise, an unused alternate path forces x = y, which rules out directed flow down both legs of the proposed route.

QMO 165 requires selected support. QMO 128 reads redistribution from the selected corridor ledger. R47 explicitly withholds identification of the portal token with a runtime edge. The P1 contact supplies no verified identification of these carriers.

**This conditional law can remove the ambiguity of net amounts. It cannot establish a pre-admission obligation, identify the original occupants or order their events.**

*Sources*  ·  Interior  ·  4.11–12  ·  4.16  ·  34.8–10  ·  QMO 165  ·  Capacity  ·  Feasibility  ·  R5  ·  Limit

## 10. Can a single crossing exclude either leg?

R37 gives a useful conditional test. A primitive crossing of an ordered two-slot cell changes one slot by one neighboring sector. R61 supplies the seed torus model. Test the extra hypothesis that each parent event projects to at most one such crossing per tested row.

| Named cases | All | Seeds A, B tested | All four rows tested |
|---|---|---|---|
| No transfer | 30 | 30 | 30 |
| Single leg on A or B | 50 | 0 | 0 |
| Single leg on X or Y | 50 | 50 | 0 |
| Balanced via either route | 60 | 60 | 60 |
| Other proposed supports | 178 | 0 | 0 |
| Total | 368 | 140 | 90 |

An isolated transfer changes both slots on its own edge. On a seed edge that costs two primitive crossings. A mixed leg changes one slot in each seed, so each seed separately passes. A balanced exchange changes s and b₀, which lie on opposite corners. Every row sees just one slot change.

With the seed test alone, each route has a mixed edge that escapes this objection whenever its values fit. Extending the test to X and Y removes all remaining isolated legs, while still failing to distinguish the two paired routes.

**The extension is unproved. R34 assigns shared relations to admitted boundaries. It does not make every such relation a seed torus or limit a parent transaction to one projected crossing. R61 also permits longer paths and joint events.**

*Sources*  ·  R37  ·  Masks  ·  Seed torus  ·  Joint paths  ·  Edges  ·  Relational state  ·  Structure

## 11. What a decisive record would have to show

A proposed transfer must be compared with all allowed responses on the other side. The absence of flow there does not imply that its relation, contents or History remain literally unchanged.

### A test for an actual overlap rule

Compare restrictions at the same incoming prefix in a common admitted chart. Let L₊ and R₊ collect interface effects of active left and right actions. Let L₀ and R₀ include every allowed nontransferring response, including compulsory incident refreshes.

    Paired match                 L₊ ∩ R₊ ≠ ∅
    No incoming alone         L₊ ∩ R₀ = ∅
    No outgoing alone         L₀ ∩ R₊ = ∅

These conditions decide matching if the rule compares equality of those effects and all other compatibility data are included. An intersection alone cannot construct a global supported action. If one alternative response matches, this particular test cannot reject that alternative.

### Direction and order need a witness

R47 distinguishes transactions by their identity, selected lift and ordered provenance. R63 retains portal words. A single coordinated event needs its own witness. A serial account needs the intermediate state and the two stage witnesses. An ordered list of edges alone can lose the boundary between events.

**A reader can decide a question only when all cases indistinguishable to that reader give the same verdict, including whether it is defined. P1 must expose the relevant distinction to the authorized test in time.**

*Sources*  ·  R47  ·  R63  ·  17.6a–b  ·  17.9a–b  ·  A21C  ·  LayerLog  ·  L24  ·  Gluing  ·  Sections  ·  Actions  ·  34.2314

## 12. What remains undecided at P1

The evidence establishes ordered relation records and a genuine compatibility test for composition. What remains unresolved is whether the parent requires a particular joint action at the original admission step.

| Part of the question | Disposition |
|---|---|
| Distinct from inactivity | The ordered action can record a nonzero transfer with an unchanged connector. Bare value equality cannot show this. A recorded idle event and an absent event can also have different records. |
| Test before admission | Genesis checks a proposed extension. Neither (16.165) nor (8.3) specifies that the P1 language compares the two transfers or the connector stress. |
| Either leg alone | Either leg refreshes both incident rows. Neither alone can meet the nonzero balanced test. The actual P1 acceptance of either leg remains unresolved. |
| Protected completion | Keep both B occupants separately identified, chirality and invariant residue transported, q at N with both origins, u marked and the attachment at s witnessed through re-resolution, closure and History. |

### ER194  /  Proposed next investigation

Derive the restrictions of one parent generator to A, B, X and Y before selection. Determine whether each restriction is a single primitive crossing, a longer word or an induced response, and whether an isolated mixed leg has an admissible extension at that same History prefix.

**This is a specific remaining test for roadmap task 1. No physical continuation, metric change or quantum-gravity completion follows from the finite controls.**

*Sources*  ·  R61  ·  Resolution  ·  Access  ·  28.12–13  ·  Portal  ·  Identity  ·  Tower  ·  Stages  ·  34.2075  ·  Gate  ·  Frontier  ·  31.32  ·  GR QMO
