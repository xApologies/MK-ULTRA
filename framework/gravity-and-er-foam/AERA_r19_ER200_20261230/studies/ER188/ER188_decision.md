# aera · ER188 · Genesis generators and marked lifts

30 December 2026 · Frozen r19 · Roadmap task 1 · Following ER187

Each section corresponds to one page of the report. The linked source ranges are indexed in ER188_sources.tsv. Equations without source numbers are deductions or diagnostic notation used here.

## 1. What can the Genesis parent authorize?

ER188 asks whether the parent gives u the current moves on X and enough information to choose a marked departure to s. The two questions have different answers even in a finite model.

**The Genesis framework supplies the permission test. The audited P1 records do not identify the active X generators, authorize the required read at u, or establish which departure closes.**

A change at s must refresh an admitted X row. The converse fails as a selection rule. A parent event can make exactly the same change on X and also act elsewhere. The extra activity matters for the receiving state and the occupants we must preserve.

| What we tested | What follows |
|---|---|
| Current generators | Equation (28.5) gives a typed set at a specific source. A complete fine reachability table recovers it in one fixed graph. That result has precise limits. |
| Read before selection | An admitted view can lead back to its formal source. Two paths that merely restrict that source to the same u record add no information. |
| Competing updates | In the inherited six-label test, 60 starts allow a change of s alone. Of these, 54 also allow a different changed pattern with the B labels held fixed. |
| Closure | Every candidate faces the same initial History test. Only a completed choice appends to the actual History. The desired final result cannot choose that event. |

### The useful new distinction

In the finite test, a single comparison involving b₀ determines which competing label changes remain once a change of s alone is known to fit. The answer concerns labels. The physical lift also needs an event, a receiving witness and permission to use them.

**Disposition under (31.32)   ·   UNRESOLVED. No arbitrary coefficients, new physical rules or preferred routes enter the derivation.**

*Sources*  ·  P1  ·  28.5  ·  R34  ·  R61  ·  R63  ·  View  ·  8.3–5  ·  31.32

## 2. Which records are actually present?

P1 identifies one null q between A and B. Its label remains N. The two tagged occurrences and their Fusion record distinguish how that null was formed.

    q = [A[01,0]] = [B[00,0]]        u = A[01,1]
    s = A[00,0]       t = A[11,0]       b₀ = B[01,0]       b₁ = B[10,0]
    X = (b₁,s)      ordered lower profile R[d,a] when admitted

In the two registered cubes glued only at q, the sole common side neighbor of b₁ and s is q. Opposite corners of a square need two. Thus this graph alone does not contain the proposed mixed square. An ambient parent could still supply a mixed relation.

| Proposed route | What the registered geometry permits us to say |
|---|---|
| Single side u → s | The addresses differ in two cube coordinates. There is no such side. A dependency arrow between the two fills would need its own admission. |
| Via q | The walk u → q → s uses the registered null. Its two parent tags must remain distinct. Incidence gives no permission to transport a resident into the null. |
| Via A[00,1] | The other two-side walk uses the second common neighbor. A tag-preserving symmetry cannot exchange this position with the Fusion contact. |
| One joint lift | A connected support and a constrained path are required. A drawn diagonal or two compatible sides do not supply the joint operation. |

### Conditional extension used below

Retain ER177’s mixed rows only where admitted. Denote labels at s, t, b₀, b₁ and u by a, b, c, d and k. X retains the order (d,a) even when the reverse profile is read at u. A local read on the LEFT scaffold needs separate justification under (34.1192) and (34.1205).

**Keep u as the marked source. A new state at s must be tied to that source and to the original occupants. Changing a basin label alone cannot establish that tie.**

*Sources*  ·  R01  ·  Fusion  ·  Activation  ·  Cube  ·  Charts  ·  E016  ·  Overlap  ·  34.1192  ·  34.1205  ·  Joint  ·  Geometry

## 3. Where the generator list must come from

Fix one decorated parent P after the preceding closure, its retained History h, and the current fine X state x, if all are defined. A set of permitted moves depends on this entire context.

    Gₓ(P) = StateGens of the current X Bandwidth at x       (28.5)
    Dₓ(P) = {p ∈ Gₓ(P)  ∣  p passes the domain predicate}    (16.120)

The second line applies when the domain filter acts on that presentation. Equation (16.122) evaluates a total predicate on supplied generators. It applies equally to a declared predicate and one derived from geometry. Neither branch produces a missing input list by evaluating the predicate.

| Source | What it establishes |
|---|---|
| Genesis Field | Thirty-six ordered profiles give 360 possible one-slot substitutions. The database records six anchored Bandwidth interfaces. Their operating rule is open. |
| R37 and R44 | Adjacent cyclic crossings reduce the candidate graph to 144 directed edges, four per profile. The localized Bandwidth, environment and History test is still needed. |
| R61, R62 and R88 | The local generator map and environment filter are distinct tasks. R62 leaves the status of longer moves open. The cyclic test is one conditional branch. |
| Prime Dependency | A directed multigraph can be represented with distinct edge tokens. The chosen regional assignment and its admission conditions are still required by (34.475a). |

R47 requires a selected available lift, typed source and actual target, transaction identity and ordered provenance. An oriented crossing alone supplies only a candidate direction. The supportability functional also depends on context. A numerical score would not fill these gaps.

**There is no supplied P1 evaluation of Gₓ here. Reporting the empty set would assert that all moves were excluded. That assertion needs evidence too.**

*Sources*  ·  28.5–6  ·  16.120–2  ·  16.149  ·  GF  ·  R37  ·  R44  ·  R61  ·  R62  ·  R88  ·  Frontier  ·  Prime  ·  T2  ·  34.475a  ·  Assignment  ·  R47  ·  E036  ·  V16

## 4. Two arrows can occur in separate words

The E023 QMO archive contains a cube dictionary and 224 local state records. It gives a concrete way to check the temptation to assemble a departure from separately listed arrows.

Compare addresses by their three bits only. Write u as 011, s as 000, q as 010 and the other midpoint as 001. This comparison preserves cube sides. The archive gives the orientations a bookkeeping role and supplies no identification with the P1 parent.

| Stored two-step word | Rows | How it is recorded |
|---|---|---|
| 000 → 010 → 011 only | 25 | Route 1-6 passes through 010. |
| 000 → 001 → 011 only | 25 | Route 2-4 passes through 001. |
| Both of these words | 9 | State 2772 contains both routes. |
| Neither of these words | 165 | Other persistent routes may occur. |

The catalog stores neither word in the requested reverse direction. Five rows contain the two separate oriented arrows for 011 → 010 → 000. Twelve others do so via 001. In all 17 rows the two arrows occur in different words. None is a recorded reverse traversal.

Across all 224 rows the local generator count agrees with the number of distinct undirected edges in the stored words. In only 56 rows does it also equal the count of distinct oriented names. The count cannot stand in for the ordered words.

### A pair with identical arrow names

States 424 and 1708 have the same six oriented arrow names and three shared two-step words. Both also start a word with 000 → 010. In 424 that word continues to 110. In 1708 it continues to 011. The arrow names and the displayed first leg fail to determine the continuation.

**The two states differ. They do not demonstrate two outcomes at one fully specified P1 state. The result rules out reconstruction from those fields alone. The archive gives no physical veto on the reverse route.**

*Sources*  ·  E023  ·  Scope  ·  Dictionary  ·  Words  ·  224 rows  ·  424  ·  1708  ·  936  ·  1172  ·  2772  ·  17.5  ·  17.9  ·  GR QMO

## 5. When reachability identifies a generator

A parent could answer a question about immediate permission without listing every primitive separately. The R63 example shows exactly when that shortcut works.

    Archived R63 graph      r₀ ↔ r₁ ↔ r₂ ↔ r₃ → r₄ → r₅
    Fixed presentation      pᵢⱼ enabled  ⇔  rⱼ reachable from rᵢ

Assume the eight named directions are the entire nonidentity alphabet. Every enabled edge must give a valid one-letter path, and every path uses only enabled letters from this fixed presentation. Read the fine states and the directions of reachability.

### Proof by the first crossing

Cut the chain between the endpoints of the edge in question. Every path to the opposite endpoint must cross the cut in the requested direction. Only that edge can do so. Conversely, an enabled edge reaches its target in one step. We checked every one of the 256 subsets and all 2,048 membership decisions.

| When permissions evolve | What can be inferred from all reachable endpoints at the start |
|---|---|
| p₀₁, p₃₂ and p₄₅ | A path to the indicated neighbor still has to start with the named edge, assuming no intervening idle update. These three tests remain valid. |
| p₁₀, p₁₂, p₂₁, p₂₃ and p₃₄ | A different first edge can leave and return. The desired edge could become available only on return. Adding it as an immediate choice changes no reachable endpoint. |

For example, compare all prefixes of the word (p₁₀,p₀₁,p₁₂) with those same words plus the single letter p₁₂. From r₁ both families reach exactly r₀, r₁ and r₂. Only the second allows p₁₂ now.

The fixed graph also matters. On the R37 cyclic product, the 72 edges advancing along the two positive directions already reach every state from every source. All 144 signed edges give the same reachability table.

**This is a conditional decoder. The six-state graph has no parallel edge names. Parallel R47 lifts, extra shortcuts or a different presentation at X require their own test.**

*Sources*  ·  R63 graph  ·  Route family  ·  28.5  ·  28.11  ·  28.15  ·  Words  ·  34.2075  ·  R47  ·  Control

## 6. What a parent reference can reveal

Section 27.182 gives a positive route to a read. An admitted view retains a reference from which the formal source can be read, including its Bandwidth algebra, History and classifier scope.

To use this route, establish that the view is available to the selector at u before departure and that its scope reaches the current X occurrence. Then use a source presentation or a proved decoder. S36 separates the view and transform queries. The S37 routine returns a schema until instance generators are loaded.

### Why two restrictions can give only one answer

    U ⊆ Cₛ ⊆ P      and      U ⊆ Cᵦ ⊆ P
    res(Cₛ,U) res(P,Cₛ) = res(P,U) = res(Cᵦ,U) res(P,Cᵦ)

Under the nested restriction law, reading the same unaugmented U section via su and via b₁u yields (z,z). This distinguishes exactly the same parents as z. Reading both intermediate rows, carrying their route witnesses or using a larger section would be a different operation.

| Authorized information | Question it can answer |
|---|---|
| Exact NextPairs at h | Strip the common prefix from each literal h · g. This recovers the admitted parent events. A joint event still needs its restriction to X. |
| Full X presentation | With the same source and context, test membership directly. A formal reference alone need not include the operative presentation. |
| Only the local reading | An answer descends precisely if equal readings imply equal answers, including undefinedness, over every compatible parent at this cut. |

**Readability and authority are separate requirements. A read obtained by a completed transport changes the prefix. A read of the selected transport comes too late to justify its own selection.**

*Sources*  ·  UTO-L1–2  ·  34.862–70  ·  Access  ·  17.6  ·  17.22a  ·  30.44  ·  Timing  ·  Overlap  ·  S36  ·  View  ·  S37  ·  Runtime  ·  R65  ·  R66

## 7. All compatible labels at one decision

Assume the three active rows from ER177, one current label at u and the R61 two-input toy readout. Hold b₀ and b₁ labels c,d fixed for this comparison. Identity still requires separate witnesses.

    A = (a,b)       X = (d,a)       Y = (c,b)        a,b,c,d ∈ {1,…,6}
    k = ⌊(a+b)/2⌋ = ⌊(a+d)/2⌋ = ⌊(c+b)/2⌋
    σ = +1 for even c+d,  −1 for odd c+d        k₀ = ⌊(c+d)/2⌋

At every compared endpoint the three readouts agree there. They may change together. Equality forces b and d to differ by at most one, because a+b and a+d belong to the same two-integer interval. Similarly, a and c differ by at most one.

| Case | (a,b) | Read at u | Change from center |
|---|---|---|---|
| Center | (c,d) | k₀ | None |
| S | (c+σ,d) | k₀ | s alone |
| T | (c,d+σ) | k₀ | t alone |
| J | (c−σ,d−σ) | k₀−σ | s and t together |

These are all the possibilities after dropping labels outside 1 through 6. Of the nine offset pairs, opposite nonzero signs put the X and Y sums two apart. A single nonzero offset must have sign σ. Equal nonzero offsets must have sign −σ. Both conclusions follow by taking the two possible parities of c+d.

### Which changes fit one neighboring crossing per role?

The center can reach the other three label pairs wherever present. S and T can reach one another by opposite changes. J differs from S or T by two on one role. It cannot reach either in one such step. This gives 121 compatible starts over the 36 choices of c,d.

**The table classifies endpoints in a finite comparison. No rule identifies this scalar readout with the full R34 record, the surviving mark or recursive closure itself.**

*Sources*  ·  Readout  ·  Pair  ·  Anchor  ·  Joint  ·  Lift  ·  Network  ·  Crossings  ·  Scaffold  ·  16.155  ·  Latent read

## 8. Which change competes with s alone?

Use S, T and J on page 7 as positions. The rows below instead count changed roles from each possible starting position. Each candidate is compared with the very same start.

| Changed label patterns available | Starts | Interpretation |
|---|---|---|
| s only or t only as the sole option | 6 + 6 | One changed pattern |
| Joint s and t as the sole option | 26 | One changed pattern |
| Both separate changes, no joint | 9 | Two changed patterns |
| s alone and a joint change | 29 | Two changed patterns |
| t alone and a joint change | 29 | Two changed patterns |
| All three | 16 | Three changed patterns |

There are 60 starts admitting an s-only change. In 54 of them a competing changed pattern also fits. In 25 of the 60 a joint change produces the very same X transition and the same final k as the s-only change.

### The missing distinction is at b₀

    Given an s-only change,   b = d    δ = +1 for even a+d,  −1 for odd a+d
    a′ = a+δ ∈ {1,…,6}          c ∈ {a,a′}

The two possible X sums 2k and 2k+1 must both occur as s changes. The same holds for the A sums, forcing b=d. The Y sum then allows exactly c=a or c=a′. The 30 eligible X profiles each have these two starts.

If c=a, the rival targets (s,t) are (a,d+δ) and (a−δ,d−δ), when in range. If c=a′, the only possible rival is (a′,d−δ), when in range. The lists always differ. If d−δ falls outside the alphabet, the first list still has the t change.

**Given s-only compatibility and X, the answer to “does c equal a?” determines the full signed rival list in this comparison. Every sufficient read must distinguish those two cases.**

*Sources*  ·  R61  ·  Joint space  ·  Anchor  ·  Update  ·  Neighbors  ·  Sufficiency  ·  R34  ·  Identity

## 9. One X change can hide a second action

Take one allowed start in the label test, with (a,b,c,d) = (3,2,2,2) and k = 2. Hold its incoming History h fixed. Compare possible endpoint descriptions before assigning any event.

| Change | Final (a,b,c,d) | X before → after | Other evidence |
|---|---|---|---|
| s | (2,2,2,2) | (2,3) → (2,2) | A changes. Y labels stay fixed. |
| s and t | (2,3,2,2) | (2,3) → (2,2) | A and Y both change. |
| s and b₀ | (2,2,3,2) | (2,3) → (2,2) | A and Y change. The b₀ label changes. |

All three targets read k=2. The second row changes both A arguments. It is excluded as a single one-slot A crossing. If the second row is represented as two completed single-site changes, only s first reaches a valid intermediate read. The t-first intermediate gives A=3 while X=Y=2. A genuinely joint path would require its own evidence.

### If a b₀ label can change while its identity persists

    c′ = a + a′ − c        so {c,c′} = {a,a′} and b = d

The third row illustrates a general result. From each of the 60 s-only starts, also change c to the other value allowed by Y. This changes c by one. It preserves the final A, X and k of the s-only alternative. Each of A, X, Y and even the optional B pair (c,d) changes at most one slot.

This construction assumes no further row joining s to b₀ imposes a two-slot veto. An actual joint event needs a connected support and a coordinated path. Either the support rule or the original b₀ identity contract could exclude it.

**Equal X labels do not prove equality of the R47 token. The two events may carry different provenance or internal paths. The construction neither overwrites b₀ nor asserts its survival.**

*Sources*  ·  Joint space  ·  Order  ·  Updates  ·  Incident rows  ·  Portal  ·  Crossings  ·  Joint  ·  17.9  ·  Persistence

## 10. When can X isolate the marked class?

Freeze the entire parent at the decision. Include all rivals, even departures that do not serve the desired destination. Use one retained prefix h and the same word family for every candidate.

    Aₕ = {g ∈ NextOptions(P)  ∣  h ⋆ [g] ∈ WordFamily(B)}
    Cₕ = Aₕ / ∼I                 K = proposed marked class

Use the admitted identity relation in (8.3). The marked property must be checked on representatives if it varies inside a class. A portal at X is not automatically a member of NextOptions at u. Keep the parent action g and its X restriction distinct.

### An exact test when X acts by a permission filter

Suppose every complete candidate witness has a known set L of required X tokens. Keep all other tests fixed, including the prefix test. Let F(L) contain the classes supported by witnesses with exactly those requirements. For a read M of the enabled tokens, the surviving classes are

    Cₕ(M) = ⋃ { F(L)  ∣  L ⊆ M }
    K is sole  ⇔  K occurs and every included F(L) ⊆ {K}.

Each admitted witness contributes its class, and every class in the union has such a witness. A witness needing no X token contributes for every M. A rival needing only tokens already required by a marked witness survives whenever that witness survives.

**Even a perfect X read cannot separate two otherwise eligible events with the identical X requirement. If the requirement is an ordered subword, use its actual word test. An unordered set cannot replace that test.**

If every mask were permitted, isolation would be possible exactly when some marked witness needs a set L that contains no rival requirement as a subset. Taking M = L proves sufficiency. The parent must still supply its own actual permissions.

This result assumes a complete list and an explicit support rule. It gives no claim that P1 has either. The equality of displayed X transitions on page 9 is weaker than equality of exact token requirements.

*Sources*  ·  8.3–5  ·  17.22a  ·  17.33  ·  Lift  ·  R47  ·  Update  ·  Guards  ·  34.2067–9  ·  Words  ·  Saturation

## 11. What it means for one lift to survive

For each proposed departure keep the same parent occurrence, the same candidate and the same stage witnesses throughout. Separate a test of possible completion from an event that actually occurs.

| Stage | Evidence for that representative |
|---|---|
| Before the gate | An admitted dependency and available lift, compatible ancestry, Bandwidth, environment, chirality, residue and History. For R47 include the required closure existence and actual transport target tests. |
| Transport | Match u, the receiving attachment at s, the route and any X restriction to this parent action. Preserve q as N with its tags and keep the b₀ and b₁ occupants distinct. |
| Re-resolution | Refresh every affected incident record. Compare X, su and b₁u where present, with the same endpoint roles, ordered History and original b₁ witness. Check restrictions at each required level. |
| Recursive closure | Check the closure input is admitted and the result retains the marked primitive address, both identity chains, chirality, invariant residue and the receipt at s. Check every required prefix. |
| Successor | A completed choice appends once. Renew the environment and Bandwidth, then test the new candidates. Equation (34.2075) gives a candidate connection update. |

    P⁺ = PathClosure(ReReadMap(Transport_g(P)))
    h⁺ = h ⋆ [g]                 next test uses h⁺

A proved failure of a required R47 guard can exclude a proposal before admission. Once a rival is admitted, failure to deliver our preferred marked result cannot remove it from (8.4). Two classes give Potential. One class still needs a representative, a selection witness or independence.

**For literal words, h ⋆ [g] = h ⋆ [r] implies g = r as recorded letters. Matching final labels alone cannot establish this. A coarser comparison needs justified equivalence of the required witnesses.**

*Sources*  ·  8.3–5  ·  R47  ·  Stages  ·  Append  ·  30.15  ·  31.30  ·  Star  ·  R61  ·  34.2075  ·  A24A  ·  A24B  ·  34.2106

## 12. Which lifts remain at P1?

The source test stops before an operative list can be formed. A geometry can rule out a particular representation of a move without ruling out a separately admitted parent operation.

| Candidate or rival | Disposition under the audited records |
|---|---|
| Direct cube side | Excluded by the two-bit separation. A declared dependency lift or a joint operation remains a separate question. |
| Via q or A[00,1] | Both are geometric walks. Neither has an established pair of consecutive permissions. The second step needs the prefix extended by the first completed event. |
| Marked lift with X | No current X presentation and authorized use at u are established for this parent. Nor is there a matched receipt and closure witness for this lift. |
| Joint, other or unchanged-label actions | Retain each in the inquiry where typed. The finite comparisons do not exhaust the native candidate family. There is no certified list of survivors or proof of extinction. |

### The next discriminating test

Look for the parent rule that binds a proposed s action to its joint support before selection. In particular, test whether t or b₀ can change under the same X requirement, whether the Y and B records enter the authorized read, and whether the occupant witnesses permit those alternatives.

Two different results would advance the roadmap. One is a unique surviving marked event. The other is a proof that all allowed representatives agree on the required identity, History and future permissions at the stated comparison level.

If that rule supplies the actual candidates, recover their event-specific requirements at h. Apply the complete gate, carry the same witnesses through closure and compare the new permissions only at the successor. This is the proposed ER189 investigation.

**Roadmap task 1 remains open. ER188 gives conditional recovery and exclusion results. It establishes no realized P1 departure, metric response or completion of quantum gravity.**

*Sources*  ·  P1  ·  Cube  ·  Assignment  ·  Local rule  ·  Environment  ·  Portal  ·  31.32  ·  Prefix  ·  Gate  ·  Update  ·  GR QMO
