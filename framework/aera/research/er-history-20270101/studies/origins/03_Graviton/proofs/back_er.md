# Backward from a gravity wave to the ER97–98 graph

**A conditional two-mode recovery.** The actual graph used by ER97 and ER98 has one repeated scalar frequency. The ER98 input contrasts reach both amplitudes, yet all three ordinary contact differences are blind to the pair. With a specified reading of site memory, the pair drives two independent shape changes in the ER metric term of r19. This is a stronger calculation than varying two unrelated static backgrounds. It still needs a physical wave vector, a native rotation action and a justified connection from memory to geometry.

The graph, source contrasts and original identities below are archived. The spectral, readout and shape calculations are deductions for this review. The comparison uses the archived unit graph as the *fixed* wave graph of r19 (2.2–6). This identification is a test hypothesis. A unit conductance in a resistance calculation is not a probability of moving in one update.

## 1. Which native modes could carry both amplitudes?

Each bead consists of a nine-site ring, a three-site core and three spokes. Indices are zero-based. Label the 12 sites of **each** bead ABC ABC ABC ACB in index order. These letters just name the three row values

$$
 A=(-1,-1),\qquad B=(0,1),\qquad C=(1,0).
$$

Stack all 24 rows as $U$. For adjacency $W$ and unnormalized graph Laplacian $L$, each vertex has one neighbor of each *other* color. All remaining edges join equal colors. Thus $LU=3U$ since $A+B+C=0$. The Gram matrix is

$$
 G=U^T U=\begin{pmatrix}16&8\\8&16\end{pmatrix}.
$$

The exact characteristic polynomial $f$ satisfies $\gcd(f,f')=t-3$. Symmetry of $L$ gives just this one repeated eigenspace, of dimension two. With the fixed unforced wave rule its two independent components have the same phase, $4\sin^2(\omega/2)=3c_A^2$. The positive-frequency branch requires $0<3c_A^2<4$. The stronger degree-based U3 bound on this graph uses $D_*=4$, hence $c_A^2<1/2$ with positive slack. No numerical speed has been chosen.

**Protection test.** Adjusting same-color weights leaves the eigenspace at 3. In particular ER97’s 1–13 link preserves the pair. The 1–15 link gives a rank-one change $w(e_1-e_{15})(e_1-e_{15})^T$ with nonzero projection onto the pair. At any $w>0$ exactly one of the two remains at 3. To see this, project the eigenvalue equation onto $U$ to force the added difference to vanish. What remains is precisely its kernel inside the old eigenspace. Thus a change already considered in the archive can break the degeneracy.

## 2. What the ER98 inputs actually excite

Let $Y=[e_{15}-e_{13},e_{17}-e_{13}]$ be ER98’s two initially quiet site contrasts. They supply independent projections onto the two modes,

$$
 G^{-1}U^TY=\tfrac18\begin{pmatrix}0&1\\-1&-1\end{pmatrix}.
$$

They excite other modes too. The three bridge differences $E=[e_{12}-e_0,e_{14}-e_2,e_{16}-e_4]$ satisfy $E^TU=0$. Any history of those differences alone therefore misses this pair in the fixed unforced system. In contrast, the integrated relaxation $X=L^+Y$ gives the documented transfer determinant $20/1241$. That rank-two transfer comes from the complementary space. This distinguishes two different meanings of “two channels” on exactly the same graph.

## 3. Readout through the complete metric variation

Let $J$ contain two columns of site covectors on a comparison screen, so the ER term per common gain is $P=J^T WJ$. This uses the index order of (1.334) with $\Xi=J^T$. For the ER97 potential fixture $V$ the beads have opposite signs. Their exchange commutes with $W$, giving $V^T WU=0$. In the ER98 zero-mean comparison,

$$
 X^T WU=\begin{pmatrix}67/66&67/33\\-1/3&11/6\end{pmatrix},\qquad
 \det(X^T WU)=335/132.
$$

Thus if the covectors vary as $\delta J=Uq\rho^T$ at fixed $W$ for a fixed nonzero two-component $\rho$, the response is $z\rho^T+\rho z^T$ with $z=J^TWUq$. It vanishes for $V$ and has two independent trace-free readings for $X$. In an orthonormal screen with $\rho$ on the first axis, the two components are proportional to $z_1,z_2$. The assumed variation is a test of sensitivity. It does not select a physical $\rho$.

**A test without prescribing a covector direction.** Write $q=(a,b)^T$, $p=Uq$. Around uniform positive memory, apply the arithmetic endpoint rule of §34.1832 to the existing edges, giving $\delta W_{ij}=W_{ij}(p_i+p_j)/2$. This also equals the geometric-mean derivative at equal positive inputs. Every differentiable symmetric endpoint lift with $F(x,x)=x$ has these same two partial derivatives $1/2$ on the diagonal. Neither minimum nor maximum has a full derivative there. Identifying this diagnostic with the actual metric-weight response is an additional physical hypothesis.

Put $K=L^+$ on the fixed mean-zero space. For the alternative where the initial loads $F_0=LJ$ are held fixed while the potential is re-solved, $\delta J=-K(\delta L)J$. This does not hold the contact returns fixed. The full variation becomes

$$
 \delta P=J^T\delta WJ+(\delta J)^T WJ+J^TW\delta J .
$$

For $J=V$ its determinant is

$$
 -\frac{2}{15094333881}
 (193139503382a^2-461690603591ab+333272441042b^2).
$$

The quadratic in parentheses has positive first coefficient and negative discriminant. **Every nonzero input gives an indefinite form.** Therefore no nonzero combination is a scalar multiple of *any* positive screen metric. Removing that screen’s isotropic part leaves rank two. The X comparison also has two independent changes modulo its own positive baseline block. The script tests both fixed and recomputed covectors. These are variations about stated comparison inputs. Retain variation of phase, chromatic terms, gain, frame and background whenever the physical realization requires them.

## 4. An exact bridge to the conditional metric

On the doublet itself, $H=U^T\delta WU$ and $\delta L=\operatorname{diag}(\delta W\mathbf 1)-\delta W$ obey

$$
 H=2\begin{pmatrix} b&a+b\\a+b&a\end{pmatrix},\quad
 \operatorname{tr}(G^{-1}H)=0,\quad
 \det H=-4(a^2+ab+b^2),\quad U^T\delta LU=-6H .
$$

Indeed, $WU=(\operatorname{diag}(W\mathbf 1)-3I)U$. Within each color the sum of degree minus three is $-2$. This gives the first identity by substituting the arithmetic rule. The last follows by summing the edge differences. Define $\widehat H=G^{-1/2}HG^{-1/2}$.

Take the 24 nonzero projected edge contrasts. For the difference $d$ of two unequal rows, written as a column, $d^T G^{-1}d=1/4$. The two-dimensional unit directions $2G^{-1/2}d$ can be put in a common screen with zero third coordinate. Nine edges have zero projected contrast and have no direction in this test. On the 24 chosen edges the arithmetic weights $1+(p_i+p_j)/2$ are positive for $1+p_i>0$. The screen block of r19 (34.2468) then satisfies

$$
 C_2=4G^{-1/2}U^T(L+\delta L)UG^{-1/2}=12(I-2\widehat H),\qquad
 \frac{2C_2^{-1}}{\operatorname{tr}(C_2^{-1})}=I+2\widehat H.
$$

The second identity is exact at finite amplitude by the two-dimensional inverse formula and zero trace of $\widehat H$. **If** the physical propagation cone has a decoupled transverse block proportional to this moment, the ER200 equation $\gamma=nC^{-1}$ forces this normalized spatial shape. The lapse, density coefficient and common conversion factor cancel. This supplies a direct target against which to test the independent Time Shell output. The moment alone cannot supply a full three-dimensional cone. If the longitudinal mode mixes with the screen, one needs the Schur complement instead.

**Two exact obstructions to an automatic physical cone.** If one uses these contrasts themselves as displacements and puts zero on the other edges, every closed walk telescopes. In the [periodic scalar comparison, §3](https://github.com/xApologies/MK-ULTRA/blob/b64366b63976aba49dfb657ad3d87b3bd4ddfe14/framework/aera/research/reverse-audit-r19/derivations.md), put $x_i=2G^{-1/2}U_i^T$, $d_{ij}=x_j-x_i$ and $\chi_i=-k^T x_i$. Then $k^Td_{ij}+\chi_j-\chi_i=0$ on every edge, so the optimized cone is **zero**.

Even a free choice of signs and lengths cannot turn these 24 **lines** into the nonzero corrected bond directions of that scalar cell on the same support. The minimizing corrected vectors obey $\sum_jw_{ij}r_{ij}=0$ at each site. At each of the twelve vertices of degree two, the two contrast lines are independent. Positive weights require antiparallel corrected vectors or two zeros there. This contradiction is local and still applies if the other nine bonds acquire physical displacements. It rules out the bond-by-bond interpretation of this drawing. A different geometry could have the same aggregate second moment, which must be tested after minimization.

Feeding these weights back into the wave operator would split the two eigenvalues at first order about a *changed background*, because $-6\widehat H$ is trace-free and nonsingular for $q\ne0$. Linearizing $L(W)x$ about a constant field has a different test, since $\delta L\mathbf 1=0$. The derived readout can therefore work to linear order about a constant state without proving nonlinear mass protection.

## 5. What the ER series must still supply

The two directions are internal modes of a finite graph. A nonzero frequency at this single eigenvalue supplies no evidence of a massless dispersion branch, a shared momentum or physical helicities. A three-color pattern alone cannot distinguish weight 2 from weight −1 under rotations by 120 degrees. The measured metric can be interpreted as a physical shear only after deriving the relevant identification, independent rotation action, clock, admissible sources and physical screen.

The P1 issue is operational. ER135 distinguishes a supplied mode restriction from an actual first event. ER161 permits a conditional pair of affinity openings but gives zero mixed flux at the instant of opening. ER200 shows that an unordered comparison can erase an ordered answer. None of these results identifies P1 with the two beads. A concrete forward test is to evaluate (16.117–120) and (17.22a) on a marked input, compute the induced variation of $W$ and $\Xi$ on its actual graph, and compare the two projected columns to the independently reconstructed shape above. A family reading only the three contact differences fails the doublet test exactly. A family distinguishing same-site amplitudes can pass the algebraic test without carrying two gravitational waves.

## Exact sources and replay

- [ER97 fixture, lines 39–56 and 79–88](https://github.com/xApologies/MK-ULTRA/blob/b64366b63976aba49dfb657ad3d87b3bd4ddfe14/framework/gravity-and-er-foam/AERA_r19_ER120_20261229/studies/ER97/verify.py#L39-L88) and [scope, lines 17–42](https://github.com/xApologies/MK-ULTRA/blob/b64366b63976aba49dfb657ad3d87b3bd4ddfe14/framework/gravity-and-er-foam/AERA_r19_ER120_20261229/studies/ER97/README.md#L17-L42).
- [ER98 graph, contrasts and return matrix, lines 64–131](https://github.com/xApologies/MK-ULTRA/blob/b64366b63976aba49dfb657ad3d87b3bd4ddfe14/framework/gravity-and-er-foam/AERA_r19_ER120_20261229/studies/ER98/relaxation_check.py#L64-L131) and [scope, lines 19–31](https://github.com/xApologies/MK-ULTRA/blob/b64366b63976aba49dfb657ad3d87b3bd4ddfe14/framework/gravity-and-er-foam/AERA_r19_ER120_20261229/studies/ER98/README.md#L19-L31).
- Frozen r19 [graph law, lines 38–84](https://github.com/xApologies/MK-ULTRA/blob/b64366b63976aba49dfb657ad3d87b3bd4ddfe14/framework/aera/r19/edition/chapters/0002-Gravity.md#L38-L84), [metric variation, lines 4035–49](https://github.com/xApologies/MK-ULTRA/blob/b64366b63976aba49dfb657ad3d87b3bd4ddfe14/framework/aera/r19/edition/chapters/0001-Graviton.md#L4035-L4049), [edge moments, lines 42822–38](https://github.com/xApologies/MK-ULTRA/blob/b64366b63976aba49dfb657ad3d87b3bd4ddfe14/framework/aera/r19/edition/chapters/0034-C19.md#L42822-L42838), [admitted generator test](https://github.com/xApologies/MK-ULTRA/blob/b64366b63976aba49dfb657ad3d87b3bd4ddfe14/framework/aera/r19/edition/chapters/0016-C01.md#L4887-L4914) and [History extension](https://github.com/xApologies/MK-ULTRA/blob/b64366b63976aba49dfb657ad3d87b3bd4ddfe14/framework/aera/r19/edition/chapters/0017-C02.md#L382-L423).
- ER135 lines 5–12 and 32–46, ER161 lines 34–78 and ER200 lines 221–231. See the source register for pinned links. The 104 study records from ER97 through ER200 were retrieved and matched by hash, with a focused examination of the cases cited here.
- Run `python check_doublet.py` using SymPy and assertions enabled. The file rebuilds matrices from the recorded topology and loads. It checks the identities in exact arithmetic and does not execute archive code.
