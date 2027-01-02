# A response and variance test on a moving History

This is a finite-time result for a single projected mode. A **stationary state, a ground state, a frequency cutoff and a periodic return are all unnecessary** for this test. The conclusions concern the observed two-point function. They do not identify the global state as a vacuum. The source coupling and the physical metric are substantive hypotheses.

## 1. What to obtain from the same History

At cuts $t_i$ use the same pair $h_{ia}$ of transported, unit-basis physical metric components, $a=+,\times$, centered in one unforced state. Allow a time-dependent generator and detector frame. Transport all indices to the same screen. Use the same model, state preparation and clock in the retarded experiment. Write

$$
C=16\pi G_N,\quad \omega=|K|>0,\quad v_*=\hbar C/\omega,
\quad z_i=e^{-i\omega t_i},\quad
W_{ia,jb}=\langle h_{ia}h_{jb}\rangle/v_* .
$$

In this note only, $W$ is the dimensionless connected Gram matrix. It is Hermitian positive semidefinite since every linear combination of the probes has nonnegative squared norm in the state. The comparison scale $v_*$ is fixed by the represented theory. It may not be set equal to an observed variance by convention.

For a physical stress coupled as $-h:T/2$, the response to a unit time-integrated stress impulse satisfies $R_{ia,jb}=-v_*\operatorname{Im} W_{ia,jb}/\hbar$ for $t_i>t_j$, by first-order evolution about the actual History. This requires a metric-conjugate perturbation and no explicit detector response. An open reduced system needs a consistent joint evolution to justify this identification. Equal-time commutators must be checked separately. Suppose the measured responses agree with $C\sin(\omega(t_i-t_j))I_2/\omega$, and the two components commute in expectation at each cut. Taking both time orderings by adjunction then gives

$$
W-\bar W=(zz^\dagger-\bar z z^T)\otimes I_2 .
$$

The independent unforced observation needed at cut $i$ is the sum of the two connected variances. The test is $\operatorname{tr}W_{ii}=2$. These are absolute, physical requirements. Under the condition below they determine *every* missing real cross-correlation as well.

## 2. Exact coverage criterion

For two or more cuts, the response and per-cut traces above force the complete target $W=(zz^\dagger)\otimes I_2$ among positive Gram matrices **if and only if** the origin is in the convex hull of the points $z_i^2$ on the unit circle. Equivalently the doubled phases do not all fit in an open semicircle. We use the doubled phase because testing a *covariance* produces a square. Its appearance does not prove a physical spin assignment.

Take nonnegative weights $\alpha_i$ summing to one with $\sum_i\alpha_i z_i^2=0$. They witness coverage and never enter the evolution. One may keep at most three nonzero weights. Indeed if more than three are positive, their real vectors $(1,\operatorname{Re} z_i^2,\operatorname{Im} z_i^2)$ are linearly dependent. Move the weights along this dependence until one reaches zero and repeat.

Let $D=\operatorname{diag}(\sqrt{\alpha_i})$, $v=Dz$, $P=vv^\dagger\otimes I_2$, $A=(D\otimes I_2)W(D\otimes I_2)$. Then $P$ and $\bar P$ are orthogonal rank-two projections because $v^Tv=0$. Also $A-\bar A=P-\bar P$. Positivity yields
$$
\operatorname{tr}A\ \ge\ \operatorname{tr}(P A)
=2+\operatorname{tr}(\bar P A)\ \ge\ 2 .
$$
Thus when the commutator matches, the weighted total variance is at least $2v_*$. Equality leaves no range outside $P$. Projecting the difference equation onto $P$ gives $A=P$. Dividing by the positive weights fixes the whole Gram matrix on the support, called the anchors.

For any other cut $i$, positivity and the anchor null space force its blocks against those anchors to have the form $W_{ij}=X_i\bar z_j$. Two anchor phases are linearly independent over the reals because the doubled phases balance. Their measured imaginary parts determine both real and imaginary parts of each entry of $X_i$, giving $X_i=z_i I_2$. Projection onto the anchor vectors now accounts for the entire trace 2 at $i$. The residual is a positive Gram matrix with zero trace and hence vanishes. This proves the result. It also shows that only the mutual anchor responses and the responses linking each additional cut to two independent anchors are needed, in the correct causal order.

**Stability of the certificate.** For the exact full commutator, let $\epsilon=\operatorname{tr}A-2$ and $b=\operatorname{tr}(\bar P A)$. Then $PAP-P=P\bar A P\succeq0$ has trace $b$. The complementary diagonal block has trace $\epsilon-b\ge b$. Factoring the positive matrix as a Gram matrix and applying the Hilbert–Schmidt inequality to the off-diagonal blocks gives the trace-norm bound
$$
\|A-P\|_1\le\epsilon+2\sqrt{(2+b)(\epsilon-b)}
\le\epsilon+2\sqrt{(2+\epsilon/2)\epsilon}.
$$
This controls the weighted matrix only. Response errors and near-collinear anchor recovery require separate uncertainty estimates.

## 3. Why coverage is necessary in this class

Outside the hull rotate all $z_i$ by one common phase so $z'_i=c_i+i s_i$ obey $c_i^2>s_i^2$ for all $i$. Such a phase exists by strict separation from the origin. For any mathematical witness $\max_i s_i^2/c_i^2<q<1$ put
$$
u_i=\sqrt q\,c_i+i s_i/\sqrt q,\qquad
W'=\left[uu^\dagger+\operatorname{diag}(1-|u_i|^2)\right]\otimes I_2 .
$$
The diagonal correction is strictly positive, $1-|u_i|^2=(1-q)(c_i^2-s_i^2/q)$. The imaginary parts are unchanged because the two real scale factors are reciprocal. All diagonal blocks are $I_2$, yet the real off-diagonal difference $(1-q)(s_i s_j/q-c_i c_j)$ is nonzero. This proves nonuniqueness even with both individual equal-time variances. The construction is a counterexample in the moment problem. It adds no coefficient to aera. Additional native equations or restrictions on the state can remove the ambiguity. Every such Gram matrix can be realized at the level of moments by choosing vectors with that Gram matrix orthogonal to a reference ket and using the Hermitian transitions between them and the reference.

## 4. A test in the actual 18-cut geometry

For $m+1$ consecutive equally spaced samples put $d=\operatorname{dist}(\omega\tau,\pi\mathbb Z)\in[0,\pi/2]$. Coverage holds exactly when $md\ge\pi/2$. If the product is smaller, the doubled phases occupy an arc of length less than $\pi$. Otherwise use the first $k+1$ samples for $k=\lceil\pi/(2d)\rceil$. Their doubled angular step, up to reversal, is $2d\le\pi$. The other gap is $2\pi-2kd\le\pi$. The polygon contains the origin.

- For all 18 cuts the sufficient and necessary coverage threshold is $d\ge\pi/34$ in this moment class.
- For any three equal-spaced six-step returns it is $\operatorname{dist}(6\omega\tau,\pi\mathbb Z)\ge\pi/4$. If $\vartheta=6\omega\tau$ and $b=\cos(2\vartheta)\le0$, the three weights are $(1,-2b,1)/[2(1-b)]$.
- For unequal times check the actual doubled phases. No equal-duration mapping is established by the cut labels. The archived angle $Z$ describes a different quantity. It cannot substitute for $\omega t_i$.

The [generic D2 exclusion](orbit.md) has an immediate consequence. Under its repeated configuration and canonical hypotheses, a three-return geometry that satisfies coverage cannot give both the target commutator and the three target variance sums. With exact commutators and all-positive balancing weights the weighted sum must strictly exceed the target. At a boundary with a zero weight, equality can hold on the anchors while a non-anchor trace fails. This statement does not locate the physical clock or determine which observation fails.

## 5. Obtaining a two-time response without restarting the background

The source in [source.md](source.md) is a continuous cosine. It does not automatically give impulse data. For each fixed observation time $t$, a response that factors solely through the physical stress obeys
$$
Y(t;\Omega)=\int_0^t R(t,s)\cos(\Omega s)\,ds .
$$
This identity remains valid for a moving system. If the allowed waves give an open interval of $\Omega$ at fixed axial $K$, the right side is an entire function of $\Omega$ for integrable kernels or finite measures on the time interval. Agreement there fixes it identically. Its even derivatives at zero then determine all integrals against polynomials in $s^2$, dense in the continuous functions on $[0,t]$ because $s\mapsto s^2$ is one-to-one there. This determines the two-time kernel as a measure, and pointwise at regular points with continuity. Different transverse $p$ values must share the same background, probes, orientation, clock and response map, with stress independently normalized. A finite periodic box alone does not ensure an open interval. Continuation from imperfect data can be ill-conditioned.

For a genuinely discrete native source there is a finite alternative. Suppose the independently derived insertion at cut $j$ is a known nonzero weight times $\cos(j\phi)$, with the weight independent of the source frequency after normalization. To resolve $N$ input cuts $j=0,\ldots,N-1$ at one output, use $N$ admitted waveforms with distinct $u_l=\cos\phi_l$. The input array is then $T_j(u_l)$ times its known column weights, where $T_j$ is the Chebyshev polynomial. Its determinant before the weights is
$$
2^{(N-1)(N-2)/2}\prod_{l<k}(u_k-u_l)
$$
by its leading coefficients. Invert this array to recover the nonstationary response columns without a stationarity assumption. If the actual finite-step weighting depends on frequency, use the full calculated input matrix and test its rank. The [clock correction](joint_test.md) explains why a naive point impulse is unsafe. These are tangent experiments around one unforced History, with no resetting of its returning current. A single source time series on a moving background does not provide all these columns.

The record contains neither a verified stress insertion nor the unforced quantum covariances, so the theorem gives a falsifiable implication and a measurement protocol. It does not report values for absent data.
