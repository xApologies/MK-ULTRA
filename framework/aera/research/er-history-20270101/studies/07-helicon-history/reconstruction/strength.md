# Recover the sign-reversing wave from the ordered strengths

**Rigidity within the tested sector.** A moving two-strength pattern forces the field, its phase evolution and the normalized wave circulation up to one global field sign, once the sign-reversing branch value $U=1/3$ has been independently checked. No initial guess for a traveling field or a choice of current direction is needed. The direction here is measured relative to the observed motion of the weak links. The equations are those of the exploratory local ER–Time Shell checkpoint §7.1, D1–D2. Canonical QMO 63307–63319 keeps this comparison outside the adopted dynamics.

## 1. Inverse theorem

Use real fields on an oriented six-cycle. Set $P(a,b,c)=(c,a,b)$ on the triple repeated twice. Work in the half-turn-even sector, with field mean and mean velocity zero. Label the sites in the observed direction of advance of the strength pattern. Suppose the admitted signed amplitudes are positive, with
$$
 r[n]=u P^n(1,x,1),\qquad 0<x<1,
 \qquad W_j[n]=r_j[n]^2,\qquad U=c_A^2 u^2 .
$$
Here and below the triples are lifted to all six sites. The first weak bond is $1\to2$ and the opposite bond has the same strength. A measurement of squares alone leaves a sign ambiguity outside this sector. Assume homogeneous $I,\nu,c_A>0$ and $r_*^2>0$, and put $y=\nu u^2/I$, $\beta=r_*^2/u^2$. The equations are
$$
 \Delta^2 H=-L(c_A^2 W)H,\qquad I\Delta^2 r_j=-c_A^2r_j g_j^2-\nu r_j(r_j^2-r_*^2),
 \quad g_j=H_j-H_{j+1}.
$$
The second differences of the strong and weak amplitudes are respectively $u(x-1)$ and $2u(1-x)$. Thus the **bridge equation alone** forces the two squared gaps to be the same at every depth of the specified type:
$$
 G_H^2=\frac I{c_A^2}[1-x-y(1-\beta)],\qquad
 G_L^2=\frac I{c_A^2}[-2(1-x)/x-y(x^2-\beta)] .
$$
A negative right hand side excludes a real solution. Around each triple the three signed gaps sum to zero. If $G_H=0$ all gaps vanish and the mean-free field is zero. Otherwise the two high-bond gaps have equal absolute size. There are only two cases.

| Relative signs of high-bond gaps | Low-bond magnitude | Centered shape, up to a sign and the observed shift | Wave eigenvalue |
|---|---:|---|---:|
| Opposite | $0$ | $(G_H/3)(2,-1,-1)$ | $3U$ |
| Same | $2G_H$ | $G_H(0,1,-1)$ | $(1+2x^2)U$ |

Both the gap option and the magnitude are constant in time. Write $H_n=\xi_n P^n v$ with $v$ the corresponding shape, $\xi_n=\pm1$ and wave eigenvalue $\lambda$. Since $Pv+P^{-1}v=-v$ and these two shifted vectors are independent, the wave equation forces
$$
 \xi_{n+1}Pv+\xi_{n-1}P^{-1}v=(2-\lambda)\xi_n v,
 \qquad \xi_{n+1}=\xi_{n-1}=(\lambda-2)\xi_n .
$$
Thus $\lambda=1$ or $3$. This classification was obtained **before** using the measured scale. At $U=1/3$ the second option in the table has $0<\lambda<1$, so it is impossible. The first gives $\lambda=1$ and alternating signs. Its remaining conditions are exactly
$$
 \beta=x^2+2(1-x)/(xy),\qquad
 9c_A^2h^2/I=(1-x)[1+2/x-y(1+x)]>0 ,
$$
where $h=G_H/3$. Conversely these conditions give the exact solution
$$
 H_n=\pm h(-P)^n(2,-1,-1).
$$
The overall sign is the only freedom left at fixed labels, parameters, zero mean and positive amplitude history. The classification is for a sustained pattern, with all required neighboring time slices present. Without the independent scale check, the two shape alternatives and both phase signs must be tested. The value $1/3$ is inherited from the previous branch, never assigned to an unknown graph speed.

## 2. One record, four independent observables

Let $W_H=u^2$ and $W_L=x^2u^2$ be the observed strengths. Use the event storage $C_j=E_j[n-1]/(9h^2)$ and oriented transfer $F_j=J_j[n]/(9h^2)$ of [the flow test](../continuity/flows.md). Then for **each site and each update**
$$
 \boxed{Q_j[n]=\frac{W_j[n]-W_L}{W_H-W_L}
 =\frac{g_j[n]^2}{9h^2}
 =-12 F_j[n]=\frac83-12 C_j[n].}
$$
Indeed $Q$ takes successive values $(1,0,1)$ and advances by one site. The incoming site fraction is $(5,8,5)/36$ and the bond current is $(-3,0,-3)/36$. The incoming amount is larger exactly at the first endpoint of each weak link in the order of pattern advance. The shifting weights give
$$
 W_j[n+1]-W_j[n]=-12(W_H-W_L)(C_j[n+1]-C_j[n]).
$$
The relation uses the incoming interval and the stated energy allocation. Centering the storage in time changes it. In dimensional terms the 12 converts a fractional storage change into a contrast measured in units of $W_H-W_L$. This equality on one solution is not a proposed response law.

There is a second way to recover the signed flow. Translation gives $C_j^+=C_{j-1}$. Applying r19 (32.193) forces $F_j-C_j$ to be spatially constant at each step. The field gap vanishes on the weak bond, so the symmetric modal current vanishes there. This sets $F_j=C_j-8/36$ everywhere. The unseen divergence-free ambiguity is fixed by that zero-current measurement. Without it, site amounts alone cannot fix the circulation. A separate native current must pass this test independently.

## 3. What would falsify the identification?

The four readings are independent tests only if measured or supplied independently. Substituting the recovered wave to generate every column checks the mathematics alone. A violation of a displayed equality on admitted data rules out their simultaneous interpretation in this solution, with this allocation and timing. It need not invalidate other Helicon sectors.

A common base in r19 (32.183–194) would make the activation advance with the strengths. Its actual propensities, clipping and threshold still have to realize that change. If the ER weights must literally remain fixed at the labeled sites, this orbit fails for $x<1$. A candidate transported isometry and its boundary caveat are given in [the spectral note](../spectral/mode.md).

The [verification program](check_inverse.py) checks the complete signed-gap alternatives, forced temporal signs, D2 residuals and the joint identities symbolically.
