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
