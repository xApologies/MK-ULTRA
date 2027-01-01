# Quantum dynamics and the ultraviolet claim

The clearest omission is at **r19 §3.74, p. 455**. The chapter gives no UV completion there. The project has adopted one for a specified finite-bandwidth model. The 1 November ruling §7 expressly recommends importing it into the next paper. The omission matters even if every bound below is treated as conditional. The evidence establishes a discrepancy between documents. It does not establish who caused it.

## Findings on M3 and audit 2 §4a

Here Q denotes line numbers in the current canonical QMO. The numbered items refer to the original Graviton Audit.

| Question | Evidence recovered | What still requires a proof or physical choice |
|---|---|---|
| High energy, items 21–22 | Q 66282–66443, U0–U3. Positive symmetric strengths with a uniform weighted degree give $0\le L\le 2D_* I$. A finite region has dimension at most $d_*^{\vert \Lambda\vert }$. Self-adjoint finite dynamics give unitary evolution, finite partition sums and bounded matrix elements. The large-volume argument controls local operators on bounded time intervals under a summable boundary estimate. | Supply interactions, local dimensions, constraints and compatible embeddings for the same evolving family. The locality estimate must be uniform there. A minimum edge length alone permits arbitrarily many neighbors. The physical scale is retained. r19 §2.233 p. 332 also leaves the separate running-coupling route unspecified. |
| Corrections, items 3, 20, 23, 25 | The ruling §5 records internal passes for 21–23. Q 66343–66368 protects a preassigned kernel inside a commutant. r19 §1.34 p. 105 independently shows that shift-invariant corrections satisfy $D^2E(x)\mathbf1=0$. | Check the actual corrections and their sector membership. Invariance of a subspace leaves freedom to shift its energy relative to others. A common vacuum, an unshifted physical pole and a positive residue require separate tests. A fixed occupation projector commuting with evolution would prohibit changes of that occupation. |
| Quantum field and probabilities, items 16–17 | r19 pp. 361, 369–372 assembles the field data under T1–T3. Q 25858 and 26080 invoke L14. A14 itself supplies stationarity at Q 23172–23189, exactly the repair made on p. 370. Q 14651 proposes basin counting. Q 22821–22885 and 66445–66455 adopt the Born rule. | Stationarity as an axiom does not construct solutions. The other L14 on pp. 1410–1411 concerns quotient descent. Orthogonality proves normalization. Finite equally weighted basin counts are rational, whereas a two-component unit vector can have an irrational squared component. A counting derivation needs an appropriate measure or limit. |
| Free quanta, poles and scattering, items 16, 19 | r19 §3.54 pp. 425–426 gives a free two-helicity representation and a conserved-source vertex. §1.33 pp. 103–104 calculates the leading scalar external-leg coefficient with common hard factors, normalization and a controlled remainder. Q 54133–54176 gives conditional path composition and explicitly retains two open obligations. | Even a constant path amplitude can factorize. A universal soft amplitude requires the physical channels, propagator residue and interactions. Exact bosonic commutation $[a,a^\dagger]=I$ is impossible on a nonzero finite matrix space by taking traces. A representation or limit is needed, as Q 66455–66461 recognizes. |
| Horizons, item 30 | r19 pp. 254–255 and 524–525 already give invariant-based counting and information accounting. Q 66487–66527 adds an independent binary-cell realization and isometric emission. At maximal rank $2^n$, matching the area law fixes $a_0=4\ell_P^2\ln2$. | At fixed area, $\ln N_n-n\ln2$ must be sublinear to preserve the leading coefficient. Rank one passes the dimension bound yet gives zero entropy. Derive the constrained ranks and emission dynamics. The same transfer gives radiation entropy in units of $k_B$ of $(0,\ln2,0)$ or $(0,0,0)$ for different inputs. Remaining ER correlations can retain information. |
| Singularity and background, items 8, 24, 26 | Q 62912–62956 separates a native White-State Core from GR geodesic incompleteness. r19 §§9.59–9.61 pp. 800–801 studies a local bounce. §12.49 pp. 1076–1077 quotients specified graph relabelings. §2.90 p. 281 tests covariance. | This answers the keyword-search concern about discussion. A transition law or justified endpoint for each claimed singular class remains necessary. Relabeling a graph preserves its spectrum even if its weights were fixed externally. Show which structures actually evolve and whether physical predictions depend on auxiliary choices. |
| Matter, item 28 | r19 pp. 262–264, 285–286 and 485 contain matter variation, conservation and example couplings. Q 63235–63248 and 63403–63415 transport the supplied matter and independent stress. | r19 §5.8 p. 621 explicitly separates two examples on different backgrounds. The comparison supplies no common source, derivation of the observed gauge representations or calibrated mass spectrum. |

Q 66426 supersedes the unconditional UV arguments of historical Chapter 87 and Appendix K. Use the finite-bandwidth proof in a revision. Keep the qualified wording of r19 §2.102 p. 285. It correctly distinguishes UV control, the physical pole, state counting and an evaporation curve.

## New calculation for this audit

**Can a finite quantum system actually obey the ER wave equation?** Yes, in a fixed scalar sector. This construction is an independent example extending §2 of the repository's reverse-audit derivations. It uses the supplied graph and introduces a reference state and a spectral projection. It does not identify these objects with a native Helicon, matter source or Time Shell.

Take a finite weighted undirected graph. Give each edge an arbitrary orientation and let its row of $B$ be $c_A\sqrt{W_{ij}}(e_i-e_j)^T$. Use dimensionless steps and set

$$
G=B^\dagger B=c_A^2 L,\qquad \|G\|<4,\qquad
D=\begin{pmatrix}0&B^\dagger\\B&0\end{pmatrix},\qquad
F=2\arcsin(D/2).
$$

The vertex and edge spaces together carry $D$. Append one orthogonal reference $|r\rangle$. Use $K=\pi I+(F\oplus 0)$, $U=e^{-iK}$ and $O_i=|r\rangle\langle i|+|i\rangle\langle r|$ for vertex $i$. The strict margin gives $K>0$. Since $\cos F=I-D^2/2$ and the vertex block of $D^2$ is $G$, conjugation cancels the common phase and gives

$$
2O_i-U^\dagger O_i U-U O_i U^\dagger=\sum_j G_{ij}O_j .
$$

Consequently every state yields $h_{n+1}-2h_n+h_{n-1}=-Gh_n$ for $h_i(n)=\langle U^{-n} O_i U^n\rangle$. The reference here lies between two energy branches. Its transitions alone would not establish a vacuum response.

**A positive-frequency projection supplies a ground-state correlator.** Keep the positive eigenspace of $D$ and the reference, with projector $P$. Restrict $F\oplus0$ to that subspace, dropping the common offset, and compress $O_i$ to $O_i^+=PO_iP$. The recurrence survives because $P$ commutes with the evolution. Now $|r\rangle$ is the unique ground state. For a real unit eigenvector $Gv=xv$ with $0<x<4$,

$$
|+\rangle=2^{-1/2}(v,Bv/\sqrt{x}),\qquad
\omega=2\arcsin(\sqrt{x}/2),\qquad
O_v^+|r\rangle=|+\rangle/\sqrt2 ,
$$

where $O_v^+=\sum_i v_iO_i^+$. Indeed, $D|+\rangle=\sqrt{x}|+\rangle$, and the vertex vector $(v,0)$ splits equally between the two signs. Thus

$$
\langle r|O_v^+(n)O_v^+(0)|r\rangle=\tfrac12 e^{-in\omega}.
$$

This is positive spectral weight $1/2$ at a specified frequency. With the convention $i\Theta(n)\langle[O_v^+(n),O_v^+(0)]\rangle$, the retarded response is $\Theta(n)\sin(n\omega)$. Dividing the observable by $\sqrt{\sin\omega}$ normalizes the response to

$$
R_n=\Theta(n)\frac{\sin(n\omega)}{\sin\omega},\qquad
R_{n+1}-(2-x)R_n+R_{n-1}=\delta_{n0},\qquad
\sum_{n\ge0}R_nz^n=\frac{z}{1-2z\cos\omega+z^2}\quad(|z|<1).
$$

The rational continuation has simple poles at $e^{\pm i\omega}$. The calculation excludes $x=0$, can require a nonlocal projection, and uses a mode normalization that diverges as $\omega\downarrow0$. It supplies a discrete scalar response. It leaves the tensor numerator, physical normalization, local interacting realization and universal soft limit to be computed.

**Why locality deserves its own test.** Suppose a proposed one-particle Bloch energy matrix $H(t)$ has finitely many bands, is twice continuously differentiable along a signed momentum line near zero and is positive semidefinite there, measured from the vacuum. If $\dim\ker H(0)=s>0$, then $\langle u,H(t)u\rangle$ has derivative zero at the origin for every unit vector $u$ in that kernel, by nonnegativity for both signs. Taylor's bound is uniformly $O(t^2)$ there. By the min–max principle the lowest $s$ eigenvalues are all $O(t^2)$, and the others stay separated from zero. Such a matrix cannot produce a positive vacuum energy branch $\alpha|t|+o(|t|)$ with $\alpha>0$. This restriction concerns direct positive one-particle energies under the stated smoothness assumptions. Collective modes, squared-frequency equations, two-sided transitions or a nonsmooth positive spectral projection need separate analysis.

**Reproduction.** The accompanying Python check uses NumPy on a weighted five-cycle, a disconnected graph and an edge near the upper spectral bound. Maximum absolute discrepancies in this run were $2.94\times10^{-15}$ for the two operator identities combined, $5.72\times10^{-14}$ for the projected two-point function through step 12 and $2.17\times10^{-13}$ for the normalized impulse equation. The identities above give the general proof.
