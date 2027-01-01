# An edge-by-edge balance for changing geometry

**Decision.** In the exploratory D1 action the bridge has its own motion and restoring potential. The term depending on both endpoints and the bridge is shared. The signed work in the changing wave balance is not generally the negative change of a stored mechanical energy. The difference can be calculated exactly, without a new coupling.

## 1. Keep the time convention explicit

Use [the ER–Time Shell report §7.1, D1–D2](https://github.com/xApologies/MK-ULTRA/blob/b64366b63976aba49dfb657ad3d87b3bd4ddfe14/api/gr-qmo/checkpoints/expanded/MKUltra_ER_TimeShell_Integration_v0_1/REPORT.md#L236-L265). The allowed graph is fixed, the weights vary, the fields and amplitudes are real, and there is no external source. Each result concerns one solution at consecutive native comparison steps. No topology change is inferred. The canonical GR QMO lines 63307–63319 treat this local replacement as exploratory.

Use **unscaled** field $H$ and bridge amplitude $r$ in this note. On one edge from i to j, put $g=H_i-H_j$, $W=r^2$ and $K=c_A^2 W$. A minus or plus superscript is the preceding or next cut. Write $d=r-r^-$ and $d^+=r^+-r$. Inertia $I>0$, restoring parameter $\nu\ge0$, reference amplitude $r_*$ and propagation coefficient $c_A$ are existing parameters. The three terms of interest in D1 are
$$
 T_{n-1}=\tfrac I2 d^2,\qquad
 U(r)=\tfrac{\nu}{4}(r^2-r_*^2)^2,\qquad
 V_{\rm int}(r,g)=\tfrac12c_A^2r^2g^2 .
$$
The first is motion of this link on the incoming interval. The second measures departure of its squared amplitude from the preferred squared amplitude. The third belongs to the interacting pair. Allocating it twice would overcount. None has been calibrated as physical joules or identified with native Persistence.

Let $F=c_A^2rg^2$ and $f=F+U'(r)$ be potential derivatives. The forces have the opposite signs. The derivative here is that of the polynomial in D1 with respect to its argument. Time remains discrete. D2 yields
$$
 I(d^+-d)=-f,\qquad
 v=\frac{d^++d}{2}=d-\frac{f}{2I},\qquad
 r^+=r-\frac f{2I}+v .
$$
All three right-hand evaluations need at most the current state and the previous signed amplitude. Use a superscript minus on f to denote a previous evaluation, never a closure propensity.

### When r measures an actual length change

The [retained network definition (N.2a–c)](https://github.com/xApologies/MK-ULTRA/blob/b64366b63976aba49dfb657ad3d87b3bd4ddfe14/framework/aera/r19/edition/chapters/N-Nature.md#L74-L105) gives length as reciprocal weight. **If** a varying allowed link uses this length convention and its actual weight is the D2 $r^2>0$, put $\ell=1/r^2$. On a common sign branch the terms above are
$$
 T_{n-1}=\tfrac I2\left(\frac1{\sqrt{\ell}}-\frac1{\sqrt{\ell^-}}\right)^2,\quad
 U=\tfrac\nu4\left(\frac1\ell-r_*^2\right)^2,\quad
 V_{\rm int}=\frac{c_A^2 g^2}{2\ell}.
$$
The graph work derived below becomes
$$
 G_n=-\frac{c_A^2}{2}\frac{\ell-\ell^-}{\ell\ell^-}g^-g.
$$
Thus a longer bridge lowers the shared potential at fixed nonzero field gap. The sign of wave work also involves the **ordered pair of gaps**. Lengthening alone fixes neither its sign nor its magnitude. In the reference, the change from strong to weak would multiply this length by $1/x^2$ while G remains zero. These are relational lengths. No calibration as a spacetime distance is supplied.

For an actual internal weight in the retained fixed-object sector, $\ell=\ell^-$ by admission. There is no length work G on that edge. The shared term can still vary with the field gap. Even a constant length cannot recover signed motion across a sign flip. A varying modal coupling on a fixed metric requires an independent identification and cannot be called a length change by assumption. These statements concern a single link. The distance between two sites also depends on alternative admitted paths.

## 2. Two exact questions about work

Multiply the bridge equation by v. The kinetic change is
$$
 T_n-T_{n-1}=\underbrace{-Fv}_{P_n}-U'(r)v .
$$
So $P_n$ is the signed work **on the bridge motion** from the interaction force under the centered difference. It is positive if the interaction contributes to that motion's kinetic gain. The spring can reinforce or oppose it. A nonzero value does not require a net kinetic gain.

The [r19 wave expression (2.7)](https://github.com/xApologies/MK-ULTRA/blob/b64366b63976aba49dfb657ad3d87b3bd4ddfe14/framework/aera/r19/edition/chapters/0002-Gravity.md#L88-L106) is invariant for fixed weights. Use the *current* weight on the outgoing interval and divide the edge cross term equally between its endpoints, as in the preceding return checkpoint. Put $V_i=(H_i^+-H_i^-)/2$. Then
$$
 E_{i,n}=\tfrac12(H_i^+-H_i)^2+\tfrac14\sum_{e\ni i}K_e g_e g_e^+,\quad
 J_{i\to j}=\tfrac12K g(V_i+V_j),
$$
$$
 E_{i,n}-E_{i,n-1}+\sum_j J_{i\to j}
 =\tfrac12\sum_{e\ni i}G_{e,n},\qquad
 \boxed{G_n=\tfrac12(K-K^-)g^-g}.
$$
This follows by multiplying the field update by $V_i$ and differencing the allocated cross terms. $G_n$ is the full edge's contribution **to the wave balance**. Positive G means the chosen wave account gains. Swapping endpoints reverses J and keeps both G and P unchanged. Reversing the order of the adjacent configurations reverses G. The [long-time note](../stability/edge_work.md) writes $W_e$ for $G_e/h^2$ in field units. That W is work, distinct from the squared bridge weight used here.

## 3. Reconcile the two calculations

The bridge part of the comparison used in the earlier nonlinear checkpoint is
$$
 B_n=U(r)+\tfrac I2 d d^+
 = U(r)-\frac{f^2}{8I}+\tfrac I2 v^2 .
$$
It is a signed discrete comparison. It need not be a nonnegative mechanical storage. Define the interval terms
$$
 T^{\rm int}_n=\tfrac12 d(F^-+F),\qquad
 Q_n=\tfrac{\nu}{4}(r+r^-)d^3,\qquad
 \Lambda_n=\tfrac12 F d^+ .
$$
The trapezoid product $T^{\rm int}$ is distinct from the kinetic T. No parameter has been assigned. The bridge equation at n and at $n-1$ gives
$$
 B_n-B_{n-1}
 = U(r)-U(r^-)-\tfrac12d(f^-+f)
 =-T^{\rm int}_n-Q_n .
$$
Here the potential difference minus the trapezoid of its derivative equals $-Q_n$ exactly for the quartic U. The two independent algebraic checks linking these terms are
$$
 P_n+T^{\rm int}_n=\Lambda_{n-1}-\Lambda_n,\qquad
 G_n-T^{\rm int}_n=-\tfrac12c_A^2d(g-g^-)(rg-r^-g^-).
$$
Thus the difference of allocation time is a boundary change. The remaining terms have the explicit form
$$
 \boxed{ G_n+(B_n-B_{n-1})=
 -\tfrac12c_A^2d(g-g^-)(rg-r^-g^-)-Q_n=:\mathcal D_n .}
$$
Equivalently $(B_n-\Lambda_n)-(B_{n-1}-\Lambda_{n-1})=P_n-Q_n$. Summing over edges recovers the earlier global defect. Splitting each B equally over its two sites gives the exact site balance with $\mathcal D/2$ in place of $G/2$. The residual is a finite-difference identity for this choice of storage. Nothing here licenses adding it as a physical source, loss, hidden particle or coupling. The model supplies no theorem that this nonlinear comparison is the unique physical energy.

**A sharp check.** If $g^-=g=0$ but one positive amplitude changes with $\nu>0$, both G and P vanish at n while $\mathcal D_n=-Q_n$ need not vanish. Even without wave interaction this choice of comparison has a defect. Conversely, the [recorded orbit](../case/direction.md) has zero G on every edge, nonzero P on strong edges, and a vanishing **sum** of defects. These are different statements.

## 4. Can some other local bridge storage cancel G exactly?

Suppose a proposed bridge-only function of three signed slices, even the entire graph's three bridge vectors, had change $-\sum_e G_{e,n}$ on an open set of D2 inputs. Allow different functions at consecutive phases. Hold $r^-,r$ fixed. The previous triple $(r^{--},r^-,r)$ depends on the preceding field only, since backward D2 gives $r^{--}=2r^- -r-f^-/I$. The current triple $(r^-,r,r^+)$ depends on the present field only. Their difference is additively separable in the two field slices. The same conclusion holds if each triple is also given its own central field.

Take the mixed rectangular difference by changing $H^-$ by a and H by b, separately and together. Every such separable difference gives zero. The actual total graph work gives
$$
 \tfrac12 a^T D^T\operatorname{diag}(K-K^-)D b ,
$$
where D takes the oriented edge differences. On the simple ring a changed edge gives a nonzero off-diagonal entry of this matrix. Choose a and b supported at its two endpoints, subtract their means if needed, and take arbitrarily small changes. This contradicts the proposed identity. The same argument works for a single changed edge. It uses no assumption about differentiability. A source restricting which pairs are admitted, a longer history, or a state containing cross-time field data can evade this test.

## 5. The exact relative account

Let $b_n-b_{n-1}=-G_n$ with one common origin for changes. This is a sum of observations. Its relation to the mechanical comparison is
$$
 b_n-b_m=B_n-B_m-\sum_{k=m+1}^n\mathcal D_k .
$$
So a relative History account that exactly balances wave work is explicitly computable from the bridge comparison **and its accumulated correction**. It cannot be inferred from $B_n$ alone. The [bounded-sum result](../stability/edge_work.md) applies on the stated tori. There, B is bounded by compactness, so each signed cumulative defect is bounded too. With that note’s indexing, $b_n$ here agrees with $h^2 b_e[n+1]$ there up to the common anchor. No absolute offset is determined. Nothing in this definition makes the account an existing input of r19.

[Symbolic checks](check_balance.py) · [Pinned locations](../sources.csv)
