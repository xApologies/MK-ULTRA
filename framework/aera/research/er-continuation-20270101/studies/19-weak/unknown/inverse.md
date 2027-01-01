# Four field updates identify an unknown weak-bridge reduction

**Result.** On the homogeneous, undriven D2 comparison, reduce the current positive amplitude of one specified weak bridge by an unknown fraction. Retain the two field cuts, previous bridge cut and all other current bridges. Four subsequent field cuts suffice to recover the fractional reduction, both dimensionless parameters and hence the instability test. This works even if the first returned bridge changes sign or the first two field changes vanish. Three subsequent field cuts are insufficient in the worst case.

These are observations of a second trajectory compared with the saved one. They do not authorize an intervention, establish two outcomes from identical full D2 initial data or determine a parameter from the normalized reference alone. The proof assumes exact measurements with a common amplitude unit and site frame. It does not assume the magnitude of the reduction or fit any physical coefficient.

## 1. State and measured quantities

Use the MK-ULTRA ER–Time Shell checkpoint §7.1, D1–D2 (lines 236–265), with the circulating solution of the previous nonlinear stability study. GR QMO canonical lines 63307–63319 give this branch exploratory status. Put $F=H/h$, $R=r/u$ with h the reference field unit and u the positive strong amplitude. Edges go from site j to $j+1$ cyclically and $g_j=F_j-F_{j+1}$. With the previous cut denoted by a superscript minus,

$$
 F_j^+=2F_j-F_j^- - (R_j^2 g_j-R_{j-1}^2 g_{j-1})/3,
 \qquad R_j^+=(K-b g_j^2/9-yR_j^2)R_j-R_j^- .
$$

The orbit relations are $c_A^2 u^2=1/3$, $0<x<1$, $y=\nu u^2/I>0$, $s=x^3y$, $K=2+y r_*^2/u^2$, $Kx=2+s$, $K-b=1+x+y$ and
$$
 b=9c_A^2 h^2/I=(1-x)[1+2/x-y(1+x)]>0 .
$$
Thus $s<x^2(x+2)/(x+1)<3/2$ and $0<bx<2$. In the reference, each triple is repeated twice,
$$
 F(-1)=(1,1,-2),\quad F(0)=(2,-1,-1),\quad
 R(-1)=(x,1,1),\quad R(0)=(1,x,1).
$$
Change only edge 1 at zero to $R_1(0)=xa$ with **unknown** $0<a<1$. Its relative change in the previous note is $t=a-1$. Below, F and R denote altered values, and $\delta F$ is altered minus reference. Direct substitution gives
$$
 q=R_1(1)=2a-1+s a(1-a^2),\quad p=q^2-1,\quad
 v=R_1(2)=q(1+x-yp)-xa .
$$
Then $\delta F(1)=0$ and $\delta F(2)=(0,p,-p,0,0,0)$. All other bridge amplitudes at cuts one and two still equal the corresponding reference values.

Useful bounds are $-1<q\le16/15$ and $-1\le p\le31/225$. For $a\le1/2$, $q<1$ follows from $q\le 2a-1+3a/2$. For $a>1/2$, set $z=1-a$. Then $q-1\le z-9z^2/2+3z^3/2\le z-15z^2/4\le1/15$. The lower bound follows immediately from $a>0$.

## 2. Nonzero second response

The outside sites at update three give
$$
 \delta F_0(3)=x^2p/3,\qquad \delta F_3(3)=-p/3 .
$$
Recover $x=\sqrt{-\delta F_0(3)/\delta F_3(3)}$. The inside equation gives
$$
 v^2=\frac{F_1(3)-2p+x^2p/3}{1-2p/3}.
$$

**The adjacent bridge reads the second field change.** At cut two edge 0 has amplitude x and field gap $-p$. At cut three its amplitude is
$$
 U=R_0(3)=1-bxp^2/9>0,
$$
because $bx<2$ and $p^2\le1$. Edge 5 is still at unit amplitude. With $g_j(3)=F_j(3)-F_{j+1}(3)$ the site-0 update gives
$$
 U^2=\frac{3[2F_0(3)-F_0(2)-F_0(4)]+g_5(3)}{g_0(3)} .
$$
The denominator is $-2+(2x^2/3-2)p-v^2(1-2p/3)<0$ throughout the interval. Hence take the positive root and recover
$$
 \boxed{b=\frac{9(1-U)}{xp^2},\qquad
 y=\frac{1+2/x-b/(1-x)}{1+x},\qquad s=x^3y .}
$$
No inferred sign of q or v enters this branch test. The nonzero $p^2$ signal may be small. The opposite neighbor gives an independent consistency check, $R_2(3)=1+bp(6-p)/9$. At site 3 the adjoining edge 3 is unchanged, so $3[2F_3(3)-F_3(2)-F_3(4)]=g_3(3)-R_2(3)^2 g_2(3)$, also valid for a zero gap.

**A stronger signal near a small response.** If $g_2(3)\ne0$ and either $p>0$ or $2|p|(6-p)<9x$, the bound $bx<2$ ensures $V=R_2(3)>0$. Use the alternate exact expression
$$
 V^2=\frac{g_3(3)-3[2F_3(3)-F_3(2)-F_3(4)]}{g_2(3)},
 \qquad b=\frac{9(V-1)}{p(6-p)}.
$$
For small p at fixed x the relative bridge shift $V-1$ is first order in p, whereas $U-1$ is second order. This can be useful when comparing data with limited precision. The two recoveries must agree where both apply. Neither formula licenses dividing by a response indistinguishable from zero.

**Recover the hidden input.** Solve
$$
 f(a)=2a-1+s a(1-a^2)=q,\quad q^2=1+p,
 \qquad [q(1+x-yp)-xa]^2=v^2.
$$
Only one $0<a<1$ can pass.

- For $p>0$, $q>1$ since $q>-1$. Then $s>1$ since $f(a)-1=(a-1)[2-sa(a+1)]$. The orbit bound implies $x>4/5$ and $y<2$, by monotonicity of $x^2(x+2)/(1+x)$ and $y<(x+2)/(x(1+x))$. Thus $v>1-2(16/15)(31/225)>0$. Recover $a=[q(1+x-yp)-\sqrt{v^2}]/x$.
- For $p=-1$, $q=0$. Strict concavity and $f(0)=-1$, $f(1)=1$ give one root at this level.
- For $-1<p<0$, let $Q=\sqrt{1+p}$. Each of the levels $\pm Q$ occurs once, at $a_-<a_+$ respectively for $-Q,+Q$. Since $f(1/2)=3s/8>0$, $a_-<1/2$. The secant slope $2Q/(a_+-a_-)=2+s-s(a_+^2+a_+a_-+a_-^2)>2-3s/4>1/2$. Consequently $v_+-v_-=2Q(1+x-yp)-x(a_+-a_-)>0$ and $v_++v_-=-x(a_++a_-)<0$. Their squares differ. The observed $v^2$ selects exactly one.

## 3. If the second response vanishes

Because $a>0$, $q=-1$ is excluded. Therefore $q=1$, $s=2/[a(1+a)]>1$ and $v=1+x(1-a)>1$. Thus the threshold test already clears its necessary inequality, without proving stability. Define $d=v^2-1>0$. Now
$$
 \delta F(3)=(0,d,-d,0,0,0),\qquad
 \delta F(4)=\frac d3(1,5-2w^2,2w^2-5,-1,0,0),
$$
where $w=R_1(3)=v(1+x)-1-vyd$. Even with no second response, a nontrivial reduction **must** then be visible on the third cut. Read $v=\sqrt{1+d}$, $m=v-1$ and $w^2=(5-3\delta F_1(4)/d)/2$.

We can recover w with its sign. As above $s>1$ implies $x>4/5$ and $y<2$. Also $s<3/2$ implies $a>3/4$, hence $0<m=x(1-a)<x/4$. Since $v=1+m<5/4$,
$$
 w/v=x+m/v-y m(2+m)>x-(9/2-4/5)m>0.
$$
At fixed observed v,
$$
 a=1-m/x,\qquad y=\frac2{x(x-m)(2x-m)},\qquad
 \boxed{\sqrt{w^2}=v(1+x)-1-\frac{2vd}{x(x-m)(2x-m)}} .
$$
The right side strictly increases for $m<x<1$. Therefore at most one x passes this equation. Use that x to recover a, y and s, and test all original constraints. The absence of a valid solution rejects at least one comparison assumption.

## 4. Why the fourth update matters

**A positive family invisible through cut two.** Take any fixed sufficiently small $m>0$ in §3. All x in an open interval just below one admit $a=1-m/x$ and the displayed y. Indeed at the limiting value one the corresponding $s=2/[(1-m)(2-m)]$ is strictly below $3/2$ by continuity at $m=0$, so the strict orbit bound holds just below one. They have identical reference fields in units of h, identical first three altered fields and different x. The compared constants are unknown across candidates but fixed within each candidate and its replay. This example even has positive bridges through cut three.

**Opposite threshold verdicts can also coincide through cut three.** Fix an x admitting $s=1$. There $q=3a-a^3-1$ increases from zero at a root in $(0,1/2)$ to $3/8$ at $a=1/2$. The value $v=q(1+x-p/x^3)-xa$ is negative at the zero and positive at $1/2$. Choose an intermediate zero of v. Hold this q and x fixed while varying s near one. The implicit derivative $da/ds=-a(1-a^2)/(2+s-3sa^2)$ is negative there. Since $p<0$, $dv/ds=-qp/x^3-x\,da/ds>0$. Equal and opposite sufficiently small v then occur on opposite sides of $s=1$, with the same $v^2$ and hence the same first three field updates. This second example allows sign reversals. It makes no claim for a sector already known to exclude them.

## Interpretation

An unknown weak-edge reduction in the declared sector cannot stay invisible beyond three field updates. A fourth observation resolves the complete inverse problem, including the exact cancellation case. This is a conditional identifiability statement within homogeneous D2. It is **not** a claim that every disturbance on an arbitrary graph has the same signature. Compare all six sites at every cut against the recovered recurrence and reject unexplained differences. Report uncertainty explicitly near $p=0$, $d=0$, $x=1$ or $s=1$. The phase-sensitive native identities and the permission for the alternative continuation remain separate obligations.

[Algebraic checks](check_inverse.py)
