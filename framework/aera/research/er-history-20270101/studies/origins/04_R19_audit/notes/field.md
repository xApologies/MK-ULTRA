## Field handoff, Genesis and the metric test

The two longer reviews raise M4, and the expanded review adds M7. The cited source lacks the stated lemma. **The frozen paper already gives the restricted proof requested in M4.** The remaining question is which physical conclusions follow. Page numbers below are frozen PDF pages. QMO lines refer to `api/gr-qmo/api/GR_QMO_API_FULL_CURRENT/GR_QMO_API_CURRENT_CANONICAL.md`.

### Two different lemmas numbered 14

The two QMO copies of field transport L13 at lines 25402–25569 and 25573–25740 match line for line. T1 and T2 then invoke field L14 at 25858–25859 and 26080–26082. No corresponding lemma body occurs there. The exact stationary-action assumption is A14 at 23172–23189. R19 pp. 361, 367, 370–371, 463 and 2534 identify the issue and use A14 directly. Genesis L14 on pp. 835–836 and 1410 concerns factorization through a quotient. The warning on p. 841 is correct.

| Claim | What the proof warrants |
|---|---|
| Field T1 | Given compatible primitives, definitions, L1–L13 and the axioms, collect the ten entries of (3.10). A14 provides the action and stationarity criterion. |
| Field T2 | The entries have the roles listed in D4. Physical fields, groups and interactions require choices. See QMO 20566–20636 and 26114–26123. |
| Field T3 | Checking those requirements proves class membership. For a map $F:T\to\mathcal Q$, write $F(t)$ for admitted $t\in T$. Evaluating $F(T)$ needs a separately typed operation. Compare p. 365 with QMO 20748–20759, 26230–26248 and 26442–26468. |
| Field T4 | Passing an actual member to an interface accepting that class is an immediate corollary. No construction of an interacting vacuum or scattering theory follows. See QMO 66445–66461, 66546 and 66594–66601. |
| Measurement | Orthogonal spectral resolution and normalization follow in finite dimensions. A12 supplies the probability interpretation. See pp. 367, 369, 371–372 and QMO 22842–22886, 66451. |

### A possible variational lemma for a future edition

This is an independent extension of p. 441, equation (3.186), to both arguments of A14. It makes no claim to recover historical text. On a fixed smooth base with a positive density and fixed fiber and form pairings, let $S=\int L(\sigma,\nabla\sigma,R_\nabla)\,d\mu$ be finite and smoothly differentiable under compactly supported interior variations. Treat complex fields as real pairs. Allow independent variations $v$ of the section and skew-Hermitian one-forms $a$ of the compatible connection. Write $L_1,L_2,L_3$ for the partial derivatives represented using those pairings, and $B_\sigma a=a\sigma$.

The linear terms in $(\nabla+ta)(\sigma+tv)$ and $R_{\nabla+ta}$ are $\nabla v+a\sigma$ and $d_\nabla a$. Integration by parts with the formal adjoints gives

$$
\delta S=\int\!\Big[\langle L_1+\nabla^*L_2,v\rangle+
\langle B_\sigma^*L_2+d_\nabla^*L_3,a\rangle\Big]\,d\mu .
$$

Here the second coefficient is represented on the allowed skew-Hermitian bundle. Arbitrary test pairs therefore give stationarity exactly when both coefficients vanish weakly. With fixed connection only the first equation follows. This is a consequence of the chosen variational problem. Existence needs its own argument. On a trivial complex line over a circle, $S=\int e^{\operatorname{Re}\sigma}d\mu$ has strictly positive derivative in the constant real direction $v=1$ at every smooth section.

### Where the deferred proofs actually are

There are 34 referrals to “relational-realization proofs” across 35 Genesis statements. T10 supplies its own argument in §16.236. Replace the vague referrals with these page references to §§10.4–10.5. Grouped arguments sometimes begin on the preceding page.

| Chapter 16 statement pages | Genesis IDs | Chapter 10 argument pages |
|---|---|---|
| 1406–1407 | L1–L4, L5 | 834, 834–835 |
| 1407–1410 | L6–L13 | 835 |
| 1410 | L14 | 835–836 |
| 1411–1412 | L15–L20, L21, L22 | 836, 836–837, 837 |
| 1413 | T1, T2 | 837–838, 838 |
| 1414–1417 | T3–T7 | 838 |
| 1417–1419 | T8–T12 | 839 |
| 1419 | T13 | 840 |

M7 is fair for immediate consequences such as Genesis L5 from A5 and D14. Other arguments have mathematical content. L14 proves existence and uniqueness of an induced set map, L17–L18 use colimit uniqueness on admitted diagrams, and T13 explicitly constructs a finite directed multigraph. These arguments alone establish no physical realization.

### New consequence for the conditional metric reconstruction

**Can the same readout hide two different reconstructed metrics?** Fix the clock, spatial frame, comparison point and reference convention. Let $q$ be a surjective readout of the underlying states and set $D=D_v r^{-2\alpha}>0$ with $r$ the density ratio and $D_v$ the reference spatial determinant. For a symmetric positive definite $3\times3$ cone matrix $C$ and shift $\beta\in\mathbb R^3$, define

$$
n=(D\det C)^{1/3},\quad \gamma=nC^{-1},\qquad
g=\begin{pmatrix}-n+\beta^T\gamma\beta & (\gamma\beta)^T\\
\gamma\beta&\gamma\end{pmatrix}.
$$

**Criterion.** On this domain $g$ descends through $q$ if and only if $(C,\beta,D)$ is constant on every readout class. For an equality of partial maps on the full quotient the admitted domain must also be a union of classes.

**Proof.** Equal data give equal $g$. Conversely the spatial block gives $\gamma$, the mixed column gives $\beta=\gamma^{-1}g_{\cdot0}$ using spatial rows, and $n=\beta^T\gamma\beta-g_{00}$. Thus $C=n\gamma^{-1}$ and $D=\det\gamma$. The two maps identify exactly the same inputs. Genesis L14 now gives the unique descended metric by assigning $[x]\mapsto g(x)$. For partial maps the domain must be the preimage of the descended domain, as in T5–T6 on p. 838. This is pointwise. Smoothness requires additional hypotheses.

For a change of spatial frame $x=A x'$ with fixed time and invertible $A$, use $C'=A^{-1}CA^{-T}$, $\beta'=A^{-1}\beta$ and $D'=(\det A)^2D$. Substitution gives $n'=n$ and $g'=\operatorname{diag}(1,A)^Tg\operatorname{diag}(1,A)$. This is the associated-target version of L15. The frame changes must themselves be justified.

**Falsification test.** At fixed $C,\beta$ in one frame, replacing $D$ by $8D$ doubles every component of $g$. A readout identifying those inputs cannot determine that metric. This is a conditional obstruction if both inputs occur. Conversely only the combination $D$ need survive for the scale, even if the separate native inputs are lost. Test the tuple on equivalent ER histories before asserting a common metric. The criterion does not establish that the density law measures this spatial determinant.

### Mass and gauge structure

**Mass.** Chapter 6 A9, equation (6.15) on p. 629, assigns positive persistence to completed nonvacuum knots. L5 on p. 635 uses this, selector fixedness and vacuum normalization directly. A stronger result appears on pp. 610–612. With orthogonal sectors, identical zero action on the separate zero sector and a translation preserving and reflecting zero, $\|M_{\rm read}u\|^2=\sum_\alpha T(m_\alpha)^2\|P_\alpha u\|^2$ vanishes exactly on $\ker M_{\rm nat}$. Equation (5.12) is the additional identification with the Higgs mass-squared operator on matched domains. On a dimensionless spectrum, $T(m)=a(m+bm^2)$ with $a>0,b\ge0$ retains the zero set and order while varying scale and spacings. The kernel therefore cannot fix particle masses. See also pp. 617–621, QMO 66036–66049 and 66366, and the [Higgs companion, lines 11–29 and 51–55](https://github.com/xApologies/MK-ULTRA/blob/b64366b63976aba49dfb657ad3d87b3bd4ddfe14/framework/foundational-papers-and-support/collections/out-3ec0179495af5f5983aba57b14398004__750530d37111/RAINBOW_ROAD_UNIFIED_API_OVERLAY_v1_0_20260825/PARENT_UNIFIED_API/CANONICAL_SNAPSHOTS/HIGGS_WORK_LAYER_CURRENT_CANONICAL.md#L11-L55).

**Gauge.** The examples on pp. 419, 479, 487 and 490 choose $SU(2)$. The QMO goes further. Lines 65513–65523 construct $F_{k\theta}=dk\wedge\theta+k(k-1)\theta\wedge\theta$ on the chosen $S^3$ branch. Lines 65530–65539 show why a fixed linear scalarization preserving that curvature universally must kill all brackets and hence all of $\mathfrak{su}(2)$ when a nonzero $k$ occurs. Pages 1460 and 1486 separate complex rank, determinant preservation and generation of a full group. Even a compatible rank-three trivial bundle with flat identity holonomy obeys the determinant condition while generating only the identity. Compare QMO 65416–65417 and the [repository’s rank-three witness search](https://github.com/xApologies/MK-ULTRA/blob/b64366b63976aba49dfb657ad3d87b3bd4ddfe14/framework/chirality-fabric/collections/out-450bf4e699a15dfe884b7bbcf44c8277__891da1f5c61a/RUNS/L09C1_QCD_REDUCTION_WITNESS.md#L3-L26). These results leave physical gauge selection, particle content and calibration unresolved.

### Editorial findings

- **Involutions.** Pages 2999–3000 give $J=(16)(25)(34)$ and $K=(16)(24)(35)$. Pages 3001–3004 and 3013–3014 already give $K=PJP^{-1}$ for $P=(45)$. With fixed labels they differ. Without labels, $3!2^3=48$ conjugators work by matching pairs and choosing their orientations. A physical interpretation requires independent support for a particular identification.
- **Repetition.** Pages 937 and 1562 give the same two-preimage obstruction. Retain one proof and cite it for recovery relative to the required equivalence.
- **Draft labels.** The uppercase labels “NEW CANDIDATE” or “STRENGTHENED CANDIDATE” occur on pp. 2592, 2612, 2682, 2699, 2719, 2759, 2783, 2800, 2818, 2838, 2861, 2891 and 2922. Keep their status visible. Page 1097 already separates narrative motivation from physical evidence.
