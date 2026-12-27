# A changing network with a checkable radiation sector

New research proposal for private evaluation. The notation in this supplement is local. No formulas or names have been inserted into the source. References to (1)–(13) on their own are to the expanded response PDF. Chapter-qualified numbers identify the frozen r19 reader.

## What the model tests

An observer who can see only the average of a pair cannot generally reconstruct the difference. That simple fact allows an exact example. A changing network can look stationary to one observer and become unstable in data that the observer cannot see. The graph supplies the frequencies. Obtaining the observed polarizations additionally requires a choice of physical states. We show exactly where that choice enters.

The first numerical test reproduces the supplied worked example. The second changes both the cell stencil and the routing inside each cell. Only the stencil changes the dispersion of the mean. The earlier 20-page proposal uses a different axis-plus-second-neighbor stencil with a different fourth moment. Keep the three examples distinct.

### 1. Inputs, outputs and possible failures

| Choice | What it supplies | What the choice does not explain |
|---|---|---|
| Two sites per cell of an odd periodic grid, side count N at least 7 | A graph with recognizable pairs and squares | Why any proposed microscopic dynamics selects this family |
| Conductances constant within two edge classes, matched row sums | A closed Laplacian on the averages | Why the hidden routing should be measurable |
| Activation alternates between matching and mixing | A specified nonautonomous evolution of the records | A matter-driven law for the connectivity |
| A common physical length a and update duration T | A unit convention with speed c = sa/T | Why this equals the speed of light measured with matter clocks |
| Nine unoriented directional records per site, with three consistency tests | Six possible spatial tensor components | Why a tensor should be preferred over a scalar |
| Four temporal records, flat signature, commuting derivative multipliers, a two-derivative self-adjoint gauge equation | A constrained visible field with two propagating components | Generation of spacetime gauge symmetry from earlier aera structures |
| Constant G, conserved matter stress, prescribed source coupling | A weak static check in the same linear system | The value of G, nonlinear self-coupling or matter dynamics |
| A fixed low band, real conjugate modes, a chosen oscillator representation | A bound on the mismatch of two free evolutions | Interacting quantization or ultraviolet completion |

The graph variables are entries of a wave record, not signed conductances. The raw arrays of the simulated network may be restricted to particular initial data. A generic collection of 13 independent channels need not satisfy the field constraints. Those constraints are additional physics. The hidden sector here is a linear diagnostic with no assigned stress or quantum interpretation.

### 2. Recovering coordinates and weights

The cell graph is the Cayley graph on three cyclic factors with displacements whose entries are 0 or ±1 and whose sum of absolute entries is one or two. This definition is a premise. A reconstruction can later be checked without node labels. The internal pair link is uniquely strongest in either snapshot. Contract the pairs and discard weights for the coordinate test.

For displacement d the number of shared neighbors is the size of the intersection of the displacement set with its translate by d. Enumeration gives eight for an axial edge and six for a face diagonal. Axial opposites have only the original vertex as a common axial neighbor. Every nonopposite pair completes one square. Orient three opposite pairs at one root. Transport straight axes by opposites, transverse axes by the squares. On the exact product graph the transported frames are restrictions of the same three translations, so loops close modulo N. The Python test permutes all labels, visits each vertex, rejects conflicts and compares every reconstructed neighborhood. The remaining freedoms include translation, sign choices and permutation of axes. The graph alone does not choose a handedness.

For a real symmetric graph Laplacian each opposite pair contributes twice its edge weight times one minus the cosine of the phase. There are six axial neighbors and twelve face-diagonal neighbors. With weights A and B, equation (5) of the report follows. At second order the coefficient is A+4B. At fourth order the pure coefficient is −(A+4B)/12 and the mixed coefficient is −B. Normalization and absence of a direction-dependent quartic correction imply A=1/3 and B=1/6. This is the 19-point Laplacian including the central site, familiar from isotropic lattice discretization. It is not a new fundamental law.

Writing yᵢ=sin²(qᵢ/2), the cancellation-safe eigenvalue is

$$
\lambda(q)=4\sum_i y_i-\frac{8}{3}\sum_{i<j}y_i y_j.
$$

The corner values as the number of negative cosines runs from zero through three are 0, 4, 16/3 and 4. Separate affinity in each cosine bounds the entire symbol. The leading spatial eigenvalue becomes $a^2|k|^2$. The quartic coefficient is isotropic. The next coefficient is $\sum_i q_i^6/360+\sum_{i\ne j}q_i^4q_j^2/72$, without a product of all three squared components. It therefore cannot be a multiple of $|q|^6$. Rotation symmetry at finite spacing remains limited.

For a second dimension check let $P_N(u)=N^{-3}\sum_q e^{-u\lambda(q)}$. Then $-2uP'_N/P_N$ is the heat dimension in (12.98) evaluated for the mean. On the infinite product, the sum becomes a normalized frequency integral. The unique zero is quadratic, and the region outside a small ball has a positive spectral minimum. With $r=\sqrt{u}q$ the rescaled integrals for P and for $-uP'$ have Gaussian domination because the symbol lies between positive multiples of $|q|^2$ inside the ball. Their ratio tends to $3/2$. Thus the dimension tends to three if the infinite-volume limit is taken first. At fixed N the constant mode dominates late diffusion and the same ratio tends to zero. Neither limit identifies diffusion time with a physical clock.

### 3. A changing graph and two independent stability tests

Let the internal weight of each pair be 1/2. For an edge of weight w on the cell graph, the two-by-two routing is w times the identity on even steps and w/2 times the all-ones matrix on odd steps. These choices can be expressed in the activation variables of (32.182)–(32.185) with base weight w, activation 1 or 0 on a matching step and 1/2 on a mixing step. Use a threshold in (0,1/2] if an active edge set is needed. Keep the full Laplacian of the weighted links. These choices do not follow from the activation definition.

Write $u=(U_++U_-)/2$ and $v=(U_+-U_-)/2$. Adding and subtracting the records diagonalizes both routing matrices. The difference sees the internal link twice, hence a stiffness of one. The matching step has the same external Laplacian as the mean. A mixing step has zero incoming difference and weighted external degree four. The average sees the same cell graph every step. For a fixed prescribed schedule, arbitrary variations of the two-component records at fixed endpoints also give this system from (2.5) using the symmetric full Laplacian at each step in the potential. One cannot reuse a conserved energy proved for a fixed graph on the entire time-varying system.

At a mode the transfer matrix for coefficient x has rows (2−x, −1) and (1, 0). The mean has x=s²λ. Every nonzero mean mode is strictly oscillatory when $s^2<3/4$. The zero mode has a linear solution. Compare equal means at the first two times if a constant zero sector is intended. For the hidden part the two-step matrix is the product in order odd times even. Its determinant and trace are (7). Each step's individual bound x<4 is insufficient.

At s=1/2 the hidden trace is between −1.6875 and −0.6875. The compact range has a margin from both endpoints, giving uniformly bounded powers by the characteristic equation. At s=0.60, mode (16,16,0) on the 33³ grid has λ≈5.32728, unstable even though both single-step matrices are elliptic. This failure holds for generic initial histories with a component along the expanding eigendirection. The average for opposite hidden inputs still agrees. At absolute trace two a diagonalizable repeated root is possible only for a scalar matrix. Otherwise histories with a generalized eigenvector can grow linearly.

**Indistinguishability theorem for this family.** For equal initial cell means at two consecutive steps and any sequence of row- and column-balanced pair routings with the same intercell totals, applying C to each next update reproduces (4). Induction proves equality of the entire mean history. Every subsequent function of this history has equal outputs, including readout, probabilities and detector statistics defined solely from it. Even a perfect measurement of these quantities cannot distinguish the switching network from a stationary member. This is an exact structural limitation. A physical difference would need an independently derived observation of the hidden sector or new coupling that breaks this equality.

### 4. One field operator with explicit constraints

At each site let the directional record for unit vector e be $b(e)=e^T h e$. Records on opposite directions of the same line count once. For the two face diagonals in an ij plane, $b_++b_-=b_i+b_j$ and $b_+-b_-=2h_{ij}$. With the three axial values these equations give a unique symmetric spatial matrix on the admitted image. The code verifies rank six and detects a single inconsistent record. This is a local set of directional records at sites, not a declaration that a shared edge's two endpoints carry an identical wave value.

Supply four temporal components and a flat background with signature (−,+,+,+). All following equalities are Fourier identities in the visible sector. Use independent signed spatial frequencies of an odd lattice, and a signed temporal branch strictly between −π and π with real fields obtained by conjugate pairing. Use p from (9), and derivative symbols $ip_\mu/a$. Their quadratic contraction agrees with the second-order update. These multipliers commute and reverse sign under simultaneous frequency reversal. The spatial square root and temporal half-step symbol are generally nonlocal on the integer grid. This choice is not a proof of locality or of exact Lorentz symmetry in the native dynamics. The temporal zero sector is treated separately. No discrete product rule is assumed.

For symmetric H write $v_\nu=p^\rho H_{\rho\nu}$ and $\mathrm{Htr}=\eta^{\rho\sigma}H_{\rho\sigma}$. Assume a self-adjoint linear equation containing two powers of p, with no tensors beyond the background metric and the displayed contractions. For the two trace-mixing terms self-adjointness equates their coefficients. Under the shift $H_{\mu\nu}\mapsto H_{\mu\nu}+p_\mu\xi_\nu+p_\nu\xi_\mu$ the changes in v and Htr are $p^2\xi_\nu+p_\nu(p\cdot\xi)$ and $2p\cdot\xi$. In (10) the remaining structures have coefficients

$$
(\alpha+\beta)p^2(p_\mu\xi_\nu+p_\nu\xi_\mu)
+2(\beta+\gamma)p_\mu p_\nu(p\cdot\xi)
+2(\gamma+\delta)\eta_{\mu\nu}p^2(p\cdot\xi).
$$

Use generic non-null p and both transverse and longitudinal parameters to conclude that all three sums vanish. Testing only radiative null p would miss conditions. Normalization $\alpha=1/2$ gives the linearized Einstein operator in this symbol convention. Contraction by $p^\mu$ gives zero for every H. Thus the normalized sourced equation $\mathcal E/a^2=8\pi G T_{\mu\nu}/c^4$ requires a conserved source in the same convention. No common amplitude for gravity and matter has been deduced independently.

On a nonzero null momentum the gauge fixing (11) sets the time row and column to zero. The 0j equations give $v_j=p_j\mathrm{Htr}$. The transverse diagonal of (10) now gives $|\mathbf p|^2\mathrm{Htr}=0$. This kills the trace and the remaining contraction. Conversely all such tensors solve the vacuum equation. Their spatial screen has two real linear polarizations per real harmonic. In a screen basis, diagonal entries u and −u and off-diagonal v rotate by twice the basis angle, as in r19 (1.127)–(1.131). This is a passive statement. The finite graph has no arbitrary active rotation group. Away from the massless characteristic one can gauge the trace-reversed divergence to zero because it changes by $p^2\xi$. Then (10) forces the trace reversal of H to vanish, hence H is gauge. These arguments agree with the computed ranks.

A shift-invariant tidal observable, with the stated Fourier convention, is
$$
2a^2 R^{(1)}_{0i0j}=p_0^2 H_{ij}+p_i p_j H_{00}-p_0(p_iH_{0j}+p_jH_{0i}).
$$
Substitution cancels the three pairs of shift terms. On the temporal-zero representative this reduces to the wave tensor times $p_0^2$. The test uses this combination on two complex representatives with independent hidden data. It compares the normalized results at equal phase. Every trial transports all 13 channels for each copy. The test chooses a null-space amplitude of (10) and its phase first. It verifies preservation of the physical constraints for admitted waves. It does not show that arbitrary initial data relax into the admitted space.


### 5. Where the boundary map acts

For the regular positive-frequency branch obtain the mean records C and their spatial Fourier amplitudes by taking two consecutive updates. For each retained harmonic the two fields at steps 0 and 1 have branch coefficients A and B determined by $A+B=U_0$ and $A e^{-i\theta}+B e^{i\theta}=U_1$. The determinant is $2i\sin\theta$ and is nonzero on the strict band. Pair conjugates to obtain real fields. The actual single-mode simulation extracts the coefficient directly from its known spatial harmonic using the orthogonality of the opposite wave vector. Do not infer that two different temporal branches can always be separated from just one spatial snapshot.

On each branch check membership in the dyad image, decode it, require (10), then apply (11). A change of representative shifts the removed vector by exactly the change, leaving the spatial TT block unchanged. A resolution cutoff then retains the desired modes and reconstructs the tensor by Fourier interpolation. Thus one candidate for the projection in (1.67) is the averaging and admissible representative calculation. A candidate resolution readout is band selection and interpolation. This statement uses the assumed persistent input sector. No proof identifies this domain with the complete native Time Shell.

For each retained ± branch, use either the actual frequency $\omega_a=\theta/T$ for an interpolant or the limiting frequency $cK$ for the continuum solution. The first reproduces the discrete samples. The second solves the vacuum linearized Einstein equation in the chosen flat gauge. At fixed nonzero a they generally differ. Filtering away hidden states loses those states. The reduced identification only covers the visible sector.

Let the periodic continuum branch amplitudes be $B_\pm(k)$ with no zero mode. Assume $S^2=\sum_{k,\pm}K^6\|B_\pm(k)\|^2<\infty$ and fixed c, s. For $aK\leq\epsilon$ below a fixed small cutoff, (6) and the Taylor series of arcsin, uniform on directions, give $|\omega_a-cK|\leq C a^2K^3$. The direction of the chosen spatial symbol is precisely k, so the TT representative need not be rotated as the grid changes. Match the branch amplitudes and truncate in Fourier space before sampling. At bounded time the retained L² error is at most $\sqrt{2}C|t|a^2 S$ by Parseval and the phase bound. The discarded tail has L² norm at most $\sqrt{2}(a/\epsilon)^3 S$. This bound uses matched physical representatives and spectral truncation. It does not bound raw site sampling with aliasing or reconstruct the unseen states.

For the optional free quantization use the single-harmonic construction on pp. 14–16 of the earlier gravity note. Keep a fixed finite set of nonzero modes, identify orthonormal number bases across the two free models, normal order each generator and restrict to at most M excitations. For any number vector the modulus of the phase difference is bounded by the sum of occupation times $|t|\,|\omega_a-cK|$. The maximum bounds the diagonal operator, proving (13). The finite-sample times and branch interpolations both obey this inequality. It gives no norm convergence on arbitrary occupations and does not equate the physical inner product to one derived from the original ER source.

### 6. Weak matter control and empirical limits

For static density contrast, take $p_0=0$, $H_{00}=-2\Phi/c^2$, $H_{0i}=0$ and $H_{ij}=-2\Phi\delta_{ij}/c^2$. The trace-reversed perturbation has only its 00 component, $-4\Phi/c^2$, and is divergence free. The time-time component of (10) gives $-\lambda\Phi/a^2=4\pi G\rho$. The spatial components vanish. For total density contrast of zero mean, invert at all nonzero k and set the arbitrary constant in the potential to zero. A nonzero mean is incompatible since the graph Laplacian sums to zero. The numerical example takes c=G=1, side $2\pi$, and $\rho=10^{-5}(\cos x+0.35\sin(y+2z))$. The continuum reference potential is $-4\pi\,10^{-5}(\cos x+0.07\sin(y+2z))$. The usual slow-body acceleration follows with the additional geodesic assumption, as in (2.102). The test is periodic and uses density contrast, not an isolated body's asymptotic field. No nonlinear matter backreaction is solved.

For the original worked example $\lambda=4\sum_i\sin^2(q_i/2)$. In the improved spatial stencil the numerator of the ith component of the original group velocity is multiplied by $(1+\cos q_j+\cos q_k)/3$ for the other two indices. In either case the common denominator is $\sqrt{\lambda(1-s^2\lambda/4)}$. Projecting onto the fixed unit direction gives (2) in the first case and (8) in the second. At constant frequency in the first case the rough upper spacing estimate is
$$
a_{\rm est}=\frac{c}{2\pi f}\sqrt{\frac{8\times3\times10^{-15}}{F-s^2}} .
$$
This assumes subluminal gravitational propagation, unmodified photon speed, a fixed lattice frame, constant scale and $K\simeq2\pi f/c$. The event comparison [1] uses a minimum distance of 26 Mpc and emission timing assumptions including a possible 10 s delay. A broadband dispersive test needs a propagation integral, source and detector model, bandwidth, uncertainties and a justified electromagnetic reference. If photons share the same delay, a comparison of the signals only tests the difference. There is no direct estimate of aera’s physical scale here.

### 7. What would count as a stronger result?

The bare graph wave law admits a scalar with identical dispersion. An otherwise admissible fixed routing has the same mean wave. A different stencil with the same leading speed has a different angular correction. These three comparisons identify independent missing steps. Supply an upstream rule that selects a graph family and an independent clock, show why the symmetry and matter constraint are necessary, and derive an observable bearing on hidden-state dynamics before comparing with data. A new status label cannot replace any of these steps.

References [1]–[5] are linked on p. 14 of the report. The external literature establishes context. The switching prescription, tests, estimates and their limitations here are independent calculations on a proposed realization.

