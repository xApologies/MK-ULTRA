# Which branch is occupied? A three-update test using the field

**Result.** One relative change at a single weak bridge is enough in principle to identify both dimensionless parameters of the homogeneous D2 family using delayed field observations. No absolute calibration of the bridge or the force coefficients is required for this inverse test. It needs the unperturbed comparison and an independently generated response to the changed input. The original normalized History alone is insufficient. A replay modifies the input once and subsequently evolves all six field and bridge variables. It is an alternative continuation, never a substitution into the original record.

## 1. Initial data and the invisible first update

Take phase zero with the saved indexing. Write $F=H/h$ and $R=r/u$. Number the edges from 0 through 5 with edge j joining j and $j+1$ cyclically, and take $(DF)_j=F_j-F_{j+1}$. The initial data, with each triple repeated twice, are
$$
 F^-=(1,1,-2),\quad F=(2,-1,-1),\quad R^-=(x,1,1),\quad R=(1,x,1).
$$
Using the [orbit relations](frequencies.md), the full dimensionless equations are
$$
 F^+=2F-F^--D^T\operatorname{diag}(R_j^2)DF/3,\qquad
 R_j^+=2R_j-R_j^- -R_j\left[b(DF)_j^2/9+y(R_j^2-\beta)\right].
$$
Here $b=9c_A^2 h^2/I$, $y=\nu u^2/I$, $\beta=r_*^2/u^2$, $s=x^3y$. All differences below are the altered trajectory minus the reference at the **same** time and named site. The original scale h is used in both. Only the current $R_1$ is changed, to $x(1+t)$, with both old slices and the opposite bridge unchanged. The fractional amplitude change t describes input data, never a new coefficient. If the positive amplitude is specified by its weight, $1+t=\sqrt{W'_1/W_1}$.

The current field gap there vanishes. The first field and momentum updates are identical. The bridge on that edge would ordinarily become strong, with $R_1^+=1$. Its new value q is
$$
 q=(2+y\beta)x(1+t)-1-yx^3(1+t)^3
  =1+2t-s\,t(1+t)(2+t),
$$
where $(2+y\beta)x=2+s$. All the other updated bridge values agree with the reference. For a fractional reduction $-1/2<t<0$ one always has $q>1+2t>0$. This interval just ensures an unambiguous square root. Admissibility of altered inputs remains to be checked. No intervention size is specified by the model.

## 2. Recover the instability test from the second update

The unaltered next field gap on that edge is $-3$ in the chosen units. Therefore
$$
 \delta F(1)=0,\qquad
 \delta F(2)=(0,p,-p,0,0,0),\qquad p=q^2-1.
$$
The old observation has re-entered the field one step after the bridge response. For $-1/2<t<0$ the result is the exact formula
$$
 \boxed{s=\frac{1+2t-\sqrt{1+p}}{t(1+t)(2+t)}} .
$$
The infinitesimal version is $p'(0)=4(1-s)$. A positive slope identifies the unstable smaller root. A zero slope is the unstable threshold. There $q=1-t^2(3+t)$, so a sufficiently small perturbation of either sign gives $F_2(2)=2-p>2$. A negative slope clears only the necessary stability test. A finite step must use the full formula since the sign of a single finite difference can be misleading. This threshold test is separate from the [proof of instability](instability.md).

## 3. Recover the two parameters and check the mechanism

At update two only the changed bridge can have a differing amplitude, because the first field was identical. At this time edge 0 has strength $x^2/3$ and edge 2 has strength $1/3$. The next changes at the outside sites are therefore
$$
 \delta F_0(3)=x^2p/3,\qquad \delta F_3(3)=-p/3.
$$
When $p\ne0$ this determines
$$
 \boxed{x^2=-\frac{\delta F_0(3)}{\delta F_3(3)},\qquad y=s/x^3}.
$$
The last ratio can be taken directly on unnormalized differences in H. Select the positive x on the reference branch. If $p=0$, s still follows and there is at most one nonzero t in the indicated interval that causes it. Indeed $(1+t)(2+t)$ is strictly increasing there. A different admissible reduction then suffices. Extremely small p makes inversion sensitive to error, especially at the threshold. These are exact identifiability results, with no claim of experimental resolution.

The pattern itself is testable. Opposite unperturbed sites must be unchanged through step two, the inside changes must cancel, the outside site 3 must give $-p/3$, and the inferred x must lie strictly between zero and one. Check $b>0$, the remaining orbit equations, and reproducibility under any other admitted replay. A disagreement would flag a failed premise such as a different update mechanism, a different frame, or a concurrent change elsewhere. Matching these few values would not establish uniqueness of the microscopic law.

For data that pass these tests, use [the spectral test](frequencies.md) followed by [the finite stability estimate](normal_form.md). Recovering x and y does not generate a native Persistence evaluator. The alternative replay would have to be admitted from a shared prior state with identities traceable across both continuations. If the altered continuation does not exist in the native theory, this D2 diagnostic cannot be used to identify the native branch. Feeding an assumed pair into D2 merely checks the inverse algebra.

[Symbolic replay of all coupled equations through the third field update](checks/check_replay.py)
