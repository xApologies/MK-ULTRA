# aera · ER200 · The next ordered values

30 December 2026 · Frozen r19 · Roadmap task 1 · Following ER199

Each section corresponds to one page of the report. The linked source ranges are indexed in ER200_sources.tsv. Equations without source numbers are deductions or diagnostic notation used here.

## 1. Can u see the next ordered A values?

Frozen r19 defines how to calculate possible continuations for an admitted event. It leaves open whether u can see those answers for each proposal before the connection selects a lift.

**The important distinction is which proposal owns each answer. In the complete R17 model, combining the possible next A values of two opposite transfers can give exactly the same observation as leaving the source unchanged.**

### What ER200 establishes

| Question | Finding |
|---|---|
| Can the parent form a separate answer for a? | Yes, conditionally. Evaluate (17.22a) again at the receiving state with its extended History and updated controls. A surviving proposal still needs a valid receiving realization. |
| Does u receive that answer? | The domain filter of (16.117–120) tests availability. Section 16.331 separately requires a Resolution rule for what the reader can distinguish. |
| Can X and Y reveal signed transfer? | Yes in the full four-edge comparison. Under restricted availability, keeping the answers attached to their candidates can resolve amounts that each answer alone leaves ambiguous. |
| Do both B residents survive? | The static Fusion record can supply their original references. Both transports must still be witnessed on one actual path through re-resolution and closure. |

### A test that goes beyond ER199

ER199 used directional maxima within one observation. ER200 also compares the entire family of proposals. In the worked example on page 8, four of five observations allow several hidden values separately. Together they admit exactly one assignment.

All numerical examples use the inherited White comparison. No fitted coefficient, probability, physical selector or extra P1 incidence is introduced. The present result is about the information needed for roadmap task 1.

*Sources*  ·  §16.331  ·  16.117–19  ·  16.120  ·  16.165  ·  17.22a  ·  17.23  ·  34.77  ·  R17  ·  Scope

## 2. What the environment actually supplies

At the registered P1 contact, q has the null label N. The two B occupants are addressed separately. Hold the marked u, chirality, inherited residue, ordered prefix h, domain, environment, versions and current Bandwidth fixed for the comparison.

Use u = A[01,1], s = A[00,0], t = A[11,0], b₀ = B[01,0] and b₁ = B[10,0]. These are addresses. Neither filled tag E is assigned a numerical value by registration.

### The environmental filter

    Gᴰ = { a in BandGen(B) with Aᴰ(a) = 1 }.

Here Aᴰ denotes the domain predicate in (16.117). The letter A without the superscript denotes the ordered pair (s,t). Equations (16.118–120) return all generators that pass the predicate on the available family. Restrict to the correct source and apply the required History and typing tests.

The domain may supply its own rule in (16.76), or an intrinsic construction may derive it. At a fixed profile and Bandwidth, two permitted rules yield the same family exactly when they agree on every available generator. Section 16.621 does not assert that two such rules occur at P1.

### Where the proposed evaluation belongs

| Stage in (16.165) | What is established |
|---|---|
| Candidate and filter | A recorded alternative may survive. Preserve its occurrence and the incoming prefix. |
| Connection selection | The connection can choose an operative lift when supplied and defined. A list of alternatives does not make this choice. |
| Completion gate | A witness decides admission to completed History. In a prospective calculation the actual prefix remains h. |

**A prospective answer needs a way to evaluate the proposed branch before selection. Treating every survivor as an already completed event would skip the gate.**

*Sources*  ·  R01  ·  16.76  ·  28.5  ·  16.117–19  ·  16.120–22  ·  Scope  ·  16.165  ·  8.3  ·  A19  ·  Guards  ·  R45

## 3. One question for each proposed event

There are two different A observations. The first is the ordered pair at a proposed target. The second is the set of ordered pairs that could follow from that target. ER199 needs the second observation as well.

### Compose the admitted event rule twice

For an admitted event a from z to y, (17.9a) supplies the pair (y,h·a). For a subsequent admitted event d, (17.9b) retains the ordered word (h·a)·d. The two entries do not collapse to the endpoint operator.

    Row for a    =    ( a, A(y), Pₐ ).
    Pₐ = { A(w) for (w, (h·a)·d) in NextPairs at (y, h·a) }.

Read the formula on a common declared alphabet, excluding idle events for the transfer test. If one proposal admits several receiving realizations, keep a separate row for each until they are proved interchangeable. Keep an explicit empty row for a known terminal event.

### Use the controls belonging to the new occurrence

Apply the domain and History tests at the receiving state, using its appropriate Bandwidth, environment and connection. The target of a chosen lift can differ from the image of its base arrow. Equation (17.23) rules out simply reusing the old generator list.

The word test in (8.3) must use the retained prefix appropriate to that step. If the next event depends on a stage witness absent from the proposal, the authorized follow-up set is still unknown.

In the R61 candidate pipeline the next ordinary family follows re-resolution, closure and History update. It can therefore probe a closed state. Applying the raw ER199 numerical test requires a proved agreement at that stage or separately supplied raw information.

**The construction is conditional at the incoming prefix. Missing receiving data, a failed proposal and a completed event with no continuation have different meanings.**

*Sources*  ·  8.3  ·  17.9a–b  ·  17.22a  ·  17.23  ·  17.33  ·  17.42  ·  34.2051–52  ·  34.2057–58  ·  34.2075  ·  R61  ·  D38  ·  Portal

## 4. When does the answer belong to u?

Fix what u is authorized to inspect before selection, including the association with a specific proposal. Consider all compatible ways of supplying the hidden data behind that same local observation.

### An exact test on ordered outcomes

Let C be the nonempty family of compatible descriptions. First check that the proposal and the question have the same status throughout C. For defined rows, let Pₐ(c) be the full set of possible next ordered A values in description c.

    Certain outcomes  =  intersection of Pₐ(c) over C.
    Possible outcomes =  union of Pₐ(c) over C.

The complete set is determined exactly when the two sets agree. Every row lies between them. If they differ, a value in the difference belongs to one row and is absent from another. No function of that single local observation can answer correctly for both.

### How much agreement is really needed?

Two rules can disagree about the admitted generators yet produce the same A outcomes. For each ordered value, it suffices that every description agree on whether some permitted continuation produces it. That weaker condition gives no common identity witness.

For example, one continuation may be allowed only after the first of two histories ending at an identical carrier. If no other continuation gives its ordered outcome, a carrier-only reader cannot supply the right answer for both.

Equation (30.44) collects readings from assigned persistent History classes. Repeated values can merge. Section 34.1738 requires separate evidence of access. The repository query for @genesis reports an algebra schema pending instance generators. It does not expose the P1 rows.

**The rules establish neither an exhaustive candidate list visible to u nor the assignment of a History reading to each proposal. This leaves the local read open.**

*Sources*  ·  17.6a–b  ·  Prediction  ·  Coverage  ·  Memory  ·  16.103–07  ·  16.122  ·  30.43–44  ·  Access  ·  StateRead  ·  Handoff  ·  E32  ·  Runtime  ·  Registry  ·  Algebra  ·  Landscape

## 5. How X and Y reveal the B action

Use the four named slots (s,t,b₀,b₁) on the conditional square. At u the working charts are A, X and Y. B is outside that chart list. R01 alone does not construct the larger square.

### Keep the order of A

| Edge | Positive direction | Ordered A response to a positive amount m |
|---|---|---|
| A | s to t | Both entries change by (−m,+m). |
| B | b₁ to b₀ | Both entries remain fixed. |
| X | s to b₁ | Only s changes by −m. |
| Y | t to b₀ | Only t changes by −m. |

Reverse moves have the opposite signs. These are orientation conventions. They preserve the stored operand order. For primitive single-edge responses this separates X and Y effects without their names. A joint operation or an extra incident edge could defeat the classification.

### Recover the proposed signed total

In the complete R16 comparison, F is the largest permitted drop of visible slot i through its mixed edge, and R the largest rise. Write j for its hidden partner. Subtracting the common excess above capacity gives

    R−F = min(j, 1−i) − min(i, 1−j) = j−i.
    dₓ = b₁−s,    dᵧ = b₀−t.

Take differences from the source to the proposed raw target. W is the sum of the four signed internal amounts, and k measures the change in the X sum. Incidence gives

    W = Δ(b₀−s) = Δ(t−s)+Δdᵧ.
    k = Δ(s+b₁) = 2Δs+Δdₓ = −W−Δs−Δt.

**The final equality uses conservation within the four slots. With ordered A and that conservation, either full mixed imbalance suffices. Missing observations cannot be counted as zero capacity.**

*Sources*  ·  P1  ·  R16  ·  Reverse  ·  Conservation  ·  Incidence  ·  Boundary  ·  Scope  ·  Amounts  ·  Grid

## 6. Two moves can look like no movement

Start at (5,5,2,2) in R17 grid numerators. Divide each value by seven. Compare two nonzero B moves at this same source. Both preserve A = (5,5).

| Observation | Slots | 7W | X (F,R) | Y (F,R) |
|---|---|---|---|---|
| Original | (5,5,2,2) | 0 | (5,2) | (5,2) |
| B forward | (5,5,3,1) | +1 | (5,1) | (4,2) |
| B reverse | (5,5,1,3) | −1 | (4,2) | (5,1) |
| Pooled outcomes | No single target | 0 inferred | (5,2) | (5,2) |

Each hidden partner permits a full interval of directed amounts. When the two next A sets are pooled, the largest rise and largest drop can come from different branches. A moves agree, and B moves in each case leave A unchanged.

    P(5,5,3,1) ∪ P(5,5,1,3) = P(5,5,2,2).

The entire union is identical to the original observation. Both mixed calculations agree on zero, and conservation passes. Neither proposed move was idle.

### Exhaustive same-source test

| B alternatives pooled | Groups | Absent W | False zero |
|---|---|---|---|
| Exactly two | 37,632 | 924 | 196 |
| Two or more, including pairs | 141,952 | 4,088 | 1,128 |

Each group is a source and a subset of its nonzero B moves. “Absent W” counts agreed X and Y inferences matching none of the grouped moves. A false zero is one such case. The test uses sets of outcomes without multiplicities.

**These counts measure a possible error under pooling. They are not frequencies of native events. Keeping the two rows separate removes this ambiguity in the full model.**

*Sources*  ·  R17  ·  Capacities  ·  17.5  ·  Ordered word  ·  Image set  ·  Multiplicity  ·  Scope

## 7. When the order alone determines W

An informative list can survive the loss of some transfers. Work in seventh parts and suppose all first B amounts occur exactly once as alternatives. Include the source as a marked comparison row, without adding an idle event.

### Which values must be represented?

Write H for the total of the two B numerators and j for the b₁ numerator in a row. Here H is a sum, distinct from the History h. A B transfer changes j and leaves A fixed. Together the rows exhaust the integers in

    max(0,H−7) ≤ j ≤ min(7,H).

### Assume the same filtering of mixed amounts in every row

This means that each row keeps the feasible members of one common set of directed X and Y amounts. When j increases, s-only rises and t-only drops can only be gained. The other two directions can only be lost. Compare the actual sets of moves, including their directions.

Between neighboring values of j, exactly one possible X amount and one possible Y amount change availability before filtering. Either surviving change separates the neighbors. If every gap has such a distinction, order the rows by growth of the first two sets and shrinkage of the other two.

    7W(a) = rank(source) − rank(row for a).

Ranks increase with j. The common unknown starting index cancels. Only the integer grid spacing from R17 converts a rank difference to an amount. This proof needs neither hidden B value individually.

**The replay checked all 3,136 adjacent gaps across 960 choices of s, t and H. A common History prefix by itself does not ensure a common filter after different proposed events.**

*Sources*  ·  Grid  ·  Transfer  ·  Stabilization  ·  17.33–34  ·  Word restrictions  ·  History dependence  ·  34.2075

## 8. Different filters can still leave one answer

Now let mixed amounts be removed independently in each row. Keep complete first B coverage. At A = (6,2) the following five rows illustrate how several incomplete observations can determine one assignment.

A signed entry denotes a possible change of that A coordinate alone, in seventh parts. The row names distinguish the four proposals. They contain no information about the B amounts.

| Row | s changes | t changes | Allowed j at H = 4 | Forced j |
|---|---|---|---|---|
| Source | +1 | +1 | 1, 2, 3 | 3 |
| α | −5 | +3 | 0, 1 | 0 |
| β | +1 | +3 | 1 | 1 |
| γ | +1, −5 | None | 1, 2 | 2 |
| δ | +1 | None | 1, 2, 3, 4 | 4 |

Five rows require H = 4 or 10. A drop of five from s requires room for five in b₁, hence j ≤ 2. This excludes H = 10, for which j starts at 3. A rise of three in t requires b₀ ≥ 3. At H = 4 that forces j ≤ 1.

The only feasible value for β is 1. Then α must take 0, γ takes 2, the source takes 3 and δ takes 4. Each possible j was used once.

    7(Wα, Wβ, Wγ, Wδ) = (3, 2, 1, −1).

### Which facts are essential?

Removing the observed drop of five in γ leaves four assignments. Keeping all the evidence but allowing missing first B amounts leaves 257 assignments across the possible totals. The example tests inference from mixed responses alone.

**This is a logical control using feasible grid observations. It shows how to recover W without an assumed common filter. No choice of these observations is attributed to P1.**

*Sources*  ·  Feasibility  ·  Restricted domains  ·  R17  ·  Coverage  ·  Rule dependence  ·  Sufficiency

## 9. Can a midpoint replace ordered A?

A symmetric display of (s,t) can hide which side changed. Even a reader that sees all later branching possibilities can miss the sign or amount when the later observations are only A midpoints.

### A symmetry of the full numerical square

    τ(s,t,b₀,b₁) = (t,s,b₁,b₀).

This operation exchanges the mixed edges and reverses the reference orientations on A and B. With both directions available it pairs each legal move with another legal move. It preserves every A midpoint. The two rooted trees of midpoint observations therefore agree at every depth.

From (2,2,1,4) in grid numerators, B amounts +1 and +2 give (2,2,2,3) and (2,2,3,2). These targets are exchanged by τ. Only the first permits the ordered next pair (5,2). The second permits (2,5) instead.

### What remains unresolved at unlimited depth?

| Future depth | State classes | Groups hiding W | Moves affected |
|---|---|---|---|
| 0 | 15 | 3,712 | 17,664 |
| 1 | 446 | 3,158 | 7,088 |
| 2 and all later depths | 2,024 | 800 | 1,600 |

For each proposal keep its full source and ordered target A. Then refine each target by the set of later midpoint classes, with no edge labels. The partition stabilizes at depth two. Every remaining ambiguous group is a pair of reflected targets at s = t.

**One authorized ordered X availability question chosen for that pair separates it. This is a conditional information test. The reflection is a numerical symmetry and grants no permission to exchange physical occupants.**

*Sources*  ·  16.136–39  ·  Orientation  ·  R17  ·  Scope  ·  Refinement  ·  Questions

## 10. How a parent action could reach u

There is a candidate comparison in frozen r19 that can carry a proposed arrow to a local context before any trial execution. Its exact hypotheses matter.

### The candidate adjunction in (34.1930)

Suppose the marked local context U has a declared map f to the parent V. Let x be the local state and suppose its forward realization f!x is the requisite parent source. For each fixed parent target y, the proposed adjunction gives a natural bijection between parent and local arrows.

    Φᵧ(a) = f* a ∘ ηₓ,       a from f!x to y.
    Φᵥ(d ∘ a) = f* d ∘ Φᵧ(a),       d from y to v.

The second equality follows by preserving composition. Thus a following action can be restricted consistently with the first. If the complete tagged primitive family and its actual domains are accessible, project these composites to obtain the corresponding ordered A values.

### The missing distinctions

A bijection for each fixed y does not identify y from a local image when two different targets have the same restriction. Retain the target and occurrence association or prove that all merged cases answer the same questions. Also show that the restriction reflects the admitted subsequent steps and the relevant stage.

For example, map a parent category with initial object z to a one-object, one-arrow local category. Its left adjoint sends the local object to z. Each target has exactly one arrow from z. The bijections hold, yet every such arrow has the same untagged local image.

A formal restriction can exist even when operative Bandwidth denies access to a target distinction. The unit and counit must respect chirality provenance and account for invariant residue. An actual History traversal requires its own records.

**Equations (34.1944–46) explicitly distinguish formal availability from operational access. No P1 instance of this comparison is established by the filter or NextPairs alone.**

*Sources*  ·  34.1929–30  ·  34.1935–38  ·  34.1944–46  ·  34.1947–48  ·  Residue and History  ·  Scope  ·  Decision timing  ·  View  ·  S36  ·  S37

## 11. Keep both original B witnesses together

At the R01 contact the B seed contains two distinct filled loci, B[01,0] and B[10,0]. The shared null has its own source tags. This gives a starting reference for the two comparisons.

### What static Fusion can recover

For a port-injective weak network, (34.77) recovers the original source records on the valid image when the full edge witnesses and provenance are kept. Tagged source chirality, null labels and execution order have explicit support. A later change of an interface requires a fresh compatibility check.

### What the actual candidate must preserve

For a proposed ordered outcome v, let C₀ and C₁ be the sets of compatible whole realizations preserving the original b₀ and b₁ witnesses, respectively. Let Cᵥ contain realizations permitting v. Compare all three on the same occurrence, stages and controls.

    A joint witness for v exists exactly when
    C₀ ∩ C₁ ∩ Cᵥ ≠ ∅.

Transport each original certificate along the path. At each required stage compare it to the certificate extracted from the transported state and the independently specified receiver. Match B with Y for b₀ and B with X for b₁. Preserve the marked u, q = N, chirality, protected residue and ordered History across depths.

If one realization must support the whole answer set, use the same realization for all required answers. For a guarantee about the actually chosen branch, check that branch or prove preservation for every compatible branch. Merely finding some good branch is weaker.

**The path alone supplies no witness maps under (34.2403). In a two-realization control, 12 of 64 cases pass all three separate existence tests while having no common realization.**

*Sources*  ·  R01  ·  Seeds  ·  Seams  ·  Record  ·  Static scope  ·  34.77  ·  34.1798  ·  34.2403  ·  32.93–94  ·  Chain  ·  R72  ·  Projection  ·  R73

## 12. What ER200 settles

The parent has a formal rule for a possible next event. ER200 identifies the additional information that would make the ordered answer available at the marked address beforehand.

| Question | Result |
|---|---|
| Preselection access | Open at P1. A candidate passing the environment test still needs a legitimate receiving description, a complete follow-up family and a local read authorized at the current prefix. |
| Signed transfer | Conditionally recoverable from ordered mixed responses. Separate candidate rows can resolve missing amounts jointly. Pooling can make nonzero transfers look idle. |
| Witness preservation | The source references are recoverable in the qualified static Fusion case. The dynamic paired chain through re-resolution and closure remains unproved. |
| Selection | The R27 reference check retains all candidates under its full conservative model. It gives no unique outgoing physical lift. |

### Proposed ER201

Derive whether the marked P1 occurrence supplies the local and parent contexts of (34.1930), with an operative restriction under (34.1944–48) that keeps each candidate attached to its receiving state and reflects exactly the permitted next ordered A values.

Check first whether u can distinguish two different parent targets with the same local restriction. Carry both original B certificates on that same comparison through closure. If the two targets merge, test whether their signed transfers and witness answers agree.

If the local reader can retain only a subset of the next outcomes, use the assignment test on page 8 with the actually justified coverage. Do not replace a missing branch by inactivity.

**Roadmap task 1 remains open. These results concern local information and identity. No new coefficient, native transfer law, propagation cone or physical metric response has been asserted.**

*Sources*  ·  Separation  ·  16.165  ·  Receiving family  ·  R27  ·  Viability  ·  34.1930  ·  34.1944–46  ·  34.1947–48  ·  History access  ·  R61  ·  GR QMO
