# Current corridor-dependent geometry

The author specifies both regimes. Intent, conditional proof and native instance verification are distinct.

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


# Changing organizational geometry: source recovery and scoped integration

This is a bounded source review for the upstream T0–T3 sector. It neither modifies the maintained registry nor supplies a new physical update law. The author now permits changing geometry upstream and requires a retained local geometry after successful locking. That scope decision is new authority; the source constructions and the mathematical consequences below retain their separate status.

## Recovered carriers and successor data

The Phase I–III master distinguishes a substrate state from its admissibility geometry. Its primitive site data are

\[
s_i=(\chi_i,\rho_i,\sigma_i,A_i),\qquad
\chi_i\in\mathcal C_0,\quad \rho_i\in SO(3),\quad
\sigma_i\in\mathbb Z,\quad A_i\in\{0,1\},
\]

with the stated possibility of a later orientation embedding group. The integer \(\sigma_i\) is the source's layer/depth index; it is not a topology variable. Topology admissibility belongs to separate compatibility conditions. The global state is the indexed family of these data. Compatibility determines the graph:

\[
G(\mathbf s)=(\{s_i\}_{i\in I},E(\mathbf s)),\qquad
(i,j)\in E(\mathbf s)
\Longleftrightarrow \mathcal A(s_i,s_j,\rho_{ij})=1.
\]

Here \(\mathcal A\) denotes the source's Boolean compatibility predicate, written with a distinct type from its activation flag \(A_i\), normalized transition weights \(A_{ij}\), and configuration kernel \(A_U\). This typographical distinction does not change any predicate. The source explicitly describes orientation-generated adjacency and supplies the conditional seed composition \(C_a\mathbin{\cdot_\rho}C_b=C_c\) when the corresponding Boolean compatibility is one. It does not evaluate that predicate for every composite.

The source's geometric expression has local form

\[
s_i^+=U_i(s_i,N(s_i)),\qquad
U=(U_\chi,U_\rho,U_\sigma,U_A).
\]

Once an actual admitted event supplies its updated site and relative-orientation data, the successor graph is therefore assembled by reevaluating the same compatibility predicate:

\[
E^+=\{(i,j):\mathcal A(s_i^+,s_j^+,\rho_{ij}^+)=1\},
\qquad G^+=(\{s_i^+\}_{i\in I},E^+).
\]

This last formula is a direct consequence of the defining graph rule, not a recovered evaluation of \(U_i\). It shows exactly where genuine incidence change enters. The declaration of \(U_i\) alone does not determine \(s_i^+\), \(\rho_{ij}^+\), or an update schedule. No identity \(\rho_{ij}=\rho_j\rho_i^{-1}\) is imposed unless the particular source sector supplies it. A source event may preserve incidence; permitting change does not require every event to alter it.

The current Mass source separately makes ER metric data explicit:

\[
G_{\rm ER}=(V_{\rm ER},A_{\rm ER},W,\ell_{\rm edge},d_{\rm ER}),
\qquad W(i,j)=W(j,i)>0,
\]
\[
\ell_{\rm edge}(i,j)=\frac1{W(i,j)},\qquad
d_{\rm ER}(i,j)=\inf_{P:i\rightsquigarrow j}\sum_{e\in P}\ell_{\rm edge}(e).
\]

The source requires the induced distance to be a metric on every relevant connected component. The subscript on \(\ell_{\rm edge}\) distinguishes the edge-length function from the Unit-String intrinsic valuation; no equality of those distinct constructions is presumed. For a supplied updated adjacency and strength, successor lengths and distances must be recomputed from the same formulas. Neither a constant sum of edge lengths nor unchanged occupied-slot count proves equality of the full metric. Conversely, a changed redundant edge weight need not change a shortest distance: the actual path infimum, rather than a blanket claim, decides. It still changes the full retained geometric tuple when that tuple includes \(W\); unchanged shortest distances alone do not preserve that stronger declaration.

## A recovered non-gauge partial mechanism

Phase IV.A Test 1 supplies more than an unnamed update. Its historical continuity/chirality family is

\[
a_{ij}=\tfrac12\bigl(1+\chi_i\chi_j\cos\theta_{ij}\bigr),\qquad
\Phi_{ij}=\kappa a_{ij}(C_j-C_i),
\]
\[
C_i^+=C_i+\sum_j\Phi_{ij},\qquad
S_i=\sum_j a_{ij}|C_j-C_i|,\qquad
f_i=\mathbf1_{\{S_i>S_c\}},\quad
\chi_i^+=(-1)^{f_i}\chi_i.
\]

In this historical branch, \(\chi_i\in\{-1,+1\}\) is scalar chirality and \(\theta_{ij}\in\mathbb R\) is the orientation mismatch angle. The lowercase \(a\) preserves the exact source formula while distinguishing this historical affinity from the separately normalized Phase II kernel and current ER relational strength. The source's own interpretation calls this a first propagation baseline, not yet a Helicon or a knot. The declared parameters remain parameters; no convenient value, calibration or random update schedule is selected.

For the component update in which the source orientation mismatch data are held fixed and the displayed stress is evaluated on the specified incoming state, substitution gives

\[
a_{ij}^+=\tfrac12\bigl(1+(-1)^{f_i+f_j}
\chi_i\chi_j\cos\theta_{ij}\bigr)
=\begin{cases}
a_{ij},&f_i+f_j\text{ even},\\
1-a_{ij},&f_i+f_j\text{ odd}.
\end{cases}
\]

This is an exact newly stated algebraic consequence of the recovered family. A one-endpoint flip changes the weighted compatibility except at \(a_{ij}=1/2\); two endpoint flips preserve it. An incoming value zero becomes one, and one becomes zero, in the odd-parity case. Thus the positive support of this affinity can change, not merely its plotted embedding or coordinate frame. The statement is conditional on the actual threshold pattern produced by the state. It does not prove that every admitted state produces a one-endpoint flip.

Fixed orientation during this component calculation is explicit. A simultaneous old-state evaluation and a sequence of local reevaluations are different schedules; the displayed parity result applies to the specified before/after endpoint flips in either case, but does not identify their resulting trajectories. No orientation evolution or complete update schedule is recovered from Test 1. Its \(a_{ij}\) is not generally row-normalized, is not automatically the Boolean compatibility predicate, and has not been identified with the metric-defining \(W(i,j)\). Consequently the genuine affinity change does not by itself establish a current Unit-String or ER-metric successor.

On a finite closed symmetric interaction graph with one common \(\kappa\) and simultaneous incoming-state fluxes, pairing each edge with its reverse yields

\[
\sum_i(C_i^+-C_i)
=\kappa\sum_{\{i,j\}}a_{ij}
\bigl[(C_j-C_i)+(C_i-C_j)\bigr]=0.
\]

This continuity conservation does not identify \(\sum_iC_i\) with intrinsic Unit-String valuation. It therefore cannot be used as a proof that a geometry-changing successor has valuation one. If nonnegative continuity is required, the separate sufficient averaging condition \(0\le\kappa\sum_{j\ne i}a_{ij}\le1\) must hold at each relevant update; conservation alone is not that condition. These are conditional mathematical consequences, not newly executed historical experiments or a universal native dynamics.

## Configuration geometry and the remaining assembly

The Atlas defines

\[
\mathcal U_1=\{c:\operatorname{Adm}(c)=1,\ \ell(c)=1\},\qquad
\widehat c=((p_0,d_0),\ldots,(p_n,d_n)).
\]

An admitted typed Bandwidth generator may transform \(c\) to \(d\) while preserving the required intrinsic valuation and chirality, topology and persistence conditions. The configuration graph records such generators; its edge weight can be a tuple of compatibility, witness, holonomy, persistence and cost information. A tuple is not automatically a scalar probability or an ER metric weight.

For declared direction transport \(P_i\), Atlas finite-turning geometry defines

\[
\delta_i=\operatorname{Dist}_{\rm Dir}\bigl(d_{i+1},P_i(d_i)\bigr).
\]

This is a way to compare an assembled successor's direction data, not a formula that produces the successor. The optional score \(\sum_iw_i\delta_i^2\) and the generic \(\operatorname{ArgOpt}\) expressly leave the choice of admissible ordering to the local theory. They do not authorize new minimizing weights or a selector. Likewise the mode-conditioned relation in Atlas 69 restricts an allowed update by a compatible Helicon mode; it deliberately does not identify the spectral and update operators.

The maintained smooth geodesic branch supplies \(\nabla_{\dot\gamma}\dot\gamma=0\) and its intrinsic measure. It does not supply a law evolving the metric, path or connection from a primitive chirality event. Preserving the geodesic definition does not complete the different changing-configuration problem.

The exact remaining interface is a source-supported assembly taking a primitive event/history and the retained incoming configuration to its new addresses, local directions, incidence/connection data and metric-defining strengths, with proof of the required \(\ell=1\) and other admission constraints. Source realization of a typed Bandwidth generator, plus the inherited event weights and full history, must be established on that assembled carrier. The accepted conditional lift already explains how to transport genuinely supplied event weights; it does not supply the missing geometric assembly and must not be rewritten to hide that gap.

## Suggested reader-facing integration

The upstream corridors admit reorganization of the native compatibility geometry. Their maps amplify chirality admissibility, route adjacency and reinforce propagation before a localized lock is selected. A geometric change must be distinguished from a frame change: an admitted change of compatibility incidence or metric-defining relational strength alters the data from which native geometry is assembled, whereas an internal re-expression on a retained path need not alter intrinsic geometry at all. The author’s regime assignment permits the former upstream; it does not require every admitted event to change every geometric component.

The native state rule determines successor adjacency by reevaluating compatibility on the actual updated states and orientations. Its operator components must therefore be supplied before a particular transition is evaluated. A historical continuity-driven chirality family provides one explicit partial action on weighted compatibility, with the parity relation derived above. It remains a partial action: the correspondence from that affinity to the current metric strengths and normalized Unit-String successor is still required. This limitation does not erase the upstream regime or convert it into fixed geometry. It identifies the outstanding construction precisely, while the recovered conditional internal-frame sector remains available after a successfully admitted lock.

## Dispositions and integration boundaries

1. **Author-directed, settled scope:** T0–T3 permits genuine changing organization; no requirement of nonidentity change at every step.
2. **Recovered source definitions:** primitive chirality state carrier, compatibility graph, named local update components, current Mass ER data, T0–T3 map roles, normalized Unit-String class and typed configuration graph.
3. **New source-supported derivations:** conditional successor compatibility reconstruction; Test 1 flip-parity affinity identity; the scoped pairwise continuity cancellation. No source parameters were invented.
4. **Recovered partial non-gauge mechanism:** Test 1 changes actual weighted compatibility under its declared conditions. Its historical provenance and incomplete orientation/scheduling data remain explicit.
5. **Not established:** a complete source-defined changing Unit-String assembly; identification of affinity, normalized transition weights, ER relational strength or intrinsic valuation; a numerical rule for the current T-stage maps; realized native/physical existence of every needed condition.
6. **Preserve:** accepted configuration lift and primitive weights, full ordered histories, native geodesic branch, legitimate fixed-sector frame construction, current gravity and Helicon qualifications. No unrelated source audit or registry change performed by this worker.

Exact source paths, original/member hashes, line blocks and verification status are in `CHANGING_GEOMETRY_EVIDENCE.json`.
