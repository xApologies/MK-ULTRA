# Astraeus • Which Helicon variations reach a tensor?

The smooth Atlas has a way to carry all transverse, trace-free spatial patterns in its curvature readout. On a round continuity sphere, the answer depends sharply on which changes of the connection are allowed. The scalar profile in the recovered static solution gives **zero linear anisotropy about a constant background**. The more general connection space already written in the Atlas allows an invertible response to an entire sector of tensor variations. The distinction matters for any attempt to build a graviton. A motion law and a physical identification of that sector are still needed.

This is a new deduction within the test geometry. The proof never uses P1, a chosen metric perturbation, a fitted coefficient or the target graviton rotation to define an input law.

## 1. Forward trace and its first undecided input

Q denotes line numbers in the pinned GR_QMO_API_CURRENT_CANONICAL.md. Other numbers refer to the frozen r19 chapters.

| Starting data | Mathematical operation actually available | Limit on using it here |
|---|---|---|
| Time-Space, Genesis Field, Resolution and Bandwidth | Q 50510–50665 records the depth tuple, an aggregate for persistence and shared availability of Bandwidth. Nature (N.2) makes temporal projection and chirality assignment commute with inheritance. | Q 50540–50570 gives self-consistency. An autonomous local evolution does not follow from that identity. Keep the older aggregate distinct from the selected r19 conventions. |
| Persistence and chirality | (N.2a–c), (N.21a) protect each designated retained geometry on its admitted domain. Q 63273–63295 keeps actual Road words as well as telescoping scalar increments. | Keep internal strengths fixed there. Varying transient contacts below must lie outside the protected data or be separately admitted. (N.19) gives an increment and §N.13 gives ordering. Neither fixes elapsed seconds. |
| Admissible configurations and Helicons | (32.476–489), (32.505–515) give the lift conditions, exact quotient under equitability and a compatible mode relation. Q 65551–65559 keeps the full Road witness and allows a multivalued result. | No unique selection follows. A positive stochastic transition alone does not define the second-order gravitational evolution. |
| Local realization | (32.174–178) ask for a conversion to the input of the ER map, sites, edges, strengths, chirality, occupancy and the sixth entry. Q 65253–65260 distinguishes the structural Helicon, ordinary one-form and Atlas connection. | A reachable History must supply the actual connection perturbation, the allowed contacts and their joint updates or determine the same observable for every completion. |
| Smooth comparison | (32.253–260), (32.326–346) give a smooth continuity base, metric-compatible direction transport, a test connection, curvature, load and its two moments. (32.354–366) offer incidence statistics and a metric correction signature. | Directions belong initially to the continuity address. No identification with three physical translations, clock, propagating field or metric follows here. |

A separate exact scalar control follows from Q 65480–65526. With the stipulated smooth kernel, prescribed source and positive screening parameter, the elliptic profile exists uniquely. The quantum residue bundle and the global connection remain different types (Q 65529–65559). The new calculation below uses the gauge-invariant load directly, avoiding a scalarization of the connection.

## 2. The moment and the scalar obstruction

On a round three-sphere of radius $R$ use an oriented orthonormal coframe $e^i$ with dual fields $E_i$. In an invariant algebra frame take $[T_i,T_j]=\epsilon_{ij\ell}T_\ell$ and unit inner product matrix. In the corresponding Maurer–Cartan frame $\theta=s T_i e^i$, $s=2/R$ and $[E_i,E_j]=s\epsilon_{ij\ell}E_\ell$. This is a choice of units and basis on the test representation. An overall positive rescaling of the invariant inner product multiplies both moments.

Write $B=*F$ as a matrix with internal index first, $G=B^\mathsf{T}B$ and $\mathrm{tf}(G)=G-I\,\mathrm{tr}(G)/3$. Equations (32.338–346) give, by summing over the algebra frame,

$$
 L(v)=\mathrm{tr}(G)-v^\mathsf{T}Gv,\quad
 M_0=\frac{8\pi}{3}\mathrm{tr}(G),\quad
 M_2=-\frac{8\pi}{15}\mathrm{tf}(G).
$$

Indeed the normalized second sphere moment is $\delta_{ij}/3$, and the fourth moment is the sum of the three paired Kronecker products divided by 15. Rotation invariance gives these forms and taking traces gives the factors. The complete Gram tensor can be recovered as $G=M_0 I/(8\pi)-15M_2/(8\pi)$. This reconstructs a positive semidefinite Gram tensor on the continuity base. It leaves an internal orthogonal ambiguity and gives no spacetime interval.

For $A=k(x)\theta$, the dual of $dk\wedge\theta$ is a skew matrix, up to sign $s[\nabla k]_\times$. The bracket contribution is $bI$, where $b=s^2 k(k-1)$. Thus

$$
 G=b^2 I+s^2(|\nabla k|^2I-\nabla k\otimes\nabla k),
 \quad M_2=\frac{8\pi s^2}{15}\mathrm{tf}(\nabla k\otimes\nabla k).
$$

This sharpens §32.301. For $k=k_*+t f$ with constant $k_*$, the anisotropy starts at order $t^2$ exactly. At a nonconstant background the principal symbol of the linearized anisotropy contains a symmetrized product of $\nabla k$ and the Fourier covector. Its transverse trace-free projection relative to that covector vanishes. This latter statement is local and leading order. It does not exclude lower-order effects, other readouts or nonlinear harmonics.

## 3. General connection variations and the exact rank test

Now allow the general algebra-valued one-form in (32.335–336). The following variations exceed the scalar ansatz (32.351–352). Testing whether the Road can generate them is a real additional requirement.

Take $A=k\theta$ with constant $k$. Write $\delta A=sX_{ai}T_a e^i$, identifying internal and frame indices with the background trivialization. Analyze the symmetric, transverse, trace-free (TT) input subspace $X_{ai}=X_{ia}$, $\mathrm{tr}X=0$, $\nabla^i X_{ai}=0$. The restriction tests the capacity of a subspace. No constraint equation selecting it has been assumed proved.

For an arbitrary matrix field $M$ with $A=sM_{ai}T_a e^i$, direct expansion gives

$$
 B_{ai}=s\epsilon_{ij\ell}E_jM_{a\ell}
       +s^2(\mathrm{cof}M-M)_{ai}.
$$

The three terms are differentiation of the coefficients, the bracket, and differentiation of the coframe. For $M=kI+tX$, the cofactor derivative is $k(\mathrm{tr}X\,I-X^\mathsf{T})$. With $K=1/R^2$, set

$$
 (CX)_{ai}=\epsilon_{ij\ell}\nabla_jX_{a\ell},\qquad d=s(1/2-k).
$$

Here $C$ denotes tensor curl only. The cone in the metric reconstruction is a separate object. Since $\nabla_{E_i}E_j=(s/2)\epsilon_{ij\ell}E_\ell$, the derivative term on symmetric trace-free fields obeys $\epsilon_{ij\ell}E_jX_{a\ell}=(CX)_{ai}+3sX_{ai}/2$. Hence

$$
 \delta B=s(C+d)X,\qquad
 \boxed{\delta M_0=0,\qquad \delta M_2=-\frac{16\pi}{15}s^3 k(k-1)(C+d)X.}
$$

Here $B=bI$ at the background. The curl properties below make $\delta B$ symmetric and trace-free. All variations are derivatives of actual smooth connections and obey the linearized covariant Bianchi identity by differentiating $D_A F_A=0$. A pure internal gauge variation cannot give a nonzero moment change, since the Gram tensor is invariant. No statement about physical diffeomorphism constraints follows.

The coefficients have the right dimensions. $s,C,d$ carry inverse base length, $X,k$ are dimensionless, $B$ has inverse length squared and $M_0,M_2$ carry inverse length to the fourth power. Physical lengths and time units are still uncalibrated.

### Classification

On real smooth TT tensors on the round three-sphere, the map $X\mapsto\delta M_2$ is bijective except at

- $k=0,1$, where the entire linear response vanishes,
- $k=(1\pm m)/2$, $m=3,4,\ldots$, where a nonzero curl eigenspace is invisible.

In particular every $0<k<1$ works in this mathematical test, with no selected number. At any nonexceptional $k$, put $g_k=\min_{m\ge3,\,\sigma=\pm1}|\sigma m/R+d|$. The inverse satisfies

$$
 \|X\|_2\le\frac{15}{16\pi s^3 |k(k-1)|g_k}\|\delta M_2\|_2.
$$

For the interval $0<k<1$ one has $g_k>2/R$. The bound is for fixed radius and degenerates at flat endpoints. It is not a continuum convergence estimate.

### Proof of the spectrum used in the classification

On the round sphere take the covector convention $[\nabla_i,\nabla_j]u_\ell=K(\delta_{i\ell}u_j-\delta_{j\ell}u_i)$ in an orthonormal frame. The trace of $CX$ vanishes by symmetry of $X$. Dualizing its antisymmetric part gives a difference of divergence and trace gradient, both zero. Its divergence is $\epsilon_{ij\ell}[\nabla_i,\nabla_j]X_{a\ell}/2=0$ by the curvature formula. Integration by parts gives symmetry of $C$ on TT fields. Contracting the alternating tensors twice gives

$$
 C^2X_{ai}=\nabla^j\nabla_iX_{aj}-\nabla^j\nabla_jX_{ai}
          =3K X_{ai}-\nabla^j\nabla_jX_{ai}.
$$

The square of $\nabla_i X_{j\ell}+\nabla_j X_{\ell i}+\nabla_\ell X_{ij}$ integrates to $3\|\nabla X\|_2^2-18K\|X\|_2^2$. Each mixed integral equals $-3K\|X\|_2^2$ by integration by parts and the same commutator. Consequently $\|CX\|_2\ge 3\|X\|_2/R$.

For completeness let $\Delta_0=\sum_i E_i^2$ act on the components in the left frame. It commutes with every $E_j$ by the antisymmetric bracket. Its eigenspaces are restrictions of degree $n$ homogeneous harmonic polynomials on four-space, with eigenvalue $-n(n+2)/R^2$. The eigenvalue follows from the Euclidean radial Laplacian. Completeness follows by decomposing homogeneous polynomials into harmonic terms times powers of the squared radius and using density of polynomials restricted to the sphere. Projection in these components therefore preserves TT and commutes with $C$.

Write $J_i u=e_i\times u$ on either tensor slot. Then $\nabla_i=E_i+(s/2)(J_i^{(1)}+J_i^{(2)})$. On symmetric trace-free matrices the sum of the squares of these combined generators is $-6I$, by contracting two alternating symbols. On TT fields, summing $E_iJ_i^{(2)}$ gives $C+3s/2$ and the first slot gives the same by symmetry. Expansion yields $\nabla^j\nabla_j=\Delta_0+2sC+3s^2/2$, so

$$
 (C+s)^2=-\Delta_0+s^2/4.
$$

The two possible curl eigenvalues in block $n$ are $(n-1)/R$ and $-(n+3)/R$. The norm gap excludes magnitudes smaller than $3/R$.

To exhibit every negative value, take a unit quaternion $(w,x,y,z)$, with $E_i$ the derivatives along right multiplication by the imaginary quaternion axes divided by $R$, and $u=(1,i,0)$ in the complexified left frame. For $f=(w-iz)^n$, $(E_1+iE_2)f=0$ and $E_3f=-in f/R$. Thus $X=f u\otimes u$ has zero trace and divergence. It obeys $CX=-(n+3)X/R$ since $(E f)\times u=-(n/R)f u$. Take a nonzero real or imaginary part. Quaternion inversion reverses orientation and preserves the round metric, so pullback reflects the curl spectrum. This proves existence for both signs. Each finite block is symmetric and diagonalizable. Inverting there with the uniform gap preserves smoothness since all component Laplacian powers commute with the inverse and smooth data have finite norms for every power. This proves the stated classification.

## 4. Rotation and normalization tests

At the identity, conjugation of the sphere by a unit quaternion acts on tangent vectors by a rotation $O$. The Maurer–Cartan form transforms by the adjoint action. Combining pullback with the compensating constant internal rotation leaves $k\theta$ fixed and acts on perturbations there by $X\mapsto O^\mathsf{T}XO$. Left translations give the analogous stabilizer at every point. Curl and the load respect this action by orientation and metric compatibility. This rotation comes directly from the chosen connection geometry.

Constant left-frame trace-free symmetric tensors are divergence-free and have $CX=-3X/R$. In particular the two transverse patterns $P=\mathrm{diag}(1,-1,0)$ and $Q=e_1\otimes e_2+e_2\otimes e_1$ are independently visible when $k\notin\{0,1,-1\}$. On their column of amplitudes the infinitesimal action around the third axis is $(a,b)\mapsto(2b,-2a)$. Thus the moment differential $V$ on this two-dimensional example satisfies the algebraic equation $VJ=2U(\pi/4)V$ of §1.42 in the passive convention (1.131). These are spatial patterns. There is no given positive frequency or propagating covector in this example.

For nonflat backgrounds the map has unequal gains on the two signs of curl with equal magnitude whenever $d\ne0$. At $d=0$ it still scales with the magnitude $m/R$. No single scalar factor makes it an isometry for the ordinary $L^2$ norm on all TT harmonics. A different inner product, physical selection or extra readout would require an independent derivation. This algebraic check cannot identify the map with GravIsom, the historical HelOp, or the gravitational perturbation $\delta C$.

## 5. What survives transient ER averaging?

For each admitted transient pair in (32.354–361), suppose the positive on and off rates $a_e,b_e$ are differentiable functions of the directional load $L$ at fixed other controls. Hold the finite pair list and weights $w_e$ fixed. Assume common isotropic background data and rate derivatives across the sphere and directions, allowing differences between pairs. At the homogeneous connection, $L_*=2b^2$ is direction independent. The stationary load derivative is then

$$
 \delta\mathrm{AdjLoad}_{\mathrm{ER}}=\chi(0)\,\delta L,\qquad
 \chi(0)=\sum_e w_e^2\frac{b_e a'_e-a_e b'_e}{(a_e+b_e)^2}.
$$

Thus the ER quadrupole equals $\chi(0)\delta M_2$ to first order. Under the candidate inequalities (32.361), the factor is nonnegative and is strictly positive exactly when a pair with nonzero weight has a strict rate derivative. Monotonicity alone permits constant rates, which erase the entire first-order ER signal.

There is a further check if the rates follow a time-dependent perturbation through the instantaneous two-state master equation. This is an extension of the fixed-context model. For occupancy probability $p_e$, linearize $\dot p_e=a_e(1-p_e)-b_e p_e$ about equilibrium. For the periodic response proportional to $e^{-i\omega t}$, after decaying transients,

$$
 \chi(\omega)=\sum_e w_e^2\,
 \frac{b_e a'_e-a_e b'_e}{(a_e+b_e)(a_e+b_e-i\omega)} .
$$

Each real part is $w_e^2(b_e a'_e-a_e b'_e)/[(a_e+b_e)^2+\omega^2]$, so the strict case retains both components at every finite real frequency. The gain tends to zero at high frequency. Here time is the Markov parameter and rates have its reciprocal units. There is no inferred physical clock. With other invariant terms fixed, (32.363–365) would give $\delta D_2=(c_F+c_{\mathrm{ER}}\chi)\delta M_2$. Relative units, possible cancellation and any extra terms must be checked. No values are assigned. This is an expected incidence moment, with no implied wave propagation through the random network.

### A direct test at the flat limit

On harmonics satisfying $m/R\le P$ with $P$ fixed in base units, the same formula implies

$$
 \|\delta M_2\|_2\le\frac{16\pi}{15}|k(k-1)|s^3(P+|d|)\|X\|_2.
$$

At fixed $k$ this operator norm is at most order $R^{-3}$ as $R$ increases, and order $R^{-4}$ on a fixed set of harmonic labels. Even per unit $\|\delta A\|_2=s\|X\|_2$ the bound vanishes. The result concerns the derivative at each background, with common input and output volume conventions. A uniformly bounded subsequent ER response and readout cannot turn this term alone into a nonzero flat limit on uniformly bounded inputs. A separate normalization, different scaling of the background, finite-radius patch or additional term would need its own derivation. This excludes a direct bounded identification in that limit only. It does not assume the continuity radius must be taken to infinity to obtain locally flat spacetime.

## 6. Decision and independent checks

The test distinguishes three claims. The scalar profile cannot by itself provide this linear signal at a homogeneous background. On the nonsingular backgrounds the general connection has exact linear TT capacity, and strictly responsive isotropic transient pairs transmit it in expectation. The same admissible History producing that connection and those statistics remains an open construction. In particular (32.366) only types a metric correction, and the inclusion of the moments in that section's hidden-sector discussion gives no gravitational identification. Test the derivative of any recovered Road-to-connection law against the allowed $X$, before solving for inputs from a desired radiation pattern. Test its actual ER rates and direction transport independently. The Time Shell, clock, dynamics, physical state count and measured cone remain separate checks.

Run `python3 check_atlas.py` with SymPy. The script directly integrates sphere polynomials, differentiates the cofactor and Gram expressions, tests the two rotations, builds the covariant derivative on homogeneous polynomial components of degrees 0–4, restricts it to divergence-free trace-free symmetric tensors, and checks the curvature identity, eigenvalues and rate transfer. The polynomial tests overlap in lower degrees, so their dimensions must never be added. They supplement the all-degree proof. The saved output is `check_atlas.txt`.
