# ER181 · Common local boundaries and the origin of an effect

This supplement proves the finite reconstruction results and specifies which observations they require. The report gives source locations in the frozen paper and QMO. The symbols below describe comparisons, with no new generator, clock, dynamical coefficient or assumed degree of coupling.

## 1. Identifying an occurrence

In the contact studied in ER178–180, write $b=b_1$, $X=(b,s)$, $L=su$ and $R=bu$. Here b abbreviates an address, not the label at t used in earlier color tests. We keep the mark at u and both B occupants. A relation name in this note refers to an admitted instance with stable endpoint roles, shared scope and known origin. When a relation is rekeyed we need a verified continuation of that instance. Absence, retirement, uncertainty and a witnessed unchanged record are different outcomes.

A completed parent history $H=(p_1,\ldots,p_n)$ has cuts $0,\ldots,n$. The identity of a use includes its lineage and position. If an operation is a proper part of a larger transaction, include the internal position or the appropriate role in a joint witness. A generator type can occur repeatedly. The two endpoints of a particular parent event are cuts in this order and need no physical clock.

Apply the three face restrictions of R65 to the common source and to the common completed target. For a shared vertex v in edges e and f, restriction through either edge equals restriction directly to v. This proves agreement at both ends on the data the comparison preserves. It does not require unique global reconstruction from the local states. The converse requires a gluing witness. In particular, R65 permits an architecture with global data invisible on every edge.

Let $P$ be a supplied completed parent map and $\rho_e^\pm$ the local observation before and after it. For an autonomous deterministic partial local rule to reproduce the restricted result and its definedness, the map $z\mapsto\rho_e^+(P(z))$, extended by a separate undefined value where required, must be constant on each attained fiber of $\rho_e^-$. When this holds, assign each attained local input its common result. This gives a mathematical map on the image. Add required controls, role references and witnesses to the inputs or outputs if the claimed emulation includes them. No such factorization is necessary simply to inspect both ends of an already witnessed global action. The two questions must be separated.

For a raw local history on one stream e, its prefix at cut i satisfies

$$H_e(i)=H_e(i-1)\,\Vert\,\Delta_e(i).$$

If the two prefixes are known, cancellation fixes the increment including the possibility of an empty block. Prefix length is a count of local entries. Multiple internal writes may themselves be framed inside one entry. Concatenating snapshots as though each were an increment would duplicate prior history. A21C protects stored segment boundaries. It cannot supply a shared origin or the cuts of a different stream merely from the total number of entries.

## 2. Exact reconstruction from three role lists

In this section each parent contributes one nonempty subset $A_i$ of $\{s,b,u\}$. The subset reports which roles were active anywhere in that block under the declared effect predicate. It need not equal the set of labels that changed. A change and return counts as activity if that is the question. For each relation e, its entry is the set $A_i\cap e$ when nonempty. If empty, omit the entry. The three rows are complete on one interval, with their keys, directions and repeated uses preserved. This is a model of the observation, stronger than the R34 rule that changing an endpoint forces a refresh. No claim is made here about the fields populated at P1.

**Proposition 1.** A compatible triple of such lists has exactly one parent sequence of active subsets.

**Proof.** At any step let $F_e$ be the first unused entry on e, or the empty set for an exhausted stream. Define

$$A=\{v\in\{s,b,u\}\mid v\in F_e\ \text{for both edges incident to }v\}.$$

Each active vertex in the first remaining parent occurs in both such entries. If v is inactive, choose an active vertex w. Edge vw exists and already contains w in the first entry. It excludes v. Hence A is precisely the active set of that parent. Require each nonempty $A\cap e$ to equal $F_e$ and remove it. A scan that encounters an empty A with unconsumed entries or a mismatch rejects. Induction gives a unique parent for every compatible input. Conversely a successful scan constructs a parent whose projections reproduce all three lists exactly. This proves the claim at the level of role sets. The scan takes linear time in the total list length.

For example, X demanding s before b, R demanding b before u and L demanding u before s form a cycle. Each role appears once on both incident rows, yet no common parent has those projections. If identifiers or payloads are supplied, verify compatible meanings at each matched occurrence. One abstract reconstruction cannot authenticate that the inputs came from that execution.

The reconstruction applies to the endpoint-bearing subsequence only. An operation invisible in all three rows cannot be positioned or counted by this method. A role known to be present in a path without being active must be handled according to the agreed effect predicate.

## 3. Recovering one s operation directly

Permit E, a marked write on X with neither s nor b active. U denotes a block in which only u is active among the three vertices. An E can be separate or, if admitted, share a parent with U. E does not contribute an s or b occurrence. Maintain one entry on each row with active endpoints whenever they occur. At this stage R has no entries with both its roles absent.

Let $i_X,i_L$ be the one-based entry numbers of the same i-th s in X and L. Count the b occurrences in X and u occurrences in L before these entries, giving $(d^-,v^-)$. Repeat through the entries, giving $(d^+,v^+)$. For a prefix of R containing j entries set

$$P(j)=(\#b\text{ among entries }1,\ldots,j,\ \#u\text{ among entries }1,\ldots,j).$$

**Proposition 2.** In a compatible triple these two pairs determine unique indices $j^-,j^+$ with $P(j^\pm)=(d^\pm,v^\pm)$. The three local before and after positions in the order $(X,L,R)$ are

$$K^-=(i_X-1,i_L-1,j^-),\qquad K^+=(i_X,i_L,j^+).$$

**Proof.** Every R entry increments at least one coordinate of P, and neither count decreases. The sum is strictly increasing. Thus the pair has at most one preimage. Completeness at both incidents of b and u ensures the parent cuts provide preimages. A single parent operation can contribute at most one R entry, so $j^+-j^-$ must be zero or one. The b and u increments specify exactly the roles that must appear on any R entry consumed. The argument is symmetric with s and b exchanged. It needs the same role instances and a common start, but no identification of the relative order of every E and U.

A missing rank pair, inconsistent roles or a jump exceeding one rules out this grouping under the stated assumptions. A successful single lookup does not alone validate unrelated parts of the three lists. Use Proposition 1 on the lists after stripping E for the global test, then verify the E assignments below.

**Sharp limitation.** If R can itself have a private write with neither b nor u active, P can repeat. A private R write just before an s-only event and one just after give identical sparse lists. The local R cut for s then differs. A parent position or a further witness can eliminate that ambiguity. An unlabeled gap must never be silently collapsed.

## 4. Counting the independent X placements

After deleting E entries, decode the endpoint masks by Proposition 1. Every block containing s or b is witnessed in X by a non-E entry. Match them in order. Each gap between such blocks, including the two outer gaps, can contain e marked X-only writes on X and v changes confined to u on the two incident records. No other interactions are assumed here. Every such placement has completed by the following s or b block, so all three prefix lengths at that block are independent of the gap ordering.

* If E and U must occupy separate parent positions, the number of placements is $\binom{e+v}{e}$.
* If each E can also coincide with one U, choose j shared positions and order $e-j$ private E, $v-j$ private U and j shared blocks. The count is

$$D(e,v)=\sum_{j=0}^{\min(e,v)}\frac{(e+v-j)!}{(e-j)!(v-j)!j!}.$$

The same count obeys $D(e,v)=D(e-1,v)+D(e,v-1)+D(e-1,v-1)$ with boundary values $D(e,0)=D(0,v)=1$. Multiply the gap counts if placements are otherwise unrestricted. In either model uniqueness of the entire word is equivalent to every gap having e or v zero. If the parent provides a known length, only assignments reaching that length remain possible. A physical rule may impose more constraints.

The three lists for E then U then s, U then E then s, and a shared E/U block followed by s agree. All locate the s operation at local cuts $(1,1,1)$ and $(2,2,1)$. Its absolute parent number can differ. The sharing option here is membership in one recorded parent. It implies no nonfactorization of underlying paths. The model does not isolate an untagged extra X effect inside an already active s or b block.

## 5. Identifying the stage

Use the parent decomposition from (8.5) and keep four state boundaries $c_0<c_1<c_2<c_3$ at source, after transport, after re-resolution and after closure. The append records the selected event. Distinct internal maps need not be separate portal generators. For a joint path keep the coordinated components in one witness. Do not impose a fictitious ordering between the components.

When an effect e is known to be internal, let a finite strict partial order give all retained constraints, including the boundary chain. Distinguish effect occurrences from the cut markers. Slot j is possible in some total extension precisely if neither $e<c_j$ nor $c_{j+1}<e$ is forced in the transitive closure. Indeed, inserting $c_j<e<c_{j+1}$ would create a cycle only if one of those reverse comparisons existed, or if the chain itself had a reverse path. The latter is excluded. A finite acyclic order admits a total extension. The stage is forced exactly when $c_j<e<c_{j+1}$ is already entailed. This result concerns possible orderings under the recorded order only. Additional dynamics or witness types can narrow the choices. The placement of a joint path is considered as a unit.

The stage matters even for a fully known pair of parent cuts. In the report's two histories the s action occurs during transport. One candidate moves b during transport, the other leaves b fixed until closure. The roles aggregated over the parent and all three external endpoint pairs agree. The actual pre-closure b differs. This proves failure of the reduced observation, not equality of complete R34 histories. A successful joint claim needs the selected coordinated witness, while a causal compensation claim additionally needs the dependency that required that correction.

An X effect with no endpoint activity is a relation-only write at the tested level. To label it causally independent one must also check the operative premises. A same-label b excursion, a separate X write, a change in the view, and a genuinely unchanged row are distinct possibilities. A pure re-read fixes every component of its underlying relational state by (16.82). This statement does not apply to additional feedback merely because it occurs near re-resolution.

## 6. What a closed state can hide

Let $C^2=C$ on the admitted carrier. For fixed ancillary observations restrict to the attained set Y of possible closure inputs. Write $d(y)$ for the b datum and $\Delta(y)$ for the indicator that $d(y)\ne d(Cy)$. If $C(Y)\subseteq Y$, then

$$\Delta\text{ is a function of }C\text{ on }Y\quad\Longleftrightarrow\quad d(y)=d(Cy)\text{ for all }y\in Y.$$

For the forward direction, $y$ and $Cy$ have equal closed outputs and $\Delta(Cy)=0$ by idempotence. A decoder must assign both zero. Conversely the constant zero answer suffices. If Y is not closed under C, apply constancy on actual observation fibers. Supplying a stage witness changes the observations. The idempotence of an abstract state closure cannot be transferred to an append-only path record without a separate correspondence. A reachability closure on sets is a different construction as well.

## 7. The special frame calculation

On the restricted sector of (32.380a–c), write $F=G_{bs}$, $L=G_{su}$ and $R=G_{bu}$. For a known action $h_u$ and matched before and after connections, covariance gives

$$h_s=(L')^{-1}h_uL,\qquad h_b=(R')^{-1}h_uR.$$

No commutation was used. Exact values in compatible frames are required. If $G_{xy}=\rho_y\rho_x^{-1}$, then $F=L^{-1}R$. In general the independent loop value $W=R^{-1}LF$ also enters, so $F=L^{-1}RW$. The inversion of the two net actions did not use this flatness condition.

If $h_u$ is unknown, the same incident observations $L'=gL$ and $R'=gR$ arise algebraically from actions $(h_u,h_s,h_b)=(g,1,1)$ or $(1,L^{-1}g^{-1}L,R^{-1}g^{-1}R)$. In the flat case F is also identical. The second assignment is excluded by the fixed-u single-site primitive in the source. It illustrates the information loss only for an expanded family permitting both actions.

The accompanying check reads the three exact fixture matrices from the archived test, replays the nine length-two paths algebraically and reconstructs all primitive cuts by group inversion. The fixture is used as an exact algebra check. No kernel weights are applied. Neither the calculation nor the source proposes that an R34 History is an invertible frame matrix.

## 8. The permitted read

The exact question at u may include local cuts, every X effect, joint path status, closure activity, actual premise use and identity preservation. The observation must include only what the active domain, Bandwidth and assigned History class permit u to read. A direct route is the full stage and interface certificate of (17.5) with roles and occurrence keys, an accessible raw archive as in A17B and the appropriate projection to each requested field. Merely having an archive at the parent does not establish this route.

On two sparse incident lists, s then b, b then s and a parent containing both have identical projections with u fixed. If both lists instead carry known common stage cuts, they can recover net changes of b and s at those cuts without X, provided both endpoint data are exact. To identify every X-only refresh, u must receive additional X evidence or a theorem excluding or reconstructing it from the other data. The reverse profile $R[a,d]$ with lifted History is a specific candidate to investigate next. Its availability at u and its distinction of stage, role, original occupant and independent X effects remain unproved.

