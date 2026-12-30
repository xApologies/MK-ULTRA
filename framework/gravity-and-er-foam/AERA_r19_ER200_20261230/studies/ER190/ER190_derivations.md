# aera · ER190 · Proofs and scope

30 December 2026 · Mathematical supplement to the research note · Frozen r19

## 1. Parent positions, incident restrictions and a local reader

Use one fixed parent occurrence $P$ with completed History $h=(e_1,\dots,e_n)$, together with its version, authority, depth, retained witnesses and corresponding primitive or composite granularity. A position in this word gives order. It has no units. A different parent word can use the same integer for an unrelated event.

At the chosen granularity, let $L_R$ be the ordered list of refresh occurrences retained on row $R$. An event restriction, where defined, gives a finite list of effects on that row. An empty list requires a defined restriction and evidence of no effects. An unknown row or an unknown restriction cannot supply that evidence. A faithful framed restriction has the form

$$
L_R=\rho_R(e_1)\Vert\cdots\Vert\rho_R(e_n)
$$

with the original indices recoverable for the entries needed by the question. The symbol $\Vert$ is concatenation. The representation can use a parent lookup, a retained block boundary or an equivalent witness. The stage position inside a block can distinguish transport, re-resolution and closure. Equality of enclosing positions does not imply equality of those stages.

For the specified S and C effects, let $A_S,X_S,Y_C,B_C$ denote the refresh occurrences attributable respectively to $s,s,b_0,b_0$. Require the same version of each cause and the same granularity. If a row has several writes for a cause, select the relevant occurrence by its stage witness or prove all admissible choices give the same answer. Under faithful restriction of the same causes, the parent lookup $\pi$ obeys

$$
\pi(A_S)=\pi(X_S)=j_S,\qquad
\pi(Y_C)=\pi(B_C)=j_C .
$$

These are conditional consequences of common origin. R34 gives incident refreshes for admitted relations. It does not itself supply all four lookups. A delayed response may have a reference to the earlier trigger and its own later entry. Use the producing entry for a grouping question and the causal chain for a dependency question.

Consequently the comparisons through $t$ and $b_1$ agree wherever both are justified. A disagreement invalidates at least one premise of the proposed identification. In a partial chronology, identify only witnessed common occurrences with compatible payloads and source inclusions. A cycle in the strict order after these identifications precludes a common ordered word. Acyclicity gives a linear extension by successive removal of a minimal element, but different extensions may still realize different answers. Lack of comparability in a partial order does not assert equality of two occurrences. See r19 §§33.61–64.

**Why a full parent can coexist with a limited local read.** Keep an ordered sequence of distinct local identifiers and the required row data on each relation. The parent holds a table matching those identifiers to its entries and witnesses. This construction satisfies the recovery requirement when every required occurrence is represented and all references agree. It needs no duplicated table at a connector. In particular the same local A and Y lists can be paired with three different parent tables for SC, S followed by C, and C followed by S. The parent distinguishes all three. Either local list can remain unchanged. This is a representation counterexample to mandatory local duplication under the stated retention clauses. It does not assert three physical P1 solutions. The completed parent is required to preserve the contracted distinctions by A16, (17.5), §34.1207 and QMO R11.6–9. A strict loss of such a distinction invalidates later use of that distinction unless independent evidence recovers it.

**Absolute position is a stronger question.** If an additional unobserved parent entry is allowed before a pair of matched effects, it shifts both indices without changing their relative order or equality. In general knowledge of the comparison alone cannot recover an absolute position. In a known word an authenticated event ID and an index into that word can suffice.

## 2. The exact test before departure

Let $O_u$ denote all information authorized at the incoming state for the decision at $u$. Let $Q$ be the specific question, such as same parent position, actual order, direct membership of both effects in the selected path, or preservation of both occupants. Include an explicit undefined value for out-of-domain inputs and retain the distinction between missing evidence and witnessed rejection.

On the admitted comparison domain, recovery of $Q$ from $O_u$ is equivalent to

$$
O_u(z)=O_u(z')\ \Longrightarrow\ Q(z)=Q(z').
$$

A decoder implies the implication. Conversely, take the common value on each nonempty observation fiber. This defines a function on the image. This does not construct an available reader or prove the value here is defined. In particular a comparison can be forced in *every* compatible alignment without the full positions being forced. If all compatible alignments agree only on whether the positions coincide, only that binary conclusion follows. An empty family supplies no positive certificate. A valid read of an R09 route class must descend to that class or be supplemented by authorized evidence that separates the needed cases.

For a guard considering its next operation, the completed prefix is fixed. The guard may test prospective words under (8.3) and may inspect the current descriptions of candidates where allowed. An actual append under (8.5) follows selection, transport, re-resolution and closure. Substituting that append into its own earlier guard would change the domain of the question. Equations (34.2073–75) allow the next connection to depend on renewed History, environment and Bandwidth. An argument slot alone does not prove a particular distinction is present, readable or influential. Compare §§10.78, 34.1364 and 34.1738 with (30.44), (31.30), (34.877) and (34.2359–60).

## 3. Exact finite comparison

The finite experiment measures information loss in a projection. R61 supplies a six-label toy readout. R37 supplies the candidate local cyclic neighbor steps. ER189 imposes three equal readings for the admitted comparison and fixes the desired X change. None of these choices is inferred as a physical P1 state.

Write the labels in the order $(s,t,b_0,b_1)=(a,b,c,d)$ and take

$$
A=(a,b),\quad X=(d,a),\quad Y=(c,b),\quad B=(c,d).
$$

Write $Q(i,j)=\lfloor(i+j)/2\rfloor$. The requirement $Q(A)=Q(X)=Q(Y)=k$ permits 121 of the $6^4$ inputs. For an $s$-only change, Y fixes $k$. Each of $a+b$ and $a+d$ must move within the same two integers $2k,2k+1$. They must start equal for the same nonzero step to work. Hence $b=d$, $r=a+\delta$ with $\delta=(-1)^{a+d}$ and $c\in\{a,r\}$. The two ends $a,r$ must be within the six labels. There are 30 possible ordered X starts and two values of $c$ for each.

Fix X at $(d,r)$ in the target. Allow $t,b_0$ to stay or take one cyclic neighbor step. A forces $b'$ to be $d$ or $d-\delta$. If $b'=d$, Y allows $c'=a$ or $r$. If $b'=d-\delta$, Y allows $c'=r$ or $r+\delta$. Bounds rule out wrap steps, and the one-step condition removes cases with displacement two. These give the five families of report page 5.

### Ordered partitions

Each changed role occurs exactly once. S, T and C refer to $s,t,b_0$. A block specifies the roles with effects recorded in the same parent entry. An ordered partition is equivalent to assigning consecutive positive ranks $j_i$ with no empty rank. Check the state at each rank boundary by substituting the new labels for roles already reached. An indivisible reported block need not have indivisible native dynamics. A grouped description earns no implicit intermediate transitions.

For a T change, $b'=d-\delta$. T occurring strictly before S produces $a+d-\delta$ outside the two allowed sums. When S occurs by T the A condition holds. In the triple with $c=a$, the Y condition similarly requires C by T. In the triple with $c=r$, moving C strictly before T instead gives $r+d+\delta$ outside the allowed sums. These conditions suffice, since all other possible partial sums are allowed. X always has either the old or the final value. Thus the constraints at the cuts are exactly

| Changed roles | Required comparisons | Pairs | Groupings per pair | Serial orders per pair |
|---|---|---:|---:|---:|
| S | None | 60 | 1 | 1 |
| S,C | None | 60 | 3 | 2 |
| S,T | $j_S\le j_T$ | 25 | 2 | 1 |
| S,T,C from $c=a$ | $j_S,j_C\le j_T$ | 25 | 6 | 2 |
| S,T,C from $c=r$ | $j_S\le j_T\le j_C$ | 20 | 4 | 1 |

There are 520 descriptions including 275 serial orders. In each group choose any linear extension of the indicated strict precedences among its tied members. The precedences are acyclic, so the refinement exists and satisfies the same constraints at each inserted cut. Two refinements occur precisely for the 60 SC blocks and, in the $c=a$ triple family, the 25 SC followed by T and the 25 fully grouped triples. The other 410 have one refinement. This argument never allows the decomposition of a witnessed native event on the basis of labels.

### What four independent lists lose

Each list keeps the ordered argument pair after a change to that pair, and the initial assignment is known. The changed slots of a pair are therefore recoverable at each local write. If both roles of a row change, that row gives their relative order including equality. Thus A gives S against T and Y gives C against T. With fixed $d$, X sees only S and B only C. No row compares S directly with C.

Only the 60 S,C cases and the first two changes of 25 triples with $c=a$ and T strictly last have three indistinguishable options. The latter have the same common T suffix. All remaining comparisons follow from A and Y or transitivity. Consequently the separate views consist of 265 singletons and 85 triples. An equality test on S,C separates the grouped case from both serial ones, increasing the number of views from 350 to 435. The three-way comparison separates all 520. Any extra observation completely resolving a triple must have at least three values within it. This lower bound is about the comparison after the specified reduction. A preexisting full R34 witness may already carry the information.

There is also a direct reconstruction from two parent-aligned rows A and Y, or X and Y. For each identified position collect all changed slots and take the union, counting a shared T once. These row pairs cover every changing role. No empty entries are allowed in this diagnostic, so sorting the recovered groups reconstructs the word. It recovers neither unobserved actions nor the stages of a composite. Full B access at $u$ is unnecessary for this conditional test.

### Matching the wrong entries

When both S and C occur, the latest positions on A and Y are $\max(j_S,j_T)$ and $\max(j_C,j_T)$ with $j_T=0$ if absent. These are equal for 250 descriptions. In 130 the matched S and C positions agree. In 70 S is earlier and in 50 C is earlier. The latter 120 would be false claims of a common S,C position. The latest comparison combined with the lists leaves 25 triples, giving 470 views. At $b_1$ an unchanged $d$ and no extra refreshes make X and B last positions the designated ones. An independent joint refresh of those rows after separate changes would defeat that shortcut if such a refresh were admitted. No physical instance of that extra refresh is assumed.

### Repeated visits

Ignore all additional constraints in a gap between identified boundaries. Suppose one list has $p$ ordered causes and the other $q$, with at most one cause per side per parent entry and no hidden entries. A final position consumes just the first side, just the second side or one from each. Thus

$$
D(p,q)=D(p-1,q)+D(p,q-1)+D(p-1,q-1),\qquad D(p,0)=D(0,q)=1.
$$

For exactly $j$ common positions the blocks have $p-j$ singletons of the first kind, $q-j$ of the second and $j$ shared entries. Their orders count

$$
\frac{(p+q-j)!}{(p-j)!(q-j)!j!}.
$$

Sum over $0\le j\le\min(p,q)$. This gives $D(1,1)=3$ and $D(2,2)=13$. These are counts of alternative alignments before execution constraints. Internal writes with the same verified parent must be grouped appropriately before applying the formula. Different guards and extra evidence can reduce the feasible family.

## 4. Independent control using a closed R16 square

R16 gives an additive coordinate model with an explicitly conditional local midpoint invariant. This comparison imports neither a physical density nor a universal conservation law. Use the square as the entire closed domain solely for this control. With directed edges along the two paths from $s$ to $b_0$, let $f_1,f_2$ be the signed integrated transfers through $t$ and $g_1,g_2$ through $b_1$ in path order. The incidence equation gives

$$
\Delta x_s=-f_1-g_1,\qquad
\Delta x_t=f_1-f_2,\qquad
\Delta x_{b_1}=g_1-g_2,\qquad
\Delta x_{b_0}=f_2+g_2.
$$

If the two connector coordinates finish at their initial values, the net changes at $s,b_0$ are opposite. This condition alone does not determine which path carries the exchange or how its primitive steps are grouped. If both connector coordinates must be fixed after *every single edge transfer*, no nonzero elementary edge transfer is possible since every edge touches a connector. A simultaneous balanced flow would be a different claim about the generator family. A fixed color cannot stand in for an exact coordinate constraint.

As a separate stronger hypothesis, identify the entire square with the R17 diagonal presentation at entry and exit in the order $s,t,b_1,b_0$. Then $x_s=x_{b_0}$ at each endpoint, so $\Delta x_s=\Delta x_{b_0}$. Opposite and equal increments are both zero over the reals. This excludes a nonzero net change in this strict case, without excluding a returning word. Preserving a transported chirality class does not by itself identify the two P1 seeds with this one square or require exact diagonal restoration.

### The anchor comparison

For this test only, give each label $i$ the existing R16 anchor $i/7$ at each inspected cut and work in grid units. The 60 S-only targets change the sum by $\delta$. All 45 triple targets change it by $\delta$. The 25 ST targets conserve the sum, and a single A transfer realizes the two coordinate changes. In the 60 SC cases, the 30 starting with $c=a$ change the sum by $2\delta$. The remaining 30 have $c=r$ and exchange $a,r$. They conserve the sum. These 30 cases do not start on the exact diagonal addressed in the preceding paragraph.

In an SC exchange the two changing roles have no direct edge. Any shortest pair of elementary transfers must use the same intermediate connector, which must be restored. Choose either connector with initial coordinate $d$ in grid units. With S first its temporary coordinate is $d-\delta$. With C first it is $d+\delta$. Both paths obey the equal rounded means at every cut when this temporary label lies between one and six. To see this, the four initial pair sums are $a+d$ and $r+d$ in some order. Moving the first side and the chosen connector in opposite directions leaves their acted pair sum fixed. It swaps the two values of the sums on the adjacent edges. The opposite edge is unchanged, so all four floors still agree.

Of the 30 eligible exchanges, 20 start at an interior $d$ and admit both orders through either connector. Ten have a boundary $d$ and admit one order through either connector. This yields $20\cdot4+10\cdot2=100$ shortest paths. Each changes one connector temporarily. The connector label that stays fixed throughout sees its two incident changes at separate positions. These restored-connector paths belong to the independent control. They are not additional cases in the 520-description test, which forbids returns.

## 5. Closure logic for the marked continuation

A positive assertion about a *specific completed joint action* requires one common primitive occurrence, a connected operative support, a witnessed nonfactorized path whose two designated changes belong to that transport, admissible History extension, selected lift, correct target, retained stages and successful closure. A post-transport response may belong to the same enclosing operation without being a selected component of the lift. A common coarse episode may also cover several primitive entries. A failure to locate a witness is not a proof that every path fails.

For a proof of forced realization, evaluate the full generator and continuation inventory at the current input. Apply (8.3) and the equivalence in (8.4). Multiple classes give Potential. For a single class check the representative or the independence of completion and of the asserted property. Establish existence of an actual completed representative. An empty family cannot force the property by vacuity. For exclusion, prove the joint family empty under all required tests or refute the two specified effects being one primitive action using incompatible verified positions or stage witnesses. Ruling out just one pair of recorded occurrences gives no blanket prohibition on a future joint action.

For each required stage compose the identity transports separately for the original $b_0$ and $b_1$ under (30.10) and (30.15), including the actual interfaces in (17.5). Require the same witness on all restrictions where that occupant occurs, preserved chirality and invariant residue, both source tags and the N-labeled contact, and the same marked primitive address and its receiving attachment. If a serial successor exists, test its source, available lifts and History on the updated state. Equality of final labels proves none of these conditions. This is the remaining P1 obligation under (31.32).
