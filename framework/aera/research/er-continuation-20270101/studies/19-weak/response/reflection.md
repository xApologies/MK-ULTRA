# A finite field test with no adjustable gain

**Purpose.** A second way to distinguish the signed branches uses no direct change to a bridge. Its magnitude follows from zero modal work on a specified direction. This is a diagnostic in the response-probe interpretation of r19 Gravity (2.3). The native unforced law does not authorize inserting a drive, and an actual native realization of the response has not been established.

## 1. Reflect the field and leave the bridges alone

Use the phase-zero labels in [the record](../input/joint_history.csv). Each triple below is repeated twice. In units of h the previous, present and future reference field values are
$$
 F_{-1}=(1,1,-2),\qquad F_0=(2,-1,-1),\qquad F_1=(1,-2,1).
$$
The differences along weak edges at the present cut vanish. The only direction supported on the two weak pairs with equal opposite perturbations and zero sum on each pair is a multiple of $v=(0,1,-1)$ repeated twice. Add an impulse $h\alpha v$ to the field equation at cut zero. Keep both bridge inputs and the incoming fields unchanged. The modal work of this impulse is its inner product with the centered field velocity, as follows by subtracting adjacent interval energies. In units of $h^2$ it equals
$$
 \tfrac12\alpha v^T(F_1+\alpha v-F_{-1})=2\alpha(\alpha-3).
$$
The unique nonzero choice is $\alpha=3$. Thus the impulse simply replaces $F_1$ by $F_{-1}$. It is the signed difference of already recorded cuts. Its centered velocity vanishes, and the reference graph-switch work at zero vanishes edge by edge because a changed edge has a zero field gap on one of the two cuts. Each global interval energy immediately before and after is $9h^2$. This is not a promise of zero energy cost of an actual intervention or conservation at later steps.

An equivalent **unforced** initial-data comparison replaces only the old field by $F_1$ and keeps the current field and both bridge cuts. It has the same future from cut zero. It has a different past, so the impulse-work statement belongs to the driven version only. Reversing both fields and bridges together would simply reverse the whole original solution and would miss the relative timing effect.

## 2. Three field updates give the strength ratio and the energy ratio

From here on F denotes the altered field. Use the signs and units of [the classification](signed.md), choosing a constant sign convention per edge so that the amplitudes at cut one are positive. The two field equations and the first bridge updates give
$$
 R_0=(\tau,x,1),\quad R_1=(1,1,x),\quad
 F_1=(1,1,-2),\quad F_2=(-x^2,2,x^2-2),\quad R_2=(x+b,\tau,1-bx).
$$
A subscript on a vector here denotes time. Write $F_j(n)$ for site j at update n. At site 1,
$$
 3F_1(3)=5+x^2-(2+x^2)(x+b)^2.
$$
Both signs give the same two readings. In particular
$$
 \boxed{x=\sqrt{-F_0(2)},\qquad
 b=\sqrt{\frac{5+x^2-3F_1(3)}{2+x^2}}-x.}
$$
Test the whole field and require $0<x<1$, $b>0$. If $b\ge B_c(x)$ both signed branches already fail the necessary stability test of [stability.md](stability.md). For signed amplitudes known to keep their sign, recover $y=(2/x-x-1-b)/(1-x^2)$ and $s=x^3y$ directly. If the sign history is unknown, the next step distinguishes it throughout the only window where stability could remain possible.

## 3. Why a fourth reading distinguishes the two sign patterns

Assume $0<b<B_c(x)$. For each $\tau$ let $y_\tau=(2/x-x-\tau-b)/(1-x^2)$ and set $k=x+b$. Define $g_j(n)=F_j(n)-F_{j+1}(n)$. Both branches have the same $F(3)$ because the squared entries of $R_2$ agree. At the next bridge cut write
$$
 U_\tau=R_0(3)=\left[\frac2x+y_\tau(x^2-k^2)-\frac b9(2+x^2)^2\right]k-1 ,
$$
$$
 R_1(3)^2=\left[x+b(1-(4-x^2)^2/9)\right]^2 .
$$
Thus the only sign-dependent coefficient in
$$
 3[2F_1(3)-F_1(2)-F_1(4)]
 =R_1(3)^2 g_1(3)-U_\tau^2 g_0(3)
$$
is $U_\tau^2$. Direct subtraction gives $U_+-U_-=2b(x+b)(2x+b)/(1-x^2)>0$. Also $U_++U_->0$ and $g_0(3)<0$ on this window, as verified by the exact polynomial argument below. Consequently the fourth site-1 field value is strictly **smaller** for the positive-sign branch. Match to the two computed values rather than applying a fitted threshold.

**Sign certificate.** Direct calculation gives $3g_0(3)=2b^2 x^4+4b^2+12bx+2x^4-x^2-10$. Substitute $b=tB_c(x)$ in $U_++U_-$ and $-g_0(3)$, cancel rational factors, and choose each denominator positive at $x=1,t=0$. For each resulting polynomial of degrees m in t and n in x substitute $t=w/(1+w)$ and $x=(4+5v)/(5+5v)$, multiplying by $(1+w)^m(5+5v)^n$. This covers the required domain because $x>4/5$ and $0<t<1$. All nonzero coefficients are strictly positive. The counts are 99 and 14 for the first numerator and denominator, 39 and 7 for the second. The [symbolic checker](check_reflection.py) expands and verifies every coefficient. The substitutions are proof devices only.

Use this finite test only for the specified paired reflection. Its conditions differ from the [unknown single bridge reduction](../unknown/inverse.md) and the [infinitesimal field variation](kernel.md). Agreement would support the compared response, while neither the existence of the drive nor the physical admissibility of a second initial state is inferred.
