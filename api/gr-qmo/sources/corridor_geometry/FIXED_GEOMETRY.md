# Fixed local geometry: recovered data, admitted sector and exact limits

This bounded review uses the current maintained Nature edition, native GR/QMO source declarations, and the new corridor decision. It does not replace the older broad core–shell construction. The author has adopted both changing and fixed local regimes on their stated domains; the remaining questions concern their actual operators and geometric data, not that authorial choice.

## 1. An actual geometry signature, rather than an identity label

The native ER construction is supplied in `_mass_b(4).txt`, Primitive P1, lines 481–571, and current §6.2, (6.6)–(6.7). Its vertices are organizational sites; its symmetric admissible adjacency has positive symmetric relational strengths. Edge lengths are reciprocals of those strengths. The shortest admissible-path distance is required to be a metric on each Mass-relevant connected component. This is native geometry, not an identification with readable XYZ geometry.

For a particular declared retained local carrier, record the following restriction of those source data:

$$\mathfrak G_{\mathrm{ER,ret}}
=(V_*,E_*,W_*,\Pi_*,\lambda_*,d_*,\mathfrak b_*),\qquad
\lambda_*(u,v)=\frac1{W_*(u,v)}.$$

Here $V_*$ is the complete retained carrier of the object under examination, including its shell when the assertion concerns the complete T5 object; $E_*$ is its incidence relation, and $\Pi_*(x,y)$ is the actual declared family of allowed paths between $x,y$. The symbol $\mathfrak b_*$ records boundary/attachment data only when that realization supplies them. It does not invent a boundary law. Define

$$L_*(p)=\sum_{(u,v)\in p}\lambda_*(u,v),\qquad
d_*(x,y)=\inf_{p\in\Pi_*(x,y)}L_*(p).$$

Use the minimum when it is attained. Require connectivity and the source metric condition on the relevant component. Positive edge weights alone do not prove that an infimum over an infinite family of finite admissible paths separates distinct vertices. No numerical weights, path restrictions, boundary conditions or selector have been supplied by this bookkeeping notation.

This tuple is an explicit packaging of source-defined geometric data for the new retained-geometry condition. It is not a newly recovered numerical evolution law. The exact relation between the carrier of a particular organized object and its occupied support must be recorded. If the chosen carrier is $\operatorname{Supp}_{\mathrm{ER}}Y$, a change in that support is a change in this tuple, even when the core identity survives. A hypothetical larger permanent carrier cannot be silently substituted to hide such a change.

The shortest-path metric intrinsic to $\Pi_*$ must not be silently equated with $d_{\mathrm{ER}}|_{V_*\times V_*}$. Ambient paths may leave the carrier and return with a shorter distance. When all internal paths are ambient-admissible, $d_{\mathrm{ER}}(x,y)\le d_*(x,y)$. Equality additionally requires that every ambient admissible path from $x$ to $y$ have length at least $d_*(x,y)$. A change in exterior attachments or their weights can violate this no-shortcut condition without changing the internal edge list. Thus a claim about the ambient restricted distance needs its own boundary/no-shortcut verification after an external update.

### Unit-String branch remains a distinct geometry declaration

The current native Unit-String definition and accepted frame construction instead retain a particular source path $\gamma_U$, its native metric/valuation datum $g_\tau$, the address/incidence set, and any supplied geometric boundary or tangent data:

$$\mathfrak G_{U,\mathrm{ret}}
=(\gamma_U,g_\tau,V,E,\mathfrak b_U),\qquad
\ell(\gamma_U)=\int_I\sqrt{|g_\tau(\dot\gamma_U,\dot\gamma_U)|}\,ds=1.$$

The path, not merely the scalar value one, is retained. This branch does not identify the Unit-String valuation with the reciprocal ER edge length, a continuity scalar, slot count or scalar Bandwidth. If both ER and Unit-String descriptions are claimed for the same native object, the dictionary connecting them must be provided and checked; no such universal dictionary is established here. Direction data belonging to the path itself cannot be treated as freely changing internal frame decorations without a declared representation map. In particular, Atlas physical direction $d_k$ is not automatically the primitive internal orientation $\rho_k$. If physical direction classes are claimed to descend from the retained frame data, the map and its invariance under the admitted frame equivalence must be supplied; no such universal map is recovered here.

If connection data belong to the geometry of the particular realization, append their declared geometric class $[G]_{\mathrm{adm}}$ to the retained tuple. The quotient is only by the source-admitted frame equivalences preserving the required invariant set; arbitrary matrix conjugacy is not a replacement for this declaration. The frame proof below verifies transformation covariance and conjugacy of holonomy, not entrywise constancy of every connection matrix. Without a source-admitted geometric equivalence, a changed connection remains a change to that component of the geometry.

## 2. Conditional lock and the genuine post-lock invariant

Current §5.1 and `_mass_b(4).txt` I1, lines 2452–2520, give the native order family

$$H_{\mathrm{nat}}:A_E\to N_4,\qquad
\operatorname{Stabilize}_4^\eta:E\to E,\qquad
\operatorname{Close}_4^\eta:A_4^\eta\to E,$$

$$P_{4,\mathrm{lock}}^\eta(X)=
\begin{cases}
\operatorname{Close}_4^\eta(\operatorname{Stabilize}_4^\eta X),
&\operatorname{Stabilize}_4^\eta X\in A_4^\eta,\\
0_E,&\text{otherwise}.
\end{cases}$$

The T4 input first undergoes inheritance. A successful non-vacuum lock has bounded connected support, lies in the admitted persistent locus, and is fixed by the stipulated stabilization and closure. These facts establish fixedness under those maps. They do not establish attraction under arbitrary iteration, global stability, fixed geometry under every later map, or a complete Standard Model Higgs identification. Native order is not globally constant: current §5.4 already admits finite order changes. Such a change stays in a retained local sector only if the resulting selected organization has the same declared geometric data and satisfies the remaining conditions.

For a specified locked realization and its source-defined update $F_e(\cdot;b)$, the geometry-preserving restriction is

$$\mathcal D_{e,\mathfrak G_*}^{\mathrm{fix}}
=\{(c,b)\in\operatorname{Dom}F_e:
\mathfrak G_{\mathrm{ret}}(c)=\mathfrak G_*,\quad
F_e(c;b)\text{ satisfies the retained-sector predicates},\quad
\mathfrak G_{\mathrm{ret}}(F_e(c;b))=\mathfrak G_*\}.$$

This is an explicit admissibility restriction, not a proof that every native operator has a nonempty domain there. Nonemptiness and closure must come from an actual action, as in the restricted frame construction below. A stipulated source-admitted isometry can replace literal equality only when the map, its action on paths and boundary data, and preservation of lengths are supplied. Mere identity equivalence, homeomorphism, candidate identity, unchanged cardinality or constant $\ell$ cannot substitute for that test.

**Conditional preservation lemma.** Suppose a finite sequence of admitted updates remains in this domain and each retains $V_*,E_*,W_*,\Pi_*$ and $\mathfrak b_*$. Every allowed path then has the same ordered edges and the same sum of reciprocal weights. Its infimum over the same path family is unchanged. Hence incidence, path lengths and $d_*$ are unchanged. Repeating the argument proves equality of the full retained tuple after every step. This is a proof of the declared invariant under its explicit hypotheses; it does not supply those hypotheses for an unexamined physical update.

## 3. Binding the accepted frame correspondence to the fixed sector

The author has now accepted the fixed-frame interpretation on its restricted intended domain. Replace the previous unresolved author-choice wording accordingly, while retaining the mathematical conditions and the distinction between adoption and verification of a particular instance.

The current native construction, canonical lines 65745–65981, keeps the path and metric fixed and carries source-defined primitive states and incident connections. At a marked site, for a declared admitted primitive transition $i\to j$,

$$g_{ij}=\rho_j\rho_i^{-1},\qquad
h_m=g_{ij},\quad h_v=1\ (v\ne m),\qquad
\rho'_v=h_v\rho_v,\quad G'_{uv}=h_vG_{uv}h_u^{-1}.$$

The assembly retains the base path, metric, address/incidence set and protected nonorientation labels, and appends the complete primitive transition and frame word to history. If the relevant ER signature is also carried, its actual weights/path family/boundary data must be retained as separate data; the existing evaluator's `path_source` and `metric_source` strings alone are not numerical verification of an ER metric.

**Transport.** If $\rho_v=G_{uv}\rho_u$, then

$$G'_{uv}\rho'_u=h_vG_{uv}h_u^{-1}h_u\rho_u=h_v\rho_v=\rho'_v.$$

**Paths and loops.** For an ordered path, intermediate frame factors cancel:

$$G'_p=h_{v_n}G_ph_{v_0}^{-1}.$$

Thus a closed-loop transport changes by conjugation; flat identity transport remains identity. In the executable synchronized-flat branch, $G_{uv}=\rho_v\rho_u^{-1}$ throughout. This is a constraint of that realization, not a theorem that every native connection is flat.

**Intrinsic geometry.** The action does not move $\gamma_U$ or change $g_\tau$, so its original valuation integral remains one. It does not change incidence or the separately retained ER edge/path data. The preceding lemma therefore applies wherever the full geometry declaration is actually bound. The proof fixes real geometry by retaining those data; it does not infer geometry from equality of visible identifiers.

**Weights and history.** With the supplied nonnegative normalized primitive kernel and declared admitted relation $E_B$, each finite history retains its product of original edge weights. The accepted configuration lift conditions their total admitted mass only after the actual assemblies and predicates are checked. A positive-successor covering relation yields $Z\ge\epsilon^h>0$, where $\epsilon$ is the minimum weight of its witnesses. This relation proves availability; it does not select a path or add probabilities. Distinct histories with one endpoint remain distinct. No extra geometry reset or uniform law is introduced.

A physical projection may forget all these internal frame changes. That possibility is consistent with the restricted frame theorem and must not be advertised as changing organizational geometry or new physical motion. Conversely, a deformation of the path, incidence, metric or protected boundary is not brought inside this theorem by calling it a frame transformation.

## 4. Reconcile the shell and relational corridor sources without discarding them

### T5 core and whole-object geometry

Current (6.16)–(6.18) and native P8/A12/A13 preserve the broader construction

$$\operatorname{Form}_5=\operatorname{Close}_5\circ\operatorname{Redistribute}_5\circ\operatorname{Propagate}_5,$$

$$\operatorname{Supp}_{\mathrm{ER}}Y=
\operatorname{Supp}_{\mathrm{ER}}\operatorname{Core}_5Y\mathbin{\dot\cup}\operatorname{Shell}_5Y,
\qquad \operatorname{Core}_5Y\sim K.$$

P8 explicitly permits movement, thickening and thinning of shell occupancy; A12 permits admissibly ER-equivalent shells but does not supply an isometry. Boundedness, recovery and retained core identity therefore do not prove fixed whole-object geometry. The new post-lock claim can consistently refer to the restriction of this broad family in which the complete declared geometric tuple stays fixed. Internal state or occupancy values can change there only when those changes preserve the declared support/carrier and geometric conditions. A change in literal shell support, intrinsic edge lengths or boundary is outside that fixed restriction unless a verified allowed equivalence covers it. Its older existence as an admitted broad shell operation remains recorded; no rupture/exit/relock dynamics is invented.

T4 selects the persistent core; the source then supplies separate T5 formation. A T4 core fixed point alone does not prove the geometry of the later whole core–shell object. The post-formation whole-object tuple and its admission witness must be supplied before asserting the full fixed-geometry conclusion. The sources do not determine a unique shell carrier or metric from the T4 knot alone.

### R4 elastic initiation

The R4 operator reads local adjacency and shell deformation gradients and emits candidate corridor graph, elastic strain, overlap and ancestry data. Its actual source requires bounded elastic deformation and does not prescribe a constitutive function. For declared constituents $c_a$, an extended state can record their complete local tuples separately from the external relation data,

$$x=(\{c_a\}_{a\in I},\mathcal R,H),\qquad
\operatorname{Geom}_{\mathrm{local}}(x)=\{\mathfrak G_{\mathrm{ret}}(c_a)\}_{a\in I}.$$

This separation names the domain to be verified; it is not a recovered universal factorization theorem. A source-instantiated R4 update fits the fixed sector if its deformation acts on external corridor/attachment state and preserves each constituent's declared local tuple and admitted boundary conditions. If it deforms the same local shell metric, carrier or retained incidence, it fails that fixed-sector test. The present conceptual operator does not decide which case holds. Missing evidence is an actual domain-tagged deformation/attachment map and its invariant proof, not another arbitrary numerical strain rule.

### R5 selection, R6 survival and R7 exposure

R5 may change the occupied external corridor network while retaining the constituent manifolds. Candidate selection among previously supplied relations is compatible with fixed local geometry if the local projections are unchanged and no forbidden shortcut or boundary change is induced. No geometric invariance of each local manifold follows from candidate inclusion alone. The current conceptual R5 operator supplies no universal cost or selector, so one is not introduced here.

Likewise the existing $\mathcal C_6\subseteq\mathcal C_5\subseteq\mathcal C_4$ relation retains corridor identities/ancestry only. A completed R6 or repeated R7 update belongs to the fixed sector when its actual local geometry check passes in addition to the established recovery and occupancy tests. A failed check cannot be counted as a successful fixed-geometry traversal. Return, loss of lock or subsequent re-formation remains governed by whatever source-defined domains are actually supplied.

## 5. Narrow reader-ready insertion

### Local geometry through formation and interaction

The two corridor regimes describe different local organizations. Before a persistent lock is selected, admissible routing and propagation may change the geometry carried by an organization. After an admitted lock and its bounded material organization are established, the fixed sector retains the complete local geometric data: the carrier, incidence, allowed paths, lengths and specified boundary structure. Internal states, retained histories and permitted relations may continue to evolve. Surrounding organizations need not already belong to the same regime.

For the native ER realization, retaining those data preserves every allowed path length and hence its intrinsic shortest-path distance. For the Unit-String frame realization, retaining the actual path and its metric preserves the original valuation. Neither conclusion follows from identity, constant Bandwidth or normalization alone. The two descriptions are used on their declared domains and are not identified without a supplied correspondence.

Native Higgs order conditions T4 stabilization and selective closure. A completed lock is fixed by these particular maps; this fact is neither a convergence theorem nor proof that every later perturbation preserves its geometry. The post-lock statement applies to the admitted updates for which the full retained structure is preserved. The internal-frame construction supplies one explicit restricted realization: orientations and their incident transport representations transform together, while the base geometry stays unchanged and the complete history is retained.

The broader core–shell construction also admits redistribution. A rearrangement confined to state data on the retained carrier can satisfy the fixed-sector condition. Literal migration of its support or deformation of its intrinsic metric does not satisfy that condition merely because its core remains recognizable. Such operations remain in the broader source construction and require their own domain; no universal failure or re-formation law is inferred. Similarly, new relations between fixed constituents may change the external corridor network. Whether an elastic initiation also deforms the constituent itself must be determined by its actual map. A declared persistent traversal includes that check instead of replacing it with ancestry preservation alone.

## 6. Smallest outstanding reconciliations

1. Supply an actual T5 whole-object retained carrier, path/weight data and boundary realization after the chosen T4 lock; fixed core identity is insufficient.
2. Supply the domain-tagged shell deformation map when claiming a particular R4 or T5 operation preserves whole-object geometry. If it changes the same retained tuple, keep that operation outside the fixed admitted sector unless a source-supported geometric equivalence is established.
3. Supply and verify any required ER-to-Unit-String dictionary. Neither branch's scalar or carrier may silently replace the other's.
4. Supply a boundary/no-shortcut witness whenever an external topology change is claimed to preserve the ambient restricted metric, rather than only the stated intrinsic local-path metric.
5. Supply the frame-to-physical-direction map and its equivariance when an application identifies Atlas physical directions with primitive orientation data. The present frame carrier and transformation law alone do not establish that identification. Similarly, specify a geometric connection quotient when connection data are included in the retained geometry.
6. An explicit numerical constitutive law, universal selector and loss-of-lock dynamics are not supplied by this repair. They must not be invented. These localized limitations do not reopen the author-adopted restricted frame scope or invalidate its existing conditional algebra.

No native source, QMO record, manuscript or historical edition was edited by this worker. The accompanying evidence JSON records exact source hashes and bounded excerpts.
