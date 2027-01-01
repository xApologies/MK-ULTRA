# Recovering bridge motion from relative phase alone over time

**Main result.** On a known phase of the positive unforced six-cycle comparison, five consecutive sets of relative temporal phase cosines locally determine the entire 22-dimensional state near the circulating wave when $s=x^3y\ne1$. This includes the candidate $s>1$ branch, even at the resonance discussed in this study. No measured field magnitude, bridge strength or work is an input to this inverse. Four sets cannot recover the state or predict the entire next strength vector on a neighborhood. A single observation of a common physical turn and a history of relative phases are different data.

## 1. The measurement being tested

Use the fixed allowed graph and unforced D2 of the ER–Time Shell report §7.1, lines 236–265. GR QMO canonical lines 63307–63319 classify it as exploratory. Use the six-site homogeneous positive reference with both field slices mean-free. Write $X=H/h$, $R=r/u$ and $(DX)_j=X_j-X_{j+1}=g_j$. Indices are taken modulo six. The strength in units of $u^2$ is $R_j^2$. In the laboratory frame,

$$
 X^+=2X-X^- -D^T(R^2DX)/3,\quad
 R^+=(A-yR^2-Cg^2)R-R^- .
$$

The existing ratios are $c_A^2u^2=1/3$, $y=\nu u^2/I>0$, $A=2+\nu r_*^2/I=2/x+yx^2$, $C=c_A^2 h^2/I=(A-y-1-x)/9>0$, with $0<x<1$. The reference at time n is $X_j=(-1)^n(2,-1,-1)_{(j-n)\bmod3}$ and $R_j=(1,x,1)_{(j-n)\bmod3}$. A comparison uses one fixed sign branch, scales and site labels.

Use the temporal phase of the preceding Helicon study, defined wherever the complex number is nonzero,

$$
 Z_j=X_j+i(X_j-2X^-_j)/\sqrt3,\quad \theta_j=\arg Z_j,\qquad
 q_j=\cos(\theta_j-\theta_{j+1}).
$$

The factor $\sqrt3$ normalizes the previously derived quadratic since $|Z_j|^2=4(X_j^2-X_jX_j^-+(X_j^-)^2)/3$. These coordinates use past and present only. The [record](../input/joint_history.csv) has $Z_j/2$ equal to its recorded unit phase on every cut with a predecessor. Each adjacent phase difference is $2\pi/3$ modulo $2\pi$. Therefore all **102** such cosines are exactly $-1/2$ and all 13 complete five-set windows of the record coincide. No periodic boundary in time is inferred.

**Scope of the read.** If the physical mismatch in the historical affinity of r19 Nature (N.7b) is this difference, with known chirality product $\sigma=\chi_i\chi_j$ and historical affinity K, the same cosines are recovered by $q=\sigma(2K-1)$. In fact $q<0$ throughout a sufficiently small reference chart, since $q=-1/2$ at its center. For the binary signs of (N.7b) the affinity **alone** then supplies

$$
 q=-|2K-1|,\qquad \chi_i\chi_j=\operatorname{sgn}(1-2K).
$$

Thus flips between samples are harmless for the inverse if each affinity uses its own contemporaneous signs. On a common six-site cut the product of the six recovered signs must equal one because each site appears twice. This is an independent rejection test for inconsistent samples. It leaves the overall chirality sign undetermined. Outside the negative-cosine chart the reconstruction requires additional sign data. No value of the transfer coupling is needed. The source does not establish this mapping, the correct transport into a common frame or the observation time. The cosines are a measurement constructed from D2 fields. They are not assumed to change the dynamics. A known reference phase and neighborhood select the local inverse. The repeating angles alone could never locate the weak link, distinguish an overall field sign or select a law. This loss matters for a native reader with no phase anchor.

**A limitation of using the same affinity as the direct flux.** Suppose (N.7b) updates the six sites simultaneously from their recorded incoming content, with just the two neighbors and one common coupling $\kappa$. In units of $1/36$ the repeated incoming triples $(5,8,5)$ have outgoing target $(5,5,8)$ after aligning by residue. The gap across the third edge is zero. Denote the first two affinities by p and q. The proposed changes divided by three are $(\kappa p,-\kappa(p+q),\kappa q)$, with target $(0,-1,1)$. On the reference the phase identification forces $p,q\in\{1/4,3/4\}$ for any chirality assignment. The largest absolute site error in the original content units is at least

$$
 \frac{3}{36}\max(\kappa p,1-\kappa q)
 \ \ge\ \frac{3}{36}\frac{p}{p+q}\ \ge\ \frac1{48}.
$$

The middle bound uses the weighted mean with weights $q/(p+q),p/(p+q)$. It is independent of the coupling. This strengthens the synchronous test in the earlier activation study. An affinity used as a retained observation can convey useful phase data while the simultaneous flux proposal fails the recorded content change. A different timing or additional relation requires its own test.

## 2. Exact rank on the reference

Let $P$ shift a vector by one site toward increasing index, $D=1-P^T$ and $M=\mathrm{diag}(-P,P)$. In coordinates $v,w$ for the current and preceding slices, each transformed by its own power of M, the map is

$$
 (v,w)\mapsto (M^T[Q(v)-M^Tw],v),\qquad
 Q(X,R)=(2X-D^T(R^2DX)/3,(A-yR^2-Cg^2)R).
$$

The reference is fixed in this frame. There are five independent field and six amplitude coordinates per slice. Split the derivative into its sectors even and odd under a three-site shift, with parity $\epsilon=+1,-1$. Use only the first three entries, with wrap $\epsilon$. Set
$$
 P=\begin{pmatrix}0&0&\epsilon\\1&0&0\\0&1&0\end{pmatrix},\
 R_d=\operatorname{diag}(1,x,1),\qquad g_d=\operatorname{diag}(3,0,-3).
$$
Using the same definitions of D and M on this triple, the derivative is
$$
 L=\begin{pmatrix}M^TJ&-(M^T)^2\\1&0\end{pmatrix},\quad
 J=\begin{pmatrix}
 2I-D^T R_d^2D/3 & -2D^T g_dR_d/3\\
 -2C R_d g_dD & \operatorname{diag}(1+x-2y,2/x-2yx^2,1+x-2y)
 \end{pmatrix}.
$$
On the even triple impose the mean constraint by taking the first two field entries as free and the third as minus their sum, on both slices. Denote the reduced derivative still by L.

Up to a fixed nonzero factor, the change in a site's angle is
$$
 \frac{X_j^-\delta X_j-X_j\delta X_j^-}
 {X_j^2-X_jX_j^-+(X_j^-)^2}.
$$
The denominator is three on the reference. At any cut, after undoing the common sign and permuting the outputs into the moving frame, the numerator rows are
$$
 H=\left(\operatorname{diag}(1,1,-2),\ 0,\ \operatorname{diag}(2,-1,-1)P^T,\ 0\right).
$$
Indeed the previous field in the current frame is $-P^T X_{\rm previous}$. Multiplying by D takes angular differences, and the derivative of cosine is the same nonzero factor at all edges. Use $N=DH$ retaining only its first two rows for even parity and all three for odd. This drops a redundant sum in the even sector. All transformations preserve the indicated ranks.

Stack the rows $N,NL,\ldots,NL^{k-1}$ in time order to form $\mathcal O_k$. The [symbolic program](check_five.py) takes the following two determinants, removing only the common row factors specified above.

$$
 \det\mathcal O_4^{\rm odd}
 =\frac{65536}{27x}(x^2-3)(2x^2+3)^2(s-1),
$$
$$
 \det\mathcal O_5^{\rm even}
 =-\frac{1492992 C}{x^3}(1-x)^2(x+2)^2(s-1)^2.
$$

The integers are results of the determinants. They never enter D2. For $s\ne1$ both blocks are invertible. The inverse function theorem applied to those 22 outputs gives a smooth local inverse of the full nonlinear observation. Nonzero determinants persist on a neighborhood, including small motions away from exact repetition. Four full samples have only 20 independent angles, with exact row rank 20 at the reference since the even stack is a subset of the five-stack and the odd stack is invertible. Locally the other cosines are determined by the five independent differences at each time, since their sine is nonzero and the winding is fixed. Four samples therefore have a two-dimensional local ambiguity in the initial **state**. This lower bound alone does not exclude prediction of a particular scalar output. No full-rank claim is made at $s=1$. Conditioning can deteriorate as $s\to1$, $C\to0$ or $x\to1$.

**Four samples miss two independently variable next strengths.** Restrict to the invariant nonlinear sector with both triples identical. The two independent adjacent cosines at each of times 0 through 3 determine all the others locally on this sector by the angle sum and fixed winding. Adjoin to $\mathcal O_4^{\rm even}$ rows 2 and 4 of $L^4$ in zero-based reduced coordinates. These are the derivatives of the next amplitudes on edges 0 and 2 in the moving frame at time 4. Write $B=x+2-xy(1+x)=9Cx/(1-x)>0$. The same checker gives the augmented determinant

$$
 \frac{6912}{x^4}(1-x)^2(s-1)^2 B\big[2B+(1-x)(x+2)^2\big]>0
 \qquad (s\ne1).
$$

The inverse function theorem allows all eight preceding independent cosine readings to stay exactly fixed while the two next amplitudes vary freely nearby. Positive amplitudes preserve the result on squaring. These are distinct autonomous trajectories compatible with identical four-sample readings. Thus five samples are sharp for the next full strength vector when only these angular observations are supplied, even if both halves must agree. Other independent inputs can change this minimum.

## 3. Causal forecast and a test for stability

Read samples from times $n-4$ through n. Invert for the signed state at $n-4$ in the known chart, check every unused observation, advance by four D2 steps, and use the resulting $R^-$, R and g to predict $(R^+)^2$ before the next read. Using fields to construct those five samples would require **six** consecutive field slices. The inverse is a local identifiability result, with no claim that a solver can select a unique distant root. [The one-edge result](order.md) also treats unknown effective ratios.

There is an all-time implication that needs no assumption about frequency or invariant tori. At each reference phase use a sufficiently small chart. In that chart the state deviation and the maximum error of its next five cosine arrays bound each other up to positive finite constants. This follows from bounded derivatives of the finite forward observation and its local inverse on smaller compact neighborhoods. A common bound exists over six phases. The constants concern sensitivity of a proof, never dynamics.

In this D2 domain, Lyapunov stability of the phased state is equivalent to **uniform all-time stability of these relative angular outputs** for every sufficiently small initial perturbation. One direction follows by continuity. In the other direction, use the five-sample bound at the initial state. Whenever the state is within the chart, small error of all its future outputs implies that the state deviation is bounded by the inverse constant times the output error. Choose that product so small that one D2 step lands in the next phase chart, by continuity. Induction keeps every step in its own chart and as close as desired. This argument needs uniform control for all future times. It gives no inference from staying close for a finite time alone.

In particular an instability at a law with $s>1$ cannot stay invisible indefinitely in these relative temporal directions. Local instability concerns departure from a neighborhood. It need not imply loss of winding, an unbounded field, or escape in a native model restricted to a smaller set of admitted perturbations.

**Provenance.** See [pinned sources](../sources.csv), r19 Nature lines 251–290, GR QMO RP-30 and lines 63307–63319, and the D1–D2 report. The coordinate convention extends the saved Helicon phase and the gap phase in the preceding bridge-energy study. No phase transport into the physical tangent sphere is assumed.
