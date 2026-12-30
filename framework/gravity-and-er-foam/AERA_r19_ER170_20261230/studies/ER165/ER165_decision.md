# aera · ER165 · Byte records and the outgoing rule

29 December 2026 · Frozen r19 · Roadmap task 1 · Follows ER164

**Question.** Does the Genesis byte supply an operative $b_0u$ boundary and simultaneous A-host records $us,ut,st$ whose values and identities survive re-resolution and enter the outgoing rule?

**Decision.** The byte and registered R01 contact alone do not supply that conclusion. The inherited pair image excludes $b_0u$. A separate parent could admit the pair. The byte has all three comparison faces in A. The seed lift gives two orderings of one pair on realized inputs. Resolution retains existing input upstream and the native filter tests updated History. The evidence examined does not establish the simultaneous occurrences, their post-closure bindings or their influence on the outgoing choice at P1. Disposition under (31.32) is **UNRESOLVED** for the actual continuation.

The PDF and ER165_sources.tsv map these results to the pinned sources. Equation labels E016, E018 and E020–23 below are the SQL labels in the closure ledger. All counts in this note are finite checks of the stated mathematical models. No distribution over states or new parameter is used.

## 1. Geometry and the domain of the lift

Keep $q=[A[01,0]]=[B[00,0]]$, $u=A[01,1]$, $s=A[00,0]$, $t=A[11,0]$, $w=A[10,1]$, $b_0=B[01,0]$. The external Fusion witness retains the two tags and the null at q. R01 carries forward the image of the two seed-internal relation sets. Even enlarging those sets to all pairs within each respective host leaves no pair with both $b_0$ and u. The two filled endpoints are distinct and neither is the identified null. The operative clause on Fusion requires availability.

Use the ER164 address chart with $q=0$, $s=-e_2$, $t=e_1$, $u=e_3$, $b_0=e_2$. Write $U(a)=a+\{0,1\}^3$. The hosts $A=U(s)$ and $B=U(-e_1-e_3)$ meet only at q. Complementary occupancy gives the four fills in A as $s,t,u,w=s+t+u$. Any two are at Hamming distance two and span one face. For $us,ut,st$ the side neighbors common to the two endpoints are q and their vector sum. For $b_0u$ only q is present. The missing corner $m=b_0+u$ with the two sides to its endpoints completes the square. Indeed $U(0)\cap U(-e_1)=\{q,b_0,u,m\}$. This comparison is an enlargement, with no inference that it is operational. R17 concerns single-coordinate adjacency. These diagonals are outside that primitive move set.

The occupancy lift in QMO object 20 uses a Cartesian graph product and complementary occupancy. SQL E016 in object 21 instead assumes a realized oriented seed with two basin occurrences and supplies

$$
\Lambda_R(a,b)=(a,b,R[a,b],R[b,a]).
$$

Grant $a$ at s and $b$ at t. The last two entries on the complementary face are profiles in the ordered pair space $C\times C$. The lifted History distinguishes roles even if their color readings coincide. Neither argument list contains a new operand u. A partial color read of one profile still needs a witness that this is a current, anchored u input. A distinct tile-level occurrence is allowed where supplied. In (34.1192) an active allocation at LEFT fails. Equation (34.1205) requires a read rule for latent allocations. A map from a chart to this encoding has to be given. The host name alone does not choose the encoding.

A symmetry of the cube fixing q permutes the three neighbors s,t,u. Fixing u reduces this action to the two permutations of s and t. In particular, even allowing reflections, the pair st cannot be carried to us or ut. Lack of a preferred global axis does not turn alternative chart presentations into simultaneous current seed records at one fixed mark.

**Reusing three seed faces.** The opposite occupied pair for st is $\{u,w\}$, for us is $\{t,w\}$, and for ut is $\{s,w\}$. If w had to carry one literal ordered parent record for all three lifts, the three different ordered origin pairs would have to be the same. That fails for distinct occurrences. Equality even of just the unordered input-label multisets requires $a=b=c$, where $c$ is the label at u. Cancel their common term in each equality. This last condition suffices for agreement of the raw label pairs alone. Distinct role-indexed records can coexist if separately given and compatible. SQL E018 glues compatible charts and does not construct those missing restrictions.

## 2. Endpoint recovery without a scalar model

Suppose all four relations are admitted and read at one common stage. Use R34's ordered endpoint basins, update History and provenance. Test the current parent, boundary, version, ordered occurrence keys and source binding independently of the labels. For labels alone the necessary and sufficient form is

$$
(r_{b_0u},r_{us},r_{ut},r_{st})=((d,c),(c,a),(c,b),(a,b)).
$$

Necessity follows by consistency at the repeated vertices. Sufficiency follows by taking the common label on each vertex. The six-basin alphabet gives $6^4=1296$ compatible tuples among $36^4=1679616$. The two incident A records give the three A labels when they agree at u. The mixed record and st would already cover all four labels. Recovering labels of a pair does not prove an extant relation, its ID, its provenance or its event log.

More generally let $L_{ij}=[x_i]+[x_j]$ in the free abelian group on the permitted symbols. These are unordered endpoint multisets retaining multiplicities. Then

$$
L_{us}+L_{ut}-L_{st}=2[x_u],
$$

and likewise for s and t by relabeling. A triple is exactly realizable when each cyclic result is twice a single allowed basis element. To see sufficiency, add two results and cancel the factor two to recover their shared pair. This handles coincident labels. If actual comparable occurrence keys are the symbols then the criterion tests those keys. Missing keys cannot be inferred from color. It also follows by subtraction that $\Delta L_{us}=\Delta L_{ut}$ and $\Delta L_{st}=0$ exactly when the compared symbols at s and t are fixed. A nonzero common difference then identifies the old and new u symbols. Its origin still needs an independent record.

## 3. Re-resolution, closure and identity

Let I be an actually available and realized arrival at u. Before the next decision, r19 (8.5) and SQL E022–23 require

$$
z_1=\operatorname{Close}\big(\operatorname{ReResolve}(\operatorname{Transport}_I(z_0))\big),
\qquad H_1=H_0\star I .
$$

Use the event exactly once in the parent. R34 requires updating incident relations when a participating occurrence changes. With a change at u, each of the three u slots must agree at the new cut. If the u label changes, a mixture of old and new u labels always fails. An unchanged label can conceal a stale version. The old st record can be retained as a previous record without establishing its present version.

QMO 05 and the Resolution operator's provenance contract preserve the exact lower-level configuration and History upstream of the readout. On the domain of this reading let $J(X,H)=(X,H,y)$ and $\pi(X,H,y)=(X,H)$. Then $\pi J$ is the identity. Any field f actually recorded in the post-transport inputs is recoverable as $f\pi J=f$. It can be a value or an occurrence key. This does not preserve a pre-transport value as the current value or imply that every local operator is entitled to project the source.

Let W send an admitted input through reading, closure and the authorized view at u, including permitted lookups. The field f descends to this view exactly if equal W values imply equal f. A decoder gives necessity. Conversely choose the common f of each attained fiber. Use statuses for undefined, unknown, absent and present as appropriate. The comparison must cover current bindings and versions. A subsequent record may carry a proved lineage without literal equality of its payload. Recovering an earlier entry is weaker than proving the current record has that lineage. Equations (34.1649–50) distinguish preserving an orbit label from changing it. UTO-L1–3 retain the formal origin of an admitted view and provenance of successful transport. They require preserving or explicitly revising the identity witness status.

For protected passage distinguish the site u from the organization at u by (6.67). Use a source-bound mark. Compare the transported identity with the independently specified receiving state in (32.93), and check each protected invariant in (32.94) at every required prefix. Preserve transported chirality, the required direction and residue. Matching a label does not supply any of these witnesses.

## 4. Exact order from a triangle

Take a finite interval with a common initial cut. Assume distinct occurrence IDs, equality of meanings for shared IDs and complete ordered projections. A record $ij$ lists once each event changing at least one of i,j. This is stronger than a statement that every incident relation refreshes. A joint event is one such ID with its internal path, even when several endpoints change.

Restrict the parent word to events affecting at least one of u,s,t. Each event then appears on at least two of the three A relations. Any two such sets of records intersect, so every pair of events is compared in at least one local log. Merge the order constraints on the matched IDs. Given consistent coverage, payloads and no conflicting IDs, a common projected word exists exactly when this directed comparison is acyclic. Necessity follows from the strict order on a word. For sufficiency its transitive closure orders every pair and has no cycle. The resulting total order is unique and restricts to each original log. Keep the source tags. This reconstructs a recorded order. It proves neither dynamic admissibility nor completeness of records beyond the declared interval. An example of failure is $U<S$ on us, $S<T$ on st and $T<U$ on ut.

**What u alone can see.** Given only us and ut, their shared events must agree in order. Split at these anchors. In gap g let $p_g$ and $r_g$ count events exclusive to us or ut. In that triangle they change only s or only t respectively. The two ordered lists can interleave in exactly

$$
\prod_g {p_g+r_g\choose p_g}
$$

ways. Positions of the first list determine the second, and gaps are independent. The projected order is unique precisely when each gap has an empty list on at least one side. This includes a missing anchor at either end and the case of no common events. Outside causal constraints may further restrict the count. With complete st, the missing s-versus-t comparisons are present.

If the parent segment consists only of pair transfers on the four specified pairs and each changes both endpoints, each touches both us and ut. Either complete incident log with exact payloads suffices for their order. This is a possible reduction of the required inputs, conditional on the declared scope and coverage. At the outgoing decision only the prefix containing I has occurred. A later entry for O cannot justify its own admission. No local log reconstructs unrelated hidden events automatically.

## 5. Conditional numerical checks

**R16.** Grant four simultaneous exact midpoint values $(w_0,x,y,z)$ on $(b_0u,us,ut,st)$. Use $M_{ij}=(X_i+X_j)/2$ in this model only. Solve by cancellation.

$$
X_u=x+y-z,\quad X_s=x+z-y,\quad X_t=y+z-x,\quad X_{b_0}=2w_0-X_u .
$$

All four results must be in the allowed interval $[0,1]$. The positive scalar departure amounts to s, before restricting to the native allowed increments, satisfy

$$
0<e\le\min(X_u,1-X_s)=y-z+\min(x,1-x).
$$

For isolated conservative arrivals d and departures e with unchanged other fields and scalar-preserving re-resolution and closure, direct substitution gives

$$
2\Delta_I M=(0,d,d,0),\qquad 2\Delta_O M=(-e,0,-e,e).
$$

All four midpoints fixed across an interval imply that all four endpoint scalars are fixed across it. Thus a retained isolated positive scalar arrival cannot leave them all unchanged. Conversely preserving the updated values from transport through re-resolution is consistent. If $X_u$ is rebuilt by a single fixed function of the unchanged ordered s,t inputs and unchanged controls, then it cannot carry a changed value. This branch requires a changed input, a separate state component, or an arrival with no net change of this readout. No source identification of an ordered profile with a White midpoint has been assumed.

**R61.** Independently use the toy integer colors $1,\ldots,6$ and pairwise truncated means $K_{ij}=\lfloor(X_i+X_j)/2\rfloor$. Write $(x,y,z)=(K_{us},K_{ut},K_{st})$, $J=(x+y-z,x+z-y,y+z-x)$. The exact fiber is

$$
\{J,J+e_u,J+e_s,J+e_t\}\cap\{1,\ldots,6\}^3 .
$$

In each true pair sum the missing bit is the exclusive OR of its endpoint parities. Either all are zero or the two edges at the unique parity outlier have bit one. Inverting the exact sums gives precisely the four possible offsets above. Conversely the three pair sums of J are even, so increasing any one component by one leaves all floors unchanged. Discard inputs outside the bounds. The 216 triples have 81 readings, with 28, 6, 12 and 35 readings of fiber sizes 1, 2, 3 and 4. The u label is fixed by 36 readings. In particular $(1,1,1)$ and $(2,1,1)$ are indistinguishable here.

Suppose a separately witnessed integer change D at u alone gives a second reading. For odd D the previous incident parity bits are $\Delta K_{ui}-\lfloor D/2\rfloor$ for $i=s,t$. This follows by writing the initial sum as twice its floor plus the lost bit. Their exclusive OR gives the st bit. Adding all bits to twice their floors restores the exact original sums, hence the inputs. For even D both incident readings shift by $D/2$, so only feasibility of the changed u within the permitted range can reduce the original fiber. None of these calculations imposes a physical quantization or chooses D for the observed contact.

## 6. The outgoing rule and a discriminating test

Let $C_1=\operatorname{Cand}(z_1)$ and $L_1(h)=\{p:h\star p\text{ is defined and }h\star p\in R_{B_1}\}$. Then (8.3) and SQL E020 give

$$
\operatorname{Avail}(z_1)=C_1\cap L_1(H_1).
$$

This confirms structural use of updated History. Use the actual renewed Bandwidth, adjacency, connection, Resolution and context. R09 records a route class. An association of its entries with the relevant edge versions is needed. r19 (34.1374–76) likewise requires a specified ledger or consistent read of it for the conditioned representation.

For fixed comparable candidates C and maintained family, the difference in the allowed sets is nonempty precisely if

$$
C\cap (L(h)\mathbin{\triangle}L(h'))\ne\varnothing .
$$

This follows by distribution over symmetric difference. To show dependence on an individual record field, exhibit admissible cases with all other controls held fixed and a changed result, or prove its effect in the actual rule. If projection dropping the field leaves each outgoing family constant on every projection fiber, a decoder without it exists on that domain. Deterministic relationships among fields can prevent independent variation. In that case recoverability does not settle physical cause. When context changes, compare the two recomputed intersections and trace their inputs.

**Possible local restriction.** In R37 the ordered pair has a first and a second phase coordinate. Suppose the frames are aligned and one isolated u crossing must project into every incident allowed set. The projection uses the second slot on $b_0u$, the first slot on us, the first slot on ut and idle on st. The allowed signs for this projection test are

$$
S_{b_0u}^{(2)}\cap S_{us}^{(1)}\cap S_{ut}^{(1)}.
$$

There are 15 nonempty subsets of four oriented slot moves. Eight contain a particular required sign and four contain both. Among the $15^3$ independent mask triples, $2(8^3)-4^3=960$ have a common sign. Of these, 64 allow both. This is a compatibility check on specified projections, with no distribution over masks. Neither the actual masks nor an identification of such a crossing with a spatial portal has been inferred.

**Retention without influence.** The fixed-input GR QMO sector retains event and contextual witness. At given marked primitive i with fixed supplied kernel A and fixed admitted relation E its positive one-step support is $\{j:(i,j)\in E,\ A_{ij}>0\}$. This is unchanged by earlier History at fixed inputs. A history-dependent admission rule or changing sector can give another answer. The fixed example acts on the primitive at the mark.

**Tests on an authorized read.** Let Z be a nonempty fiber of actual closed parents agreeing on that read. Compare protected permissible tokens to s in sets $T(z)$, with explicit cross-state identification of their source, lift, ID and provenance. Universal target permission requires each set to be nonempty. A common specified continuation requires a nonempty intersection and identification of that token. The whole family is determined exactly when its union over Z equals its intersection, since each set lies between those two. Distinct singleton tokens with one target give the first property alone.

R47 requires a selected Bandwidth-available lift reaching the actual target with distinguishability, compatible chirality, invariant residue, closure and provenance. For actualization use (8.4) on all available classes before selecting a desired target. Zero classes give no realization, several leave potentiality and one requires a representative witness or representative independence for the stated output. Check direction, identity and mark on the actual carrier. The preceding tests do not supply a selected transition by themselves.

## 7. Endpoint of ER165

The earliest missing input is an operative mixed relation at the registered contact or a justified ambient extension that supplies it. Even granting that, a protected departure requires a witnessed arrival, a common binding of the refreshed data through closure and the actual family the next generator sees. ER166 can target the native Fabric incidence and its event reference in that family. The three-record theorem identifies precisely when access to st adds necessary ordering information in the stated observation model.

No physical coefficient was chosen. No claim of completed quantum gravity or a new metric law follows. The repository and frozen edition are unchanged.

