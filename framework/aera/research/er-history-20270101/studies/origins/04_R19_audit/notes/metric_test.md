# Can different Histories leave different shear?

**A calculation for this review, 31 December 2026.** This note extends the conditional metric reconstruction. It is a test for a proposed realization. No new physical axiom, fitted number or change to frozen r19 is proposed. ER200 remains the named checkpoint.

## 1. What would have to agree

Use a fixed chart, comparison of points, time unit, positive reference spatial determinant $D_v$ and fixed shell exponent $\alpha$. Let $r=\mu_f/\mu_v>0$, $n=N^2>0$, and let the symmetric positive matrix $C$ describe the measured propagation cone $(\Omega+\beta^T k)^2=k^T C k$. Assume r19 (4.25) measures the same spatial metric that occurs in the cone. This identification is the substantive hypothesis. It is not a consequence of taking a determinant. Write $D=D_v r^{-2\alpha}$. Then
$$
 n=(D\det C)^{1/3},\qquad \gamma=nC^{-1},\qquad
 g=\begin{pmatrix}-n+\beta^T\gamma\beta &(\gamma\beta)^T\\\gamma\beta&\gamma\end{pmatrix},\qquad h=g_f-g_v.
$$
The cone fixes $n\gamma^{-1}$, hence $\det\gamma=n^3/\det C$. Positivity supplies the unique cube root. A spacetime density $\sqrt{-\det g}$ would require the different fourth-root calculation in the repository. Use $\alpha$ from (4.24), distinct from the phase coefficient of (4.26).

For an independent Time Shell output $g_S$, extract $\gamma_S$, $\beta_S=\gamma_S^{-1}(g_S)_{i0}$, $n_S=\beta_S^T\gamma_S\beta_S-(g_S)_{00}$. In an aligned representative with positive spatial block and lapse the following tests together are necessary and sufficient for equality of the two reconstructions.
$$
 n_S\gamma_S^{-1}-C=0,\qquad
 \log(\det\gamma_S/D_v)+2\alpha\log r=0,\qquad \beta_S-\beta=0.
$$
Sufficiency follows by the same cube root and block formula. A TT comparison alone misses the shift, scale and longitudinal sectors. An unknown shift leaves a family of spacetime metrics. A reader who reconstructs $n$ from $C,r$ and feeds it back as evidence has only checked an identity.

## 2. A finite test with three actual states

Consider the fixed-geometry, connected periodic scalar graph of the repository reverse audit §§3–5. Keep cell, displacements, support, time step $T$, wave coefficient $c_A$ and frame fixed. For both edge orientations the homogenized cone is
$$
 k^TC(w)k=\frac{c_A^2}{2mT^2}\min_\chi \sum_{e:i\to j} w_e(k\cdot d_e+\chi_j-\chi_i)^2 .
$$
Take three admitted positive-cone states $-,0,+$ whose actual weights satisfy $w_0=(w_-+w_+)/2$. This requires no curve through the states. The minimum of an average is at least the average of the minima. Thus $C_0\succeq (C_-+C_+)/2$ in quadratic-form order. This is already a direct test.

For each state evaluate the independent clock and shell readings. In common units define
$$
 f=3\log(n/n_v)+2\alpha\log r=\log(\det C/\det C_v),
$$
where the calibrated reference obeys the same reconstruction. Let $\lambda_i$ be the eigenvalues of $C_-^{-1/2}C_+C_-^{-1/2}$. Then
$$
 \boxed{ f_0-\tfrac12(f_-+f_+)\ \ge\ \sum_{i=1}^3\log\cosh\left(\tfrac12\log\lambda_i\right)\ \ge\ 0.}
$$
**Proof.** The determinant is monotone on positive matrices in this order. Conjugation by the inverse square root of the smaller matrix gives eigenvalues at least one. Divide the determinant of the arithmetic mean by the geometric mean of the two determinants. Each eigenvalue contributes $(1+\lambda_i)/(2\sqrt{\lambda_i})$, precisely the displayed hyperbolic cosine. Taking logarithms proves the bound. A negative slack contradicts the listed hypotheses jointly.

**Consequence.** If the independent readings make $f$ equal in the three states, each $\lambda_i=1$, so the endpoint cones agree. The midpoint dominates their common value and has the same determinant, hence it too is equal. This even holds when only the log midpoint relation is exact. Constant $f$ fixes $C$ on any admitted affine segment. Constant $n,r$ additionally fix $\gamma$. A varied shift can still change $g$. The full metric need never be affine. The old jointly affine rank result and this test use different assumptions.

## 3. A concrete test on the ER200 square

Follow the orientation of ER200 §5. One increment is $1/7$. The tuple is $(s,t,b_0,b_1)$. A transfers $s\to t$, Y transfers $t\to b_0$, X transfers $s\to b_1$, B transfers $b_1\to b_0$. Take the earlier comparison starting at $(5,5,2,2)/7$ and run two blocks. Entries below are numerators.

| Sequence | After step 1 | After step 2 | After step 3 | After step 4 | Total in order A,B,X,Y |
|---|---|---|---|---|---|
| AYAY | 4,6,2,2 | 4,5,3,2 | 3,6,3,2 | 3,5,4,2 | 2,0,0,2 |
| AYXB | 4,6,2,2 | 4,5,3,2 | 3,5,3,3 | 3,5,4,2 | 1,1,1,1 |
| XBXB | 4,5,2,3 | 4,5,3,2 | 3,5,3,3 | 3,5,4,2 | 0,2,2,0 |
| XBAY | 4,5,2,3 | 4,5,3,2 | 3,6,3,2 | 3,5,4,2 | 1,1,1,1 |

All four conserve the sum and respect slot capacity in the complete comparison. They do not prove that P1 admits these Histories. That requires legal moves from the same prefix, both resident certificates, the receiving state, recorded order, and access by the actual reader. No idle event or half-step has been added.

The middle total is exactly the average of the two extreme totals, with neighboring difference $z=(1,-1,-1,1)$ before division by seven. **If** installed weights depend affinely on the totals, and the clock and shell density depend only on the common endpoint, all three cones and spatial metrics must agree. A hidden circulation in the weights then cannot supply a missing spatial shear. This is stronger than losing the circulation by failing to record it. The alternative middle route tests order sensitivity even at identical totals. If histories are admissible and the two middle routes produce different weights, the totals-only hypothesis fails. If a route is inadmissible, record its rejection and restrict the test. A native read might retain order, affect geometry or time, or be nonlinear. Each possibility makes a different prediction for the first step at which the comparison breaks.

## 4. Differential test and number of independent responses

On a twice differentiable affine weight family let $K=C^{-1/2}C'C^{-1/2}$ along a parameter line. The cone is matrix concave and
$$
 -f''=\operatorname{tr}(K^2)-\operatorname{tr}(C^{-1}C'')\ \ge\ \|K\|_F^2,
 \qquad \|K_{\rm TF}\|_F^2\le -f''-(f')^2/3.
$$
In a spatial orthonormal frame the trace-free part of $\gamma^{-1/2}\gamma'\gamma^{-1/2}$ is $-K_{\rm TF}$ by differentiating $\gamma=n C^{-1}$. TT projection cannot increase its norm. This bounds any spatial shear by second derivatives of independent clock and density readings, even when the first derivatives vanish.

In several real controls the quadratic form $-\nabla^2 f$ dominates the Gram form of $dC$ in this norm. Its kernel is contained in $\ker dC$. A fixed local response that must span both TT components on every screen therefore requires $\operatorname{rank}(-\nabla^2 f)\ge4$. For proof, let $V$ be the image of the trace-free metric differential in the five-dimensional space of real trace-free symmetric matrices. If $\dim V\le3$, its orthogonal complement contains independent $X,Y$. The determinant on $X\cos t+Y\sin t$ changes sign at antipodes or already has a zero. A nonzero singular matrix in this complement is itself TT along a null direction. That component is inaccessible. This is the screen argument of the repository §5, here applied to a bound on the clock and density response. The test uses the same local family at one base point for all directions. It does not count polarizations at one fixed momentum. A scalar function can have a full-rank Hessian.

## 5. An exact control that saturates the bound

Use the Science01 normalized 18-link cell from the earlier §3, axial $1/3$ and face-diagonal $1/6$, with fixed units chosen so $C_v=I$. Add $+u,-u$ to the x and y axial weights and $+v/2,-v/2$ to the two xy diagonals. The degree stays 4. For $|u|,|v|<1/3$ all weights are positive. The normalized second moment is
$$
 C=\begin{pmatrix}1+u&v&0\\v&1-u&0\\0&0&1\end{pmatrix},\qquad \det C=1-u^2-v^2.
$$
For fixed $n=1,D_v=1$ an exact match **requires** $r=(1-u^2-v^2)^{1/(2\alpha)}$ if $\alpha\ne0$. When $\alpha=0$ no nonzero perturbation here is compatible with fixed lapse. At the origin the two first derivatives of $\gamma=C^{-1}$ are the negative plus and cross matrices along z. Yet both first derivatives of the density vanish. The required negative Hessian of $f$ is $2I_2$ there. For $u=\pm1/5$, $v=0$ and the central state, the midpoint gap on each side of the bound is $\log(25/24)$. Fixing both the clock and density would give zero on the left and fail this test.

This control prescribes no physical density. It specifies what an independent density computation must return. The parameters are test coordinates, not inferred couplings. Varying two weights of a scalar family creates two responses across backgrounds. It does not create two propagating quantum modes of one background. The fixed-offset assumption also needs independent justification if lengths in U0 change with strength.

**Source trail.** ER200 metric supplement §§1–4, reverse audit derivations §§3–5, ER200 decision §§4–6, r19 (1.337), (4.24–26), (17.22a), (34.1930), (34.1944–48), (34.2075). New here are the finite determinant test, its differential form, and the doubled square as a diagnostic. No physical instance is inferred from the calculation.
