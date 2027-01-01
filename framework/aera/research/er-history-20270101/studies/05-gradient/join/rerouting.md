# One changing contact history with an exact area test

**What this adds.** In the six-site matching family of 09_Evolution/dynamics/selection.md §4 the signed energy carried by each link, the absolute stress at a neutral center, the activation change and an inverse test from shell areas can be followed on the same update. This is a separate realization from the four-frame response. Its switches are deterministic. Neither rates nor a programmable clock are needed.

## 1. The discrete solution

Use a chain with three cells, two sites per cell. Each site is eligible for the two possible neighbors in each adjacent cell. No other links are in this comparison. At each cell take opposite historical signs and parallel orientations at all sites. By (N.7b), equal signs then have affinity one and unequal signs zero. One perfect matching connects each pair of adjacent cells. Call the two labels in each cell upper and lower. A straight matching becomes a crossed one when exactly one of its cells reverses both signs.

For the input take equal continuity on both labels in a cell, with left, middle and right values $C_*+x,C_*,C_*-x$ for $0<x<C_*$. Assume simultaneous incoming-state evaluation. Each middle site has degree two, so take $0<\kappa\le1/2$, the source averaging range. Both sites in each cell see equal stress and therefore flip together. Since every matching carries the same common fields, induction gives
$$
 x_n=(1-\kappa)^n x,\qquad S_{\rm middle}=2x_n,\qquad S_{\rm ends}=x_n.
$$
For $x_n\le S_c<2x_n$ the middle signs alone flip, both matchings change together and every active edge is replaced. Outside the window all or none flip, as decided by the same strict test. If $x_n>S_c$, all flip. If $2x_n\le S_c$, none flip. The choices of $x$ and $S_c$ are not fitted. This branch acts on upstream historical signs only. It does not rewrite a locked chirality.

**ER interface.** To interpret this as actual activation in (32.183–196), require the historical bits to give the active contacts, $0<\mathrm{LinkThresh}\le1$, and the joint exchange to be admitted. For zero neighbor forcing and propensities in the unit interval, (32.191) would require the used opening propensity on a zero bit or closing propensity on a one bit to equal the exchange indicator. That is a test on the supplied functions, not their derivation. Transfer uses the old matching. Recording the switch first would attach the same amount to different edges.

## 2. Energy actually crossing the middle

Test the common increasing affine conversion from continuity to stored energy of the reverse note. Write the three per-site energies $U_*+d_n,U_*,U_*-d_n$, with $0<d_0<U_*$ and $d_n=(1-\kappa)^n d_0$. Each active edge exports $J_n=\kappa d_n$ toward the right. The two end cuts each carry $2J_n$ per update. The middle receives and sends equal amounts. Total storage remains $6U_*$, the number of active contacts remains four, and cumulative energy through either cut in $N$ steps is exactly
$$
 2\sum_{n=0}^{N-1}J_n=2(d_0-d_N).
$$
Every center can remain at constant density on equivalent patches with a fixed one-to-one constitutive relation while its contact partners change and it carries energy. For the surface smoothing branch $0<\alpha<1$ the current is downhill in density. The sum of the two exterior areas per layer decreases as $d_n$ decays. The highest density side starts with the **smaller** area.

The location of the switch window is recoverable as an interval constraint. Put $h=S_c/x$, $r=1-\kappa$. An observed exchange at update n requires $r^n\le h<2r^n$ and each non-exchange excludes that interval. Intersect the positive and negative records with $h\ge0$. An empty intersection rejects all constant thresholds at once. For $r\ge1/2$ any switches form one consecutive block, with strict endpoints as above. With equal label energies a fixed straight matching yields exactly the same site energies, shell areas, cut throughput and common wave evolution. A separate identity-bound partner record is indispensable for detecting the exchanges.

## 3. Recover relative energy contrast from three areas without a chosen exponent

On identical material patches with a common nonzero finite power $p$, let $A_*,A_+,A_-$ be the center, high-energy and low-energy area respectively. From the [inverse calculation](../reverse/shell_inverse.md) the surface case has $p=-\alpha/(1-\alpha)$. More generally require $A_\pm/A_*=(1\pm u_n)^p$, where $u_n=d_n/U_*$. For a nonzero contrast define
$$
 O_n=\tfrac12\log(A_+/A_-),\qquad D_n=\tfrac12\log(A_+A_-/A_*^2),\qquad t_n=\operatorname{atanh}u_n.
$$
The odd and even log readings obey
$$
 O_n=p t_n,\qquad D_n=-p\log\cosh t_n,\qquad
 -D_n/O_n=\log\cosh(t_n)/t_n .
$$
On $t>0$ the last function increases strictly from zero to one. Its derivative has numerator $t\tanh t-\log\cosh t$, zero at zero and with derivative $t\operatorname{sech}^2t>0$. Thus a measured ratio in $(0,1)$ fixes one $u_n=\tanh t_n$ without choosing any exponent. Swapping fixed endpoint labels changes the recovered sign. The zero-contrast case has no ratio, and near zero the small even signal is noise sensitive.

Reject this comparison unless the center area stays fixed, $O_n/t_n$ is common across updates, and $u_{n+1}/u_n$ is a common value in $[1/2,1)$. For initial area measurements and subsequent independent flux readings the exact prediction is
$$
 J_n/U_*=u_n-u_{n+1}.
$$
Two consecutive contrasts predict the next by $u_{n+2}u_n=u_{n+1}^2$. An overall energy calibration is still needed for an absolute amount. Passing these checks does not distinguish the surface measure from a bulk law with the same net power, and it does not identify the actual contact matching.

## 4. What can appear at second order?

The two opposite areas have a mean fractional excess $p(p-1)u^2/2+O(u^4)$. This survives the cancellation of a purely odd input. More generally, on the historical angular metric of Chat 00 1824, let the fractional energy contrast of each equivalent solid-angle element be $e(n)=d\cdot n$ with $|d|<1$. Use the area-ratio reading $(1+e)^p$. With $\langle\cdot\rangle$ the full sphere mean, the fourth moment of the unit sphere gives
$$
 \left\langle (nn^T-I/3)(1+d\cdot n)^p\right\rangle
 =\frac{p(p-1)}{15}\left(dd^T-|d|^2 I/3\right)+O(|d|^4).
$$
The constant and odd terms vanish. The quadratic term uses $\langle n_i n_j n_k n_l\rangle=(\delta_{ij}\delta_{kl}+\delta_{ik}\delta_{jl}+\delta_{il}\delta_{jk})/15$ by rotation and contraction. This is a quadrupole of *area on a direction sphere*. Reversing the gradient leaves it unchanged. Viewed down the gradient its transverse trace-free projection is zero. It does not require a vortex, and it does not supply the two independent propagating polarizations. This continuous angular comparison uses no equal-weight replacement of the sphere by the six sites.
