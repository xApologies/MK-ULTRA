# aera · ER189 · Y, B and joint support

30 December 2026 · Frozen r19 · Roadmap task 1 · Following ER188

Each section corresponds to one page of the report. The linked source ranges are indexed in ER189_sources.tsv. Equations without source numbers are deductions or diagnostic notation used here.

## 1. Can u tell whether b₀ also changes?

The Genesis parent can carry enough information to answer the question. ER189 identifies a sufficient read, tests the competing changes and asks what the registered contact actually supplies.

**A current ordered Y or B record exposes the b₀ label if u can read the right occurrence. The audited P1 records do not establish that access before departure. Connected support alone cannot eliminate the rival.**

ER188 found a case where changing s alone and changing s together with t gave the same result on X. We now allow the b₀ label to change as well, keeping the original occupant subject to its own identity test.

| Finding | Scope of the result |
|---|---|
| The missing comparison | A pair mean can be an integer or fall halfway between integers. Under the inherited toy readout, keeping this distinction for B and X decides whether b₀ and s have the same label. |
| The surviving rival | In every one of 60 eligible starts, changing b₀ as well as s yields the same final X profile and the same readout at u. This passes the label tests only. |
| The missing order | For 85 of 190 start and target pairs, two serial orders leave identical ordered lists of local label changes. The parent positions distinguish them. |

### Why this matters

Given the right readings, a reader can identify which labels changed without knowing whether one joint event or several successive events produced them. The distinction affects the next History test and the identity certificates required through closure.

**P1 remains UNRESOLVED under (31.32). No coefficient, preferred direction, new support edge or physical change of occupant has been assumed.**

*Sources*  ·  P1  ·  R34  ·  R61  ·  Joint  ·  LayerLog  ·  Gate  ·  31.32

## 2. Where the b₀ record can live

Write a, b, c and d for the labels at s, t, b₀ and b₁. The question inherited from ER188 is whether c equals a. Equal label values never identify the two occupants.

**Lower pair records**  ·  A joins s and t, X joins b₁ and s, Y joins b₀ and t, and B joins b₀ and b₁. X and Y are conditional relations. Lines in the PDF indicate pair membership only.

R01 identifies q = [A[01,0]] = [B[00,0]], keeps the label N and retains both parent tags. The B fills b₀ = B[01,0] and b₁ = B[10,0] are distinct addresses. Both carry E in the registration. That symbol records a fill. It does not assign either a six-basin value.

In ER177’s larger chart comparison, u = A[01,1] lies in A, X and Y. The registered B chart extends on the other side of the contact. B and Y can share b₀ where the charts are admitted. Their common data there do not automatically reach u.

    X = (b₁,s)     Y = (b₀,t)     A = (s,t)     B = (b₀,b₁)

### Two separate qualifications

First, R01 carries the seed relations through the quotient. A live R34 record at the current depth needs its own admission, version and provenance. Second, (34.1192) allows no active whole-scaffold basin allocation on LEFT. Local or latent labels need a lawful read under (34.1205).

**We will test what the records would reveal if admitted. We add neither a mixed chart nor a fourth chart forcing the B reading at u.**

*Sources*  ·  R01  ·  Quotient  ·  Tags  ·  Operative  ·  Cube  ·  Overlap  ·  Ordered lift  ·  R34  ·  34.1192  ·  34.1205  ·  Charts  ·  R65  ·  R66

## 3. Which evidence is available before departure?

Fix one completed parent state P with retained History h. A readable answer requires both enough information and permission to use it at u before selecting the next event.

| Evidence | What it gives at this decision |
|---|---|
| Fusion and R09 | R08 retains ordered source images, chirality, seam, witness and provenance. R09 adds a route class. The archived example has no explicit current Y or B label field. |
| Exact R34 record | The first argument of Y = (c,b) or B = (c,d) is c. Compare with the second argument of X = (d,a). Resolve order, identity, version and parent occurrence before comparing. |
| Whole parent | A successful gluing witness must recover its declared components. The input to that recovery is the whole realization. A local state need not expose the same components. |
| Selector at u | An admitted view may lead to its formal source. The required scope, Bandwidth, occupancy, chirality and access to the current version still have to be established. |

### A test that applies to any proposed read

    D(P) = “the current b₀ and s labels agree”
    Oᵤ(P) = Oᵤ(P′)   ⇒   D(P) = D(P′), including definedness

Here Oᵤ includes exactly the information authorized at the decision. The implication is necessary because a decoder gives one answer per reading. It is sufficient for an answer on the observed image because every compatible source gives the same answer there.

**A truthful answer obtained after transport cannot authorize that same transport. If obtaining the read completes another event, use the resulting state and its new prefix.**

*Sources*  ·  R08  ·  R09  ·  Example  ·  Rows  ·  17.6  ·  Recovery  ·  View  ·  34.877  ·  34.2312–14  ·  Access  ·  Timing  ·  GuardPick

## 4. What rounding removes

Use the R61 two-label mean only on the conditional ER177–188 branch. The three rounded readings of A, X and Y must agree at u. The B reading need not be equal to them.

    k = ⌊(a+b)/2⌋ = ⌊(a+d)/2⌋ = ⌊(c+b)/2⌋
    pA = a+b−2k       pX = a+d−2k       pY = c+b−2k
    pB = (c+d) mod 2       Each p is 0 or 1.

Here the six inherited ordinal values run from 1 to 6. The brackets discard the fractional part. Use pA, pX, pY and pB for the remainders of the four pair sums on division by two.

A zero means the unrounded pair mean is an integer. A one means it is halfway to the next integer. These are properties of the existing labels. They carry no assumption about physical chirality.

### A single comparison answers the b₀ question

    c−a = pY−pA                    b−d = pA−pX
    c = a   ⇔   pY = pA   ⇔   pB = pX

Subtract the sums for Y and A. They share b, so c and a differ by at most one. The sums for B and X share d. Their parities agree precisely when that difference is even, which here forces equality.

### The same information reconstructs the other labels

Given the ordered X profile, k and pX are known. Every role appears twice in the four sums, so their combined parity is even. Use ⊕ for addition modulo two.

    pA = pX ⊕ pY ⊕ pB        b = 2k+pA−a        c = 2k+pY−b

**This recovers all 121 compatible assignments from X and two authorized parity readings. In the 30 paired cases from ER188, both rounded Y and B outputs equal k for either possible c. They resolve none of the 30 distinctions.**

*Sources*  ·  Toy read  ·  Labels  ·  State and mean  ·  Upstream  ·  Network  ·  16.155–6  ·  Sufficiency  ·  View scope  ·  Joint recovery

## 5. Can a previous reading recover c?

Sometimes it can. This gives a second route even when only truncated pair values were retained. The comparison must follow the same b₀ occurrence with a known unchanged label.

Let m be the known partner label in a Y or B reading. A recorded value K constrains c to exactly two successive integers before the alphabet bounds are applied. Intersect these sets over authorized earlier readings and the current one.

    Candidates from one reading = {2K−m, 2K+1−m} ∩ {1,…,6}
    If m and n have opposite parity,
    c = Kₘ + Kₙ + (1−m−n)/2.

Exactly one of c+m and c+n is odd. Adding the two unrounded sums proves the formula. For the ER188 paired starts, both current candidates are in range. Every additional reading with the same partner parity repeats exactly the same pair, provided c stayed fixed.

### Can the contrasting reading occur in the label model?

| Earlier t with parity unlike d | Starts | Shortest label route back |
|---|---|---|
| One step away | 25 | A change at t returns to the present labels. |
| Two steps away | 25 | A t change followed by an s change reaches the present labels. |
| No such earlier t | 10 | At fixed c, d and k the contrasting t lies outside the six labels. |

Here we hold both B labels fixed throughout. From ER188’s four possible positions for (s,t), only (c,d+σ) has a different t at the same k, with σ equal to +1 for even c+d and −1 for odd c+d. When present it reaches the center (c,d), then the alternative s value if needed.

**The 50 routes are possible label histories. The actual earlier observation, its permission and continuity of c must be found in h. Preserving the occupant alone does not prove a constant label.**

*Sources*  ·  Pair read  ·  Neighbor  ·  Anchor  ·  History view  ·  30.44  ·  30.15  ·  Identity  ·  Prefix  ·  Recovery

## 6. Every start has a rival with the same X

Start from each of the 60 assignments where s alone can change. Require the same final ordered X profile as that change. Let t and b₀ also hold or cross one neighboring sector. The X target fixes the b₁ label.

    b = d        r = a + δ        c ∈ {a,r}        X changes (d,a) → (d,r)
    δ = +1 if a+d is even, otherwise −1.

The final X keeps k fixed. A then allows t to end at d or d−δ. In the first case, Y allows the b₀ label to end at a or r. In the second, Y allows r or r+δ. Reject labels outside the alphabet and changes larger than one neighboring crossing.

| Changed roles | Final (s,t,b₀,b₁) | Pairs | Why possible |
|---|---|---|---|
| s | (r,d,c,d) | 60 | Original comparison |
| s and b₀ | (r,d,a+r−c,d) | 60 | Other allowed c |
| s and t | (r,d−δ,r,d) | 25 | Starts with c=r |
| s, t and b₀ | (r,d−δ,r,d) | 25 | Starts with c=a |
| s, t and b₀ | (r,d−δ,r+δ,d) | 20 | Starts with c=r |

This enumeration also gives a simpler exclusion test. If an exact Y pair must keep both labels, only the 60 s-only targets survive. Holding the B labels alone still leaves 25 s and t rivals. Both restrictions need a native justification.

The 190 pairs count a particular start together with a particular final assignment. Ten starts have two possible targets, 30 have three, and 20 have all four. These numbers do not measure likelihood or the number of native generators.

**Even if an extra chart required the final B read to equal k, only the last 20 cases would disappear. All 60 alternatives changing s and b₀ together would remain.**

*Sources*  ·  Read  ·  Pair paths  ·  Crossings  ·  Available subset  ·  Scope  ·  Profiles  ·  Records  ·  Gluing  ·  Pair orientation  ·  Admitted fiber

## 7. What the native joint rule excludes

The QMO closes the definition of a joint event. It requires a finite connected region C of the operative dependency graph and one coordinated path in the constrained configuration space over C.

    Γ : [0,1] → Config(C)       Γ(t) = (γᵥ(t)) for v ∈ C       J = [Γ]

The path must be nonfactorized for the joint interpretation. The path parameter supplies no physical clock. Record one completed joint event with its internal witness. A product of independent actions and an ordered sequence are separate cases.

| Evidence checked | Consequence |
|---|---|
| Closure database | Object 25 and equation E019 specify the path. Closure record 9 resolves the semantics and leaves concrete selection to the update context. Test 7 forbids forcing a serial order. |
| R62 database | The joint update path is a candidate. The joint closure entry points to simultaneous update semantics and the local coupling law. The database supplies no P1 instance. |
| Frozen r19 | Equation (34.488) intersects generable, visible and supportable paths. Chirality can restrict that family further. Membership alone does not certify one irreducible multicomponent event. |

### Connected in which graph?

For a fixed h use the operative incidence allowed by Resolution, Bandwidth, environment and chirality. If no permitted connected region contains the required activity, that joint proposal fails. If such a region exists, the constrained path and the remaining guards still need witnesses.

**This resolves the apparent tension between a closed QMO entry and an open application. The rule states what qualifies. It does not name the support or the path at P1.**

*Sources*  ·  Joint event  ·  Phase paths  ·  Cases  ·  Open operator  ·  25.1  ·  25.3  ·  34.487–90  ·  Active graph  ·  34.1103  ·  Irreducibility  ·  Joint evidence

## 8. Can an unchanged tile connect the changes?

Consider the candidate lower graph in which each active pair is an edge. The endpoints s and b₀ are opposite one another. A and Y meet at t. X and B meet at b₁.

| Support being tested | Result, subject to operative admission |
|---|---|
| Only s and b₀ | No direct edge joins them in the four-row graph. This exact two-vertex support is disconnected. |
| Through t or b₁ | The regions {s,t,b₀} and {s,b₁,b₀} are connected when their edges are active. A connector can have a fixed label while both incident records refresh. |
| Through u | If the marked operation includes u and both su and b₀u are operative, u could connect the changes. The contact alone supplies neither edge as a usable transport. |

R61 permits fixed components of a larger path. This leaves room for an unchanged connector. It gives no license to add arbitrary inactive positions, and it does not prove that a particular connector belongs to the support of the event.

### When two extra conditions would exclude the rivals

Suppose every active edge allows at most one of its two labels to change in a single event. Then no two changed vertices are adjacent. If the support must also consist exactly of changed vertices, a connected support has at most one vertex. A connected graph with two or more vertices has an edge.

    Out of 190 pairs       one slot per row alone       120
                           connected changed roles alone  130
                           both assumptions together       60

**Only the s-only targets remain under both assumptions. Neither the R37 single-crossing model nor the QMO joint-path definition makes both restrictions universal. We cannot apply that exclusion at P1.**

*Sources*  ·  Joint support  ·  Incident rows  ·  Fixed components  ·  R62  ·  R37  ·  Masks  ·  ER109  ·  Traversability  ·  Graph  ·  History  ·  Lift

## 9. Two Y and B comparisons separate four cases

Take one of the 20 starts allowing every changed pattern. Begin with (a,b,c,d) = (1,3,2,3). In every row X changes from (3,1) to (3,2) and k remains 2.

| Changes | Final labels | Final Y | Final B | Flips (Y,B) |
|---|---|---|---|---|
| s | (2,3,2,3) | (2,3) | (2,3) | (0,0) |
| s and t | (2,2,2,3) | (2,2) | (2,3) | (1,0) |
| s and b₀ | (2,3,1,3) | (1,3) | (1,3) | (1,1) |
| s, t and b₀ | (2,2,3,3) | (3,2) | (3,3) | (0,1) |

A flip records whether the sum of the two labels went from even to odd or the reverse. Let T indicate a change at t and C₀ a change at b₀. Each single neighboring crossing reverses the parity of that role. The b₁ label is fixed by the target X.

    ΔpY = T ⊕ C₀          ΔpB = C₀
    C₀ = ΔpB              T = ΔpY ⊕ ΔpB

These equations recover the changed roles for every pair on page 6. The example shows why a reader must distinguish at least four answers in the worst case. Two yes-or-no readings suffice when the incoming state and X target are known.

### The timing limit

Before departure these tests apply to proposed outcomes only if the parent exposes their restrictions to the chooser. After closure they can describe a recorded result. They cannot reveal an unrecorded excursion that returned a label to its initial value.

**Every outcome here can be separated by a sufficiently rich read. That still leaves the question of which event the parent can actually perform.**

*Sources*  ·  Before and after  ·  Readout  ·  Joint space  ·  Crossing  ·  Sufficiency  ·  16.156  ·  Timing  ·  Chooser  ·  Return

## 10. Even four local lists can miss the order

For each of the 190 pairs, change each affected label exactly once. Test all orders by requiring the three rounded readings to agree at every intermediate state. This checks serial descriptions only.

| Changes | Pairs | Allowed orders in the label comparison |
|---|---|---|
| s | 60 | s |
| s and b₀ | 60 | s then b₀, or b₀ then s |
| s and t | 25 | s then t |
| All three from c=a | 25 | s and b₀ in either order, then t |
| All three from c=r | 20 | s then t, then b₀ |

There are 275 such orders. In 85 cases two orders fit the same start and target. When b=d, the s and b₀ labels may each be either a or r independently. All four combinations pass. A nonfactorized event would need a further constraint on their paths or shared records.

### Why separate ordered lists can agree

    s refreshes A and X         b₀ refreshes Y and B
    h ⋆ [s,b₀]       h ⋆ [b₀,s]       h ⋆ [J]

In these schematic words the letters stand for distinct recorded actions. If each row retains just its own changes and drops global positions, swapping the first two actions leaves all four lists unchanged, even before a common final t step. A joint event can also lose its grouping under this projection.

**A full LayerLog with the parent positions and witnesses can retain the distinction. Each serial step needs fresh admission at its actual prefix. A true joint event has one append and an internal path.**

*Sources*  ·  Dependence  ·  Joint causes  ·  Incident History  ·  Append  ·  34.1788–9  ·  Composition  ·  Domains  ·  Word  ·  Path  ·  Witness

## 11. What must survive the same operation?

Use one parent occurrence and its actual action throughout. A witness for the occupant in one branch cannot be combined with a successful closure in a different branch.

| Protected information | Required evidence |
|---|---|
| Both B occupants | Follow the original b₀ through B and Y and the original b₁ through B and X, where present. Match each to its own incoming identity at every required prefix. A common label cannot certify either chain. |
| Chirality and residue | Preserve the declared chirality class and invariant residue. Retain q as N, its two parent tags and the Fusion witness. The integer tests on page 4 say nothing about handedness. |
| Marked primitive u | Keep u as the marked source with its actual primitive transition and context. A completed u → s claim also needs the receiving attachment at s and its transport witness. |
| Ordered History | Match the parent position and the local restrictions before and after transport, re-resolution and recursive closure. For a joint path retain its internal evidence. Preserve any intermediate state used by a later operation. |

### What the frozen framework already proves

If every segment transports each occupant witness on matching intermediate fibers and the witness class is closed under composition, (30.10) composes the two chains separately. The fixed-frame family in (32.380a–c) retains the marked site, protected labels and GraphHist for admitted frame changes.

A color change at b₀ can coexist with a preserved identity. A constant color can hide a changed occurrence. Neither fact licenses a specific event or a new incidence.

**R47 requires a valid lift, its actual target and required closure. The records checked here do not furnish a single P1 action with all of these witnesses.**

*Sources*  ·  GR QMO  ·  Transport  ·  30.10  ·  30.15  ·  32.380a–c  ·  Identity  ·  Guards  ·  R47  ·  Residue  ·  Stages  ·  Closure

## 12. What ER189 establishes at P1

The useful distinction is now explicit. The unresolved part is whether the operative parent exposes the records and admits the action with its actual witnesses.

| Question | Answer |
|---|---|
| Can Y or B expose b₀? | Yes, given the exact ordered occurrence and permission to compare it with X. The mean parities also suffice in the conditional label model. The two present rounded values fail in all 30 paired cases. |
| Can h help before departure? | Yes, if an authorized earlier read supplies the missing partner contrast and the same c is verified. A future result cannot serve as that earlier record. |
| Does joint support force a single choice? | No such implication follows from connectivity. Separate label changes can fit both orders. A nonfactorized parent path requires evidence beyond that comparison. |
| Which lift closes? | No marked lift or rival is certified as completing at P1. An empty candidate set is also unproved. |

Even if a further rule excluded every joint alternative, changing b₀ alone also passes the label test at all 60 starts. It leaves X unchanged. It can compete at the gate only if it is a parent option there and the same prefix admits it.

Use (8.3) on every proposed parent event at the same incoming h. Count all admitted classes under (8.4). A rival cannot be discarded merely for missing the desired receipt. A completed representative appends once under (8.5). Recompute the next permissions with the renewed state and History.

### Proposed ER190

Determine whether t or b₁ must retain a common parent position for their two incident refreshes, even when their own labels stay fixed. Test whether that record is readable at u before departure and forces or excludes one coordinated s and b₀ action.

**Roadmap task 1 remains open. The results are conditional statements about information, support and order. They establish no physical metric change or quantum-gravity completion.**

*Sources*  ·  8.3–5  ·  Update  ·  28.5  ·  Readout  ·  Section  ·  LayerLog  ·  34.2075  ·  31.32  ·  Frontier  ·  GR QMO
