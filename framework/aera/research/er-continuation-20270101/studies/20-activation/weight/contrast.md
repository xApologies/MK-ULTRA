# Which change would actually identify the missing response?

## 1. Distinguish a recorded bit from a numerical effect

Use a completed event layer and the next weak edges $a$ and $a+3$ in [the order test](../occurrence/history.md). The outer-site order bit distinguishes them. Compare the activation updates **at the same cut where the input is legally readable**. The first output affected by a completed layer can be later than that layer. A rule may not look ahead. If opposing copies enter with the same activation $a_0$ and fixed common positive base $\bar w$, then for interior outputs

$$
 (w'_1-w'_2)/\bar w=(1-a_0)\Delta\Gamma^+-a_0\Delta\Gamma^-+\Delta\mathcal R .
$$

Here $\Delta$ means contact 1 minus contact 2, and $\mathcal R$ is the neighbor or reconnection term. At saturation compare the actual clipped results. With different bases compare the full products. This is a subtraction of r19 (32.184, 32.191). A differing record is insufficient if that expression vanishes or clipping merges the results. If other inputs also differ, even a positive result does not uniquely attribute the effect to order. An independently specified readout or a matched comparison is required for attribution.

## 2. A direct test using three consecutive strength readings

Suppose an independent native ledger supplies both ordered weights, the common scale and frame, and signed local fields on one admitted History. The comparison below requires a symmetric effective strength $W_j$ on each D2 edge. Verify that the two ordered products $a_{ij}\bar w_{ij}$ agree or supply an independently justified map. Never silently average. Use strong reference strength $W_H=u^2$ and the reference field unit h. Define
$$
 w=W_j/W_H,\quad R=r_j/u,\quad w=R^2,\quad g=(H_j-H_{j+1})/h,\qquad J=(R^-+R^+)/R .
$$
The quotient requires $R\ne0$. Use the verified relative signs at all three cuts. On a positive branch the R values are positive square roots. With unknown signs, test each admissible relative sign and keep every survivor consistently across overlapping triples. A common sign reversal of an entire edge is invisible.

The D2 equation gives $J=A-yw-Cg^2$, with $A=2+\nu r_*^2/I$, $y=\nu u^2/I$ and $C=c_A^2h^2/I$. Compare two sites, or two visits to the same site, in the same homogeneous law. If $g_1^2=g_2^2$ but $w_1\ne w_2$, then

$$
 \boxed{y=\frac{J_2-J_1}{w_1-w_2}.}
$$

This is a finite difference identity. No derivative, new physical gain, manipulated input or assumed propensity is needed. With an independently measured reference $x=\sqrt{W_L/W_H}$, the fixed-sign reference test uses $s=x^3 y$. Positive y requires the larger strength to have the smaller J. This can falsify the comparison even before stability testing. Failing the sign test does not rule out a different sign history. Opposite edges at an equal-gap time are a convenient pair. Varying both together can instead permit comparison with another visit.

## 3. An exact selection criterion even when gaps differ

Assume the measured positive reference obeys the same D2 law compared on candidate rows, with known $0<x<1$. Two ordinary reference rows in $(w,g^2)$ are $(1,9)$ and $(x^2,0)$, with $J=1+x,2/x$ respectively. They impose $A=2/x+yx^2$ and $9C=2/x-x-1-y(1-x^2)$. For any other interior row put
$$
 D=x^2-w+(1-x^2)g^2/9,\qquad
 N=J-2/x+(2/x-x-1)g^2/9 .
$$
Then **$N=yD$**. The coefficient system for $(A,y,C)$ using the two reference rows and the new row has determinant of magnitude $9|D|$. Thus the points on the line through the two reference rows may vary in time while leaving the parameter invisible. The original wave stays on that line at every interior row.

- If $D=0$, $N\ne0$ contradicts the law. If both vanish, that row cannot determine y.
- Any $D\ne0$ gives $y=N/D$. All informative rows must agree, with $y,C>0$. Leave subsequent data unused for an independent test. If both triples have zero gap, this reduces to the paired formula above.
- If field differences change too, checking activation variation alone is insufficient. The observable must depart from the reference line. With neither reference row independently available, use the full three-column matrix with rows $(1,-w,-g^2)$ and demand rank three and consistent right side J.
- This criterion is exact for the signed local bridge equations with fixed reference assumptions. The field recurrence, clipping, graph, native admission and stability checks remain separate. At $R=0$ use $R^+=-R^-$ instead. A near-zero D with uncertain input can be badly conditioned. Do not interpret numerical noise as recovery.

For the paired reduction of [the symmetric analysis](../symmetry/paired.md), the measured third row is $(T^2,0)$ with $0<T<x$. Its independent information is exactly $D=x^2-T^2>0$. The history-based inverse and the weight-based inverse must agree when both apply.

## 4. Reproduction

[check_contrast.py](check_contrast.py) proves the identities symbolically, verifies every interior position of the reference using symbolic x, and checks incompatible and informative symbolic rows. Its function **recover** accepts exact supplied signed readings in the order **previous R, current R, following R, current g** plus the independent reference x. It returns a candidate only if the informative rows agree. It does not certify acquisition or experimental precision. The archived Q flags are labels, not measured strengths. No numerical y is assigned.
