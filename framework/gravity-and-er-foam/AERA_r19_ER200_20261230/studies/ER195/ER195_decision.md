# aera · ER195 · Conservation and joint response

30 December 2026 · Frozen r19 · Roadmap task 1 · Following ER194

Each section corresponds to one page of the report. The linked source ranges are indexed in ER195_sources.tsv. Equations without source numbers are deductions or diagnostic notation used here.

## 1. When must the four slots conserve?

ER194 excluded isolated mixed transfers under two simultaneous requirements. ER195 checks where conservation actually applies and whether one coordinated response can preserve both original B occupants.

**R16 conserves the four-slot sum after each complete internal redistribution in its working model. A sector crossing is a change of color label. Applying the same conservation rule there requires a separate derivation.**

| Question | Finding |
|---|---|
| Every crossing? | A common crossing must preserve the sum if it is itself a complete internal R16 transfer on the same four values. That correspondence is unproved at P1. |
| Only at closure? | The four slots can exchange with a larger parent. Their sum returns if the net exchange cancels and the final readout and closure preserve that sum. Parent closure alone gives no such guarantee. |
| One joint event? | R61 permits a coordinated path as a candidate. The operative P1 path and the two original identity witnesses through closure are still missing. |
| What can be ruled out? | In the R36 half-open sector test, conserving the four integer color weights at every point of a continuous path prevents every color change. |

There is a second obstruction. Even the four exact pair sums cannot distinguish which B occupant changes in the two mixed proposals. An addressed slot value resolves the numerical ambiguity. The occupant still needs its own identity witness.

**The results are conditional on the specified carriers and comparisons. They introduce no coefficient, phase speed, event order or new Genesis edge.**

*Sources*  ·  R16.A1  ·  R16.8  ·  R34  ·  Sectors  ·  Joint  ·  12.147–148  ·  16.50  ·  8.5

## 2. The four slots are a subset of the parent

Use slot order (s, t, b₀, b₁). A = (s,t) and B = (b₀,b₁) are the two seed pairs. X = (b₁,s) and Y = (b₀,t) are proposed mixed records. The four lines below are sides incident to q in the lower charts.

**Side diagram**  ·  q has s and t as neighbors on A, and b₁ and b₀ on B. These are the four lower sides incident to q. X and Y describe proposed pairs, with no extra side added.

R01 identifies two tagged null occurrences at q and leaves the common label N. In the comparison with complementary product bytes, identifying only q gives 15 vertices. Removing q leaves two separate seven-vertex components. No two of the four filled slots share a direct product side.

### Two changed slots can require a larger support

On those sides alone, every route between hosts must pass through q. A coordinated response could involve a stationary dependency, or a separately admitted relation. Assigning a transferable value of zero to N would introduce an unsupported state. Neither a usable transit through q nor an operative X or Y edge follows from the drawing.

The marked primitive address u remains separate. A colored assignment on the A scaffold also requires its own authorization under (34.1192). The ambient product in (34.1205) alone does not grant it.

**The four numerical slots below are a comparison inherited from ER194. Every native claim requires the actual admitted support, color domain and address restrictions.**

*Sources*  ·  P1  ·  Null  ·  Byte  ·  Gluing  ·  34.1192  ·  34.1205  ·  LEFT  ·  Void  ·  Support

## 3. The exact four-slot conservation test

Let S consist of s, t, b₀ and b₁. Track the primitive mark u separately. Use R16’s White coordinates on a fixed set of slots. Write f for the transfer amounts and D for the incidence matrix, with −1 at the donor and +1 at the receiver.

    Q(S) = sum of x(i) over i in S       x′ = x + D f
    ΔQ(S) = total entering S − total leaving S

Sum the update over S. An internal transfer contributes its debit and credit once each. A transfer outside S contributes neither. Only transfers crossing the boundary of S survive. The signs follow from the endpoints. This derivation covers a simultaneous vector f as well as a single edge.

| When to test | Necessary and sufficient balance on the R16 carrier |
|---|---|
| Each completed step | The net boundary transfer vanishes separately at every step. This holds automatically if all active transfers are internal. |
| End of a sequence | The net boundary transfers sum to zero across the sequence. Intermediate values may differ. |
| After re-resolution and closure | If those stages also change the diagnostic, include their changes. The total of all changes must vanish. If the roles or units are lost, the comparison first needs a map. |

### A counterexample to automatic local conservation

Allow one admissible transfer δ from a slot to an exterior site. The whole parent conserves while S loses δ. An admitted return restores the original sum. Omitting that return leaves the parent total intact and S short by δ.

**For the entire candidate family, test the cut against every allowed transfer vector. Independently usable boundary edges can violate the balance. Joint actions can balance them.**

*Sources*  ·  Block  ·  R16.9  ·  Capacity  ·  12.146–148  ·  §12.361  ·  10.106  ·  15.2 scope  ·  16.50

## 4. What R16 permits on two slots

Assume an admissible mixed edge with donor value a and receiver value b in the White interval. Hold the two spectators fixed. The working midpoint condition uniquely determines the form of a transfer, leaving its amount variable.

    a′ + b′ = a + b      ⇒      (a′, b′) = (a − δ, b + δ)
    0 ≤ δ ≤ min(a, 1 − b)

The allowable segment can be written (a − r, b + r) for 0 ≤ r ≤ δ. Every point preserves the sum. The variable r is transferred amount. No time dependence, velocity or amount is selected. If every intermediate pair must conserve, neither coordinate can move alone.

### What the surrounding rows see

For s to b₁ on X, the midpoint of X stays fixed. A loses δ/2 and B gains δ/2 in their midpoints. Y is unchanged in value. For t to b₀ on Y, the same changes occur at A and B, and now X keeps both of its old values.

| Condition | Consequence |
|---|---|
| Conserve the acted pair | R16 supplies the segment above. Neighboring readouts can change through a shared slot. |
| Conserve every row midpoint | A two-slot mixed transfer is impossible. One endpoint on each neighboring row changes while its partner stays fixed. |

The factor one half follows from the midpoint definition. The segment establishes coordinate feasibility alone. A path through the actual Genesis domain must also satisfy its changing permissions and identity requirements.

**R34 retains the White model as a possible representation and supersedes its use as a hidden continuous source for the six basin states.**

*Sources*  ·  Model  ·  R16.1–2  ·  R16.10  ·  Bandwidth  ·  16.18–20  ·  Scope  ·  Prototypes  ·  Grammar

## 5. Three readings of the same event

Start at (2, 3, 1, 3) and propose X from s to b₁, ending at (1, 3, 1, 4). The four-slot sum is nine on both sides. Suppose two continuous phases cross their adjacent sector boundaries at exactly the same path parameter.

| Reading | Just before | At boundary | Just after |
|---|---|---|---|
| Donor s | 2 | 2 | 1 |
| Receiver b₁ | 3 | 4 | 4 |
| Four-slot sum | 9 | 10 | 9 |

The R36 test partitions the circle into sectors that include their lower endpoint and exclude their upper endpoint. At the exact boundary, the descending donor still reads 2. The rising receiver already reads 4. The two spectators remain at 3 and 1.

### Which numbers are being compared?

The one-sided before and after readings conserve. The exact boundary reading exceeds them by one. This discrepancy follows from the sector convention. It does not represent an extra physical unit or a newly occupied tile.

If the crossings occur at distinct parameters instead, the intermediate sum is eight or ten, depending on the order. One coordinated History entry does not, by itself, make the crossings simultaneous. A path parameter also need not measure physical time.

**A continuous White transfer, a discrete change of two labels and the phase values at the exact sector boundary answer different questions. Only an explicit comparison can carry conservation from one to another.**

*Sources*  ·  Half-open sectors  ·  R61 weights  ·  Phase path  ·  Coupling  ·  Event  ·  12.147–148  ·  Scope

## 6. Pointwise conservation freezes the labels

Assume four continuously varying phases on a connected path, fixed occupancy, R36’s half-open sector convention and R61’s integer weights 1 through 6. If the sum is constant at every parameter, every sector label stays fixed.

### Proof including the wrap from 6 to 1

Fix any point on the path. By continuity, sufficiently nearby phases either remain in their current sector or, at a boundary, lie in its cyclic predecessor. Compare a nearby label to the label at the chosen point.

| Local possibility | Difference | Modulo six |
|---|---|---|
| Same sector | 0 | 0 |
| Preceding sector | −1 | −1 |
| Predecessor of 1 is 6 | +5 | −1 |

If k slots differ, the sum changes by −k modulo six. A constant sum requires k to be divisible by six. Since at most four slots differ, k must be zero. Every label is locally constant and therefore constant on the connected path. The argument allows detours, repeat visits and winding attempts.

### Why the number of slots matters

This proof works for fewer than six slots. At six, start on boundaries labeled (1, 2, 2, 2, 2, 2) and move all phases slightly backward to (6, 1, 1, 1, 1, 1). The sum remains eleven. This establishes sharpness in the unrestricted phase product.

**All 19,440 nonempty local predecessor patterns on four slots fail even the modulo-six test. This excludes the pointwise integer rule for a changing label. It leaves the R16 transfer law intact.**

*Sources*  ·  Sector rule  ·  Winding  ·  Weights  ·  Fixed occupancy  ·  Adjacency  ·  Scope  ·  §12.361

## 7. What the 30 inherited starts determine

Test X and Y separately from each ER194 input. A named transfer moves one level down on the donor and one up on the receiver, staying in levels 1 through 6. The comparison considers both directions. It supplies no P1 rate.

| Endpoint comparison | Cases | Result for the integer sum |
|---|---|---|
| Named X or Y | 50 | Unchanged across the completed change. At the exact shared boundary it is higher by one in the R36 test. |
| Cyclic continuation | 10 | Allowing the other moves to wrap gives six changes of +6 and four of −6. These endpoints fall outside the directed nonwrapping comparison. |

### Can another weight assignment fix the problem?

Let w(i) be any common real weight depending only on the label. Define d(i) as the gap from w(i) to w(i + 1). For a transfer from level i + 1 to level j, conservation requires the following equality.

    w(i) + w(j + 1) = w(i + 1) + w(j)    ⇒    d(i) = d(j)

Every ordered pair of gaps from 1 through 5 occurs exactly twice among the 50 named proposals. Consequently all five gaps must agree if all 50 proposals are required to conserve. This fixes the form of the weights up to a common origin and scale, without choosing either.

Adding just one of the ten single-wrap proposals makes the wrap gap agree too. All six cyclic gaps sum to zero. Each must vanish.

**No nonconstant common real weight of a label alone can conserve all 60 endpoint comparisons. An actual Bandwidth restriction could admit a smaller family.**

*Sources*  ·  Grid  ·  Weights  ·  Sectors  ·  Bounds  ·  Bandwidth  ·  Scope  ·  28.5

## 8. A transfer that all four readouts miss

R61’s test readout takes the integer part of a mean. On the inherited starts, write the two endpoint levels as L and L + 1. Both connectors have level d, and L + d = 2k. The four-slot total is 4k + 1.

Every initial pair sums to 2k or 2k + 1. In a mixed transfer the higher seed loses one from its odd sum and the lower seed gains one on its even sum. The acting pair keeps its sum and the opposite pair does not move. Every final pair still reads k.

| Observation | Checks | Result |
|---|---|---|
| Four truncated pairs | 50 named transfers | All four agree with the start in every case. |
| Only the seed pair means, truncated | 100 possible first crossings | Both agree with the start despite an imbalance of one in the total. |
| All four truncated pairs at that first crossing | 100 possible first crossings | 50 hide the imbalance. Only the acting pair changes in the other 50. |

### Why this cannot be generalized to an arbitrary parent

Across all 1,296 label assignments there are 3,600 directed one-level mixed changes within bounds. The direct truncated four-slot mean is unchanged throughout. Averaging truncated seed means and truncating again gives 448 increases and 448 decreases.

    Example    (1, 1, 1, 5) → (2, 1, 1, 4)
    Direct          2 → 2           Via A and B      2 → 1

**Unchanged readouts cannot establish conservation or inactivity. A changed recursive readout can also accompany an exactly conserved transfer.**

*Sources*  ·  Truncation  ·  Response  ·  Recursive  ·  Scales  ·  Quotient  ·  Ordered records  ·  12.10a–b

## 9. Which B occupant changed?

Keep the exact sums instead of rounding any pair. At the 20 inherited starts where both mixed transfers fit, X and Y still have identical final pair sums. Their effects on b₀ and b₁ differ.

| Case | Slots (s, t, b₀, b₁) | A, B, X, Y sums | B slot changed |
|---|---|---|---|
| Before | (2, 3, 1, 3) | (5, 4, 5, 4) | Neither |
| X from s | (1, 3, 1, 4) | (4, 5, 5, 4) | b₁ |
| Y from t | (2, 2, 2, 3) | (4, 5, 5, 4) | b₀ |

Subtract the two outcomes. The four differences cancel in every observed pair. In general, if two configurations have equal A, B, X and Y sums, their difference in slot order must have the form below.

    Δslots = (r, −r, r, −r)

The A sum forces the second change to oppose the first. X does the same for the fourth. B then fixes the third. The remaining Y equation follows. This proves both the ambiguity and its remedy.

### A sufficient additional observation

Knowing any one addressed slot value fixes r. For example, b₀ together with the exact sums recovers b₁ from B, t from Y and s from A. An ordered R34 record carries operands if it is present, retained and readable. A rounded value alone cannot be used as an exact sum.

For these two alternatives, even the sign of the change in b₀ − b₁ suffices when the transfer direction is known. Forward X decreases this difference and forward Y increases it. Reversing both directions reverses the signs.

**A numerical reconstruction can identify the slot whose value changed. To establish continuity of the two original residents, each still needs its own identity witness.**

*Sources*  ·  R16.10  ·  Operands  ·  Pair domain  ·  Fiber test  ·  10.22  ·  30.10  ·  Fine identity

## 10. What R61 and the QMO actually close

R61 explicitly allows two components of one coordinated path to move together. The later joint-event record requires connected operative support C and one path in its constrained configuration space. Two changing slots may need a larger C.

    Γ(λ) = (γ₁(λ), …, γₘ(λ))  in the admitted domain on C
    J = [Γ]      one event, with its internal path retained

| Source or test | What it supplies |
|---|---|
| R61 and R62 | Fixed occupancy is compatible with joint phase motion. The full phase product is only an ambient space. Path choice and tile coupling need an operative rule. |
| QMO closure record 9 | The semantics of a joint event are closed. The record assigns concrete selection to the update context. A path that factors into independent actions needs that distinction retained. |
| Frozen r19 (8.3–5) | The candidate must extend the retained History under current Bandwidth. Completion requires a selected representative or independence from the choice, then transport, re-resolution and closure. |

R19 §16.276 gives a useful warning. Local restrictions can agree on their overlap even when they have no global extension. Pairwise agreement and a simultaneous drawing therefore cannot establish a common parent action.

If these tile labels are the portal colors of §34.1769, each moved tile needs an admitted change of color class. A portal preserving each tile’s old color cannot produce the requested endpoint, even when every coarse row keeps its color.

**One joint event is an available mathematical form. The evidence examined does not yet establish membership of this specific response in the P1 candidate family.**

*Sources*  ·  Phases  ·  Joint  ·  R62  ·  Support  ·  Update  ·  Ledger  ·  8.3–5  ·  §16.276  ·  34.2438–40  ·  Fine identity

## 11. What must survive the joint operation?

For either proposed leg, begin at the same parent, History prefix h, Resolution, Bandwidth and environment. The R47 portal identifies a transaction. Its identifier does not identify either resident of B.

| Protected item | Evidence needed on that same event |
|---|---|
| Both occupants | Bind distinct original witnesses at b₀ and b₁ to their own continuations. At each required prefix the intermediate witness data must match. An unchanged spectator label cannot certify its occupant. |
| Chirality and residue | Transport the inherited chirality class on the selected lift and preserve its invariant residue. Check whether a changed basin alters ancestry. A mirror pattern alone does not decide this. |
| Address and contact | Carry the primitive mark at u through the relevant restrictions. Keep q at N with both tagged origins. Establish the actual receiving attachment at s for any claimed onward passage. |
| Ordered History | Retain the joint path, its original event position, the affected R34 records and the true intermediate stages. If operations execute separately, preserve their boundaries and test each new prefix. |

A valid identity witness on each actual segment, with matching intermediate records and composition in the preserving class, gives a witness for the full path by induction. Apply that argument separately to the two original residents under the same joint event.

Reread the affected seed, byte and block records. After recursive closure, verify both continuations and the mark again. Append the admitted event once, and use the resulting History, environment and Bandwidth to test the next connection.

**Endpoint recovery can follow a loss of identity in the middle. Persistence throughout the operation requires the stronger prefix test.**

*Sources*  ·  R47  ·  10.22–23  ·  30.10  ·  31.48  ·  34.1499  ·  Profile  ·  LayerLog  ·  Stages  ·  8.5  ·  34.2075

## 12. Where the derivation stops

The conservation question is settled for the R16 working representation. Its applicability to the four native Genesis occurrences, and the realization of a protected mixed response at P1, remain open.

| Claim | ER195 disposition |
|---|---|
| Every internal R16 step | Proved on fixed White coordinates. On a subset the exact condition is zero net boundary exchange at that step. |
| Only the final parent state | Zero cumulative exchange can restore a total after an excursion. Recovery of an identity class alone cannot enforce numerical equality. |
| Every phase parameter | Ruled out for a changing four-label path under the R36 half-open test and R61 integer weights. |
| Simultaneous X or Y | Allowed as an event type. Neither the bare product graph nor the readouts supply the selected mixed lift and protected occupants. |
| Effect on ER194 | Its two diagonal sums stay invariant under its original hypotheses. A coordinated mixed response changes both slots in one row and falls outside the one-crossing limit. |

### The next decisive test

The exact sums leave one undetermined quantity. Check whether the signed change in b₀ − b₁ is available to the reader at u and remains bound to the same event through closure. This would distinguish the two proposed responses without choosing a new coefficient.

**Proposed ER196   /   Derive whether R34 and R47 expose the proposed change in b₀ − b₁ at u before selection, distinguish X from Y at the same History prefix and preserve both original witnesses through closure.**

Roadmap task 1 remains open. This local result supplies no physical metric response or propagation cone. Frozen r19 is unchanged.

*Sources*  ·  Conservation  ·  16.49a  ·  16.50  ·  R34  ·  R47  ·  Path  ·  Frontier  ·  31.32  ·  GR QMO
