# Configuration admissibility from the recovered path algebra

This is a newly supplied derivation from recovered premises, with explicit realization hypotheses. It does not establish that the missing realization correspondence exists in the intended native model. Parameterized native families are acceptable; a universal numerical implementation is not a prerequisite for mathematical completion.

## Sources and distinctions

The original MK43U AERA Phase I–III Master Copy Full, physical page 9, SHA-256 5478f6d94bd7cb49b08900c185db35da023e3bdcd3973b842dbc26277e92f87e, supplies
\[
A_{ij}=\alpha_{ij}\theta_{ij}\gamma_{ij},\quad
A(P)=\prod_{e\in P}A(e),\quad \sum_jA_{ij}=1.
\]
Here \(\alpha_{ij}\in[0,1]\), \(\gamma_{ij}\in\{0,1\}\), and \(\theta_{ij}\) is orientation admissibility with no supplied range or formula. Allowed transitions have \(A_{ij}>0\); forbidden transitions have \(A_{ij}=0\). The derivation below explicitly selects the finite, real, nonnegative, row-normalized sector. In that sector \(0\le A_{ij}\le1\), but there is no separate conclusion that \(\theta_{ij}\in[0,1]\).

Atlas v8 FORMAL/64 reads the composition law as powers of \(T_A\). Thus
\[
(A^{m+n})_{ik}=\sum_j(A^m)_{ij}(A^n)_{jk},
\]
with step counts distinguished. This does not assert \(A^2=A\) for a one-step matrix.

Atlas FORMAL/50, /52 and /65 define
\[
\mathcal U_1=\{c:\operatorname{Adm}(c)=1,\ \ell(c)=1\},
\]
with typed Bandwidth-generator actions preserving the active constraints. FORMAL/52 permits tuple-valued weights and explicitly makes scalarization task-specific. FORMAL/65 labels \(A_U\) a typed lift target, distinct from primitive \(A_{ij}\). S33 permits different operator histories with the same endpoint operator but different history/holonomy.

The original native Unit-String smooth/geodesic branch remains intact. General finite/recursive Atlas configurations are not thereby identified with smooth geodesics. The complex interaction kernel \(K=\sum_PA(P)e^{i\Omega(P)}\), its modulus squared, and the component update \(U_A\) are not the configuration kernel \(A_U\). No new Born rule, selector or scalarization is inferred.

## Realization data and admitted family

Let \(S\) be a finite or countable primitive state carrier with the selected scalar kernel \(A\). Fix a declared sector of \(\mathcal U_1\). For each starting configuration \(c\), require:

1. A source-supported primitive realization and initialization law \(\mu_c(i)\ge0\), \(\sum_i\mu_c(i)=1\), on its declared primitive fiber. A fixed state is the special case of a source-defined point mass. No uniform distribution, terminal-point selection or representative choice is inferred.
2. A family \(\mathcal R_c\) of disjoint primitive realization events representing one declared configuration step. A finite primitive path \(P=(i_0,\ldots,i_n)\) has weight
   \[
   w_c(P)=\mu_c(i_0)\prod_{k=0}^{n-1}A_{i_ki_{k+1}}.
   \]
   A prefix-free family of state-path cylinders is a sufficient mathematical event model. Event identity and its source interpretation must be established, not inferred from unique string labels.
3. A source-supported assembly \(F_c(P)\in\mathcal U_1\), with a typed generator witness for \(c\to F_c(P)\). A primitive endpoint state is not automatically a configuration. A generator word is not automatically one allowed generator step.
4. The sector's bandwidth, chirality/orientation, topology, normalization and persistence/identity conditions. Let \(I_c(P)\in\{0,1\}\) denote their conjunction. These may be abstract source predicates; no universal numerical algorithm is demanded.

Different histories cannot be merged merely because they have the same endpoint. Conversely, repeated presentations of one event cannot each receive its full weight. If distinct native histories project to one scalar state-path event, a source-defined subdivision of that event's mass or a richer primitive carrier is required. Neither counting each presentation nor silently discarding it resolves that missing correspondence.

The input family is deliberately conditional on this structural realization. An arbitrary numerical choice of \(A\), \(\mu\) or generator does not establish native correspondence. The mathematical obstruction is missing source linkage and aggregation, not the absence of numerical values or a universal enumerator.

## AU-P1 — Disjoint path mass

For a finite prefix-free family, choose its largest path length \(N\). Extend each shorter path to all length-\(N\) paths. Its extension weights sum to its original weight by the row-normalization of \(A\). Prefix-free paths have disjoint extension sets; therefore
\[
0\le\sum_{P\in\mathcal R_c}w_c(P)\le\sum_i\mu_c(i)=1.
\]
For a countable prefix-free family, every finite partial sum satisfies the same bound. Monotone convergence gives the countable result.

A path and its proper extension are overlapping cylinder events. Summing all finite horizons instead gives total mass \(\sum_{n\ge0}1\), not a one-step normalization. A source-specified event/stopping rule is essential. The formal weight of an empty word does not establish a positive configuration self-loop.

Recursive configurations also do not automatically provide finite realization events. All finite factors may be positive while an infinite product vanishes. The required event measure, stopping rule and assembly must be specified for any such extension.

## AU-P2 — The induced normalized kernel

Partition accepted events by their assembled target:
\[
W(c,d)=\sum_{\substack{P\in\mathcal R_c\\F_c(P)=d}}I_c(P)w_c(P),
\qquad Z(c)=\sum_dW(c,d).
\]
On \(D=\{c:0<Z(c)<\infty\}\), define
\[
\boxed{A_U(c,d)=\frac{W(c,d)}{Z(c)}}.
\]
In the disjoint normalized-event model, \(Z(c)\le1\) by AU-P1. More general source-defined weighted-event models must establish finite positive \(Z\) directly rather than inheriting this bound.

Every summand is nonnegative. The target fibers partition accepted events, so nonnegative-sum rearrangement yields
\[
\sum_dA_U(c,d)=Z(c)^{-1}\sum_dW(c,d)=1.
\]
The construction preserves relative raw target weights. Among rows obtained by one common positive rescaling, normalization is unique: \(b(c,d)=k(c)W(c,d)\) and \(\sum_db(c,d)=1\) force \(k(c)=Z(c)^{-1}\).

This is the declared conditional prescription of retaining the relative primitive-event weights while conditioning on accepted events. Row conservation alone does not select this prescription among all possible task-specific scalarizations. It is not proof that the unfiltered primitive law already preserves the sector. Uniqueness holds given the realization and conditioning prescription, not independently of them.

A nonempty generator-successor set alone does not establish \(Z>0\): it must have a positive-weight accepted primitive realization. If \(Z=0\), the normalized row is undefined. No self-loop, uniform row, floor or convenient transition is inserted.

## AU-P3 — Operators and their domains

For bounded real or complex \(f\) on \(\mathcal U_1\),
\[
(T_Uf)(c)=\sum_dA_U(c,d)f(d),\quad c\in D.
\]
Since
\[
\sum_d|A_U(c,d)f(d)|\le\|f\|_\infty,
\]
the series is absolutely convergent and \(T_U:\ell^\infty(\mathcal U_1)\to\ell^\infty(D)\) is linear, positive on real nonnegative functions and contractive. It preserves the constant function on \(D\).

To iterate it as an evolution, require a declared successor-closed \(\mathcal C\subseteq D\):
\[
A_U(c,\mathcal C)=1\quad(c\in\mathcal C).
\]
Then \(T_U\) is an endomorphism of \(\ell^\infty(\mathcal C)\), and
\[
L_U=I-T_U,\quad L_U1=0,\quad \|L_U\|_{\infty\to\infty}\le2.
\]
Without this closure the partial-row construction is not an evolution on all \(\mathcal U_1\).

These are bounded-function results only. They do not establish unitarity, self-adjointness, detailed balance, physical energy conservation or global stability. Those require separate measure, symmetry and dynamics.

## AU-P4 — Representative independence

For two admissible microscopic realizations \(r,r'\) of the same configuration, write raw target masses \(W_r(d)\) and positive totals \(Z_r\). A normalized law independent of the representative exists exactly when
\[
\frac{W_r(d)}{Z_r}=\frac{W_{r'}(d)}{Z_{r'}}\quad\text{for every }d.
\]
Necessity follows by evaluating any common law at each target; sufficiency follows by taking the common row.

For a finite or countably supported source-supplied nonnegative normalized mixing law \(\nu_c(r)\), with \(0<\sum_r\nu_c(r)Z_r<\infty\), conditioning the mixture gives
\[
A_U^\nu(c,d)=
\frac{\sum_r\nu_c(r)W_r(d)}
     {\sum_r\nu_c(r)Z_r}.
\]
If the normalized rows agree, their common factor can be taken outside the sum, proving independence of \(\nu_c\). If they differ, choosing \(\nu_c\) changes the law. A convenient uniform average cannot supply missing native initialization.

After filtering, equality of normalized block sums is the necessary criterion; equality of raw block sums is stronger when \(Z_r\) varies. In the unfiltered case \(Z_r=1\), a source-defined quotient \(\pi:S\to\mathcal C\) obeys the usual condition
\[
\sum_{\pi(j)=d}A_{ij}
\quad\text{independent of }i\in\pi^{-1}(c).
\]
This proves a criterion; it does not recover the missing native quotient map.

## AU-P5 — Restricted Helicon quotient

Assume a Helicon-compatible sector is successor-closed and is partitioned by its declared disjoint nonempty classes \(C_a\). If
\[
q_{ab}=\sum_{d\in C_b}A_U(c,d)
\]
is independent of \(c\in C_a\), then \(\sum_bq_{ab}=1\). Define \(T_H^Qh(a)=\sum_bq_{ab}h(b)\) and \(Qh(c)=h(a)\) on \(C_a\). Directly,
\[
(T_UQh)(c)=\sum_b\sum_{d\in C_b}A_U(c,d)h(b)
=\sum_bq_{ab}h(b)=(QT_H^Qh)(c).
\]
Thus \(T_UQ=QT_H^Q\) and \(L_UQ=QL_H^Q\). A nonzero quotient eigenfunction whose lift belongs to the declared function space lifts with the corresponding eigenvalue.

If mass escapes the covered classes, the restricted rows need not sum to one. Renormalizing them defines a separately conditioned kernel. If block sums depend on the representative, the quotient is not defined by the displayed formula.

The proof supplies Atlas/66's conclusion once its configuration-lift, closure and equitability hypotheses hold. It does not identify historical \(L_H\) with \(L_H^Q\), certify native realization of the hypotheses, or close the pending operator correspondence.

## AU-P6 — Composition boundary

Primitive fixed-length products obey \(A^{m+n}=A^mA^n\). Iterating the completed configuration kernel is also mathematically defined on a successor-closed sector. Identifying that iteration with direct multi-step primitive recovery additionally needs compatible concatenation, an unambiguous intermediate cut/assembly, and a source-supported conditional-state or renewal law.

Filtering and renormalizing each step is generally different from conditioning only on a final endpoint after several primitive steps. Normalization alone does not prove their equivalence. Return paths, overlapping cuts and untracked history require explicit source treatment.

## Disposition

Completed: a conditional path-induced family with normalization, finite/countable convergence, operator-domain and contraction proofs, representative-independence criterion and restricted quotient proof.

Still needed for the intended native family: the verified link from primitive histories to a declared configuration action/valuation, its initialization and history-sensitive event-weight aggregation, and proof of positive accepted mass and sector closure. Abstract or parameterized source definitions can supply these; unique numerical choices are not required.

The original primitive source is now recovered. The remaining obstacle is not an unavailable Phase II paper: it is that the recovered text does not supply the required primitive-to-configuration correspondence. No global mathematical nonexistence is claimed.
