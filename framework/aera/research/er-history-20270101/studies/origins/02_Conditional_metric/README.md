# aera · From a propagation cone and a density ratio to the metric

**31 December 2026 · ER200 research supplement · PUBLIC**

A propagation cone tells us how a disturbance can move. By itself it leaves a common scale undetermined. If the historical Time Shell density law measures the determinant of the same three-dimensional spatial metric, an independently calibrated reference fixes that scale. Under those conditions there is exactly one positive solution. A second result rules out two independent metric responses in a restricted scalar model.

This supplement records the derivations on pages 7–9 of the [reverse audit](aera_ER200_Reverse_Audit.pdf). It preserves frozen r19, the maintained QMO and the ER200 checkpoint. It introduces no fitted coefficient and makes no claim of a completed physical realization.

## 1. Conditional reconstruction

Compare a reference state $v$ with a state $f$ using the same calibrated clock, spatial coordinates, units, orientation and comparison of points. Let $C_f$ be the independently obtained symmetric positive-definite cone matrix and $\beta_f$ the measured shift. Write $n_f=N_f^2>0$ for the squared lapse and $\gamma_f$ for the positive-definite spatial metric. The convention of r19 (1.337) gives

$$
(\Omega+\beta_f^T k)^2=k^T C_f k,\qquad C_f=n_f\gamma_f^{-1}.
$$

Use positive densities, $r=\mu_f/\mu_v$, an independently supplied $D_v=\det\gamma_v>0$ and the dimensionless shell coefficient $\alpha$ of (4.24). Its role differs from the phase-gradient coefficient in (4.26). **The physical hypothesis** is that the determinant ratio in (4.25) applies to this same $\gamma$ on this family. Then

$$
\det\gamma_f=D_v r^{-2\alpha}.
$$

**Derivation.** The cone implies $\gamma_f=n_f C_f^{-1}$. Taking a three-dimensional determinant gives $\det\gamma_f=n_f^3/\det C_f$. Positivity selects a unique cube root, so

$$
\boxed{\displaystyle
\gamma_f=\left[D_v\,r^{-2\alpha}\det C_f\right]^{1/3}C_f^{-1}}
\qquad
n_f=\left[D_v\,r^{-2\alpha}\det C_f\right]^{1/3}.
$$

Substitution recovers both measured inputs. Three spatial dimensions determine the exponent. If the calibrated reference or the shell identification is missing, the cone still allows $(n,\gamma)\mapsto(\lambda n,\lambda\gamma)$ for every $\lambda>0$.

With the shift and a known reference metric $g_v$, the finite change in that frame is

$$
g_f=\begin{pmatrix}
-n_f+\beta_f^T\gamma_f\beta_f & (\gamma_f\beta_f)^T\\
\gamma_f\beta_f & \gamma_f
\end{pmatrix},\qquad h=g_f-g_v.
$$

The determinant used above is spatial. For a separately measured spacetime volume density $\nu=\sqrt{-\det g}$, one instead has $N=(\nu\sqrt{\det C})^{1/4}$. The two expressions agree when $\nu=N\sqrt{\det\gamma}$. No logarithm of a negative Lorentzian determinant is required.

## 2. What changes the shape

Hold $v$ and $\alpha$ fixed. Suppress the subscript $f$. Differentiating the determinant and the matrix inverse gives

$$
\delta\gamma=
\frac{\operatorname{tr}(C^{-1}\delta C)-2\alpha\,\delta\log\mu}{3}\,\gamma
-\frac{\gamma\,\delta C\,\gamma}{n}.
$$

Taking the trace against $\gamma^{-1}$ cancels the cone terms and returns $-2\alpha\,\delta\log\mu$. At fixed cone, varying the density gives a pure rescaling. A trace-free spatial change must therefore come through the cone in this construction. This is a first variation. The finite difference $h$ above retains the full dependence on the shift.

## 3. Rank bound for a fixed scalar network

Consider the periodic scalar model with connected finite quotient of $m$ sites, fixed support, both edge orientations, symmetric nonnegative finite-range weights, fixed physical displacements $d_e$, fixed wave coefficient $c_A$, fixed positive time step $T$ and a common frame. Assume that the weights and all components of the full metric $g$ are affine functions of the same parameters on an open patch. Require exact equality of the effective cone and $n\gamma^{-1}$ throughout the patch, with $n>0$ and $\gamma$ positive-definite.

**Claim.** The differential of the full metric map has rank at most one.

For every fixed $k$ the effective quadratic form is

$$
k^T C k=\frac{c_A^2}{2mT^2}
\min_{\chi}\sum_{e:i\to j}w_e\left(k\cdot d_e+\chi_j-\chi_i\right)^2 .
$$

Every trial is affine in the parameters. The pointwise minimum is concave on each segment in the patch, so $C''\preceq0$ along every line. Differentiability here follows from the assumed exact smooth metric expression.

At any interior point use a single fixed spatial basis with $\gamma(0)=I$. Along a parameter line let $\gamma(t)=I+tD$ and let $b=(g_{0i})$ be a column. Both $b$ and $g_{00}$ are affine. Since $n=-g_{00}+b^T\gamma^{-1}b$, expansion of the inverse through second order gives, at the base point,

$$
n''=2\lVert b'-Db\rVert^2,\qquad C''=n''I-2n'D+2nD^2.
$$

Take any tangent direction satisfying $n'=0$. Concavity and symmetry of $D$ imply

$$
0\succeq C''=2\lVert b'-Db\rVert^2 I+2nD^2\succeq0.
$$

Both terms must vanish. Then $D=0$, $b'=0$ and $g_{00}'=0$. Thus $\ker(dn)\subseteq\ker(dg)$. Since $n$ is scalar, $\operatorname{rank}(dg)\leq1$.

This restricts the specified jointly affine scalar model. It leaves nonlinear dependence, changing geometry or clock, coupled modes and purely first-order agreement to separate tests. It does not exclude two physical graviton polarizations in general.

## 4. What remains to be established

The same admitted ER History must produce the calibrated cone and shell reading. Show that the Time Shell determinant in (4.25) really measures the spatial block above. Compare the resulting $h$ with the actual installed response, including changes in basis, gains, shift, feedback and independently supplied sources. Two admissible states indistinguishable to the authorized reader must require equal outputs modulo the permitted gauge. A counterexample would rule out that reader.

The derivation supplies a target for this test. It does not establish an operative P1 read, a common physical quantum family, a soft-graviton limit, or a positive physical pole residue. The historical amended 35/35 is retained with its stated scope.

## Reproduction and sources

- [13-page audit](aera_ER200_Reverse_Audit.pdf), [35-question register](aera_Graviton_Audit_35.csv) and the original checklist in this directory. The two supplied checklist copies had identical bytes.
- [r19 §4.10, equations (4.24)–(4.26)](https://github.com/xApologies/MK-ULTRA/blob/e0f122e8ec0455d3c88760ef0ca9913a1984c966/framework/aera/r19/edition/chapters/0004-DarkMatter.md#L360-L452) and [the periodic cell and cone calculations in §§3–4](https://github.com/xApologies/MK-ULTRA/blob/e0f122e8ec0455d3c88760ef0ca9913a1984c966/framework/aera/research/reverse-audit-r19/derivations.md).
- [Roadmap](https://github.com/xApologies/MK-ULTRA/blob/e0f122e8ec0455d3c88760ef0ca9913a1984c966/framework/gravity-and-er-foam/AERA_r19_ER120_20261229/ROADMAP.pdf) and [ER200 decision](https://github.com/xApologies/MK-ULTRA/blob/e0f122e8ec0455d3c88760ef0ca9913a1984c966/framework/gravity-and-er-foam/AERA_r19_ER200_20261230/studies/ER200/ER200_decision.md).

Use Python 3.12 and SymPy 1.14.0 with assertions enabled in a clean environment. Run from this directory.

```sh
python -I -B aera_ER200_reverse_checks.py
python -I -B check_metric.py
```

The original controls exercise finite and symbolic examples. The additional checks cover a non-diagonal cone, a noncommuting variation, a nonzero shift, and the second-order identity for a general symmetric three-dimensional variation. The rank implication follows analytically above. The examples introduce no measured inputs. [Expected output](checks.txt) records the two runs without any external data.
