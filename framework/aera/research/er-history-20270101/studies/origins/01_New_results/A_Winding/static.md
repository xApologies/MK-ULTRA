# A static source tests something the two radiation modes cannot

The same three-mark comparison used in travel.md yields a sharper test than asking only whether two waves travel together. This derivation uses r19 (1.337), (2.99–101) and (4.24–25), the ER200 spatial determinant hypothesis, the QMO fixed point (Q 63188–63271), and the static control from the original reverse audit §6. Units in this note use the calibrated background light speed as one. No physical calibration is inferred.

## 1. A local inverse for the entire metric variation

Set the background spatial metric, squared lapse and cone to identity, one and identity respectively, and shift to zero. For a general symmetric perturbation write $h_{00}=a$, $h_{0i}=b_i$ and $h_{ij}=H_{ij}$. Let $D=\delta C$, $m=\delta\log\mu$ and $s=\delta n$. The first-order inverse at that point is

$$
 s=-a,\qquad \delta\beta=b,\qquad D=-aI-H,\qquad m=-\frac{\operatorname{tr}H}{2\alpha}.
$$

Indeed $s=(\operatorname{tr}D-2\alpha m)/3$ and $H=sI-D$. This fixes the ten required readings for a proposed perturbation when the spatial determinant law holds and $\alpha\ne0$. It prescribes no microscopic generator for them.

On the unit control with third mark on $0\to1$, augment the six-row map $A$ of geometry.md by the row of ones. The resulting matrix $R_7$ has exact rank seven. Thus $J=R_7^T(R_7R_7^T)^{-1}\binom{I_6}{0}$ gives $AJ=I$ and $\mathbf1^T J=0$. Unlike the earlier shape-only inverse this one also preserves the specified cone scale at zero total change in site memory. Transform the desired orthonormal D to the return frame as $C_0^{1/2}D C_0^{1/2}$ before applying J. Given independent shift and log-density controls this realizes all ten entries at first order, conditional on the stated graph, clock and metric assumptions. A frozen scalar graph with no drift does not itself furnish three independent shift controls. At a different spatial point, frame or clock, redo the identification.

## 2. The Science01 comparison

Use a static spatial Fourier wave with nonzero vector k and

$$
 h_{\mu\nu}=b\cos(k\cdot x)\,\delta_{\mu\nu}
$$

in the flat chart with background $\operatorname{diag}(-1,1,1,1)$. Here b is a scalar amplitude, distinct from the shift vector in §1. Spatial TT projection vanishes. Nevertheless direct linearized curvature gives

$$
 G_{00}^{(1)}=|k|^2 b\cos(k\cdot x),\quad G_{0i}^{(1)}=G_{ij}^{(1)}=0,\quad
 R_{0i0j}^{(1)}=\tfrac12 k_i k_j b\cos(k\cdot x).
$$

At $k=(2,0,0)$ and $b=A_{\rm src}/4$, this reproduces the archived crest $R_{0101}=A_{\rm src}/2$. The cone and density coefficients independently required from any native realization are

$$
 \boxed{D=-2bI,\qquad m=-3b/(2\alpha),\qquad \delta\beta=0.}
$$

For the same comparison chart the finite *algebraic* inputs realizing the corresponding diagonal metric at a point with local amplitude $u=b\cos(k\cdot x)$, $|u|<1$, are $C=(1-u)I/(1+u)$ and $\mu_f/\mu_v=(1+u)^{-3/(2\alpha)}$. This is not a nonlinear solution of Einstein’s equations.

**A density safeguard.** If one additionally identifies $\mu$ with a strictly conserved total E divided by the physical volume of that very same fixed coordinate cell, $\mu_f/\mu_v=V_v/V_f$ while (4.25) gives $V_f/V_v=(\mu_f/\mu_v)^{-\alpha}$. Hence $(1-\alpha)\log(V_f/V_v)=0$. Nontrivial volume change in such a closed cell would require $\alpha=1$, in which case the two statements are redundant and the total by itself cannot calibrate the change. Do not set $\alpha$ to one by convention. Exchange, a different density, a different measured area, or another volume rule changes the conclusion. Conservation of a graph sum does not equate these physical quantities.

## 3. A necessary long-distance condition on the native fixed point

For a general Fourier perturbation the energy constraint reads

$$
 2\kappa\,\delta T_{00}
 =|k|^2\operatorname{tr}H-k^THk
 =k^TDk-\frac{|k|^2}{3}(\operatorname{tr}D+4\alpha m).
$$

Here $\kappa$ is the matched Einstein coefficient. Thus any family matching a normalized matter source at small nonzero k must have a static response of order at least $|k|^{-2}$ in the operator norm of the source-to-metric map. This is a statement about the linear susceptibility, taking the weak-source derivative first. It does not suppose that an unbounded finite-amplitude perturbation remains linear. A bounded local algebraic change of a finite set of matter variables cannot supply the enhancement by itself.

Write the actual QMO response as $D\Pi_T (I-A_0)^{-1}B_0$ composed with the map from stress to the native source. Suppose the outer maps are bounded uniformly in this momentum limit, with fixed calibrated units and no other singular explicit terms. The least singular value of $I-A_0(k)$ must then be $O(|k|^2)$ or smaller. A contraction bound $\|A_0(k)\|\le1-\epsilon$ with fixed positive $\epsilon$ would rule that out by the geometric series. The small singular directions must overlap source and readout. In a nonnormal problem, checking eigenvalues alone does not suffice. A singular source map or projection must itself be justified if it supplies this enhancement.

## 4. Does the same graph even have the right singularity?

Yes, for the unprojected spatial inverse. With $e=\mathbf1/\sqrt{24}$ and $k=t C_0^{-1/2}n$ as in travel.md,

$$
 \frac{t^2}{24} e^* L(k)^{-1}e\longrightarrow1 .
$$

The single acoustic eigenvalue is $t^2/24+O(t^4)$ and its eigenvector has limiting squared overlap one. All other inverse eigenvalues are bounded. The replay solves the entire 24-by-24 system at three decreasing momenta on four rays. The comparison excludes the exact zero mode. The same spatial denominator occurs at zero external frequency in the conditional retarded kernel of C_Quantum, with its own $c_A^2$ and vertex factors. A radiative tensor projector annihilates the purely static time-time source, so the denominator alone is insufficient.

A concrete test for a future native proposal is to check whether its static constraint reduces to $I-A_0=\tau L$ on the surviving nonconstant sector, or has the same singular directions. If that equality holds with independently fixed $\tau\ne0$, the inverse is $L^{-1}/\tau$ there. A sourced steady continuity equation could have this form. The recovered conservative update on its own supplies no such normalized external stress input, no automatic metric readout and no selection of $\tau$. Assigning these to fit the test would beg the question.

**Stop here unless independent source data are available.** Test one static mode and the two traveling polarizations with the very same generator, source normalization, clock, determinant law and Time Shell. The controls in static.py check the reachability algebra and the required response, not physical origin.
