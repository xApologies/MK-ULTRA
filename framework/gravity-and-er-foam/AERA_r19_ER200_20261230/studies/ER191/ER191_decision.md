# aera · ER191 · Serial orders and joint admission

30 December 2026 · Frozen r19 · Roadmap task 1 · Following ER190

Each section corresponds to one page of the report. The linked source ranges are indexed in ER191_sources.tsv. Equations without source numbers are deductions or diagnostic notation used here.

## 1. Can only the joint update survive?

ER191 tests two successive changes against one coordinated action at the same Genesis parent P1. Both B occupants must retain their identities, with chirality, the marked primitive address u and the actual ordered History preserved.

**Frozen r19 permits a joint action whose separate parts are inadmissible. The registered contact does not establish that this happens at P1. The decisive issue is which conditions must hold between the two changes.**

| Test | What the derivation establishes |
|---|---|
| Separate pair readings | If each row accepts the beginning and end independently, it also accepts both intermediate arrangements. This holds for all 60 ER190 cases in which s and b₀ change while the other labels stay fixed. |
| Closed redistribution | In the R16 model, conservation rules out either isolated change with all other coordinates fixed. It allows a balanced exchange in 30 cases, subject to the actual support and event rule. |
| Temporary changes | Every directed edge set that can carry a balanced unit exchange also allows a serial relay under the same static permissions and capacity bounds. We checked all 7,680 cases. |
| Actual realization | Failure of a second step can leave its first step available. Such a step can still compete with a joint candidate at the current gate. |

### What would settle P1

Identify one admitted joint generator and its internal path. Show, at the correct History prefix, why each separate route fails. Then test every competing first action and verify closure on the same witnesses.

**Roadmap task 1 remains open. No coefficient, preferred edge, threshold or replacement generator has been assigned.**

*Sources*  ·  §25.3  ·  8.3–5  ·  28.13  ·  Joint event  ·  P1  ·  R16  ·  31.32

## 2. The four states behind the test

Use the ordered pairs A = (s,t), X = (b₁,s), Y = (b₀,t), B = (b₀,b₁). The four letters a, b, c and d name their endpoint labels. In ER190’s 60 two-role cases b = d. Assume the indicated relations are active only for this comparison.

**Lower pair records**  ·  A joins s and t, X joins b₁ and s, Y joins b₀ and t, and B joins b₀ and b₁. X and Y are conditional relations. Lines in the PDF indicate pair membership only.

Let S change the s label from a to r. Let C change the b₀ label from c to w. The values a and r are neighbors in the inherited six-label test, and c and w are the same two values in one order or the other. Each row below is written in the order s, t, b₀, b₁.

    00   (a,d,c,d)   initial             10   (r,d,c,d)   S first
    01   (a,d,w,d)   C first             11   (r,d,w,d)   final

The symbols 10 and 01 are possible intermediate label arrangements. A serial execution also needs a complete state at that point, including an actual successor, changed relation records, environment, Bandwidth, occupants and History. The four numbers cannot establish that completion.

**A relay is a different route. During a relay t or b₁ changes and returns. Its intermediate state is neither 10 nor 01. A joint event instead requires a single supported path and its own witness.**

*Sources*  ·  Incident rows  ·  Tile and labels  ·  Crossings  ·  Profiles  ·  Ordered lift  ·  Configuration  ·  Update  ·  Joint event  ·  8.2

## 3. A failed second step leaves a real question

Take a single incoming decorated state z with retained History h. S, C and J below designate families of possible first events. J must produce the specified changes by a coordinated transport.

### Test the actual successor

    S first    z → z(S) with h ⋆ S      then test C at z(S)
    C first    z → z(C) with h ⋆ C      then test S at z(C)
    Joint      z → z(J) with h ⋆ J      retain the internal path

Each arrow denotes a hypothetical successful completion, including re-resolution and recursive closure. The second operation must start on the actual intermediate state with its renewed controls. It need not be the same lift available at the original state.

| Point of failure | Consequence |
|---|---|
| No first candidate | The route cannot start. A proved exclusion here also removes that first option from the current gate. |
| First closure fails | No certified intermediate state arises from that choice. Determine whether the active rule checked closure before or after counting available classes. |
| Second step fails | The two-step word fails. An independently valid first option can remain at the original gate. |
| Missing evidence | An unknown permission or a missing witness leaves a proof obligation. It cannot by itself certify exclusion. |

A single failing representative does not refute every lift of a given order. Both serial families are excluded only when no witness chain for either order survives the stated tests.

**Section 28.17 permits a restriction that retains every generator but removes a composite. Sections 34.1462–63 prohibit using an abbreviation to bypass a failed stage.**

*Sources*  ·  28.5  ·  28.8–11  ·  28.12  ·  28.13  ·  34.2057–8  ·  Stages  ·  Word  ·  D38  ·  Gate

## 4. Where the native joint event enters

Section 25.3 allows a collection of causes to be admissible together even when its members cannot occur independently. The QMO supplies a precise form for such a proposal.

    J = [Γ]      Γ maps [0,1] into the allowed configurations on K.

K must be a finite connected region of the operative graph. Γ must be coordinated so that it does not factor into independent events. Its parameter orders the path. The parent appends one event with the internal witness. A synchronized display of two independent changes is insufficient.

| Source | What it contributes |
|---|---|
| Closure QMO | Object 25 and E019 describe the joint path. Dependency 22 places it among candidate event classes of update 26. Dependencies 20 and 21 require History admission and a maintained domain. |
| R62 | The tile coupling question remains active. A fixed neighbor might retain its state, acquire new future options, compensate during closure or participate in the selected action. |
| Frozen r19 | The environment rule filters supplied generators. A pure Bandwidth restriction can remove a route. It cannot produce a new joint generator absent from the larger family. |

### What counts as a connection between s and b₀?

In the four-row graph these roles are opposite. An operative path through t or b₁ could connect them. A connector can retain its color while its incident records change. Participation still needs a witness. A passive, unused address cannot be added merely to satisfy connectivity.

**A valid J must carry a dependency of its own. Failed serial proposals provide no positive witness for that dependency.**

*Sources*  ·  §25.3  ·  E019  ·  Cases  ·  Responses  ·  Operator  ·  16.120  ·  Rule  ·  28.13  ·  Generators  ·  Exclusion

## 5. Why separate pair tests cannot suffice

Hold the full shared context fixed for this test. Allow any rule on each ordered pair of labels, with different rules on different rows. Admit a configuration if all four tests pass.

    A and X depend only on the choice at s.
    Y and B depend only on the choice at b₀.
    Pass(i,j) = Left(i) AND Right(j)

If 00 and 11 pass, each side accepts its own starting and final value. Combining the accepted values in either mixed order gives 10 and 01. This proves the result without assigning any weight, mean or preference to a row.

| Check | Result |
|---|---|
| ER190 label test | All four arrangements preserve the same rounded means in every one of the 60 cases. The additional rounded B read does not remove either intermediate arrangement. |
| Arbitrary pair tests | Each row sees two possible inputs. There are eight yes-or-no answers across four rows. All 256 assignments per case were checked. None retains just 00 and 11. |
| History and identity | The proof stops if an occurrence, a joint witness, a changed permission or an updated connector makes the two sides dependent. |

### The stronger path condition

If the allowed paths also split into independent components, each component may wait, and neither completed side changes the permissions of the other, then either order can run. The label result alone never proves these assumptions about transport.

**To forbid both mixed states while accepting the endpoints, one needs a condition involving both changes, or a context that changes at the intermediate cut. An inability to reach a valid state is a separate possibility.**

*Sources*  ·  R34  ·  R61  ·  Dependence  ·  Context  ·  Composition  ·  Overlap  ·  Sections  ·  Coverage  ·  34.2075

## 6. A condition that blocks both isolated changes

Apply the R16 working model on a closed four-site square. Its exact coordinates x are mathematical readouts. Conservation of their sum applies only when all transfers are internal.

    Δx(s) + Δx(t) + Δx(b₀) + Δx(b₁) = 0
    With the two connectors fixed,   Δx(b₀) = −Δx(s).

Either isolated change violates this condition. A nonzero balanced exchange satisfies it. At the existing R16 anchors, 30 of the 60 targets exchange the s and b₀ values. The other 30 change both by the same signed amount and fail conservation.

### An explicit coordinated coordinate path

Take an exchange. Let H be the higher endpoint, L the lower one and Δ their incoming difference. Use a permitted two-edge route through a connector m. At path position λ, the cumulative transfer along both H to m and m to L is λΔ.

    x(H,λ) = x(H,0) − λΔ        x(L,λ) = x(L,0) + λΔ
    x(m,λ) = x(m,0)               0 ≤ λ ≤ 1

The connector receives and passes on equal amounts. Each endpoint stays between its starting and final values. Neither nonzero endpoint change can act alone within the fixed-connector conserved domain. The parameter merely traces that segment. Its magnitude comes from the two given endpoints.

**This constructs a balanced path in the coordinate model. The two legs still need permission to run as one operation. No R47 lift or identity certificate follows from the conservation equation.**

R34 retains R16 as a possible representation. It supersedes the interpretation of six formal basins as labels produced from a hidden continuous state. The two calculations are compared only under the stated anchor convention.

*Sources*  ·  Anchors  ·  Capacity  ·  Closed sum  ·  Boundary  ·  Simultaneous flow  ·  Bandwidth  ·  Grid  ·  Scope  ·  Path

## 7. What changes if a connector may return?

Keep R16’s closed square. Fix which directed edges permit a unit transfer. Use the same edges and capacity bounds for the simultaneous flow and the serial alternatives. Temporarily changing a connector is allowed in this test.

### A necessary directed path

Let H supply one unit and L receive it. Consider every vertex reachable from H by the allowed arrows. If L is outside this set, no enabled edge leaves the set. Summing the coordinate changes over the set then gives a nonnegative result. Supplying the unit requires the sum to be negative. This is impossible.

Consequently some simple path runs from H to L. In this square it must run through t or b₁. Let its connector have initial coordinate d in grid units. The donor may send first, raising d temporarily, or the connector may pass a unit on first, lowering d temporarily.

    Full grid      0 ≤ d−1  and  d+1 ≤ 7   for d in {1,…,6}
    Named grid   at least one of d−1 and d+1 lies in {1,…,6}.

| Allowed intermediate | Result for this fixed edge set |
|---|---|
| Both connectors fixed | No nonzero elementary transfer can start. Each edge touches a connector. |
| Return allowed | A feasible net exchange guarantees a two-transfer relay under the stated unit permissions and bounds. |
| History-dependent | A new restriction after the first leg can block the second. Such a restriction has to be evaluated from the actual successor. |

**This result concerns a shared, static set of allowed edges. A coupled event with different permissions for its components lies outside the proof. Section 25.3 explicitly allows that possibility.**

*Sources*  ·  Bounds  ·  Incidence  ·  Defect  ·  Permitted amounts  ·  R17  ·  Restrictions  ·  Lock and permission  ·  §25.3  ·  Updated context

## 8. All 256 directed edge sets

The square has eight directed edges. Test all subsets for each of the 30 balanced exchanges. No subset is proposed as the actual P1 Bandwidth. Each included edge permits one unit when capacity allows it.

| Donor to receiver | Edge sets | Cases | Full-grid orders |
|---|---|---|---|
| No complete route | 144 | 4,320 | Neither |
| One connector works | 96 | 2,880 | Both |
| Both connectors work | 16 | 480 | Both |
| Total | 256 | 7,680 | 3,360 feasible cases |

Each potential route requires two forward arrows. To break one route, three of the four patterns for those arrows are possible. The four reverse arrows are unrestricted. Thus 3 × 3 × 16 = 144 subsets break both forward routes.

### A separate check on the named anchors

If the intermediate connector must stay between 1 and 6, 2,240 cases allow both orders. In 560 only the s side can act first and in 560 only the b₀ side can act first. All 3,360 cases with a complete route still allow at least one relay.

With every edge open, the 30 exchanges give 120 shortest full-grid routes. ER190 counted 100 routes confined to the named anchors. The extra 20 visit a boundary value of 0 or 7. They have no automatic six-basin interpretation.

R27 found that the backward viability check retains every candidate in the fully reversible model. Returning to the original carrier appends more History. Such a return alone does not certify persistence of the two original occupants at the intermediate state.

**Zero of the 7,680 tests supported a net flow while excluding every relay under the same static unit-transfer rule. This counts mathematical possibilities, not physical frequencies.**

*Sources*  ·  Grid  ·  Edges  ·  Capacity  ·  Scope  ·  Example restriction  ·  Stabilization  ·  Full availability  ·  Representations  ·  Masks

## 9. What the continuity law can establish

Frozen r19 supplies a second calculation in (N.7b). This is a historical partial action. Its continuity variable is distinct from the R16 coordinate and from the six basin labels.

Assume a closed, symmetric square, simultaneous evaluation and the source coupling g different from zero. For a connector m let p and q be its two nonnegative historical affinities to s and b₀. Let x, y and z be the corresponding incoming continuity values at s, b₀ and m.

    Stationary m     p(x−z) + q(y−z) = 0
    If p+q > 0       z = (px+qy)/(p+q)       K(m) = pq/(p+q)

Set K(m) to zero for a disconnected connector. Summing over the two routes gives the changes below. The stresses at the endpoints are equal. The connector stress is the sum of the magnitudes of two equal and opposite contributions before multiplication by g.

    Δx = g(K(t) + K(b₁))(y−x)             Δy = −Δx
    All four signs persist iff  2 max(K(t),K(b₁)) |x−y| ≤ FlipLimit_c.

The endpoint stress is (K(t) + K(b₁))|x−y|. Each connector stress is 2K(m)|x−y|. The larger connector stress bounds both endpoints. Equality at the source threshold causes no flip because (N.7b) tests strict excess.

### A direct label identification fails this test

For nonzero exchange, a connector with both affinities positive must have continuity strictly between x and y. Under any common strictly monotone assignment of continuity to the six labels, the two endpoint labels here are equal or adjacent. No connector label lies strictly between them.

**Thus the direct monotone label assignment cannot give this stationary exchange. Independent continuity data could. Preserving four signs would still leave the transported chirality class, PairGate and closure to verify.**

*Sources*  ·  N.7a  ·  N.7b  ·  N.7c and conservation  ·  31.48  ·  Chirality  ·  Layer distinction  ·  Labels

## 10. What must survive on one path

For each proposed order and for J, keep the incoming b₀ and b₁ witnesses distinct. A common endpoint or the same pair of labels cannot replace those witnesses.

| Obligation | Test on the actual candidate |
|---|---|
| Both occupants | Track b₀ through Y and B and b₁ through X and B wherever admitted. Match their identities at every required prefix. A later return cannot repair an earlier failure of strong persistence. |
| Resolution depth | Under the R72–73 profile contract, carry incidence and the declared invariants through each active level. Projection and transport must commute. Retain essential Bandwidth labels and coherent History. |
| Chirality and mark | Use the selected lift to transport chirality. Keep u as the marked primitive source with its transition and context. Retain N at the shared null, both tags, the mirror relation and invariant residue. |
| R47 and closure | Identify the supported lift and actual receiving state. Preserve the interfaces from transport through the incident changes, re-resolution and recursive closure, including the attachment at s. |
| Ordered History | For J, retain one entry with its internal coordinated path. For serial realizations retain both actual entries in order and their intermediate state. A later repair is a separate stage. |

    For each occupant at each active level   π′ ∘ T(high) = T(low) ∘ π

R07 checks the mirror on occupancy and null labels. It supplies no equality of the lower basin labels. The ER150 chart mirror exchanges the upper addresses u and v, so it cannot by itself implement a primitive action fixing u.

**If b₀’s exact basin is identity-essential and must remain fixed, the proposed final change fails for J too. If only occupancy is fixed, that fact alone rejects neither order. The P1 profile must settle which invariants apply.**

*Sources*  ·  Contact  ·  R07  ·  Residue  ·  R72  ·  R73  ·  GR QMO  ·  30.14–16  ·  31.48  ·  34.2421  ·  32.380  ·  Color  ·  Portal  ·  Stages  ·  Ledger

## 11. Surviving the comparison and being selected

At the common incoming prefix, let W be all available continuation classes under (8.3–4). Denote the existence of complete, protected candidate paths for the two orders by SC and CS. Let J stand for a complete coordinated candidate under the same contract.

    Only the joint route among these three     J and no SC and no CS
    Unique first class for J                   W = { [J] }

The first statement compares candidate paths before the realization decision. The second examines the original gate. Actual completion also needs an admitted representative or a proof that completion is independent of representatives.

| With J available | If neither serial sequence can finish |
|---|---|
| Neither first step passes | J can be the sole class if the complete inventory has no other inequivalent option. Its closure still needs certification. |
| S or C passes first | If that first action is inequivalent to J, the current gate has at least two classes. Failure of a later operation leaves this competition intact. |
| Coarser equivalence | Prove that being a coordinated action descends to the class or supply the actual representative. A quotient of the final labels cannot settle the question. |

Under a symmetry that relabels addresses bijectively and preserves before-and-after equality at matched slots, the count of changed labels is invariant. A one-label change cannot then share a class with the two-label change. The actual quotient must justify this comparison.

**Do not count only paths that attain the desired target. An allowed first action with a different X result still belongs at the gate. The algebraic identity counts as an idle option only under a declared event rule.**

*Sources*  ·  8.3–5  ·  Identity  ·  Idle steps  ·  Symmetry  ·  Candidate A19  ·  Prefixes  ·  No replacement  ·  Disposition

## 12. Where ER191 stops at P1

We can now state what an operative joint-only explanation must do. It must connect the two changes by a constraint or path that survives the same witnesses under which the separate alternatives fail.

| Question | Result |
|---|---|
| Does r19 allow that form? | Yes. A jointly admissible event can have unavailable components. The QMO gives a connected, coordinated path definition and requires its retained witness. |
| Do the inherited labels force it? | No. Both serial arrangements pass the independent label tests in all 60 comparisons. |
| Does a fixed edge filter force it? | No in the closed R16 unit-transfer test with temporary connector changes allowed. Every feasible exchange has a relay. |
| Does P1 exclude both orders? | Unresolved. The records examined do not establish the active permission and closure results at both intermediate states. |
| Does the joint path close? | Unresolved. The balanced coordinate construction supplies no operative P1 lift, two-occupant identity chain or complete marked History witness. |

### ER192  /  Proposed next investigation

Determine whether t or b₁ must preserve its exact state after each incident transfer, or may change and return through closure. Use the inherited parent to evaluate the first allowed transfer and the next generator at its renewed History. Test whether the paired action has permission unavailable to either isolated leg.

**The physical continuation remains open under (31.32). The frozen paper and repository are unchanged. No arbitrary coefficient or schedule has been selected.**

*Sources*  ·  Joint causes  ·  History access  ·  Generator rule  ·  Domain  ·  28.5  ·  Pipeline  ·  34.2075  ·  31.32  ·  Frontier  ·  GR QMO
