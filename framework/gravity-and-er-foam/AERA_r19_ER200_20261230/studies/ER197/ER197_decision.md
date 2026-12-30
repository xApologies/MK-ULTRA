# aera · ER197 · Before selection

30 December 2026 · Frozen r19 · Roadmap task 1 · Following ER196

Each section corresponds to one page of the report. The linked source ranges are indexed in ER197_sources.tsv. Equations without source numbers are deductions or diagnostic notation used here.

## 1. Can u see both changes before selection?

ER196 showed what two ordered records would reveal. ER197 asks whether the connection at the marked occurrence u receives both records for the same available proposal in time to use them.

**The three cited rules do not grant that read. They allow a prior comparison if the required information is already available under a declared rule. The P1 records examined here leave that condition open.**

| What the reader has | What follows |
|---|---|
| The current History only | At a fixed start it cannot distinguish two different proposals. |
| An ordered A proposal | If the four slots conserve their total, one additional yes-or-no answer can determine which mixed pairs change. Exact changes need the signed amount in general. |
| Separate lists for A, X and Y | With independent edge bounds the lists and the total recover the possible endpoints. With coupled permissions the same lists can hide entirely different joint proposals. |
| One selected operation | Each original B resident still needs a witness connecting it to the correct receiver at every required stage, including closure. |

The central distinction is between knowing what X and Y can each do and knowing what they do together on a particular lift. The second question requires a common candidate or a proof that all compatible pairings give the requested answer.

### Scope

This study follows Astraeus’ first roadmap task, identifying an admitted evolving family. The exact comparisons use the ER196 input rows and the pinned QMO. No coefficient, edge permission, ranking rule or physical scale is fitted. Frozen r19 remains unchanged.

*Sources*  ·  31.11–16  ·  34.2067–68  ·  34.2106  ·  16.155–156  ·  R34  ·  R43  ·  30.10

## 2. One parent, one prefix, one decision

At P1, the registered A and B seeds identify a tagged null q, whose label is N. The marked primitive occurrence is u = A[01,1]. The four lower roles in this comparison are s, t, b₀ and b₁.

| Chart | Lower occurrences | Ordered view used here |
|---|---|---|
| A | s = A[00,0], t = A[11,0] | A = (s, t) at u |
| B | b₀ = B[01,0], b₁ = B[10,0] | B = (b₀, b₁) away from u |
| X | b₁ and s | X = (s, b₁) at u, in reverse order |
| Y | b₀ and t | Y = (b₀, t) at u |

The last two views are conditional on the larger parent examined in ER177. The two registered bytes share a null. They do not install both mixed charts. In the larger construction, X and Y overlap at q and u, with neither lower B operand in that overlap.

### What counts as the same family?

Fix one dependency arrow f, one decorated source x and its retained History h. Hold Resolution, Bandwidth, environment, occupancy conditions, chirality, mark and version fixed. Compare alternatives at this start. Test each proposed History extension separately under (8.3).

    T = LiftSet_f(x)             L = LiftBand_f(x) ⊆ T
    Γ = supplied candidate arrows over this f and x, if available

T and L contain targets. A candidate arrow in Γ must have an available endpoint and pass the applicable guards. Neither a target nor its readable class specifies the arrow. Both mixed restrictions must refer to that same arrow or give a pairing-independent answer.

**If X and Y are different base arrows, keep their families separate. Comparing them as alternatives needs an admitted parent choice over those arrows. Fixing h alone cannot create that choice.**

*Sources*  ·  P1  ·  Null  ·  Byte  ·  Ordered lift  ·  Overlap  ·  7.18  ·  8.3  ·  Arrow type  ·  31.28–31  ·  R33

## 3. What the three equations actually do

The formal comparison, the choice of a lift and the change of chart operate on different objects. In particular, a map on families need not identify any member of one family with a member of the other.

| Frozen r19 | What is supplied |
|---|---|
| (31.13–14) PDF p. 1862 | TargetRead defines when two formal targets are indistinguishable at active Resolution. It supplies a quotient of T. It does not specify which target coordinates u receives. |
| (34.2067–68) PDF p. 3279 | ContextPick selects the detailed transport. Ordinary Resolution reads it afterward. Earlier conditioning requires a declared change in actual information or admissibility. |
| (34.2106) PDF p. 3295 | With History and environment fixed, compare Bandwidth-available horizontal families on an overlap. This presupposes a typed action on lift families and a comparison. The state map alone supplies neither. |

### Two additional checks in the paper

Equation (34.2104) separately requires local readouts and a map between their readable outputs. Even a perfectly compatible readout can discard exactly the distinction in question. A constant readout satisfies compatibility under an identity transition.

L5 and L6 carry formal admissibility across a valid transition. The paper gives a counterexample near (34.2252). Two charts with the same two labels can choose different labels under an identity transition. The compatibility of the choices is a separate assertion.

**R43 also calls a selected lift a horizontal candidate. Before using a horizontal family as the input to this decision, establish that its members are available before this choice and correspond to its candidates.**

*Sources*  ·  31.13–14  ·  34.2067–68  ·  34.2104  ·  34.2106  ·  Scope  ·  L5  ·  L6  ·  34.2252  ·  34.2055  ·  Timing

## 4. When can the reader use a class?

Write ρ for TargetRead on the fixed formal target family T. First restrict to the available subset L. The classes seen there correspond exactly to the values in ρ(L). This still leaves the identity of their members open.

### Can we reverse those two steps?

    A pass or fail test on whole classes exists exactly when
    L = { y ∈ T   |   ρ(y) ∈ ρ(L) }.

If membership depends only on the readout, every target sharing a value with an available target must be available. Conversely, the displayed equality allows a class to pass exactly when its value occurs in ρ(L). This property is called saturation.

If one candidate passes and a merged rival fails, the class has an available member. Selecting any member of it would be unsound. The same argument applies to an arrow-level permission, with the candidate arrow as the object being classified.

### Can the local reader give the requested answer?

Let Oᵤ(γ) be all the information authorized before this decision for candidate γ. Let D(γ) denote the requested ordered changes, or just the pair of change flags. Record missing answers explicitly. An exact decoder on the observed values exists precisely when

    Oᵤ(γ) = Oᵤ(η)    ⇒    D(γ) = D(η).

Necessity follows because a function has one answer per input. For sufficiency choose the common answer on each observed class. The proof constructs no access right. When Oᵤ contains only the fixed incoming record, it is constant across all rivals.

As a diagnostic, group the inherited endpoints by the four truncated pair means at each start. Only 372 of 411,424 possible target subsets are unions of whole classes. This is a count of subsets, without any physical probability assignment.

**The readout quotient in (31.13) and the identity quotient in (8.3) answer different questions. Substitution requires proof that they preserve the distinctions used in this decision.**

*Sources*  ·  31.11–14  ·  34.2205–06  ·  34.2207–11  ·  17.6a–b  ·  8.3–4  ·  Access  ·  Means  ·  R09  ·  Depth

## 5. How much does u need to read?

Assume the four slots conserve their total on this proposed step and their values share an additive representation. Compare this candidate with its own source. Let k be the change in the X sum.

    k = Δ(s + b₁) = −Δ(b₀ + t)
    ΔX = (Δs, k − Δs)       ΔY = (−k − Δt, Δt)

These equations follow by subtracting the known A operands from their mixed sums. They recover both ordered changes. For the simpler question of which pair changes, a nonzero k forces both pairs to change. If k vanishes, each A operand decides its own pair.

    X changes   ⇔   Δs ≠ 0  or  k ≠ 0
    Y changes   ⇔   Δt ≠ 0  or  k ≠ 0

### The same A proposal can hide three answers

Start from (2, 3, 1, 3) in order (s, t, b₀, b₁). All three examples propose A = (1, 3). Each row belongs to the ER196 comparison.

| Proposed slots | k | ΔX | ΔY | Changed |
|---|---|---|---|---|
| (1, 3, 1, 4) | 0 | (−1, 1) | (0, 0) | X |
| (1, 3, 2, 3) | −1 | (−1, 0) | (1, 0) | X and Y |
| (1, 3, 3, 2) | −2 | (−1, −1) | (2, 0) | X and Y |

Among 177 groups with the same start and proposed A, 70 hide different flags. Sixteen admit three values of k. One yes-or-no answer is sharp in the worst case for the flags given A. It cannot recover all exact changes in these groups.

**If the four slots exchange with the exterior, the Y sum changes by the total change minus k. A total restored only at closure cannot justify this reduction before selection.**

*Sources*  ·  Profile order  ·  R16 conservation  ·  Incidence  ·  Scope  ·  Operand signature  ·  Levels  ·  Sufficiency

## 6. When separate lists recover all targets

Suppose u receives complete lists of proposed A, X and Y pairs from one family, without any matching between lists. Assume each edge amount varies independently within an integer interval, subject to the slot bounds.

Use the ER196 orientation. The amounts p, r, x and y act on s to t, b₁ to b₀, s to b₁ and t to b₀. For a common reversal negate the changes first. In this calculation x is the X amount. Write the resulting slot changes as (a, b, c, d).

    (a, b, c, d) = (−p − x, p − y, r + y, x − r)
    x = −a − p      y = p − b      r = c + b − p = −a − d − p

One direct test follows. In the forward orientation k = −p − r. With nonnegative amounts the sum changes exactly when A or B transfers. If the action already exposes this support, u can evaluate the flag without reading a future state.

### Proof by four intervals

Combine one X entry with one Y entry. Keep only candidates conserving the total whose A entry occurs in the A list. Each allowed range for p, x, y and r now gives one interval of possible p values. For binary amounts these are

    Iₚ = [0, 1]                 Iₓ = [−a − 1, −a]
    Iᵧ = [b, b + 1]             Iᵣ = [c + b − 1, c + b]

The X entry certifies a common point for the p, x and r intervals. The Y entry covers p, y and r. A covers p, x and y. These triples cover every pair. The greatest lower endpoint is therefore no larger than every upper endpoint. It is an integer, so it realizes all four requirements.

Every true endpoint passes these tests. Conversely, this construction gives at least one support for every retained endpoint when the independent ranges and the individual slot bounds exhaust the restrictions.

**This recovers the set of possible endpoints. It cannot choose an arrow or prove access to the lists. A coupled History or Bandwidth restriction requires another test.**

*Sources*  ·  R16 direction  ·  R16 incidence  ·  Bounded comparison  ·  Profiles  ·  Arrow fibers  ·  History test  ·  Joint restrictions

## 7. Identical lists can hide different events

First include every combination of edges that keeps the four slots within their inherited bounds. Counts are summed across 30 starts. Every pairing stays within one start.

| Filtering the separate X and Y lists | Start and target pairs |
|---|---|
| All combinations of distinct X entries with distinct Y entries | 1,076 |
| Keep the four-slot total fixed | 370 |
| Also require the proposed A entry at that start | 338 |
| Actual distinct pairs in the inherited comparison | 338 |

Set equality was checked row by row. The 338 pairs represent 368 in-range descriptions. The interval proof also passed all 2,430 cases obtained by allowing zero, one or either amount on each edge at each start. These include 282 empty families.

### A counterexample when permissions can be coupled

Start at (2, 2, 3, 2) and hold the A edge amount at zero. Divide the eight B, X and Y supports by whether an even or odd number of those edges act. Each row lists four distinct proposed endpoints in slot order. This division tests information loss only.

| Subset | Proposed endpoints |
|---|---|
| Even | (2,2,3,2)     (3,3,2,1)     (2,3,1,3)     (3,2,2,2) |
| Odd | (2,3,2,2)     (3,2,3,1)     (2,2,2,3)     (3,3,1,2) |

The endpoint sets are disjoint. Yet each separate list at u agrees, including multiplicity. Toggling B preserves the A view, toggling Y preserves X, and toggling X preserves Y. Each toggle pairs the even and odd subsets differently.

**Only the odd subset includes the isolated X and Y transfers. Separate chart agreement cannot certify which joint family is present. The comparison introduces no parity rule into Genesis.**

*Sources*  ·  Edge effects  ·  Levels  ·  Scope  ·  Family test  ·  Choice  ·  Admissibility  ·  Decorated source

## 8. Can u tell if either isolated leg is available?

This weaker question concerns membership in a family, before identifying any one arrow. In the coherently directed comparison the answer depends on whether unchanged operands can occur together.

For nonnegative amounts, unchanged Y implies r + y = 0 and p − y = 0, hence r = y = p = 0. Only x can act. Unchanged X implies p + x = 0 and x − r = 0, leaving only y. Common reversal preserves both implications.

    Number of X-only proposals = count with Y unchanged − m
    Number of Y-only proposals = count with X unchanged − m

Here m counts proposals with both operand pairs unchanged, using the same unit of counting throughout. With one proposal per binary support, m is zero or one. The counts require complete lists with multiplicities. A list of distinct views can erase those counts.

### Why m cannot be filled in by assumption

At each of the 20 starts where both isolated effects fit the level bounds, the separate X and Y lists agree for two different subsets. One offers X alone or Y alone. The other contains the zero support and the combined X and Y support.

The formal identity lift in (34.2223) and (34.2227) is over the identity base arrow. It says nothing about the availability of the zero support for the particular f at P1. Unchanged values can also accompany a History update.

| Views counted | Distinct list results | Results ambiguous about isolated membership |
|---|---|---|
| X and Y | 36,225 | 2,415 |
| A, X and Y | 48,641 | 255 |
| A, B, X and Y | 49,151 | 1 |

This last check spans all 65,536 subsets of the 16 binary supports at one interior start. Even with all four lists, one result remains ambiguous. B is included only as a stronger diagnostic.

*Sources*  ·  34.2223  ·  34.2227  ·  Formal family  ·  Balance  ·  History  ·  Availability  ·  Occupancy

## 9. What the ordered A record protects

There is a structural way to identify both receiving positions without a numerical color test. It requires one common map of the incidence structure, with the two A occurrences carried in order.

### Restrict to the four lower roles

    A = {s, t}        B = {b₀, b₁}
    X = {s, b₁}       Y = {t, b₀}

Assume the map preserves the ordered occurrences s and t, the host B as a set and the mixed family as a set. Among the mixed pairs only X contains s, so X must be carried to the corresponding X. The same argument with t identifies Y. Now take intersections.

    B ∩ X = {b₁}                     B ∩ Y = {b₀}

Thus the map fixes the two receiving roles, relative to their labels in the new chart. The proof uses no separation between numerical values. The intersections are taken only among the four lower roles, excluding the shared null and other byte positions.

| Information preserved in a permutation | Permutations remaining, of 24 |
|---|---|
| A and B as named sets, mixed family as a set | 2, including the simultaneous exchange of s with t and b₀ with b₁ |
| Also preserve A in occurrence order | 1, the identity on these four roles |

This is a test of the incidence pattern, with no physical exchange inferred. An ordered pair of equal readout values cannot replace the ordered occurrences. A common map must also respect the inherited orientation, q, the mark u and the History positions.

**This rules out an address swap under the stated map. To exclude replacement at an unchanged address, transport the original resident’s identity witness.**

*Sources*  ·  Contact  ·  Ordered lift  ·  Profiles  ·  Tower equivalence  ·  Transitions  ·  Persistence  ·  Occurrence

## 10. How to certify both original residents

Let w₀ and w₁ be the two original certificates. The operation must carry each to the independently specified receiver on the same marked event. Naming the receiver after seeing the image would remove a required test.

### Before the choice

Equation (34.2083) distinguishes identity-preserving transport from a change of stratum. If the operator contract protects both residents, a candidate already known to violate that contract can be rejected. A certificate for the parent suffices for the two classes only if parent identity determines the ordered resident classes on the relevant domain.

    Q(z) = Q(z′)    ⇒    (J₀(z), J₁(z)) = (J₀(z′), J₁(z′))

Here Q is the protected parent class and Jᵢ the class at the corresponding role. The implication is a factorization test. Even when it holds for classes, the two certificate maps and their compatibility still require evidence.

### During transport, re-resolution and closure

At each required stage compare the transported original, the witness recovered from the transported state and the receiver’s witness in a common witness space. Use the same event and its ordered prefixes for i = 0 and i = 1.

    transport(wᵢ)  ∼  extractᵢ(transported state)  ∼  receiverᵢ

Check b₀ on B and Y and b₁ on B and X wherever those restrictions exist. Check ancestry, transported chirality, invariant residue, q at N and the marked primitive u. Compose valid segment witnesses across matching interfaces. If invoking T4, cover every ordered pair of admitted times, justifying any reversal.

**A return to the same labels or an idempotent closure is insufficient. The examined records do not supply this common protected completion for P1.**

*Sources*  ·  34.2080–83  ·  Closure  ·  32.93–94  ·  32.148  ·  Separation  ·  30.10  ·  T4  ·  Prefixes  ·  8.5  ·  17.5

## 11. Where a prior read could enter

The repository contains a place to look for an earlier comparison. The most direct route is to inspect an action that the connection can already evaluate at the current prefix, before any resulting History append.

| Project record | What it contributes to this decision |
|---|---|
| R01 and R34 | The contact retains the null and operative conditions. R34 describes decorated boundaries, proposed before and after pairs, and ordered updates. Mutual access at u still needs evidence. |
| R33 and R68 | The decorated candidate family and the available morphisms precede choice. If a candidate action already determines its restrictions at u, the reader may calculate its effect from the source without executing it. |
| R43 and R45 | Selection evidence and a localization test are typed per lift. The latter includes joint readability. A predicate naming this requirement supplies no P1 value or operand map. |
| R47 and R63 | The portal contains a selected local lift. Such a portal can enter a later route choice. Using its completed local record to authorize that same earlier choice would be circular. |
| R73, R81 and R82 | Incidence and transported History matter. Simultaneous availability of profiles leaves their joint action, restrictions and possible order dependence to be specified. |

### What remains to be shown at P1

For the same candidate, establish a restriction readable at u that determines the ordered target operands or their changes. If Resolution supplies that restriction, identify the declared change of admissibility or information. If the action supplies it, prove access and the restriction law for that action.

**If inspecting a proposal appends an event, the next test starts from a different prefix. Equation (34.2075) uses updated controls for the next connection. It cannot retrospectively authorize this read.**

*Sources*  ·  R01  ·  R34  ·  Access  ·  R33  ·  R68  ·  R43  ·  R45  ·  R47  ·  R63  ·  R73  ·  R81  ·  R82  ·  34.2075

## 12. The next test is on the candidate action

The cited equations leave preselection access at u underdetermined. They expressly allow declared information to affect selection. Neither that exception nor an identity-preserving P1 action has been instantiated by the records examined.

| ER197 question | Disposition |
|---|---|
| Can u see both changes? | No grant follows from the three equations. A source-only observation is identical for rivals at the same prefix. A declared candidate action could distinguish them. |
| What is enough? | Under stepwise four-slot conservation, ordered A and the signed X sum change recover both mixed changes. Its zero test suffices for the two flags. |
| Can lists replace a shared lift? | Independent interval bounds recover possible endpoints. Coupled restrictions can defeat the reconstruction. Neither method alone identifies the selected arrow. |
| Do both originals survive? | Ordered A fixes the receiving roles under a common incidence map. P1 still needs both original witness chains through re-resolution and closure on one realization. |

### Proposed ER198

Derive whether the R33 and R68 candidate morphism, under R45’s local readability condition, restricts at u to the ordered A action and the net transfer across X before selection. Test whether the same morphism is typed to preserve both original B witnesses through recursive closure.

If the four slots are open at that stage, use the actual boundary exchange or the two full mixed restrictions. If the candidate action is inaccessible, identify the first failed restriction before pursuing a selection preference.

**Roadmap task 1 remains open. These calculations test the information needed to admit one evolving family. They establish no physical propagation cone, metric change or quantum-gravity completion.**

*Sources*  ·  R33  ·  R68  ·  R45  ·  Selection  ·  Persistence  ·  Choice  ·  Overlap  ·  Completion  ·  GR QMO
