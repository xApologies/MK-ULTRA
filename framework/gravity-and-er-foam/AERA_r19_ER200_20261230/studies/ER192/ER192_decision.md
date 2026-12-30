# aera · ER192 · Connector return and paired transfers

30 December 2026 · Frozen r19 · Roadmap task 1 · Following ER191

Each section corresponds to one page of the report. The linked source ranges are indexed in ER192_sources.tsv. Equations without source numbers are deductions or diagnostic notation used here.

## 1. Must the connector stay fixed?

In the P1 square a transfer from s to b₀, or back, can pass through t or b₁. The issue is what must remain true between the two legs, before the connector has a chance to return.

**The identity of the continuing object must survive each required stage. Frozen r19 allows its displayed value to change and return if the identity contract permits that change. A later match cannot repair the loss of a protected value at a required stage.**

| Question | ER192 finding |
|---|---|
| What does closure do? | Closure stabilizes its output. If the first closed state still differs, repeating the same idempotent closure leaves that difference in place. |
| Can a relay return? | Yes in the R16 comparison. All 100 inherited relays restore the connector value. The stronger claim that either original occupant survives a particular P1 relay needs its identity witnesses. |
| Can only the pair pass? | The framework allows that possibility. Independent leg permissions with idle available cannot explain it. A common balance requirement could, if the operative rule tests it before admission. |
| What can be read? | Two different connectors can move on routes that have the same starting state and identical exact midpoints after every transfer. |

### Decision at P1

The examined records do not establish which connector values are protected or whether the active Bandwidth accepts the joint event and rejects all separate legs. The finite tests establish what evidence would decide those questions.

**Roadmap task 1 remains open. No new coefficient, preferred route, threshold or rule of motion has been assumed.**

*Sources*  ·  16.145–47  ·  Identity  ·  Stages  ·  Closure  ·  Joint causes  ·  8.3–5  ·  P1  ·  Operator  ·  31.32

## 2. Two ways through the same square

Use the inherited order (s, t, b₀, b₁) for the four lower roles. The marked primitive address u and the shared null q are separate from this list. The two original B occupants retain distinct identity witnesses.

**Lower pair records**  ·  A joins s and t, X joins b₁ and s, Y joins b₀ and t, and B joins b₀ and b₁. X and Y are conditional relations. Lines in the PDF indicate pair membership only.

Let H denote the donating endpoint, L the receiving endpoint and m the chosen connector. The other connector is n. Either s or b₀ can be H. These names describe a proposed redistribution and give no preference to a direction.

    Via t      s — t — b₀       using A and Y
    Via b₁    s — b₁ — b₀     using X and B

ER191 separated a change of s alone from a change of b₀ alone. Here each isolated leg changes two slots. The incoming leg moves an amount from H to m. The outgoing leg moves it from m to L. Starting with the outgoing leg uses what m already holds.

R61 makes an important distinction. A change at one end refreshes the relationship. It does not by itself force the partner to change color. Fixed t or b₁ can still participate in a changing record.

**Compare both legs and the paired action from one parent occurrence with the same incoming History. Test the second step of a relay only on its own renewed state.**

*Sources*  ·  Incident rows  ·  Fusion  ·  Tile  ·  Partner  ·  Crossings  ·  Update  ·  Pair  ·  Scope

## 3. What must survive at each step?

A cut is a position where the rule requires a comparison. A completed transfer gives a cut. The path inside a joint event may carry further obligations even though the parent records one event.

| Comparison | Required evidence |
|---|---|
| Identity recovery | Under (16.145–47), some admitted continuation returns to the declared identity class with provenance intact. This alone proves no particular route was taken. |
| Corridor persistence | Sections 34.246–257 require identity at every stage, invariant residue, transported chirality, continuation compatibility and sufficient Resolution and Bandwidth. Recursive states must track the same lift. |
| Interval persistence | For the claim in (34.2399), supply composable witnesses for every ordered pair of admitted times. Reversing a witness requires justification. |
| Exact connector value | If that value is determined by the invariants fixed at a cut, it must equal its original value there. Section 34.1784 expressly allows color changes under suitable higher invariants. |

Equation (34.2450) explicitly allows a road back to the starting basin. Equation (34.2447) requires every intermediate portal to accept its actual input, with corresponding segment and color records. A closed sequence of colors alone cannot certify a continued occupant.

### Test the claimed invariant on the right object

Write Dₘ for the specified connector value in a common chart. On a nonempty family of protected paths, it stays fixed exactly when every required prefix gives the same Dₘ as the start. A parent invariant establishes this only if its restriction determines Dₘ on the relevant states.

**A change of b₁’s displayed value requires a continuing witness for the original b₁ occupant. A replacement with the same final label cannot supply that witness.**

*Sources*  ·  Recovery  ·  T4  ·  Corridor  ·  Thresholds  ·  Target  ·  Lift  ·  34.2399  ·  Color  ·  34.2447–50  ·  30.14–16  ·  Identity  ·  Tile

## 4. When can a change return?

Let x be the closed starting state. Let y be the result of transport and re-resolution, before closure. On the admitted recursive carrier, write K for the fixed closure of Definition I2. Its use in (8.5) requires the corresponding realization.

    K(x) = x              K(K(y)) = K(y)
    Return at m in this step     ⇔     Dₘ(K(y)) = Dₘ(x)

If K preserves Dₘ, a change still present at y survives closure. If K changes that coordinate, its actual value on y must be evaluated. Once K(y) differs from x at m, another application of the same K cannot undo the difference. A new observation or transfer can supply a new input.

### A case with an exact return test

For (34.2466), let Q be the coarse map and ρ a recovery section with Qρ equal to the identity. Put K = ρQ. Since QK = Q and x is closed, applying Q proves necessity below. Applying ρ proves sufficiency.

    K(y) = x     ⇔     Q(y) = Q(x)       for this retraction only

Equality of a single component can be weaker. At the categorical level (34.1842–43) gives idempotence up to isomorphism. Fixing a dependency or identity projection needs its own comparison.

**A return inside one closure and a return after another admitted action have different Histories. Neither cancels a failed invariant at a required intermediate position.**

*Sources*  ·  I2  ·  §34.243  ·  8.5  ·  34.2466  ·  34.1842–43  ·  Same lift  ·  Provenance  ·  Pipeline

## 5. The exact balance at a connector

Use the R16 conservative model as a comparison. Its White coordinates do not define the R61 tile identity. Along one route let f and g be the accumulated transfers into and out of m. Assume no other increments at the tested cuts.

    Slot order                    H           m             L          n
    Current values             H₀ − f      d + f − g      L₀ + g      n₀

| Condition on m | Consequence for a positive amount Δ |
|---|---|
| Fixed at every cut | f = g at every cut. Neither isolated first leg can pass if it leaves a full uncompensated change at a required cut. |
| Fixed only at the end | Only the final totals must agree. The intermediate value is d + Δ for incoming first or d − Δ for outgoing first. |
| Allowed class I at m | The connector test rejects both isolated legs exactly when d + Δ and d − Δ both lie outside I. A balanced pair keeps d in I if d was admitted initially. |

These are tests on a particular component. A requirement that m stay fixed leaves the other connector n free unless separately constrained. If both stay fixed and the closed block conserves its sum, every retained donor debit requires an equal credit at L by that cut.

If the protected object includes complete, current ordered pairs incident on m, an endpoint exchange changes both such records. Requiring those records to be literally unchanged would reject the proposed pair too.

**A coordinated redistribution can keep f = g along its entire internal path. The equation states the condition. The native generator must supply the path, its support and its witnesses.**

*Sources*  ·  R16 scope  ·  Capacity  ·  Closed sum  ·  Incidence  ·  Permission  ·  Record  ·  Later typing  ·  Tile  ·  E019

## 6. Can capacity alone block both legs?

Take a feasible end-to-end amount with 0 < Δ ≤ min(H₀, 1 − L₀). In the R16 interval the incoming leg must fit in the connector and the outgoing leg must have enough to send. Test both against the same initial d.

    Incoming fits     Δ ≤ 1 − d          Outgoing fits     Δ ≤ d
    Both fail            Δ > max(d, 1 − d)

In ER191’s 30 balanced exchanges, Δ is one inherited grid unit, 1/7. The connector begins at 1/7 through 6/7. Both legs fit from every start on the full grid. Requiring intermediate values also to stay among the six named anchors leaves 100 of 120 routes.

| Full grid test | Cases | Serial construction |
|---|---|---|
| Both full legs fit initially | 488 | Either order |
| Only incoming fits | 296 | Incoming first |
| Only outgoing fits | 296 | Outgoing first |
| Neither full leg fits | 40 | Three if splitting is allowed |

The table counts all 1,120 feasible (H₀, d, L₀, Δ) on the eight-point grid. In the last row send 1 − d into m, send Δ out, then send the remaining Δ − (1 − d) into m. Every cut satisfies capacity and m ends at d.

**Both full legs can fail while a split relay succeeds. This needs smaller transfers to be available. If the pair must pass each full leg’s initial bounds too, the same obstruction blocks it.**

*Sources*  ·  R16 bounds  ·  Net flow  ·  Amounts  ·  Grid  ·  Kernel  ·  Scope  ·  Restricted recovery

## 7. Two different routes, one readout

Here are two of the 100 inherited relays. Coordinates are integer grid units in (s, t, b₀, b₁) order. The final column gives twice the exact midpoints in row order A, Y, B, X. No rounding is used.

| Position | Slot values | Twice the midpoints |
|---|---|---|
| Common start | (2, 3, 1, 3) | (5, 4, 4, 5) |
| P first, s → t | (1, 4, 1, 3) | (5, 5, 4, 4) |
| Q first, b₁ → b₀ | (2, 3, 2, 2) | (5, 5, 4, 4) |
| P ends, t → b₀ | (1, 3, 2, 3) | (4, 5, 5, 4) |
| Q ends, s → b₁ | (1, 3, 2, 3) | (4, 5, 5, 4) |

Only t changes among the connectors on P. Only b₁ changes on Q. Subtract the first intermediate states. The difference (−1, +1, −1, +1) cancels on every edge of the square. The exact total is unchanged as well.

### How much information is lost?

Given the initial slots, the 100 named relays produce 60 distinct midpoint histories. Twenty identify a single relay. Forty each admit two. With the initial slots withheld, only 20 midpoint histories remain. In the paired cases every slot changes on exactly one of the two first steps.

**With the starting slots known, one reliable yes-or-no record of whether any specified slot changed at the first cut breaks every tie in this family. R34 ordered data can carry more information. Access at u still needs proof.**

*Sources*  ·  Midpoints  ·  R34  ·  Scope and access  ·  Readout  ·  Distributed History  ·  LayerLog  ·  Dependence

## 8. What an independent row test misses

Test a proposed first action using only the four changes of exact doubled midpoints. Keep every other input to the tests fixed. Use row order Hm, Hn, Lm, Ln with the initial connector m shared by the two proposed legs.

| Candidate | Hm | Hn | Lm | Ln |
|---|---|---|---|---|
| Unchanged | 0 | 0 | 0 | 0 |
| Incoming H → m | 0 | −Δ | +Δ | 0 |
| Outgoing m → L | −Δ | 0 | 0 | +Δ |
| Balanced pair | −Δ | −Δ | +Δ | +Δ |

Every isolated entry is either zero or that row’s entry for the balanced pair. If each row separately admits the unchanged and paired readings, every row passes each isolated leg as well. Switching connectors exchanges the two isolated signatures. The result holds for arbitrary independent acceptance sets.

### What a coupled comparison can detect

    2 δ(M(H,m) + M(L,m)) = δxₘ − δxₙ    for a closed square

Here M is the exact midpoint and δ denotes a change. Add the two row sums and use conservation. A rule preserving their sum rejects either single leg and accepts the balanced change on this test. It is blind to equal motion of both connectors. If n stays fixed, the expression measures the change of m exactly.

**This identifies information sufficient for exclusion. It gives no authority to impose a new invariant. A rule using full ordered pairs, actions or History can behave differently.**

*Sources*  ·  Incidence  ·  Midpoint  ·  Ordered slots  ·  Scope  ·  16.120–22  ·  8.3

## 9. A locked edge still permits return

R22’s prose claims that locking the used boundary creates unrecoverable cases. Its counts, empty failure list, machine record, correction and R23 instead support complete recovery in this particular finite test. An independent replay settles the discrepancy.

### A return that never reuses the edge

After one unit moves, send a unit back along the other three sides of the square. The original receiver now has a unit to give and the original donor has space. Each intermediate slot starts between zero and seven units.

At an empty intermediate slot, receive before sending. At a full slot, send before receiving. At any interior slot either order works. The resulting precedence constraints lie on a path of three operations and cannot form a cycle. Executing a compatible order restores every slot.

    8 directed edges × 7 donor levels × 7 receiver levels
                          × 8² other levels = 25,088 starts

| Legal orders out of six | 1 | 2 | 3 | 6 |
|---|---|---|---|---|
| Number of starts | 784 | 784 | 9,408 | 14,112 |

Every start has a return even under H2, which locks both directions. H1 forbids only immediate reversal. In the two-leg relays the second edge is different, so neither newly imposed lock blocks that second leg by itself.

**This proves carrier recovery under these locks. A stricter lock, an inherited restriction or lost Bandwidth can change availability. The return adds History and supplies no P1 identity proof.**

*Sources*  ·  R22 conflict  ·  Failure list  ·  Machine result  ·  Correction  ·  R23  ·  Broader claim  ·  Grid  ·  Scope

## 10. A restriction is different from a solo action

An isolated incoming action would leave m at d + Δ. An isolated outgoing action would leave it at d − Δ. These are incompatible post-states on the same slot for a positive amount. They cannot simply be identified to obtain d.

### Two different constructions

R16 sums incidences before reading the resulting state. The opposite increments cancel at m. The native joint-event definition instead requires a coordinated path on a connected support satisfying all joint constraints. A balanced endpoint does not construct that path.

Suppose the two restrictions of such a path can be compared on the overlap after the admitted chart change. Write w for their common interface effect and w₀ for the idle effect, using the required equivalence. The following test assumes an idle extension is otherwise meaningful.

| Proposed extension | Necessary overlap comparison |
|---|---|
| Paired restrictions | w agrees with w. Other constraints and existence of the joint extension still need proof. |
| Incoming with idle | w must agree with w₀. |
| Idle with outgoing | w₀ must agree with w. |

If w and w₀ differ, both attempts to extend these restrictions by idle fail. If only an unchanged value d is compared, that test cannot distinguish the pair from idle. A differing transfer or History obligation must be demonstrated on the actual interface.

**An overlap test on local connections does not automatically define a gluing rule for events. Excluding every isolated action also requires checking alternatives to these particular restrictions.**

*Sources*  ·  Joint event  ·  34.2088  ·  34.2093–94  ·  Restriction  ·  Sections  ·  Coverage  ·  Overlap  ·  Composition  ·  R16

## 11. The same incoming History must decide

Fix the complete decorated parent z, its retained History h and current Bandwidth. Compare the paired family J with all independent incoming and outgoing candidates I and O at that same prefix. Let F denote the available set in (8.3).

    F = {a in NextOptions(z)  |  h ⋆ a in WordFamily(StepBand)}
    Required     F ∩ J ≠ ∅      F ∩ I = ∅      F ∩ O = ∅

An empty intersection can mean there is no candidate, or that every candidate fails the word test. To attribute exclusion specifically to Bandwidth, exhibit the candidates and their failed extensions or the upstream Bandwidth rule that removes them.

### A test that rules out independent permissions

Suppose permissions on the two amounts form a product U × V, with idle zero in each factor. Admission of (Δ, Δ) places Δ in each set, so (Δ, 0) and (0, Δ) also pass. Pair-only permission therefore requires a failure of these assumptions, such as a joint constraint or a separately typed event.

Section 25.3 allows a joint cause without independent members. Equation (28.13) cannot introduce a missing generator by restriction. The QMO closes the joint path definition. The R62 database leaves the concrete coupling law open.

In particular, a fully balanced candidate with exactly zero net change at m can still fail if its internal path violates the identity contract, consumes unavailable support or loses either original occupant.

**After any separate first action, recompute the next gate on the new state and History. Failure then does not remove the first action from the original comparison. Unique realization still needs (8.4–5).**

*Sources*  ·  8.3–5  ·  §25.3  ·  28.5  ·  28.13  ·  16.120–22  ·  R84  ·  R88  ·  R62  ·  Path  ·  34.2075

## 12. What P1 still has to supply

The registered contact establishes a shared null. The sources examined do not supply a complete, operative P1 transaction that decides both connector persistence and exclusive paired admission. The following checks belong to that same transaction.

| Record | What would decide the question |
|---|---|
| Protected contents | Keep q at N with both Fusion origins. Track the two original B occupants separately. Transport chirality and residue, preserve the primitive mark u and verify the receiving attachment at s. |
| Connector and rows | Identify what t and b₁ must preserve at each cut. On active boundaries refresh A and Y at t, X and B at b₁ when their endpoints change. Keep the ordered inputs and their provenance. |
| Admissible path | Supply the operative R47 lift, the active domain predicate and the complete extension tests for the pair and its rivals. Verify each required projection across tile, seed and byte. |
| Closure and reader | Retain the actual ordered word and internal witnesses. Show which distinctions the new History, environment or Bandwidth exposes to the connection in (34.2075) before departure. |

### ER193  /  Proposed next investigation

Derive whether the shared interface at t or b₁ carries an ordered transfer obligation that differs from idle, whether the parent tests it before admission, and whether any isolated action can meet the same obligation at the original History prefix.

**The exclusion mechanism is now testable. P1 admission, protected completion and a physical continuation under (31.32) remain open. Frozen r19 is unchanged.**

*Sources*  ·  P1  ·  Rows  ·  R47  ·  R72  ·  R73  ·  31.48  ·  Fragments  ·  34.2075  ·  Frontier  ·  31.32  ·  GR QMO
