# Conditions for an ER realization of the readable field

30 December 2026 · Proposed mathematics for review · Frozen r19 and the restored GR QMO through ER200

The calculations below are a reverse audit. The additional tests and theorems here have no standing as native axioms. A conditional counterexample rules out a particular inference, not every realization of aera. In particular, a scalar periodic cell is a test class motivated by r19 §2.3, U0–U3 and Science01. No step below selects it at P1.

## 1. The joint requirement

A family must contain a nontrivial admitted example. Pick an incoming History prefix, its marked occurrences, physical constraints and authorized alternatives **before** calculating the target field. Keep the law fixed across sources and perturbations. The following conditions separate a test of existence from a claim that the theory selects a unique physical law.

| Given independently | Required output | Falsifying comparison |
|---|---|---|
| Genesis state, Resolution, Bandwidth, Persistence, chirality, connection and ordered History | Actual graph, Helicon carrier, weights, updates, allowed observations and identity transport | Empty family, undefined restriction, or dependence on a hidden selection changing the claimed answer |
| One physical quantum sector and generator | The ER evolution for observables, constraints, two propagating positive-norm amplitudes with the required rotation and gauge law | Missing transition, wrong frequency or loss of physical rank |
| Physical phase, clock and spatial comparisons | Stable three-dimensional principal cone plus an independent local scale | Rank loss, different limiting cones, unconstrained clock, or use of the desired GR metric for calibration |
| Complete closed Time Shell input | Same metric from propagation and from the response to all allowed changes | Readout kernel hides a non-gauge metric change, or actual readout differs from the induced map |
| Independent sources, action, boundary and initial data | Sourced equations, exchange, matched observables and an error bound on one specified domain | Source is defined by the desired field, explicit variations cancel a residual, or static gravity is absent |
| Independent observation protocol | A distinguishable prediction with a calibrated uncertainty and a possible rejection | Prediction has the same measured law as an allowed rival or was fitted to the test |

A successful instantiation of the first five rows would address the central derivation on its domain. It would not by itself establish empirical support, all of quantum gravity, a universal law outside the domain, or the historical replay claims. The final row and editorial corrections must be judged separately.

## 2. From the finite quantum model to the ER recurrence

**Recovered.** U0 bounds a counting-measure Laplacian by $0\le L\le 2D_*I$ using nonnegative symmetric strengths and a uniform weighted degree. U1 bounds the state dimension of a finite region by $d_*^{|\Lambda|}$. U2 gives a finite self-adjoint generator on invariant constraint sectors, under the supplied interaction restrictions. U3 requires a strict margin $2c_A^2D_*\le4-\delta$ and imposes the principal phase relation. Here $\delta>0$ can be the full slack. An edge ceiling alone does not control weighted valence. The notation $\Lambda$ here denotes a region, distinct from the cosmological term below.

**r19 already contains a variational step.** At fixed $G=c_A^2 L$, vary (2.5) at an interior real amplitude. The two differences give $2x_n-x_{n-1}-x_{n+1}$, the quadratic potential gives $-Gx_n$ and the probe gives $F_n$. Hence (2.3) holds. The native modal force there is zero. This argument starts with the displayed action and does not derive its choice from the Genesis update. The feedback drive in (2.13) is a distinct object. A proposed identification needs a typed map, matching units and a derivation.

**Exact compatibility criterion for a closed linear observation.** On a nonempty physical block let $U=e^{-i\Delta u K/\eta}$ and let $O=(O_i)$ be a vector of restricted Hermitian observables. Here $\Delta u$ is the native interval and $T$ below denotes the physical interval. For $O_n=U^{-n}OU^n$ the unforced fixed-graph recurrence holds in expectation for every state if and only if

$$
2O-U^\dagger OU-UOU^\dagger=GO. \tag{A}
$$

Necessity follows from the zero quadratic form of a Hermitian difference on the whole block. Sufficiency follows by conjugating (A) for each step. In the energy basis of $K$ and a graph eigenbasis, every nonzero $(O_j)_{rs}$ requires

$$
4\sin^2\!\left(\frac{\Delta u(E_r-E_s)}{2\eta}\right)=c_A^2\lambda_j .
$$

Conversely these equalities on the support of $O$ give (A). The null observable is vacuous. Demand nonzero overlap, sector coverage, two independent amplitudes at the same positive frequency for a graviton, a branch prescription excluding aliases and physical source response. For a restricted family of states use the separated operator quotient they actually probe. Time-dependent weights, changing carriers, an environment trace or a nonlinear observable require the full corresponding evolution. No scalar claim here replaces a tensor constraint calculation.

A finite unitary observable is bounded under conjugation. The affine zero-mode growth allowed by (2.6) is therefore excluded in this realization. Switching graphs requires a new estimate. For the recurrence matrix with rows $(2-x,-1),(1,0)$, the product at $x=3,1$ has trace $-3$ and determinant $1$, hence an expanding direction despite separate interior phases. This is a control on the inference from stepwise bounds.

**White control.** The repository's White candidate has $W=I$ and $L=0$. This makes the phase band trivial. In the scalar difference rule, each $L(W)$ annihilates the constant spatial vector. For equal consecutive initial data $a\mathbf1$, any sequence of such weights keeps the solution equal to $a\mathbf1$ by induction. Even the linearized restoring force at this background vanishes,

$$
D[L(W)x]_{I,a\mathbf1}[\delta W,\delta x]
=L(I)\delta x+L(\delta W)a\mathbf1=0 .
$$

For a differentiable two-sided path of nonnegative off-diagonal weights starting at zero, every such weight also has zero first derivative by minimality. One-sided openings and discrete changes need separate analysis. None of these arguments erases the separate metric contraction $\Xi W\Xi^T$. A state-dependent connection, independent tensor data or nonuniform initial records could evade the scalar conclusion. Their admission is the question.

## 3. Geometry and a signed finite-step consequence

**Assumptions.** Use an infinite periodic cover, a finite connected quotient with $m$ sites, symmetric nonnegative finite-range strengths and counting measure. The unique zero eigenvector in the quotient is constant. The local step $T>0$ and physical edge displacements $d_e$ are constant on the test background. Spatial phase and frequency are faithfully carried through any claimed observation. Each oriented bond, including the reversed orientation, is counted. No momentum-dependent clock, frequency remapping, damping or memory kernel is included. The finite ring alone has discrete wave numbers and does not support differentiation at zero.

### Recover the leading matrix

For wave vector $k n$ the normalized cell energy is

$$
\langle v,L(k)v\rangle=\tfrac12\sum_{e:i\to j}w_e|v_i-e^{ik n\cdot d_e}v_j|^2,\qquad \|v\|=1.
$$

The simple lowest eigenvalue has an analytic continuation near zero in each direction by the implicit function theorem for the characteristic polynomial. Conjugation changes $k$ to $-k$, so the branch is even. At zero $v_i=1/\sqrt m$. Expand the normalized eigenvector as $(1+k a_i+i k\chi_i+O(k^2))/\sqrt m$. The real differences of $a$ add nonnegative energy and can be set to zero. The remaining first-order differences minimize the quadratic coefficient. Indeed each phase trial $v_i=e^{ik\chi_i}/\sqrt m$ is an upper bound and the true expansion gives a lower bound by the same minimum. Thus

$$
\lambda_2(n)=\frac{1}{2m}\min_\chi\sum_{e:i\to j}w_e(n\cdot d_e+\chi_j-\chi_i)^2 .
$$

After fixing mean zero the corrector is linear in $n$ by the connected graph normal equations. Write $\chi_i=n\cdot y_i$ and $r_e=d_e+y_j-y_i$. A direction has zero energy exactly when its projected displacement vanishes around every closed walk on the positive support. Sum the edge equations for necessity. For sufficiency integrate them on a spanning tree, then close the other edges using the walk test. The count of independent translation periods gives the rank on a faithful translation space. Count that space before projecting it to three directions. A supplied three-column coordinate map could silently discard additional modes.

Set $p_e=c_A^2w_e/(2m)$, $P=\sum_e p_e\le c_A^2D_*/2\le1-\delta/4$ and put the residual weight $1-P$ at displacement zero. These are algebraic averaging weights. They introduce no probability assumption into the native update. Let $m_j(n)=\sum p_e(n\cdot r_e)^j$. Then

$$
v_n^2=\frac{m_2}{T^2}=n^TCn,\qquad C=\frac{\sum p_e r_e r_e^T}{T^2}.
$$

This result is a scalar dispersion calculation. A physical result requires independently justified clock, spatial identification, a common cone across matter and physical wave sectors and control of other long-range modes. On a changing graph, prove a uniform estimate in the relevant time and wavelength range. A local cone does not alone prove convergence to a smooth spacetime.

### Quartic sign and its scope

For the minimizing phase trial, expand the cosine to obtain

$$
x=c_A^2\lambda(k)\le m_2 k^2-\frac{m_4}{12}k^4+O(k^6).
$$

Equality in the coefficients holds for the one-site scalar case. For a larger cell the coefficient of $k^4$ can only decrease since the quadratic coefficient is exact. U3 gives $(T\Omega)^2=x+x^2/12+O(x^3)$. Thus with $\Omega^2=v_n^2 k^2+B_n k^4+O(k^6)$,

$$
B_n\le-\frac{m_4-m_2^2}{12T^2}
\le-\frac{T^2 v_n^4}{12}\frac{\delta}{4-\delta}<0
\quad (v_n>0).
$$

The second inequality follows from $m_2^2\le Pm_4$. For one site the first difference is minus a variance divided by $12T^2$. In an unrestricted dispersion expansion the graph and clock terms might cancel. They cannot cancel in this class with strict U3 slack. For an isotropic leading cone in three dimensions one can even average over directions using $\langle(n\cdot r)^4\rangle=|r|^4/5$ and $\sum p_e|r_e|^2=3T^2v^2$. Then $\langle m_4\rangle\ge9T^4v^4/(5P)$, giving $\langle B\rangle\le -T^2v^4/15$ even for $P=1$ on the small-wave branch.

The dimensionless observable $\Omega(2k)/(2\Omega(k))-1=3B_n k^2/(2v_n^2)+O(k^4)$ is negative sufficiently near zero. A zero-free, finite, nonzero multiplicative readout cannot relocate a simple pole. On this class it cannot turn the finite dispersion into an exact linear pole on a whole neighborhood. This does not exclude an infrared limit. For a fixed shape with displacements and clock scaled together by a factor $\epsilon$, the squared-frequency error on a fixed compact wave-number band is $O(\epsilon^2 k^4)$. The positive-frequency error is $O(\epsilon^2 |k|^3)$ away from degeneracies with speed bounded below. Integrating this error over a fixed duration bounds the phase error. This comparison of scales does not remove the adopted physical U0 cutoff.

### Two source examples

1. r19 Fig. 2.1 has $q=6\pi/32$, $\lambda=2(1-\cos q)+0.4(1-\cos2q)$, and the phase $2\arcsin(0.52\sqrt\lambda/2)$. The verification file recomputes both. On the periodic cover in index units $(m_2,m_4)=(1521,3549)/3125$. This is one-dimensional.
2. Science01 D2 uses axial weight $A$ and face weight $B$ with $A+4B=1$ by normalization. The quartic polynomial in its expansion is $\sum q_i^4/12+B\sum_{i<j}q_i^2q_j^2$. Isotropy at that order requires $B=1/6$ and then $A=1/3$. These values follow only under the stated benchmark conditions. They are not Genesis couplings.

For the second example $D=6A+12B=4$. Broad symbol stability uses $s^2<3/4$ where $s=c_A$ in the benchmark units. The restored degree-based U3 contract imposes the stronger $s^2<1/2$ since $D_*\ge4$. On the axis $\lambda(q)=4\sin^2(q/2)$. Consequently at $q=\pi/4$ and $2q$,

$$
R(s)=\frac{\arcsin(s\sin q)}{2\arcsin(s\sin(q/2))},\qquad
\cos(\pi/8)<R(s)<\frac{\arcsin(1/2)}{2\arcsin(\sin(\pi/8)/\sqrt2)}.
$$

The lower endpoint is the $s\downarrow0$ limit. The logarithmic derivative of $\arcsin x$ with respect to $x$ on a log scale is $\tan z/z$ for $z=\arcsin x$, strictly increasing for $0<z<\pi/2$ since $z-\sin z\cos z>0$. Thus the ratio increases and the upper endpoint follows by taking $s\uparrow1/\sqrt2$. At the inherited benchmark $s=1/2$, $R=0.938474828125\ldots$ versus 1 for a nondispersive flat vacuum wave. This is a proposed mathematical control on a periodic cover or a grid with the requisite modes. It is neither a timestamped physical prediction nor evidence of an observed discrepancy. The chosen test harmonics are independent of any target data.

## 4. The metric is testable once the scale is independent

Let the physical eikonal of the common branch be $(\Omega+\beta^i k_i)^2=k^TCk$ in an independently justified frame. For covector $(-\Omega,k_i)$, the inverse of (1.337) gives $C=N^2\gamma^{-1}$, with $N>0$ and positive spatial metric $\gamma$. The cone does not determine $N$. Require an independent positive volume density $\nu$ in this chart, or an equivalent native lapse determination. Since $\det \gamma=N^6/\det C$, the unique positive solution is

$$
N=(\nu\sqrt{\det C})^{1/4},\qquad
\gamma=N^2 C^{-1},\quad g_{0i}=(\gamma\beta)_i,\quad g_{00}=-N^2+\beta^T\gamma\beta .
$$

This constructs a candidate metric with the specified cone, orientation and density. It tests whether the Time Shell already realizes it. It does not postulate a density law. For an inherited variation, the full perturbation is

$$
\begin{aligned}
\delta\log N &= \tfrac14\delta\log\nu+\tfrac18\operatorname{tr}(C^{-1}\delta C),\\
h_{ij} &=2\delta\log N\,\gamma_{ij}-(\gamma\,\delta C\,\gamma)_{ij}/N^2,\\
h_{0i} &= (h_{\rm spatial}\beta+\gamma\delta\beta)_i,\\
h_{00} &=-2N^2\delta\log N+\beta^T h_{\rm spatial}\beta+2\beta^T\gamma\delta\beta .
\end{aligned}
$$

For unchanged cone and shift, $h=\tfrac12(\delta\log\nu)g$. This is generally a genuine missing response even when the TT shear vanishes. Under constant $T$ and spatial scale $a$ in the 18-link example, $C=(c_A a/T)^2 Z$. A change of basis, clock, displacements, lapse, gains or corrector must be varied if it depends on History. The fixed-offset result by itself cannot certify (1.334).

### Actual readout versus a possible readout

Let $B$ be the derivative of all data the installed Time Shell is authorized to use after closure and $H$ the independent metric derivative above modulo allowed boundary-preserving gauge directions. A linear response on $\operatorname{im} B$ exists exactly when $\ker B\subseteq\ker H$. It is forced there by $P(Ba)=Ha$. This proof needs linear maps on an actual tangent space. With discrete candidates use equality of outputs on every nonempty fibre instead. Necessity follows by composing and sufficiency by defining the output at any representative. For physical perturbations across resolutions require $\|Ha\|\le K\|Ba\|$ in specified norms with $K$ bounded independently of refinement. If the family has overlapping images, values must agree there under the comparison maps. A bounded extension to the closure of the image requires a complete output space.

Test the actual installed derivative, including direct input dependence. For $q_*=\mathcal R(d+\mathcal F(q_*))$ in (2.13), with $J=D\mathcal R\,D\mathcal F$, explicit variations at fixed arguments denoted by $\partial$, and a bounded inverse,

$$
Dq_*=(I-J)^{-1}\{D\mathcal R(Dd+\partial\mathcal F)+\partial\mathcal R\},
\qquad
Dg=D\bar g+D\operatorname{GravRead}\,Dq_*+\partial\operatorname{GravRead}.
$$

This includes (2.15). If $h$ denotes the perturbation relative to a fixed background, compare in that convention. Compare against (1.334) including phase, chromatic, adjacency, the two $\delta\Xi$ terms and all varying gains. For dynamics, equality of present inputs has to imply equality of required next outputs too. For an autonomous deterministic quotient of a native evolution $F$ this is $B(x)=B(y)\Rightarrow B(Fx)=B(Fy)$, now using $B$ for the full nonlinear observation. With choices use equality of the relevant sets or pushforward laws, including witness information. The weaker current-output test alone does not give a dynamical quotient. At P1 the preselection read and postclosure read must be tested separately.

## 5. How many native response directions are needed?

### Scalar branch obstruction

For the connected scalar cell in §3 the zero eigenvalue at zero momentum is simple. Its positive-frequency branch at a fixed nearby propagating momentum has one complex amplitude. A differentiable translation-equivariant phase-preserving linearization maps that fibre with rank at most one. Spatial or temporal derivatives only multiply that amplitude by symbols. Neither a gauge quotient nor a TT projection raises rank. Two independent positive-frequency waves are required. This excludes a single scalar band as the complete carrier. It does not exclude a tensor Helicon multiplet or dynamical bonds.

### A constructive shear map within the benchmark

Use a single representative for each pair of opposite offsets in units of grid spacing. For axial weights $A_i$ and weights $B_{ij}^{\pm}$ on $e_i\pm e_j$ write $Z=\sum_{\rm pairs} w_r rr^T$. Then $Z_{ii}=A_i+\sum_{j\ne i}(B_{ij}^++B_{ij}^-)$ and $Z_{ij}=B_{ij}^+-B_{ij}^-$. At the Science01 values $Z=I$. For a symmetric trace-free $S$,

$$
\delta A_i=S_{ii},\qquad
\delta B_{ij}^+=S_{ij}/2,\qquad
\delta B_{ij}^-=-S_{ij}/2
$$

give $\delta Z=S$ and $\delta D=2\operatorname{tr}S=0$. Thus small two-sided variations are possible for the positivity and degree tests. Any active U0 edge ceiling, dependence of physical distances on $W$, reciprocal bond compatibility between cells, native incidence, and constraint preservation must still be tested. This is a right inverse of the moment map on local shear. No law has chosen this right inverse. In a unit spatial frame, fixed volume and scale with zero shift, $h_{\rm spatial}=-S$. Pure axial strength changes at fixed offsets cannot give the $xy$ shear for a wave along $z$.

### Lower bound on local response dimension

Use the real five-dimensional space $\mathrm{Sym}_0(3)$ with Frobenius inner product in one orthonormal frame. Let $V$ be the total linear span of trace-free spatial responses, allowing all directions. At unit direction $n$ let $E_n=\{S\in\mathrm{Sym}_0(3):Sn=0\}$ be the two-dimensional TT plane. The orthogonal projection of $V$ onto $E_n$ is onto exactly when $V^\perp\cap E_n=\{0\}$. Thus coverage of all screens by the total span requires that $V^\perp$ contain no nonzero singular matrix.

If $\dim V\le3$, choose independent $X,Y\in V^\perp$. The matrix $\cos t\,X+\sin t\,Y$ never vanishes. Its determinant is continuous and has opposite signs at antipodes unless already zero. It must be singular somewhere. Hence at least one screen is missed. Dimension four suffices for the purely algebraic screen test when the missing normal is nonsingular, for example $\operatorname{diag}(1,1,-2)$. If the nonzero total span itself is invariant under every spatial rotation, it is all five-dimensional. To see this, diagonalize a nonzero member by a rotation. Differences with its rotated permutations yield a nonzero diagonal difference and then both diagonal trace-free directions. Rotations by 45 degrees in coordinate planes generate the three off-diagonal directions. These are counts over all directions, never a count of physical polarizations. Even full total span is insufficient unless the actual modes at each momentum supply the two required independent polarizations.

### ER200 and a lost circulation

In ER200 §§5–6 use slot order $(s,t,b_0,b_1)$ and oriented amount order $(A,B,X,Y)$ in the four-edge comparison. The incidence operator is

$$
Df=(-A-X,\;A-Y,\;B+Y,\;-B+X),\qquad
\ker D=\operatorname{span}\{z\},\quad z=(1,-1,-1,1).
$$

Solving the zero equations gives the kernel and rank three. A local fixed linear response depending only on the conserved endpoint changes therefore has dimension at most three. The total span argument excludes that restricted route. This does not assume a differentiable tangent on the discrete R17 grid. It also does not exclude propagation using several sites, derivatives, changing context, resolved orientations, extra records or a nonlocal map.

At the ER200 source $(5,5,2,2)/7$, controls A then Y and X then B visit $(4,6,2,2)/7$ and $(4,5,2,3)/7$ respectively. Each ends at $(4,5,3,2)/7$. Each has $W=\Delta(b_0-s)=2/7$ and $k=\Delta(s+b_1)=-1/7$. Yet $z\cdot f$ equals $+2/7$ and $-2/7$. Appending this contrast to the incidence would recover all four net edge amounts algebraically because $z\cdot z=4$. Even that would not recover every temporal ordering.

The contrast is a diagnostic. It must not be installed as an extra read by hand. Ask whether (34.1930), (34.1944–48) already provide an authorized local restriction distinguishing the relevant parent proposals. Compare the same History prefix and same physical input. Check candidates, receiving states, next ordered A sets, both B certificates, marked address, chirality and ordered History under (17.9a–b), (17.22a), (17.23), R61 and (34.2075). A forbidden route removes that rival. A missing read is unresolved. If both routes survive with identical authorized data and the same required answers, that particular hidden distinction is harmless. If the answers differ, a response relying on that information cannot factor through the supplied read.

## 6. How linearized GR would follow, conditionally

Use Science01 §§9–11 and 15 in a flat, parity-even, local, Lorentz-covariant single-metric sector. For symmetric $h$ let $p$ be a covector, $v=h\eta^{-1}p$ and $d=\operatorname{tr}(\eta^{-1}h)$. In the self-adjoint two-derivative basis write

$$
L(h)=a p^2 h + b(pv^T+vp^T)+c(pp^T d+\eta\,p\cdot v)+d_0\eta p^2 d .
$$

The symbols $a,b,c,d_0$ describe possible tensor structures. For $h=p\xi^T+\xi p^T$, $v=p(p\cdot\xi)+p^2\xi$ and $d=2p\cdot\xi$. Setting $L(h)=0$ at all momenta, including off shell, gives $a+b=b+c=c+d_0=0$. A nonzero operator has ratios $1,-1,1,-1$. The Einstein normalization is obtained by common action variation in the stated conventions. This demonstrates why the gauge assumption matters. Relabeling a graph does not establish it.

Derive the native equivalences, physical rotation action, constraints and norm first. Show two positive-norm physical modes on each nonzero null direction and no extra observable low-energy mode. For constant couplings, a matched background, full conserved independent stresses, and compatible initial and boundary data, require

$$
D(G+\Lambda g)[h]=\frac{8\pi G_N}{c^4}\delta T .
$$

Account for varying couplings when present. The linearized conservation equation includes the variation of the connection. The static control of Science01 §15 has $p=(0,2,0,0)$, $\kappa T_{00}=A$ times a cosine and $h=(A/4)I$ as its cosine coefficient. It has zero spatial TT projection but tidal curvature $R_{0101}=A/2$ at the crest. A radiation-only reader fails that test. Matching nonlinear sourced gravity further requires stationarity reflection in (2.233), including all explicit terms, satisfaction of other field equations and coverage for any converse equivalence. Identical GR signal and likelihood follow only after the matched physical inputs and observation law are established.

## 7. Two independent quantum checks

**Born probabilities.** r19 A12 is an assumption. For a finite-dimensional sufficient route, suppose $p_\psi(E)$ depends only on the effect $0\le E\le I$, is nonnegative and sums to one on *every* finite measurement summing to $I$. Comparing $\{E,F,I-E-F\}$ with $\{E+F,I-E-F\}$ gives additivity when $E+F\le I$. Subdivision gives rational homogeneity and monotonicity extends it to real factors by approximation. Scaling and taking differences extend the functional linearly to Hermitian matrices, yielding $\operatorname{tr}(\rho E)$ with $\rho\ge0$ and trace one. If the prepared rank-one projector is certain, positivity puts all support there. This recovers Born's formula. See [Busch, 2003](https://arxiv.org/pdf/quant-ph/9909073). Derive the availability and equivalence of effects and the certainty premise from the native measurements to promote this route. Fixed finite equally weighted counts alone give only rational ratios.

**Horizon test.** Write $N_n$ for the constrained count and $\sigma_n$ for the additive dimensionless correction in (2.158). A one-cell area step of $4\ell_P^2\log 2$ is equivalent to

$$
(N_{n+1}/N_n)\exp[-(\sigma_{n+1}-\sigma_n)]=2 .
$$

Independent doubling with constant correction suffices. A pair of labels or a leading asymptotic area law does not imply this finite difference. An isometric emission into radiation and the joint remaining system preserves total purity. Entanglement with residual ER degrees of freedom can still leave mixed radiation. A shrinkage of the black-hole factor alone does not prove purity of the final radiation. Supply constrained ranks, dynamics, exterior matching, thermality and final capacity. The same spacing also occurs in [Bekenstein and Mukhanov, 1995, p. 2](https://arxiv.org/pdf/gr-qc/9505012#page=2). It cannot uniquely identify the Genesis mechanism.

## 8. A single computation to request for the next physical candidate

Fix a nonzero wave vector in a candidate homogeneous region where translations are meaningful. Let $F_k$ be the linearized one-step map on constrained native perturbations, with the second slice included when the evolution is second order. If the proposal comes from U2, use the matching physical transition sector in (A) or exhibit its intertwining map to $F_k$. Let $V_k$ contain exactly the admissible positive-frequency solutions of

$$
F_k a=e^{-i\theta(k)}a,\qquad
4\sin^2(\theta(k)/2)=c_A^2\lambda(k).
$$

For a branch with a different native law use its derived symbol instead. Let $G_k$ be its genuine gauge directions within $V_k$. At fixed background compare the actual closed input $B_k$ and the installed response $P_k$ to the directional cone change on these same vectors. In the common orthonormal frame, the two TT columns must obey

$$
\mathcal T_k=\Pi_{\rm TT}(n)\,(P_k B_k)_{\rm spatial}
=-\frac1{N^2}\Pi_{\rm TT}(n)\big[\gamma\,DC_k[\,\cdot\,]\,\gamma\big],
\qquad
\ker(\mathcal T_k|_{V_k})=G_k,\qquad
\operatorname{rank}(\mathcal T_k|_{V_k})=2 .
$$

Here $DC_k$ means the Fourier amplitude of the change of the **local** leading cone matrix due to the native perturbation. It does not mean differentiating a dispersion curve with respect to its momentum. This comparison assumes a valid local principal symbol, for example via independent shorter-wavelength probes in a controlled separation of scales. The isotropic scale term drops out by trace removal. Use the kernel equality for the proposed complete gravitational radiation sector only. If the physical claim is restricted to its visible quotient, identify, control and bound all additional dark channels rather than calling them gauge.

The two independent TT columns must also transform as helicities $+2$ and $-2$ under the native rotation action, with positive physical norm. For an amplitude-preserving shell map $S$ check $S^\dagger S=I$ on that physical sector and the relevant evolution intertwining. For a reduced system, derive the channel and its retained environment. The full metric test of §4, the source test of §6 and a uniform error estimate remain necessary even when the displayed comparison passes. The rank test alone is intentionally falsifiable. A single physical column, a missing scale, or disagreement of the two evaluations of any one column identifies a specific failure without fitting a coefficient.
