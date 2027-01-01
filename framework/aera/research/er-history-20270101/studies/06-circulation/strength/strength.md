# Can the bridge strengths be recovered without a fitted coupling?

**Result.** A normalized transition record on a finite connected component loses one common magnitude. Under explicit compatibility conditions either an independent resistance measurement or the ER load and open fractions restore it. In the four-site pulse, resistance readings predict the sign and size of circulation even before a specific affinity-to-strength rule is chosen. A scalar redistribution trace can distinguish two proposed normalizations. None of these identities equates a historical, configuration, response and wave operator by definition.

## 1. The useful distinction between two normalizations

Use r19 (N.7b–c), (4.3–4), (4.125–127), (32.475a–b) and GR QMO 66199–66239. The latter explicitly separates historical affinity, normalized primitive transition and metric strength. On fixed labels in the simultaneous symmetric historical comparison with $\kappa>0$, let $a$ be affinity with zero diagonal, $D=\operatorname{diag}(a\mathbf1)$, $L=D-a$ and $C$ continuity. On nonisolated sites in the averaging regime,
$$
 T=D^{-1}a,\qquad P=I-\kappa L=I-\kappa D+\kappa D T,\qquad C^+=PC .
$$
Both matrices are stochastic. $T$ gives the destination conditional on leaving, while $P$ retains the probability $1-\kappa D_{ii}$ of staying. This probability follows from the displayed historical update. It supplies no permission to add self-loops to another kernel. The off-diagonal elements of $P$ are precisely $\kappa a_{ij}$. Using the defect $I-P$ and using the original $L$ therefore differ only by a common scale. Using $I-T$ loses the departure totals. For a nonregular connected graph $T$ is generally asymmetric in counting measure. It is symmetric exactly when the two degrees agree on every positive edge, by entrywise comparison. Inserting $T$ as a symmetric wave weight on an irregular graph would violate (1.46–47).

**Scalar test.** Given incoming $C$, recorded successor $C^+$ with external additions removed, and $T$, put $g=C-TC$, $b=C-C^+$. Where $g_i\ne0$ the departure fraction is $b_i/g_i$. A zero $g_i$ requires $b_i=0$ and gives no fraction. One common historical coupling requires $b_i/(D_{ii}g_i)$ constant across all informative rows and steps. A common departure fraction instead requires $b_i/g_i$ constant. Compare cross-products, with no need to fit either number. Both pass a nonzero test precisely when the inferred fractions satisfy one law and all informative degrees agree. For the four-site pulse $p\to (p,q,p,q)$, $q=1-p$, the degrees move from $2p$ to $1$. For nonconstant observations the ratio of the middle departure fraction to its initial value must be $1/(2p)$ in the historical case and $1$ with fixed departure. Equivalently use the ratio $C^Tb/C^Tg$ at each step of this regular graph. At zero coupling the historical field stays fixed, leaving the conditional destinations unobservable from that step. The common total $\sum C_i$ by itself cannot distinguish them. This test concerns redistribution only. It does not decide what multiplies the wave.

## 2. Recover a symmetric strength from normalized data

Use any independently established $T=D_W^{-1}W$ in the domain of (32.475a), with finite, nonnegative entries, unit rows, and positive degrees. On each nontrivial connected component an undirected realization requires paired support and
$$
 \prod_{i\to j\;\mathrm{on\ a\ cycle}} T_{ij}/T_{ji}=1.
$$
These tests suffice. Start from any root with relative weight one and propagate $z_j=z_i T_{ij}/T_{ji}$ along paths. The cycle test gives path independence. Set $Z_{ij}=z_iT_{ij}$. This is symmetric, has row sums $z_i$, and gives the same $T$. Every solution is $W=tZ$, $t>0$, since each ratio of neighboring degrees is forced. A different root only rescales $Z$. Include diagonal entries if present in the recorded $T$. A retained conditional-on-departure matrix alone cannot recover any dwell weight.

**Option A, static resistance.** For distinct sites $i,j$ in this component let $R_{ij}(W)$ be the effective resistance in (4.13), measured from unit injection and withdrawal on the same frozen network. Then $R_{ij}(tZ)=R_{ij}(Z)/t$ and the one reading forces $t=R_{ij}(Z)/R_{ij}(W)$. Further pairs are consistency tests. Resistance is distinct from the inverse-weight shortest path in Nature §N.7.

**Option B, mean ER load.** Use (32.184), (32.198–199), (32.354–359) on a single fixed directional context. Suppose $T$ normalizes the **mean** strengths $m_e=t Z_e$, with a common connected edge set, no uncounted entries, independently supplied binary open fractions $\pi_e>0$ and fixed positive base weights $w_e$. Each unordered pair is counted once. Then $m_e=\pi_e w_e$ and the measured load $A=\sum_e\pi_e w_e^2$ imply
$$
 \boxed{t^2=\frac{A}{\sum_e Z_e^2/\pi_e},\qquad w_e=t Z_e/\pi_e .}
$$
The positive root is unique. The base strengths for repeated contexts must agree if the same base is asserted. A zero open fraction requires a zero mean and cannot identify the base. For several disconnected components the load gives only one equation in the squared scales unless additional independent totals are available. A directional sum mixed with additional fields in (32.363) cannot silently stand in for the isolated load $A$.

A window average of instantaneous normalized transitions need not equal the normalization of the window mean. In row $i$, the difference is controlled exactly by $\operatorname{Cov}(D_{ii},T_{ij})/\mathbb E D_{ii}$, since $W_{ij}=D_{ii}T_{ij}$. Compare only rows where instantaneous normalization exists. Also, a mean weight need not act like the instantaneous weight in the wave equation. Substitution in (1.48) after averaging would omit the covariance between each strength and its field drop.

For nonbinary activation $x_e\in[0,1]$, the second moment $\mathbb E[(x_e w_e)^2]$ is at most $w_e^2\mathbb E[x_e]$, with equality for $w_e>0$ precisely for binary $x_e$ almost surely. Thus if the proposed load is a sum of second moments, the displayed recovery cannot be transferred to fractional activation from duty fractions alone. If the load is given as $\sum w_e^2\mathbb E[x_e]$ by independent definition, the algebra still works for that definition.

## 3. When the transition is not observed

On a known connected simple graph, the effective resistances **only on its positive edge pairs** already determine all positive strengths uniquely. Delete one row and column from $L$ and the same coordinate from each incidence vector $b_e$, denoting the result by $G$ and $u_e$. Then $G=\sum w_e u_eu_e^T$ is positive definite. Grounding a potential adds a constant, which leaves the edge difference unchanged. Thus
$$
 \partial_{w_e}\log\det G=u_e^TG^{-1}u_e=R_e,\qquad
 D^2\log\det G[h,h]=-\|G^{-1/2}(\sum h_eu_eu_e^T)G^{-1/2}\|_F^2.
$$
The matrix in parentheses determines every $h_e$. Off-diagonal entries give all nongrounded edges, then diagonals give the edges to ground. Strict negativity for every nonzero $h$ implies injectivity of the gradient by integration along the segment between any two positive strength vectors. An observed resistance list is consistent exactly if $\log\det G(w)-\sum_e R^{\rm obs}_e w_e$ has an interior stationary point on the positive orthant. Its uniqueness is proved above. This inverse identity leaves physical selection open. Self-weights and separate parallel-edge contributions are not identified by it.

For unknown support, all-pair data on one component give $L^+=-J R J/2$ by expanding (4.13), where $J=I-\mathbf1\mathbf1^T/N$. Taking the pseudoinverse and negating the off-diagonal entries recovers the candidate weights. Recheck connectivity, signs, zero row sums and the supplied resistances. With access only to boundary ports, the same inversion returns the static Schur response (4.8) on those ports. Unit injections at ports force zero interior sources, hence the Schur reduction. Interior edges need not be determined. A single edge of strength $ab/(a+b)$ and a two-leg chain of strengths $a,b$ have identical two-port response by (4.11), but different wave state spaces.

## 4. An observable pulse prediction

Use the separate four-site comparison, fixed labels and opposite-site sector, with symmetric strength $w_0>0$ on every bond before the pulse. At the pulse let the strengths on bonds 01,12,23,30 be $(u,v,u,v)>0$. Do not impose an affinity formula. The following tests require a static response comparison at each snapshot, measured independently of the wave, with the **same** strengths appearing in the unforced two-slice stencil. The unpulsed phase in this sector gives $l=1-\cos\omega=c_A^2 w_0$. Define
$$
 A=\frac{R_{12}-R_{01}}{R_{02}},\qquad r=R_{02}/R_{02}^{\rm before}.
$$
By the two-branch series and parallel reductions in (4.8–13),
$$
 R_{01}=\frac{2u+v}{2u(u+v)},\quad
 R_{12}=\frac{2v+u}{2v(u+v)},\quad R_{02}=\frac{u+v}{2uv},\quad
 R_{02}^{\rm before}=1/w_0.
$$
Hence $A=(u-v)/(u+v)$, $(R_{01}+R_{12})/R_{02}=(3-A^2)/2$, $u/w_0=1/[r(1-A)]$ and $v/w_0=1/[r(1+A)]$. Opposite ports alone lose the sign under $u\leftrightarrow v$.

Write $X_n=(H_0[n],H_1[n])$, $X_1=(a,b)$, $H_{j+2}=-H_j$, $Z=X_2+X_0-2\cos\omega X_1$ and $\Omega_j=\det(X_j,X_{j+1})$. Direct subtraction of the uniform stencil yields
$$
 Z=2l\left[\left(1-\frac1{r(1-A^2)}\right)(a,b)+\frac A{r(1-A^2)}(b,a)\right],
 \qquad
 \boxed{\Omega_1-\Omega_0=\frac{2l A}{r(1-A^2)}(a^2-b^2).}
$$
The full residual can detect a component along $X_1$ lost from the determinant. The coefficient comes from independent resistances and the unpulsed wave, without a rate, amplitude normalization or fitted coupling.

| Proposed $W$ | $A$ | $r$ | $Z/l$ |
|---|---|---|---|
| Fixed multiple of historical affinity | $2p-1$ | $1/(2q)$ | $(2p-1)(a+b,a+b)/p$ |
| Fixed multiple of the conditional move matrix $T$ | $2p-1$ | $1/(4pq)$ | $2(2p-1)(b,a)$ |
| Strengths stay equal and fixed | $0$ | $1$ | $(0,0)$ |

Here the prescribed historical affinity changes from $p$ on all edges to $(p,q,p,q)$, $q=1-p$, $0<p<1$. The second row is symmetric because each snapshot is regular. Outside $p=1/2$ the two responding alternatives give different full vector predictions for every nonzero $X_1$. Indeed their difference is a nonzero multiple of $(a+b-2pb,a+b-2pa)$, whose kernel is zero on that domain. When $a^2=b^2$ both give zero circulation change and the residual is indispensable.

**Source boundary.** The QMO historical pulse, Atlas scalarized transition, static network response, mean occupancy and native wave evolution have different domains. These derivations give ways of comparing independently established records. It would be circular to evaluate $R$ using a candidate law and then cite the derived agreement as evidence for the same law. P1 remains paused. The conditional ER200 metric is unchanged. Run `python3 -I -B check_strength.py` for symbolic checks.
