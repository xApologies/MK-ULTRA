# aera · ER187 · Exact portal and marked departure

30 December 2026 · Frozen r19 · Roadmap task 1 · Following ER186

Each section corresponds to one page of the report. The linked source ranges are indexed in ER187_sources.tsv. Equations without source numbers are deductions or diagnostic notation used here.

## 1. Who can tell whether X can move?

A record of the portal that was used answers a question about the past. To authorize a departure, the reader must know which moves are available at the instant it chooses.

**The pair’s own Bandwidth presentation can answer the generator question. The inherited records do not establish that b₁, s or u has this presentation at P1.**

ER186 showed that every named portal in the archived graph loses immediate permission after use. ER187 asks who can read that change and whether it reaches the marked departure from u to s.

| Test | Finding |
|---|---|
| Exact portal | A fine source and the complete set of coarse targets identify all enabled names on the eight-edge graph. With a coarse source, two readings remain ambiguous. |
| Retained prefix | Equation (8.3) tests the actual parent History so far, extended provisionally by the candidate. A completed joint event enters once. |
| Marked departure | The class gains permission only if it gains its first supported representative. Removing competitors can instead leave a previously available class as the sole choice. |

### What changed since ER186

Under the typed Resolution rule of §27.140, reverse arrows between distinct fine states cannot replace each other. This closes that branch of the graph calculation. A separate rule compares the actual marked continuations at u.

**P1 remains unresolved under (31.32). No coefficient, preferred route, generator or physical clock has been inserted.**

*Sources*  ·  R61  ·  R63  ·  Graph  ·  28.5  ·  D61  ·  8.3–5  ·  34.2075  ·  Status

## 2. What each location can establish

Assume the mixed boundary X has been admitted. Keep the shared null, its label N, its two parent occurrences and the Fusion record. Registration alone identifies only the null.

    q = [A[01,0]] = [B[00,0]]           u = A[01,1]
    b₁ = B[10,0]       b₀ = B[01,0]       s = A[00,0]
    X = (b₁, s)          current profile R[d,a]

| Location | What can be used if retained | What is still required |
|---|---|---|
| b₁ | Its first basin d, local incidence, Resolution, Bandwidth, ordered History and closure context. | A current read of the pair generator or a local rule that determines its exact membership. |
| s | Its second basin a and its own local context. It participates in X and can also participate in a relation with u. | A way to distinguish the active X occurrence and its permission from the other relations at s. |
| u | Its own permitted read, including any authorized references into the common parent. | Access to X across the overlap and a rule connecting its status to a departure from u. |

The shared s argument does not put X in the set of relations incident to u. In the A byte, u and s differ in two binary positions. The proposed departure needs a supplied dependency step or a witnessed composite.

    Same permitted read   ⇒   same answer about p, including definedness

Apply this criterion separately to b₁, to s and to u on all compatible histories. A read shared by the two tiles may succeed even when neither tile can answer on its own.

**R34 requires a changed tile to update incident relations. It supplies no converse rule that copies each pair permission back to the tile.**

*Sources*  ·  R01  ·  Fusion  ·  Byte  ·  E016  ·  R34  ·  R61  ·  R62  ·  R65  ·  R66  ·  Profiles  ·  Access  ·  Overlap  ·  17.6  ·  L24

## 3. Before use, after use and after closure

A portal name in the R63 graph labels a directed edge. The full R47 transaction also identifies its selected lift, actual output and distinguishing History.

    p = (idₚ, x, ℓ, y, hₚ)                source x       target y

Ask before selection which admitted completions could realize the proposed token. The witness of a later completed transaction cannot be used as an earlier input. For an occurrence-specific token, compare its declared generator identity across cuts.

| Observation point | What the evidence licenses |
|---|---|
| Before selection | If p is a declared primitive, (28.5) tests membership in the current generator family at x. The History and lift tests may still exclude it. |
| Completed use | An admitted use certifies earlier permission retrospectively. It does not list all alternatives that were open. |
| Arrival at y ≠ x | The same source-specific edge cannot be used next from y. The filter may be unchanged. Even an expanded filter cannot move the source of that token. |
| After closure | If the source remains different, exclusion persists. A return to x restores only the source match. Recheck the filter, retained prefix and operative guards. |

For a completed R47 witness, verify the selected lift, sufficient Resolution, chirality, residue, recursive closure and actual target. A token identifying a single historical occurrence cannot be equated with a new occurrence of its generator.

**An undefined transaction or missing read is an unresolved question. A known source mismatch for a defined edge gives a genuine negative answer.**

*Sources*  ·  RR-010  ·  RR-011  ·  R47  ·  28.3–5  ·  17.6  ·  17.9  ·  17.23  ·  Arrows  ·  Guards  ·  34.2058

## 4. A smaller read that answers the question

For the archived R63 graph, let Q be the coarse state reading. Let M be the complete set of coarse targets of the currently enabled outgoing edges, including the possibility of an empty set.

The three classes are {r0,r1}, {r2,r3} and {r4,r5}. The eight directed portals are p01, p10, p12, p21, p23, p32, p34 and p45. A portal pij has source ri and target rj.

From each fine state the outgoing targets have distinct coarse readings. For example, r1 can go to r0 or r2. Their readings are 0 and 1. Knowing r1 and M therefore tells us exactly which of p10 and p12 are enabled.

    p is enabled   ⇔   source(p) = x   and   Q(target(p)) ∈ M

### Why the test works

An enabled token contributes its target to M. Conversely, any reported target comes from an enabled token. At a known fine source x only one outgoing token has that target reading, so it must be the proposed p.

All 17 distinct readings of the fine source and M give a unique set of names. The result covers every subset of the eight edges. Knowing x without M leaves every outgoing edge optional in this comparison.

**M must come from a complete current permission read. A list of possible neighbors or of previously visited states cannot substitute for it. The graph supplies no automatic M at P1.**

*Sources*  ·  R63 graph  ·  Resolution  ·  Available edges  ·  Sufficiency  ·  Generators  ·  Targets  ·  Parallel tokens

## 5. Only two readings hide the direction

If the source is known only by Q, ten of twelve possible readings still determine the entire set of enabled portal names. The other two each leave a choice between opposite directions.

| Source Q | Target set M | Enabled names consistent with the read |
|---|---|---|
| 0, 1 or 2 | Empty | None. These are three distinct source readings. |
| 0 | {0} | Either p01 or p10. The direction is hidden. |
| 0 | {1} or {0,1} | p12 alone, or p10 and p12, respectively. |
| 1 | {1} | Either p23 or p32. The direction is hidden. |
| 1 | {0} or {0,1} | p21 alone, or p21 and p23, respectively. |
| 1 | {2} or {1,2} | p34 alone, or p32 and p34, respectively. |
| 2 | {2} | Only p45. Its target r5 has no outgoing portal. |

The six states and 256 filters give 1,536 comparisons. The two ambiguous readings cover 192 and 128 cases. Every question about p12, p21, p34 or p45 has a definite answer under this read, even when another token remains ambiguous.

### The smallest refinement that keeps Q

Separate r0 from r1 and r2 from r3. The two remaining states can stay together. Five source classes suffice. Each split is necessary because the two opposite singleton choices give the same target reading.

**This counts information needed for this observation scheme. It adds no physical bit, weight or decision rule to either tile.**

*Sources*  ·  Portal data  ·  Routes  ·  10.20a–b  ·  17.6  ·  L24  ·  Arrow fibers

## 6. When earlier readings recover direction

Suppose there is one retained reading of Q and M at every decision, with exactly one actual portal between successive readings. The filter may change. Can earlier readings remove the ambiguity?

    Start r0     p01, p10, p01, …      always Q = 0, M = {0}
    Start r1     p10, p01, p10, …      always Q = 0, M = {0}

Enable only the two displayed directions. The same observation can repeat for as long as the walk continues. The histories differ on the very first move. An equally persistent ambiguity occurs between r2 and r3.

### These are the only two exceptions

An empty M gives the answer immediately and cannot precede another step. A nonempty unambiguous read identifies the source because every listed name starts at one state. From there each next Q fixes at most one edge. A coarse crossing also fixes both ends of its edge.

Thus an ambiguous present reading can remain ambiguous only when the same exceptional reading has persisted from the start. The finite verifier follows all reachable sets of possible states until no new set and observation can arise.

| Additional evidence | What it settles |
|---|---|
| Known last target | If still current after closure, that fine state and M determine the next names. |
| Full past word only | It determines the attained source when composition is certified. A changing filter can still suppress any next option. |

**Skipping closure steps or inserting unknown idle moves breaks the observation schedule. No such schedule is assumed at P1.**

*Sources*  ·  R63  ·  History  ·  R09  ·  Verifier  ·  Earlier arrows  ·  Future tests  ·  Idles  ·  LayerLog  ·  34.2058

## 7. The exact History tested by (8.3)

Use the decorated state in the domain making the decision. Write hₙ for its HistKeep, Dₙ for its NextOptions and Wₙ for the word family maintained by its StepBand.

    Aₙ = {g ∈ Dₙ  |  hₙ ⋆ [g] ∈ Wₙ}                             (8.3)
    hₙ₊₁ = hₙ ⋆ [ContPickₙ]                                     (8.5)

The first line tests an extension. The second records the event only after an admitted completion. By (17.9a–b), repeated appends concatenate the actual picks in order. Under one retention convention, at any later decision m the prefix is

    hₘ = hₙ ⋆ [ContPickₙ, …, ContPickₘ₋₁].

| What happened on X? | Prefix tested at the next parent decision |
|---|---|
| p is the parent pick | Use hₙ ⋆ [p]. The proposed departure g is tested by appending g provisionally to this result. |
| p is internal to J | Use hₙ ⋆ [J] with its internal witness. J contributes one event even when multiple subactions are visible. |
| Closure refreshes X | Retain the recorded pick. Add another token only if a separate completed event exists in this domain. |
| Another domain reads | Use its own retained prefix. To reuse the parent word, establish the handoff of the required data and the same retention convention. |

**The rule fixes the form of the prefix. P1 has not supplied a completed parent word that identifies which of these cases occurred.**

*Sources*  ·  8.3  ·  8.4–5  ·  Handoff  ·  10.151  ·  17.8–9  ·  17.32–33  ·  Joint  ·  History  ·  Update  ·  R62  ·  30.44

## 8. Losing the next move can leave a path open

The source check for the next generator is different from asking whether the new word family accepts a continuation of the entire recorded prefix.

    r1  →  r0  →  r1              word [p10, p01]
    At r0, p10 cannot act. The word ending in p01 still composes.

In the family of all graph walks from r1, the first token cannot repeat at r0. Yet the two-token word is admitted. Deleting every word containing p10 would instead block every extension of the recorded prefix [p10].

### A necessary condition for any departure

    If some g passes (8.3), then hₘ is a prefix of a word in Wₘ.

For a one-step departure there must be an accepted extension of exactly one candidate event. The history may survive in storage even when no such extension exists. Equation (28.13) permits loss of a composite while every generator remains available.

| Comparison | Result for a common candidate |
|---|---|
| Two return paths | [p10,p01] and [p12,p21] both end at r1. In the unrestricted graph, p10 can follow either. |
| One fixed family per test | Keep both words and their prefixes. Vary the four possible one-step extensions. Among the 16 families, each yes/no pair for p10 occurs four times. |

**The permission to continue can change with History alone. Which family the parent actually supplies at P1 remains to be derived.**

*Sources*  ·  Graph  ·  8.3–5  ·  L24  ·  28.11  ·  28.13  ·  Example  ·  17.22a  ·  17.23  ·  17.33  ·  30.1–5  ·  34.475a

## 9. Can a reverse replace the used portal?

ER186 allowed a comparison that retained just the coarse source and target. Frozen r19 also supplies a stricter test in §27.140. It compares only parallel arrows in the declared types.

    p01 goes from r0 to r1.      p10 goes from r1 to r0.
    Both display 0 to 0.         Their fine sources differ.

With fine endpoint types retained, none of the eight distinct graph names is parallel to any other. Among 4,140 partitions of the names, only the partition into eight individual names respects this requirement. No reverse can substitute in this typed test.

| What the reader gets | Can it recover exact membership? |
|---|---|
| Typed generator image | Yes for this graph if the reader gets the image of the actual available generators. Each fine endpoint pair identifies one name. |
| Coarse class image | Uniform admission on the class makes the test exact. A mixed class needs further evidence about the representative. |
| Whole algebra | Its closure need not identify which transformations were designated generators. Distinct generating lists can give the same algebra. |
| R47 target | Only a unique admitted arrow over that target determines the transaction. Parallel arrows can differ in their lift or History. |

Allowing both coarse reverse identifications preserves the used class in 256 of 1,024 fixed-filter uses. Keeping fine types preserves it in zero. These comparisons describe the pair graph.

**The identity or symmetry rule at u in (8.3) has its own domain. Transferring the fine graph result to that rule requires an identified map of actions.**

*Sources*  ·  D61  ·  28.25  ·  Saturation  ·  28.21  ·  Targets  ·  R47  ·  Names  ·  Gate  ·  8.6

## 10. From an X event to a choice at u

Equation (34.2075) can change operative lifts on a fixed dependency structure. It takes the previous connection together with three updated inputs.

    C′ = ConnStep(C, HistLog′, E′, B′)                         (34.2075)

| Required link | Test at the marked decision |
|---|---|
| Parent History | Does the actual X witness survive in the retained parent pick, and does the permitted History read distinguish it? |
| Changed controls | Does a resulting change enter the operative connection through its ledger, environment or Bandwidth? A different ledger may leave every lift unchanged. |
| Supported action | For the actual post-closure source, match a candidate passing (8.3) to an available lift with the same controls, identity, chirality, residue and mark. |
| Receiving end | Establish the attachment to s and match the actual intermediate outputs. A chart comparison alone supplies no action on horizontal lifts. |

The History read in (30.44) can collect equal values only once. A route identifier can still resolve a full transaction if an accessible reference supplies it. The joint parent witness need not be copied into either tile.

When the old connection and all inputs it actually uses agree, a fixed single-valued update gives equal connections. For a fixed set-valued rule the available output set agrees. Recheck the source and external guards separately.

To attribute an effect to the connection, hold the prior connection and other permitted inputs fixed wherever that comparison exists. A new prefix may already change (8.3) with no change in the connection itself.

**The pair arrow on X and the proposed u to s departure have different roles. Even a perfect local read of the former does not prove support for the latter.**

*Sources*  ·  34.2075  ·  34.1374  ·  Context  ·  Composition  ·  34.2069  ·  34.2106  ·  31.30  ·  30.44  ·  17.5  ·  34.2251  ·  QMO

## 11. First permission or a sole remaining choice?

Fix a common comparison of the two decisions. Let K name the same marked departure class from u to s. At each decision collect all valid representatives of K with their required witnesses. Compare a marked class only where the mark is preserved or an explicit marked refinement is supplied.

    Sᵢ(K) = {supported representatives of K at decision i}
    K is available at i   ⇔   Sᵢ(K) is nonempty.

| Before | After | Meaning |
|---|---|---|
| Empty | Nonempty | First permission. At least one representative newly qualifies. |
| Nonempty | Empty | Permission lost. Every previous representative fails and no replacement qualifies. |
| Nonempty | Nonempty | The class is still available. The representative or its witness could have changed. |
| Empty | Empty | The class remains unavailable at both decisions. |

A missing comparison is outside this table. With the same candidate meanings and class rule, pure deletion gives a subset of the earlier classes. An absent class cannot appear. A surviving class becomes the sole choice if every rival disappears.

### Why this matters for departure

A sole class can resolve previous multiplicity. Under (8.4–5) completion still needs an admitted representative, a selection witness or independence of the representative. Check the complete gate, including rivals outside the marked subset.

**Nothing in (34.2075) forces the two decisions to be related by deletion. A changed prefix or environment can admit new representatives. The actual response must be evaluated.**

*Sources*  ·  8.3–5  ·  Gate rule  ·  Restriction  ·  LiftAdm  ·  Selector  ·  34.2230  ·  34.2075  ·  Comparison  ·  Definedness  ·  Status

## 12. What the P1 evidence still needs

The missing link can be stated as one test on the same parent before and after a completed action. It requires both the exact event and its effect on the available lifts.

### Where the source audit ends

Equation (28.5) gives the right Bandwidth question. The Prime dependency discussion near (34.475a) still requires the regional generator assignment. The cited S37 routine reports a schema until instance generators are loaded. The work-layer History mask specifies a conditional route to changed incidence.

A successful transduction view can refer back to its formal source. To use it here, identify the active presentation, classifier and parent History at this cut. Follow the original b₁ through B and X at every prefix. Preserve b₀ separately, together with chirality, residue and u.

| Finding | Scope |
|---|---|
| Exact names | All six graph states and 256 filters were tested. Two of twelve coarse readings hide direction. A known fine source plus enabled target readings removes that ambiguity. |
| Marked class | In the four-representative check, none of 81 restrictions produces first permission. Fifteen leave a previously contested marked class as the sole choice. |

### Proposed ER188

Derive whether the registered parent supplies the source-specific generator assignment of (28.5) for X and an authorized view of it at u. Test the actual post-closure representatives of the marked class and its rivals against the same retained prefix.

**Roadmap task 1 remains open. The graph and finite tests establish conditional information results. They do not certify a physical departure or a metric response at P1.**

*Sources*  ·  34.475a  ·  Assignment  ·  Runtime  ·  S37  ·  Mask  ·  10.20  ·  View  ·  Witness  ·  30.15  ·  34.1909  ·  31.32  ·  GR QMO
