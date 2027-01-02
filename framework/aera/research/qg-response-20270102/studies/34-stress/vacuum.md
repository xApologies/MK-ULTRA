# The vacuum and the signed mote pair

This note asks how much of the Study 33 two-point target follows from the stress response of the very same quantum system. It also tests a concrete pair of operators constructed using the existing Genesis maps. The tests are finite-dimensional. They introduce no fitted physical coefficient.

## 1. What the installed theory selects

The canonical GR QMO, lines 1294–1324 and 1390–1448, supplies two chirality labels, the no-mote ket and a creation map. Its corrected algebra uses the symmetric-line projector. R19 Graviton (1.4–8) agrees. The zero-mote ket is a local algebraic datum. R19 Graviton (1.151–58), lines 1517–1575, and Quantum (3.155–57), lines 2040–2064, separately specify a conventional positive-frequency construction and its vacuum. It requires a choice of modes, kinetic normalization, representation and positive frequencies.

The QMO at lines 66331–66367 and 66451–66461 requires a compatible physical ground vector for a common vacuum. For a **specified** finite U2 generator a ground eigenspace exists. The algebraic requirements alone do not select its physical vector or identify a local no-mote state with the gravitational ground state on a populated History.

## 2. An exact same-system criterion

Take a stationary branch with physical time $t$, a physical self-adjoint generator $H$, normalized ground vector $|\Omega\rangle$ with energy $E_0$, and two Hermitian unit-basis metric components $h_a$ of one normalized nonzero spatial mode. Use the **actual** calibrated generator so its unitary phases agree with $uK_\Lambda/\eta$ in the QMO. A different clock for one observable invalidates the comparison. Assume an independently established perturbation $-\sum_b h_b T_b/2$ in the Hamiltonian, with no explicit source dependence of the detector. This sign corresponds to $+\delta g:T/2$ in the action as in r19 (3.157).

Write $F_a=(h_a-\langle h_a\rangle)|\Omega\rangle$, put those vectors into the two columns of $F$, and let $D=(H-E_0 I)/\hbar\geq0$. The connected unordered covariance and retarded response for positive $t$ are

$$
W(t)=F^\dagger e^{-itD}F,\qquad
\chi_{ab}(t)=\frac{i}{2\hbar}\langle[h_a(t),h_b(0)]\rangle
=-\frac1{\hbar}\operatorname{Im}W_{ab}(t).
$$

The response follows by expanding the interaction-picture propagator to first order in the stress. The first-order ket correction is $(i/2\hbar)\int h_b(s)T_b(s)\,ds\,|\Omega\rangle$ with the adjoint correction to the bra. The difference of the two terms is the commutator above. The imaginary part is entrywise. For a nonstationary background this two-time commutator formula still applies with explicit arguments, while the single positive $D$ representation requires further proof.

Use the independent target frequency $\omega=|k|>0$ in $c=1$ units and write $C=16\pi G_N$ for the Einstein–Hilbert source normalization from Study 33. Both target functions

$$
\chi(t)=C\sin(\omega t) I_2/\omega,\qquad
W(t)=C\hbar e^{-i\omega t} I_2/\omega
$$

hold exactly if and only if

$$
DF=\omega F,\qquad F^\dagger F=(C\hbar/\omega)I_2.
$$

Sufficiency follows by direct substitution. Conversely the zeroth, first and second derivatives of the target covariance give $F^\dagger(D-\omega I)^2 F=0$. Hence the two columns are orthogonal equal-norm transitions at a single independently specified gap, and at least two excited states at that gap are required.

### Response-only test and its one invisible contribution

All derivatives below are right derivatives of the smooth positive-time kernel. Do not differentiate the retarded step distribution. Define $M_1=\chi'(0^+)$, $M_3=-\chi'''(0^+)$ and $M_5=\chi^{(5)}(0^+)$. Then $M_j=\operatorname{Re}(F^\dagger D^jF)/\hbar$ for these three indices. The following sum of squares needs only the same two input columns.

$$
M_5-2\omega^2 M_3+\omega^4M_1
=\hbar^{-1}\operatorname{Re}F^\dagger D(D^2-\omega^2 I)^2F\succeq0 .
$$

If this matrix is zero, every visible transition is at frequency zero or $\omega$. This follows by summing the nonnegative contributions to each diagonal. Let $P_0$ project onto $\ker D$. The tests $M_1=CI_2$ and $\chi''(0^+)=0$ then fix the real and imaginary parts of the positive-gap Gram matrix. Indeed $\chi''(0^+)=\operatorname{Im}(F^\dagger D^2F)/\hbar$. Requiring $\chi(0^+)=0$ removes the imaginary part at zero. The remaining covariance is exactly

$$
W(t)= C\hbar e^{-i\omega t} I_2/\omega + F^\dagger P_0 F .
$$

The residual is a real positive semidefinite **static covariance**. It vanishes for a nondegenerate ground state by centering. For a degenerate ground state it must be checked separately. An orthogonal ground partner coupled to one component by a Hermitian off-diagonal transition adds its squared matrix element to that component's covariance and changes no retarded response. Thus a unique physical ground, or just $P_0 F=0$, together with the displayed response tests supplies the full vacuum prediction.

### A weaker measurement can suffice

With $V=\operatorname{Re}W(0)$, computed directly from the native state, define the excess

$$
B=V-\hbar\left(\frac{3M_1}{2\omega}-\frac{M_3}{2\omega^3}\right)
=\tfrac12\operatorname{Re}F^\dagger(D/\omega-I)^2(D/\omega+2I)F\succeq0.
$$

The coefficients come from the polynomial identity $y^3-3y+2=(y-1)^2(y+2)$. If the first and third derivatives match, $V\succeq C\hbar I_2/\omega$. Saturation forces $DF=\omega F$, including removal of static weight. With $\chi(0^+)=0$ this also fixes the entire complex covariance. For real directions $u,v$, the exact finite-time estimate is

$$
|u^T[W(t)-e^{-i\omega t}W(0)]v|
\le |t|\omega\sqrt{(u^TVu)(v^TBv)}.
$$

Use $|e^{-itd}-e^{-it\omega}|\le|t||d-\omega|$ and $(D/\omega+2I)/2\succeq I$. This is a controlled short-time comparison, with no conclusion of indefinite stability. A sampled recurrence alone does not give the physical-time derivatives. Folded frequencies must first be excluded or handled by a discrete spectral test.

## 3. A native two-channel candidate

On the QMO direct sum of the vacuum and two signed states write $G^\dagger=|s\rangle\langle 0|$, where $s=(|+\rangle+|-\rangle)/\sqrt2$ and $a=(|+\rangle-|-\rangle)/\sqrt2$. Use $Z=|+\rangle\langle+|-|-\rangle\langle-|$ for the signed chirality observable. All maps are extended by zero off their stated source. The algebra of $G,G^\dagger$ alone takes the vacuum only into the span of $|0\rangle,s$. Its centered vacuum transitions have complex rank at most one. In contrast, the following Hermitian pair uses the existing chirality label before taking the adjoint.

$$
X_+=G^\dagger+G,\qquad X_\times=iZG^\dagger-iGZ,\qquad
X_+|0\rangle=s,\qquad X_\times|0\rangle=i a.
$$

Thus the two transitions have exactly identity Gram matrix. The circular combinations $(X_+\pm iX_\times)|0\rangle/\sqrt2$ are $|\mp\rangle$. The factor $i$ picks the phase quadrature of the signed excitation and permits the real double-angle action below. This is a mathematical composition of the archived maps. Actual admission of these **two source insertions** remains to be derived.

Assume the vacuum is a ground state and its orthogonal one-mote space is invariant. A gap operator there commuting with $Z$ is diagonal. If it also commutes with the unitary exchange of the two labels, the gap is identical on both states. The converse holds for a scalar gap on this space. The equality of the two Genesis probabilities in QMO Principle 13.3 does not prove these dynamical symmetries. R19 Mass (6.109–10) explicitly leaves the two energies unspecified.

In the $Z$-diagonal case let the actual physical gaps be $\omega_+,\omega_-$. Put $f_\pm=e^{-i\omega_\pm t}$. Then

$$
W_X(t)=\tfrac12\begin{pmatrix}
 f_++f_-&i(f_+-f_-)\\
 -i(f_+-f_-)&f_++f_-
\end{pmatrix}.
$$

The off-diagonal signature directly tests chiral splitting. Conversely, exchange alone allows the symmetric and antisymmetric lines to have distinct gaps. An independent measurement of the gap on each line is necessary. When the common gap equals $\omega$ the dimensionless pair has exactly the target shape. The squared metric transition norm still has to equal $16\pi G_N\hbar/\omega$ by native normalization. Multiplying the pair by a factor obtained from the requested answer would only embed the target. No such multiplication has been used to claim a native match.

### Rotation and admission

Under the candidate lift $U(\psi)=|0\rangle\langle0|\oplus\exp(2i\psi Z|_{\rm mote})$, the two components transform by $(X_+,X_\times)\mapsto(cX_++s'X_\times,-s'X_++cX_\times)$ with $c=\cos2\psi$ and $s'=\sin2\psi$. This is r19 (1.130–31). The factor two is taken from the required transformation. Independent physical identification of this rotation is open.

A literal quarter-turn of the bottom-layer square at fixed addresses exchanges the two occupied diagonals of the QMO chirality definition. Any lift that only permutes these two kets and attaches phases has trace zero on the transition plane, even after allowing a common relative vacuum phase. The required quarter-turn on a two-component spin-two plane is $-I_2$, with trace $-2$. Consequently this literal assignment cannot be the sought screen rotation. The obstruction concerns the two-label square alone, without a further transported frame or History.

There are two further checks on U2. If $P_g$ is interpreted as one-particle occupation, then $[H,P_g]=0$ for every allowed driven generator prevents production from an external vacuum. The QMO at lines 66359–67 explicitly marks this interpretation as requiring justification. And if rotations are exact symmetries of **every** independently driven Hamiltonian at fixed external stress, differentiating in each stress component forces both probes to commute with those rotations. A quarter-turn would also negate them, so both would vanish. Instead test a covariant family with stress transformed along with the probes, or a jointly invariant matter–field interaction. A bare externally driven perturbation is not automatically an allowed U2 correction.

## 4. Decision

A finite local pair can carry both required transition vectors using the symmetric creation map and its signed phase quadrature. The literal spatial swap fails, a common physical gap is unproved and the no-mote state need not be a vacuum of perturbations on the populated History. The independent experiment must determine the actual field normalization, reference state, clock, gap and joint matter coupling, then evaluate the spectral squares on that same state. The supplied checker verifies the algebra and the counterexamples. It cannot establish the missing physical identifications.
