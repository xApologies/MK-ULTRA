# A finite quantum realization of two angular channels

**New conditional result.** Three states per site suffice to match the complete free vacuum two-point function at every integer time on the positive-frequency subspace. A larger finite local occupation bound gives exact higher vacuum moments through a calculable order. This construction tests compatibility with finite state counting. Its generator and field need additional locality checks.

The inputs are the [QMO wave branch](https://github.com/xApologies/MK-ULTRA/blob/b64366b63976aba49dfb657ad3d87b3bd4ddfe14/api/gr-qmo/api/GR_QMO_API_FULL_CURRENT/GR_QMO_API_CURRENT_CANONICAL.md#L53650-L53706), [U0–U3](https://github.com/xApologies/MK-ULTRA/blob/b64366b63976aba49dfb657ad3d87b3bd4ddfe14/api/gr-qmo/api/GR_QMO_API_FULL_CURRENT/GR_QMO_API_CURRENT_CANONICAL.md#L66282-L66411), [the optional bosonic representation](https://github.com/xApologies/MK-ULTRA/blob/b64366b63976aba49dfb657ad3d87b3bd4ddfe14/api/gr-qmo/api/GR_QMO_API_FULL_CURRENT/GR_QMO_API_CURRENT_CANONICAL.md#L66453-L66461) and [r19 §3.54](https://github.com/xApologies/MK-ULTRA/blob/b64366b63976aba49dfb657ad3d87b3bd4ddfe14/framework/aera/r19/edition/chapters/0003-Quantum.md#L2038-L2078). As in §4 of the angular transport calculation, assume a physical oriented transverse screen and independently admitted profiles $\sqrt2(a\cos2\theta+b\sin2\theta)$ at each site. The map $S f=2\langle f(nn^T-I/2)\rangle$, $n=(\cos\theta,\sin\theta)$ with uniform unoriented angle, takes these isometrically to the unit Frobenius basis $E_+,E_\times$ of traceless symmetric screen tensors. A rotation by $\psi$ acts through $2\psi$, so the circular combinations have weights $\pm2$. Assume parallel transport trivializes this pair, both copies see the same fixed real symmetric graph, and the physical readout agrees with $S$. These are essential hypotheses. The scalar ER98 cell alone does not furnish them.

## 1. Invert the update with the correct residue

Write $G=c_A^2 L=\sum_x x P_x$, $0\le x\le4-\delta$, $\delta>0$, and $\Omega=2\arcsin(\sqrt G/2)$, with eigenphases $\omega_x$. Set one update and the quantum phase scale to unity. Drop $x=0$ from the radiative field. A unit impulse there would require linear growth $n$ for $n>0$, impossible for a bounded observable of a finite stationary unitary system.

For normalized boson operators on each orthonormal positive mode, a Hermitian oscillator with vacuum transition amplitude $c$ gives $i\langle[Q(n),Q(0)]\rangle=2|c|^2\sin(n\omega_x)$. Unit response at step one fixes $|c|^2=(2\sin\omega_x)^{-1}$. Thus for a common screen and unit kinetic normalization the vacuum kernel and retarded impulse are

$$
 W_n=\sum_{x>0}\frac{e^{-in\omega_x}}{2\sin\omega_x}P_x\otimes\Pi,
 \qquad R_n=-2\mathbf1_{n\ge0}\operatorname{Im}W_n,\qquad
 \Pi=\sum_{a=+,\times} E_a\otimes E_a .
$$

$\Pi$ projects onto the screen tensors. If the physical axis varies by mode, use its own projector inside the sum. The jump at zero is $(I-P_0)\otimes\Pi$. Fourier summation at $\operatorname{Im}\nu>0$ gives

$$
 \sum_{n\ge0}e^{in\nu}R_n
 =\sum_{x>0}\frac{P_x\otimes\Pi}{x-4\sin^2(\nu/2)} .
$$

The residues in $\nu$ at $\pm\omega_x$ are $\mp P_x\otimes\Pi/(2\sin\omega_x)$. The positive spectral weight equals the negative of the positive-frequency residue in this retarded convention. Per simple graph mode the numerator has rank two. A paired stress exchange multiplies it by $\kappa_q^2/4$ if both projected vertices have exactly the r19 normalization. Neither the recurrence nor isometry alone fixes the physical source strength. Where $x\sim v^2|k|^2$, the low-frequency denominator is $v^2|k|^2-\nu^2$ to leading order. A physical momentum map and calibrated time are still required.

## 2. Finite sites and exact agreement

Take two boson modes per site. Use the full Fock space only as a comparison, with one-body generator $\Omega\otimes I_2$, number-preserving second quantization $H$ and vacuum $|0\rangle$. For a site and polarization $j$ use $Q_j=b(f_j)+b^\dagger(f_j)$, where $f_j=(\sum_{x>0}P_x/\sqrt{2\sin\omega_x}\otimes I_2)e_j$. This realizes $W_n$ directly. Leaving zero modes in $H$ gives a possibly degenerate vacuum, with no zero-mode insertion.

Let $P$ cap the **total** occupation of each site at an integer $M\ge1$. This treats both helicities symmetrically. Use $H_M=PHP$ and $Q_{j,M}=PQ_jP$ on the range of $P$. Local dimension is $(M+1)(M+2)/2$. Positivity, self-adjointness, the vacuum, number and global screen rotations survive compression. Each bond term summed over both polarizations and paired with its adjoint preserves number and global screen rotations. On total particle number $r\le M$ the projection is the identity and dynamics are exactly free.

**Claim.** Vacuum words of at most $2M+1$ linear fields agree with the free theory at arbitrary times, with any ordering. Expand into raising and lowering steps. Every nonzero vacuum path returns to zero and reaches at most half the word length. Evolution between steps preserves particle number. Consequently no such path sees the cap. In particular $M=1$ gives every two-point function and its pole exactly. On the ER98 unit cell at $c_A=1/2$ the assumed angular extension has 46 positive channels, four at $x=3/4$. The latter four are gapped.

The first possible discrepancy has a closed form. For any single profile $f=(f_i)$ with $f_i\in\mathbb C^2$ and $Q=b(f)+b^\dagger(f)$,

$$
 \langle Q^{2M+2}\rangle_0-\langle(PQP)^{2M+2}\rangle_0
 =(M+1)!\sum_i\|f_i\|^{2M+2}.
$$

Only the path raising $M+1$ times before lowering can differ. The discarded component has all $M+1$ particles on the same site. Different sites are orthogonal and the bosonic norm squared there is $(M+1)!\|f_i\|^{2M+2}$. For a flat normalized mode on $N$ sites this gives $(M+1)!/N^M$. Exact finite-matrix canonical commutation remains impossible by the trace identity.

## 3. A limit at fixed local dimension

Even $M=1$ allows convergence for fixed-order vacuum words of sufficiently spread profiles over bounded times. Assume uniformly bounded one-body norms of all profiles and that every freely evolved profile needed in the word has maximum site norm at most $\epsilon_N\to0$ throughout the time interval. This holds for normalized extended eigenmodes bounded by $C/\sqrt N$. The physical prefactor can diverge for soft modes, so the hypotheses must be checked on the actual profiles.

Every intermediate free state is a finite sum of symmetrized products of these vectors with bounded coefficients, by the creation and contraction rules. For a tensor product, the squared norm of the part with a given pair at the same site is bounded by $\epsilon_N^2$ times the product of the other bounded norm factors, by summing $\|u_i\|^2\|v_i\|^2$. Sum over pairs and permutations. Thus $\|(1-P)\psi(t)\|=O(\epsilon_N)$ for each intermediate state. On sectors through word length $r$, $\|H\|\le r\pi$ and each field acting there is bounded by $2\sqrt{r+1}\|f\|$. During free evolution the projected state solves the compressed equation with forcing $PH(1-P)\psi(t)$. Its integrated norm is at most $r\pi |t|\sup_s\|(1-P)\psi(s)\|$. At each insertion the extra error is bounded by $\|PQ(1-P)\psi\|$. Induction through the fixed word gives an $O(\epsilon_N)$ vacuum error. This is a controlled moment limit for specified observables, without an exact finite canonical algebra.

## 4. Where U2 still bites

The construction satisfies U1 for the displayed local capacity and uses the U3 phases. It does not establish full U2 for the native projectors or interactions. On a periodic gapless branch, direct positive one-particle hopping with finitely many bands cannot have a smooth nonnegative Bloch matrix and a linear acoustic energy simultaneously. Along signed momentum $t$, each unit vector in the zero kernel has nonnegative expectation, minimized at zero, uniformly $O(t^2)$ for a twice differentiable matrix. The min–max principle bounds every initially zero eigenvalue by $O(t^2)$. Exponentially summable translation-invariant hopping would be smooth. Here $\Omega\sim v|t|$ escapes smoothness, and the unit-response readout also has a singular low-mode factor. A fixed finite matrix alone provides no uniform locality bound. This obstruction is specific to the direct positive hopping realization. A collective interacting carrier could evade it.

The next comparison requires the actual native generator, its admissible projectors and two independently excited profiles on one History. A projected stress coupling must survive both channels and satisfy the same clock and units. Neither a universal soft theorem nor a local interacting graviton follows from these vacuum moments.

Run `python -B quantum_check.py` with NumPy. The checks use a three-site path and the ER98 unit graph. The convergence estimate is analytical.

## 5. How far the locality obstruction reaches

The strength of a no-go result depends on what the wave equation is required to describe. The following tests distinguish a one-particle block, a ground-state response and a full operator identity. They concern periodic families with arbitrarily many cells. One finite network need not contain a continuous momentum interval.

### A. Any fixed number of positive auxiliary bands

Let $K(t)$ be a finite Hermitian matrix of excitation energies along a signed momentum line, twice continuously differentiable and positive semidefinite on both sides of zero. The matrix may contain arbitrary mixing and arbitrarily many **fixed** auxiliary bands. Set $P=\mathbf1_{\{0\}}(K(0))$ and $s=\operatorname{rank} P$. For $u\in\operatorname{ran}P$ the expectation has a minimum at zero. Polarization gives $PK'(0)P=0$. Taylor expansion gives

$$
 0\le PK(t)P\le \tfrac12 t^2\sup_{|v|\le |t|}\|K''(v)\| P.
$$

If $s>0$, min–max with this trial subspace bounds all $s$ lowest eigenvalues by the same expression. The others remain separated from zero by continuity. If $s=0$, the gap persists. No compression of the resolvent by frequency-independent readout vectors can create a missing pole. Eliminating auxiliary amplitudes by an exact Schur complement gives the same compressed resolvent where defined. Thus auxiliaries of this type cannot turn the result into a linear positive excitation. A uniformly nonsingular smooth positive kinetic metric reduces by conjugation with its inverse square root to the same case.

This argument requires actual energies measured from a ground state and no phase folding. Discrete samples alone can alias energies near a multiple of $2\pi$. The argument does not concern a positive **squared** frequency, indefinite dynamical matrices, particle–hole transitions, infinitely many accumulating bands, a nonsmooth positive projection, or the many-body spectrum of a general interacting Hamiltonian.

### B. Even a ground-state pole has a price

Assume a translation-invariant ground state, local fields of uniformly bounded norm and the unit-response pole of §1 with nonvanishing physical overlap down to $k=0$. On an acoustic branch $\omega(k)\sim v|k|$ the connected equal-time positive spectral weight of a coupled component is bounded below by $c/|k|$ on the coupled directions, for some $c>0$. Extra positive spectral channels cannot cancel that weight. Absolutely summable connected correlations would have a bounded Fourier transform. Thus this identification excludes a product or exponentially clustering ground state with such a local observable. In one spatial dimension the weight even has divergent integral, contradicting bounded on-site variance in the thermodynamic limit. In higher dimensions this integral test alone permits long-range correlations. A vanishing form factor, an unbounded or nonlocal field, different source normalization, a gap or an infrared cutoff changes the hypothesis.

### C. The operator equation is substantially stronger

**Claim.** Consider the full tensor product of finite-dimensional sites on a periodic lattice, with finitely many sites and fields per cell. Let $Q_{a,j}$ be translates by cell $j$ of fixed finite-support Hermitian observables, with index $a$ inside the cell. Suppose unitary Heisenberg evolution obeys the exact unforced linear recurrence of §1 as an operator identity for every integer time. Let $G(k)$ be its periodic Hermitian spatial matrix. On a smooth isolated dispersion branch $\omega(k)$ with a nonzero second derivative in some direction on an open patch, these observables must have zero nonconstant operator component on that branch. This conclusion does not require a quadratic Hamiltonian or a chosen ground state.

**Proof.** Subtract normalized traces, which satisfy the same recurrence by tracial invariance. The symmetric combination at steps $n$ and $-n$ is
$$
 \tfrac12[Q(n)+Q(-n)]=T_n(I-G/2)Q(0),\qquad T_n(\cos\omega)=\cos(n\omega).
$$
Each component on the left has operator norm bounded by its initial norm. On the right, assume finite-range $G$ for simplicity, so at fixed $n$ there are finitely many terms.

Expand a component in translated tensor strings of a fixed orthonormal Hermitian single-site basis for normalized trace, including the identity. All nonidentity strings occurring have bounded diameter independent of $n$, since the right side only translates the original observables. For any one nonempty pattern $B$ let $d_j$ be its translated coefficients. Their sum of absolute values is bounded independently of $n$. To see this, split translations into finitely many colors such that copies of the support in one color are farther apart than the maximal string diameter. On each such block use density proportional to $I+\operatorname{sgn}(d_j)B_j/\|B\|$, with the normalized trace state elsewhere. No contributing string can touch two blocks. Orthogonality and the vanishing trace outside the selected patterns give expectation $\sum_{j\text{ in color}}|d_j|/\|B\|$. The uniform norm bound and summation over colors prove the assertion.

Collect the pattern coefficients of all components as a Fourier vector. It equals $T_n(I-G(k)/2)a(k)$, where $a$ is its initial vector. Multiply by a smooth cutoff inside the patch and the smooth spectral projector of the selected eigenvalue or constant-multiplicity cluster with the same phase. This preserves the uniform Fourier-coefficient $\ell^1$ bound by convolution with an absolutely summable sequence. A nonzero component would give a smooth nonzero amplitude $b$ supported on a smaller patch and the function
$$
 b(k)\cos(n\omega(k)).
$$
Shrink the patch so a directional first derivative stays nonzero and the second derivative in the same direction stays bounded away from zero. Such subpatches exist wherever the stated curvature and nonzero amplitude persist. Parseval and integration by parts in the oscillatory cross term give squared Fourier $\ell^2$ norm tending to $\|b\|_2^2/2>0$. But each Fourier coefficient is uniformly $O(n^{-1/2})$. Indeed along the chosen direction the phase $\pm n\omega(k)-j\cdot k$ has monotone derivative on the small patch and second derivative of magnitude at least $cn$. The zone with first derivative at most $\sqrt n$ in absolute value has length $O(n^{-1/2})$. Off that zone, one integration by parts costs $O(n^{-1/2})$ uniformly in $j$, since the reciprocal derivative has that size and bounded variation of the same order on each side. Integrate over the bounded transverse support. The inequality $\|d\|_2^2\le\|d\|_\infty\|d\|_1$ now contradicts the positive limit. This proves the claim.

For a simple moving acoustic band in a finite-range periodic graph with the strict U3 margin, a curved patch must occur on any open region of nonconstant smooth dispersion. Otherwise the phase is affine there. Along a line with nonzero slope, analyticity would continue $\det[G(k(t))-4\sin^2((a t+b)/2)I]=0$ from that interval to all real $t$. Some $t$ would give eigenvalue 4, excluded by U3. The proof also applies to families of large tori with identical local rules, by taking the torus large enough to avoid wraparound at each fixed $n$. Constraints that restrict all tested states, nonlocal or unbounded fields, a recurrence only for selected matrix elements or linear response, and a finite observation horizon evade this argument. In particular the cap construction of §2 claims a vacuum kernel, not this operator identity.

### D. Does filling an incidence dilation solve the problem?

Let $B^\dagger B=G$, $D=\left(\begin{smallmatrix}0&B^\dagger\\ B&0\end{smallmatrix}\right)$ and $F=2\arcsin(D/2)$. For unit $Gv=xv$ with $x>0$, the orthonormal modes $(v,\pm Bv/\sqrt{x})/\sqrt2$ have energies $\pm\omega_x$. An empty reference lies between them. Discarding the negative subspace by spectral projection reintroduces the nonsmooth positive energy. With unrestricted boson occupation the negative branch makes the empty-reference Hamiltonian unbounded below.

For fermions, filling every negative mode and leaving positive modes empty does give a ground state after subtracting the filled energy. A vertex Majorana $\gamma_v=c_v+c_v^\dagger$ on a real mode creates a particle and a hole, each with squared amplitude $1/2$ and energy cost $\omega_x$. Thus its vacuum two-point function is $e^{-in\omega_x}$. This evades A by using energy differences. It still needs the factor $1/\sqrt{2\sin\omega_x}$ for the normalized response. Crucially the probe is odd. Different vertex Majoranas anticommute. Even dressing by a **shared** auxiliary Majorana $\chi$ does not fix this, since $(i\chi\gamma_i)(i\chi\gamma_j)=\gamma_i\gamma_j$ for $\chi^2=1$ and the probes share support. Independent local auxiliary modes in an uncorrelated parity-even reference instead kill off-site two-point functions. A local even composite with a different correlated reference needs its own spectrum and matrix elements. The filled construction therefore establishes a positive transition example, without supplying the local bosonic graviton observable.


### E. The actual ER98 cell fails the independent-site operator test at every admissible speed

There is an even shorter finite-volume obstruction. Suppose each component $Q_i$ of **one** wave copy acts solely on its own finite site, with arbitrary on-site auxiliaries, and all product states are available to test the operator identity. Let $w_i$ be its largest eigenvalue minus its smallest. Set $A=I-c_A^2L/2$ and $C_n=T_n(A)$. The width of the average of $Q_i(n)$ and $Q_i(-n)$ is at most $w_i$ by unitary invariance and subadditivity. The width of the corresponding linear combination of initial observables is exactly $\sum_j |(C_n)_{ij}|w_j$ because both extremal choices can be attained independently on the tensor factors. Therefore
$$
 w\ge |C_n|w
$$
entrywise. At step one, $A$ is symmetric stochastic with strictly positive diagonal by U3. On a connected graph with $c_A>0$, summing forces $w=Aw$, so all widths are equal. If any probe is nonconstant this common width is positive. Each $C_n$ has row sums one. The inequality bounds every absolute row sum by one, forcing every entry to be nonnegative.

Now take a positive eigenvalue of multiplicity $m\ge2$ in the **scalar** graph and let its phase be $0<\omega<\pi$. The nonnegative sequence $g_n=\operatorname{tr} C_n$ has Cesàro mean one from the unique zero eigenvalue. The mean of $g_n\cos(n\omega)$ is $m/2$ by orthogonality of distinct unit phases. Consequently $g_n(1-\cos(n\omega))$ is nonnegative and has mean $1-m/2\le0$. Equality would force it to vanish identically. Indeed a bounded nonnegative sequence of zero mean has zero mean square, which for a finite trigonometric sum equals the sum of squares of the combined Fourier coefficients. But $g_1=\operatorname{tr}A>0$ and $1-\cos\omega>0$. This is impossible.

The ER98 unit graph has two independent eigenvectors at $\lambda=3$. Hence for **every nonzero speed satisfying the strict margin** the exact all-state recurrence cannot be the evolution of nonconstant independent on-site Hermitian probes. At $c_A=1/2$ the contradiction is already visible at step two. The zero-indexed site 0 has $(C_2)_{00}=-3/8$ and absolute row sum $7/4$. The result does not assume a locally generated unitary, positivity of its energy or a ground state. It concerns a stronger demand than a wave rule for selected amplitudes. Overlapping or constrained observables, a projected response or a recurrence for matrix elements alone are different possibilities. The finite-cap vacuum realization above uses precisely such a weaker requirement.
