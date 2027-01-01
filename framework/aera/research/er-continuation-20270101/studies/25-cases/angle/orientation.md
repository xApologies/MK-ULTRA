# How much independent variation must orientation supply?

**Single-History result.** On the nearby circulating tori specified below, the closure of returns to one phase contains an open set of **six current strengths together with any five next strengths**. The same point works for all six omissions. A fixed regular predictor given all six current strengths therefore needs at least five additional independent real coordinates even on a single such trajectory. One common angle, one freely turning spatial direction and one arbitrary rigid spatial rotation all fail this test. The angular inputs may be chosen from the entire past. This strengthens the older three-sample monotonicity test and the earlier volume test across a family of different trajectories.

This is a conditional exclusion. The repeating reference has only finitely many states. A given physical History has yet to be shown to lie on one of these tori. Five is a local lower bound on information supplied at a decision, with all six current strengths already granted. It does not count gravitational polarizations or prove a native mechanism.

## 1. What a genuine orientation can change

In the round screened family of r19 (32.351–353), let $z=\nabla k$ at the occurrence. In the source's paired orthonormal frames the dual curvature is $B=aI+t[z]_\times$, where $[z]_\times v=z\times v$. The bracket factor a and signed Maurer–Cartan scale t come from the existing curvature. A direction v has unit length. Equations (32.338) and §32.301 yield
$$
 B^TB=(a^2+t^2|z|^2)I-t^2zz^T,\qquad
 L(v)=\operatorname{tr}(B^TB)-v^TB^TBv
 =2a^2+t^2\big(|z|^2+(z\cdot v)^2\big).
$$
A coordinate change acting on both v and z leaves the scalar fixed. So does reversal of v alone. For a physical turn relative to the same curvature, $\delta v=\omega\times v$,
$$
 \boxed{\delta L=2t^2(z\cdot v)(v\times z)\cdot\omega.}
$$
The derivative vanishes at a critical point of k and for directions parallel or perpendicular to the gradient. An independently admitted turn along $v\times z$ at an oblique direction gives both signs of small load change. QMO's synchronized frame update does not supply such a relative turn by itself.

**Reference test.** If the two strong gap phases of the prior bridge study actually bind to physical directions $(\sqrt3/2,\pm1/2,0)$ modulo reversal in the inherited axes, the first load minus the second equals $\sqrt3\,t^2 z_1z_2$. This follows by squaring the two projections. Reproducing a high successor followed by a lower one via the same nondecreasing rule at equal current activation requires $z_1z_2>0$ and a strictly different response between the readings. A nonincreasing rule reverses the sign test. The source's monotone candidate (32.361) is for a separate binary process. No monotonicity of (32.191) is presumed. Identifying a two-time gap phase with the physical direction would itself require evidence.

## 2. Inputs and dynamical setting

Use the unforced homogeneous D2 six-cycle of the earlier return study. Its positive amplitudes R and mean-free fields X use the fixed reference units u and h. Write $(DX)_j=X_j-X_{j+1}$ modulo six and $(P X)_j=X_{j-1}$. Put $M=\operatorname{diag}(-P,P)$ and express the current and preceding slices in their own rotating frames as v and w. In this section v stands for a full slice. The return study's map is
$$
 F(v,w)=\big(M^T[Q(v)-M^Tw],v\big),\quad
 Q(X,R)=\left(2X-\tfrac13D^T(R^2DX),\ AR-yR^3-CR(DX)^2\right)
$$
with componentwise products. Its fixed point has each slice $U=((2,-1,-1)^{\times2},(1,x,1)^{\times2})$ where the superscript denotes repetition. Here
$$
 0<x<1,\quad c_A^2u^2=1/3,\quad y=\nu u^2/I>0,\quad
 A=2+\nu r_*^2/I=2/x+yx^2,\qquad 9C=A-y-1-x>0.
$$
On the 22-dimensional mean-free space the canonical coordinates are v and $m(v-M^Tw)$ with $m=\operatorname{diag}(3CI_6,I_6)$. The symplectic form is constant. Let $T=DF(U,U)$.

Assume the eleven simple unit-circle pairs are nonresonant and the generic projection condition of §3 holds. Nonresonance means no nontrivial integer combination of eleven chosen angles equals a multiple of $2\pi$. Use any sufficiently close smooth compact invariant Lagrangian torus with dense sixth iterates, as in the prior study. We assume its existence. All claims here concern this fixed law and a single such torus. No explicit bound on its allowable distance is asserted.

## 3. A projection test for the linear modes

Select one complex eigenvector from each reciprocal pair in any of the $2^{11}$ ways. Project onto the twelve current and previous bridge coordinates, then drop any one of those twelve rows. The generic condition is that **every resulting eleven-by-eleven determinant is nonzero**.

The [exact check](check_orientation.py) establishes genericity by a polynomial identity test. The tangent commutes with translation through three sites. Its even sector has five reciprocal pairs after mean removal and its odd sector six. Keep the first three bridge entries at both slices in each sector. The checker verifies all $2^6=64$ odd determinants and all $6\cdot2^5=192$ even minors obtained by omitting any one row. To see why these suffice, a projected vector vanishing on eleven physical entries vanishes on five complete opposite pairs. Each of those five supplies an even and an odd zero by sum and difference. The even columns therefore vanish in combination only with zero coefficients. The last observed entry now forces the sixth odd zero, so all odd coefficients vanish as well.

For reproducibility the checker adapts the previous return study's finite-field witness. It verifies the derivative directly from F, all 22 eigenvectors, simple eigenvalues, reciprocal pairs, parities and symplectic normalizations. The evaluation $x=2,\ y=230$ over the field modulo $1000003$ with a square root of $-1$ is outside the physical domain. Its only role is to disprove vanishing identities. To justify that inference, the simple roots at the witness lift formally in the completed local ring of Gaussian integer polynomials at $(1000003,x-2,y-230)$. Successive Newton corrections work because each characteristic derivative is a unit. Normalizing an eigenvector by a row solve with 23 unit pivots in the full space lifts it too. Every reported minor stays a unit. Thus all choices are nonzero over the generic splitting field. Clearing denominators and multiplying by all algebraic conjugates gives nonzero polynomial conditions over the base. Their exceptional sets have zero planar measure. This certifies generic rank in the open elliptic regime without identifying a physical parameter pair.

## 4. From the linear test to one nonlinear trajectory

At the fixed point choose real symplectic coordinates on the eleven elliptic planes so T acts as rotations with signed angles $\alpha_j$. Distinct eigenvalues pair symplectically only with reciprocals, by invariance of the form. Pairing with each conjugate is nonzero by nondegeneracy. Rescaling real and imaginary parts therefore supplies those coordinates. Write $z_j=q_j+i p_j$ there.

For any real Lagrangian plane H let Z be the complex matrix of a real basis in the z coordinates. Z is invertible. Indeed a complex dependence implies real vectors $u,w\in H$ with $z(u)=-i z(w)$. Their symplectic product has magnitude $\|z(w)\|^2$ and must vanish. Thus both vectors vanish.

Rotate the eleven planes independently by angles $\theta_j$. For each choice of eleven bridge rows, the matrix on H is of the form
$$
 B_+ \operatorname{diag}(e^{i\theta_j}) Z+
 \overline{B_+}\operatorname{diag}(e^{-i\theta_j})\overline Z .
$$
The columns of $B_+$ are the projected complex modes, with nonzero normalization factors included. The determinant's term of frequency $(1,\ldots,1)$ is exactly $\det B_+\det Z\ne0$. This is the only frequency of total degree eleven in the sense of summing the signed frequency entries, since using only the first summand gives its determinant. Therefore the product of all twelve determinants also has a nonzero highest term.

Evaluate that finite trigonometric polynomial at $\theta=6n\alpha$ for integers $n\ge0$. Distinct frequencies give distinct exponential multipliers by nonresonance. If the sequence vanished identically, the Vandermonde matrix for as many consecutive samples as there are nonzero coefficients would force every coefficient to vanish. Hence some sixth-multiple iterate sends H to a plane passing **all twelve tests simultaneously**.

The set of real Lagrangian planes is compact. For each H the successful finite iterate still succeeds for all nearby planes and all base states sufficiently near the fixed point, by continuity of that iterate’s derivative. A finite subcover gives a common small neighborhood of states and a finite menu of iterates. Apply this to a tangent plane of the actual invariant torus in that neighborhood. The derivative carries it to the torus tangent plane at the selected later point. This proves simultaneous rank on the nonlinear torus. Returning to laboratory coordinates only permutes bridge entries on each slice. Squaring positive amplitudes preserves rank. Label the earlier of the two slices current and the other successor.

The inverse function theorem now gives a neighborhood in the eleven coordinates made up of all six current and any five next strengths. On a local level set of the six current values, the five successor values can vary independently. Because sixth iterates are dense, the closure of a single trajectory's same-phase pairs contains this neighborhood. Exact repeats of the same six current values along the sampled orbit are unnecessary. This conclusion supplies no period or measured amplitude for a native History.

## 5. Consequences for a proposed activation

Grant all six current strengths, any fixed context and a compact d-dimensional smooth family of angular inputs. Allow a finite number of discrete branches and a locally Lipschitz decoder on the compact domain including limit states. This includes clipping. No smoothness or dynamics is demanded of the choice of angles from History. At a fixed phase the graph of current strengths and any five predicted successors is covered by finitely many compact images of dimension at most $6+d$. For $d<5$ each has zero eleven-dimensional volume. Indeed a cover at spacing $\epsilon$ costs order $\epsilon^{11-(6+d)}$ in image volume on every Lipschitz chart. Their union is closed and cannot contain the open region in §4. Thus a single dense return sequence must fail somewhere, even if the angles were chosen anew at every visit. The contradiction also persists along a subsequence with a positive error for that fixed decoder, since some interior point lies a positive distance from its compact image.

**How much discrete order could supplement a turn?** For a sequence of approximation tests suppose the K branches have a common Lipschitz bound on the same bounded parameter domain, uniformly as the maximum permitted successor error $\epsilon$ tends to zero. If the error bound holds throughout one dense return sequence, the closed $\epsilon$-neighborhood of the image in the maximum norm contains the open patch of §4. By the same cube cover, the volume of that neighborhood is at most $O(K\epsilon^{5-d})$. The patch has fixed positive volume. Thus $K$ must grow at least on the order of $\epsilon^{-(5-d)}$ for $d<5$. With one unrestricted rigid rotation the exponent is two. The implicit comparison constants depend on the trajectory and regularity. They are estimates of required information, with no role in the dynamics. The bound gives no specific finite word length for a given experiment.

**Practical test for independent directions.** At a regular point of §4 keep the current six values fixed. For a smooth realization on the limiting states, the six successor derivatives along the resulting five-dimensional tangent must have every five-row minor nonzero. If each output reads its own scalar load at fixed context, each row is the corresponding derivative in load times the row in §1, pulled back through the supplied angular transport. An isotropic site, a parallel or perpendicular direction, a zero rate response or two proportional rows fail there. For a coupled decoder test the full product of its Jacobian and the six load rows. Conversely, six independently admitted oblique turns supply six independent load changes locally. If the actual smooth strength response also has invertible load Jacobian and passes through the target, the inverse function theorem gives all nearby strength vectors as possible outputs. This is a local sufficiency test for available variation. It does not cause the turns or select the correct next strength.

A common rigid turn has at most three real parameters, even if the local gradients differ. Earlier angular samples, a varying field or curvature, independent local rotations, variable bases, and labels encoding additional History can escape the common-turn test. Across a positive-volume family of D2 states the previous return study requires six additional inputs even if both field slices are supplied. The present five-input bound trades that scope for a single recurrent trajectory and grants only current strengths. Neither result establishes general nonlinear stability.

**Provenance.** MK-ULTRA revision b64366b63976aba49dfb657ad3d87b3bd4ddfe14. See r19 0032-C17.md lines 2573–2602, 4434–4489 and 4607–4747, GR_QMO_API_CURRENT_CANONICAL.md lines 63307–63319 and 66061–66089, and ER–Time Shell integration REPORT.md lines 236–265. Prior internal inputs are aera_ER_Return.zip, stability/stability.md §§1–5, stability/check_twist.py and native/activation.md §4, and aera_ER_Bridge_Energy.zip, case/direction.md §3.
