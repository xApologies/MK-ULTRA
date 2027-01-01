# From the crossing plane to a gravitational image

## 1. The native domain and a reverse test

Let $F$ be the incidence matrix of the 72 moving triples in the saved itinerary, with 36 linked occurrences as columns. Its real kernel $K$ has dimension two. If $t=\lfloor i/2\rfloor\bmod3$ is the recovered starting class of occurrence i, write
$$
 X_{i,:}=C_{t,:}=\sqrt2(\cos(2\pi t/3),\sin(2\pi t/3)).
$$
The [exact check](checks/check_selector.py) finds $FX=0$ and $X^TX/36=I_2$. This identifies the plane in equal occurrence counting. It does not identify its norm with a physical Hilbert norm.

Frozen r19 (1.45), (1.81–87) distinguishes a gravitational Helicon from the full family. Its constraints concern admissibility, continuity, chirality orbit, topology and Time Shell compatibility. Its gravitational identity also tracks the massless spectral branch, tensor condition and shared coupling. The projector $P_g$ acts on the specified native space. The crossing projector $XX^T/36$ acts on occurrence scalars. Equality would require a map between these carriers. In particular, r19 (1.278–280) requires a continuity generator before the transverse-traceless (TT) projection. The ordinary symmetrized derivative of a one-form is annihilated by the plane-wave TT test in (1.277).

The canonical GR QMO records coherent propagation upstream of the gravitational mode (45545–45550 and 51569–51576). It assigns the wave equation to **admissible** gravitational modes (53622–53666). The projectors in 53712–53723 and 54279–54315 constrain preservation. On the U2 branch (66359–66368), an actual update U commuting with $P_g$ obeys
$$
 P_g U(I-P_g)=0 .
$$
The same is true of every product of such updates. A state initially wholly in the complement cannot acquire sector membership through those updates. This statement applies only to the specified common projector and correction algebra. It makes no identification with a fixed one-particle count.

There is a direct reverse test if the optional representation in (1.141–143) and QMO 63250–63260 is available. Let S be its restricted isometry, Y a matrix whose two columns are independent proposed readable wave states on the same background, and D the independently evaluated differential taking native states to the 36 signed occurrence readings, with scalar background subtracted. Require
$$
 SS^\dagger Y=Y,\qquad Z=D S^\dagger Y,\qquad FZ=0,\qquad \operatorname{rank}Z=2 .
$$
Then $S^\dagger Y$ supplies the unique preimages within the represented gravitational image and the two occurrence columns span K. The first equality must be tested on complete admitted readable states in the correct norm. Two tensor coordinates by themselves do not define those states. Compare the transported columns before and after closure on every required slice. These checks establish sector occupation in the chosen representation only with the actual S and D. The listed sources do not give either of these evaluations for the crossing data.

**Alternative if there are multiple lifts.** Let A and B give, on the same constrained tangent space at fixed controls, the two crossing coordinates and the two physical shear coordinates, respectively. An unambiguous linear bijection from the first pair to the second exists exactly when
$$
 \operatorname{rank}A=\operatorname{rank}B=\operatorname{rank}\binom{A}{B}=2.
$$
Indeed the stacked kernel is the intersection of the kernels, so the ranks enforce equal kernels and bijection on the common quotient. Two separate rank-two tests can pass with disjoint input subspaces. This criterion rules that out. A chosen physical subspace of allowed lifts must be specified in advance. The conclusion does not require every unrelated perturbation in the universe to be determined by two coordinates.

## 2. The regular fixed point cannot create missing angular inputs

The displayed r19 (1.71–80) and QMO 53737–53823, 63262–63271 have $q=\mathcal R_C[m+\mathcal F_g(q)]$. Let $A_*=D_q\mathrm{FeedUpdate}_m$ at the solution. Hold matter m and all explicit operator, initial and boundary inputs fixed. Any differentiable family of fixed points through it must satisfy
$$
 (I-A_*)\,\delta q=0.
$$
If the response is regular, $\delta q=0$. Thus an angular direction entering only through quantities whose first variations vanish cannot be amplified by the resolvent into a physical shear. Under the uniform contraction hypotheses of r19 §§1.39–40, uniqueness also rules out a separate finite branch in that ball at those same inputs. For a singular homogeneous response to carry a pair via q alone, $\ker(I-A_*)$ must contain at least two independent directions that survive the readout. On a real invariant two-plane commuting with a 120° turn, $A_*=aI+bJ$ with J a quarter turn, so $\det(I-A_*)=(1-a)^2+b^2$. Singularity there would require identity on that plane. It does not by itself give a nonlinear family.

This is a restriction on the fixed-point route. A freely specified incoming wave, initial fields or a signed retained state can enter as independent data. For actual such inputs u the full derivative would instead give
$$
 D_u h_{\rm TT}=P_{\rm TT}\big[D_q\mathrm{GravRead}\,(I-A_*)^{-1}D_u\mathrm{FeedUpdate}
                  +D_u\mathrm{GravRead}\big] .
$$
Here the screen and frame are held fixed. Both explicit derivatives must come from the realization. The formula does not add an input to the source. On K any dependence confined to transfer totals $Fx$ gives zero, and dependence confined to an isotropic quadratic scalar has zero first variation at the unpolarized point.

## 3. A test on the full metric derivative

On a fixed orthonormal screen let $e=e_1+i e_2$ and $\mathcal T(M)=e^TMe/2=(M_{11}-M_{22})/2+iM_{12}$ for symmetric M. This is a bilinear contraction, with no complex conjugation. The transverse dyad detects the plus and cross entries for the radiative comparison. With $p=e^T d\tau$ and $z=\Xi^Te$, r19 (2.16) and the **full** differential (1.334) give
$$
 \delta\mathcal T(g)=\alpha p\,\delta p + \mathcal T(\delta g_\chi)
 +\mathrm{AdjGain}\left[\tfrac12 z^T(\delta W)z+(\delta z)^TWz\right].
$$
This uses symmetric W, a fixed reference and fixed source couplings. It includes both moving-covector terms. GR QMO 3666–3673 displays the ER dyad. The earlier list at 4328–4337 flags the covectors and chromatic formula. r19 Gravity lines 254–263 expressly requires actual realizations for the covectors and chromatic contribution. No numerical coupling has been assigned here.

If the same six-site bridge weights, covectors, phase gradient and chromatic metric are fixed, this metric realization has zero response on the proposed pair. Fixed bridge strengths alone do not suffice for that conclusion. For example, the phase term also vanishes if $p=0$ or a plane-wave phase change has no transverse gradient, while a moving channel basis can contribute at fixed W.

For a realized linear response on three signed slot values $x=Cv$ denote the two-dimensional output per slot by $b_t$, including all mediated and direct terms, and set $M=[b_0\ b_1\ b_2] C$. Then
$$
 \det M=\sqrt3\,\det[\,b_1-b_0\quad b_2-b_0\,] .
$$
Adding the same output to every column does not affect this result. Identical sensitivities give rank zero. Nonidentical collinear sensitivities give rank one. A nondegenerate triangle gives rank two. The physical turn supplies a sharper test. If M intertwines an independently realized 120° turn R of K with $R$ or $R^{-1}$ on the screen, then $M^TM=\|M e_1\|^2 I$. Therefore **one nonzero shear plus that proven equivariance implies rank two**, on the admitted plane. It does not identify the continuous spin. r19 §1.42 separately requires the native rotation generator and the full intertwining law. A sampled class permutation is insufficient.

## 4. Why directional slots by themselves do not settle propagation

Consider one symmetric channel between the moving source j and neighbor $j-1$ at the same slice. A unit change in the common off-diagonal weight changes the complex ER shear by $z_j z_{j-1}$ times the fixed source gain. If every member of a moving triple has the same endpoint directions and response per member, the three outputs coincide. Every contrast in K is annihilated. This remains true with the recorded site phases.

A useful **conditional control** gives each slot a consistently lifted axis at both endpoints. With $Z_j=\exp[-i(2j+n)\pi/3]$, $\omega=\exp(2\pi i/3)$ and $p=(j-n)\bmod 3$, use unit directions $z_{j,t}=\bar Z_j\exp(i\pi t/3)$ solely to test the doubled-angle interpretation. Divide out the common gain and let each signed slot variation act on its own symmetric weight. Then
$$
 b_t=z_{j,t}z_{j-1,t}=\omega^{2p-1+t},\qquad
 \sum_t b_t(Cv)_t=\tfrac{3}{\sqrt2}\,\omega^{2p-1}(v_1+i v_2).
$$
The area test passes at all 72 crossings. Independent sign reversals at one endpoint in only a proper subset of slots break the calibrated common rotation. This calculation tests an angular separation of weights and axes that the data have not independently established. A doubled angle alone fixes an unoriented line.

Two further tests prevent mistaking this local bound for the desired wave.

1. **Time.** The dyads repeat after three updates. Any fixed aligned perturbation acted on by them and by strengths depending only on p repeats as well. The target $q_j Z_j^{-2}$, with $q_j=H_j/h$, reverses after three updates. The inner product over the full period between these periodic and sign-reversing sequences is zero. Summing equal contributions on the four moving bonds gives the time-independent factor $2(\omega^2+\omega)=-2$ before the common amplitude. A signed field or another nonrepeating argument must enter to recover the target.
2. **Location.** As a separate test split each moving bond's shear equally between its endpoints on the same six-site slice, with no weak-link or local terms. The two connected triples each have a center at residue zero and leaves at 1 and 2. The center must read the sum of its two leaves, even for arbitrary signed bond responses. The target after removing the common sign and amplitude is $(2,-\omega^2,-\omega)$. The leaves sum to 1, whereas the center is 2. The incidence rank is four and rises to five with the target attached. If repeated responses on all three bond residues are allowed, the complex factors multiplying $\omega^{2p-1}$ would have to be proportional to $((1+3\sqrt3 i)/4,(1-3\sqrt3 i)/4,-1/2)$. These are incompatible with purely real per-residue scalings of that same axis comparison. They are diagnostic solutions of the inverse problem, never proposed as coefficients.

The location test concerns a specified symmetric allocation on the graph. The physical metric need not be localized that way. It is independent of the separate modal-energy inventory. The calculation rules out using active transfers alone under that allocation, while leaving open a local retained field, the positive weak links, or a different source-derived localization.

## 5. A signed divergence passes the wave test

There is a distinct existing operation which gives the right site dependence. Let D take the forward edge difference $(Dq)_j=q_j-q_{j+1}$ and let $K_{\rm edge}$ denote the diagonal of wave strengths $c_A^2 W_j$. The high entries are $1/3$ and the low entries $x^2/3$. Low gaps vanish, and the three-site envelope sums to zero. Consequently
$$
 L_n q_n=D^T K_{\rm edge} D q_n=\tfrac13 D^TD q_n=q_n .
$$
At the center the two signed forces add to $2(-1)^n$ and each leaf receives $-(-1)^n$. The opposite signs in a divergence are essential. The symmetric sharing rule above has the same sign at each end.

Let $A_n$ be block diagonal with the real rotations represented by $Z_j(n)^{-2}$, and put $Y_n=A_n(q_n\otimes I_2)$. Then $L_n^{\rm loc}=A_n(L_n\otimes I_2)A_n^T$ satisfies $L_n^{\rm loc}Y_n=Y_n$. Since $q_{n+1}+q_{n-1}=q_n$, one has
$$
 A_n A_{n+1}^T Y_{n+1}-2Y_n+A_n A_{n-1}^T Y_{n-1}+L_n^{\rm loc}Y_n=0.
$$
This gives both columns exactly **if the independent angular doublet is supplied**. It is a graph field force in transported axes. QMO 53622–53666 applies the Laplacian to an admissible gravitational mode. Neither that wave law nor the metric formula (2.16) identifies the signed divergence of two graph fields with a continuity tensor or a metric variation. Such an identification requires the generator and evaluated maps in §§1–3 above.

**Limits.** All shear tests here are tangent or algebraic checks on a prescribed screen. A physical claim still requires the native angular input, common domain, a gauge-consistent radiative readout, and propagation on the same admitted History. The results do not determine an experimental identification, a quantum-state occupation number or long-time stability.
