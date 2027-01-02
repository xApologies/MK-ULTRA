# A three-cut vacuum test for the moving six-site History

**Result.** In an open elliptic region of the exploratory D2 branch a positive, return-invariant quantum covariance exists for the entire reduced linear response. On a generic part of the admissible branch the same response cannot support the exact free, single-frequency two-polarization vacuum of Study 33 through a repeated linear readout of the field and bridge coordinates. Three returns are enough. Even arbitrary rotations of the output screen at those cuts do not repair this identification. A separate, longer response-only test allows unrelated source and observation matrices.

This result concerns the linearized comparison on the six-cycle. Its input is the [Study 18 orbit](https://github.com/xApologies/MK-ULTRA/blob/88a3566c9f04596565ab9fd0be7beb76b8c2c138/framework/aera/research/er-history-20270101/studies/18-nonlinear/frequencies.md) and its [instability boundary](https://github.com/xApologies/MK-ULTRA/blob/88a3566c9f04596565ab9fd0be7beb76b8c2c138/framework/aera/research/er-history-20270101/studies/18-nonlinear/instability.md). The [GR QMO](https://github.com/xApologies/MK-ULTRA/blob/88a3566c9f04596565ab9fd0be7beb76b8c2c138/api/gr-qmo/api/GR_QMO_API_FULL_CURRENT/GR_QMO_API_CURRENT_CANONICAL.md#L63307-L63319) leaves this branch exploratory. The tests do not equate it with the full native theory.

## 1. The return on the recorded fields

On the [108 rows](input/joint_history.csv), the signed field, bridge types, angles and recorded stocks repeat after six updates. The six choices of starting phase give triples $(j,j+6,j+12)$ for $j=0,\ldots,5$. The clock and source identification need separate physical evidence. Individual share identities or unobserved memory need not recur just because the table does.

Use the existing dimensionless ratios $0<x<1$, $y>0$, $b=(1-x)[1+2/x-y(1+x)]>0$ from Study 18. Let $P$ advance the sites by one, $D=I-P^T$, $M=\operatorname{diag}(-P,P)$, $Z=\operatorname{diag}(1,0,-1,1,0,-1)$ and $R=(1,x,1,1,x,1)^T$. In unit-mass tangent coordinates $q=(\delta H/h,\sqrt{3/b}\,\delta r/u)$, set

$$
K=2I-\begin{pmatrix}
D^T\operatorname{diag}(R^2)D/3&2\sqrt{b/3}\,D^TZ\\
2\sqrt{b/3}\,ZD&E
\end{pmatrix},
$$

where $R^2$ is entrywise and the diagonal of $E$ repeats $(1-x+2y,2yx^2-2(1-x)/x,1-x+2y)$. These are the differentiated D2 terms, including the mixed bridge variation. Remove the uniform field and its velocity throughout. For the two slices $r_n=(q_n,q_{n-1})$ write $s_n=\operatorname{diag}(M^{-n},M^{-n})r_n$. Both slices use the same frame. The identity $K_n=M^n K M^{-n}$ yields

$$
s_{n+1}=F s_n,\qquad
F=\operatorname{diag}(M^T,M^T)\begin{pmatrix}K&-I\\I&0\end{pmatrix},\qquad
F J F^T=J,\qquad J=\begin{pmatrix}0&I\\-I&0\end{pmatrix}.
$$

Here $J$ represents the normalized commutator $i[s,s^T]/\eta$, using the same action units as the canonical comparison. Since $M^6=I$, the return in a common frame is $B=F^6$ on 22 real directions. Changing the initial cut conjugates the physical return by the corresponding block rotation. All statements apply to its conjugate.

## 2. A window-independent positive covariance

For centered coordinates put $W=\langle s s^T\rangle/\eta$, with $\eta>0$ left in its actual action units. At the level of second moments the requirements are

$$
W=W^\dagger\succeq0,\qquad W-\bar W=-iJ,\qquad B W B^T=W.
$$

**Criterion.** A solution exists exactly when $B$ is diagonalizable over the complex numbers and every multiplier has modulus one.

The real part of $W$ is strictly positive definite. A real null vector of the covariance would be killed by $W$ and $\bar W$ by positivity, contradicting invertibility of $J$. Invariance therefore makes $B$ similar to an orthogonal matrix. Conversely let $P_\lambda$ be its spectral projectors. They need not be orthogonal. Since $BJB^T=J$, cross terms $P_\lambda J P_\mu^\dagger$ vanish for $\lambda\ne\mu$. Define

$$
H_\lambda=-iP_\lambda J P_\lambda^\dagger,\qquad
W_*=\sum_\lambda(H_\lambda)_+ ,
$$

where the positive part replaces negative eigenvalues of each Hermitian block with zero. The range of each block lies in the corresponding eigenspace. Since $H_{\bar\lambda}=-\bar H_\lambda$, $W_*-\bar W_*=\sum H_\lambda=-iJ$. This proves sufficiency. If the spectrum is simple, $W_*$ is the unique least covariance in Hermitian order among return-invariant solutions. On each conjugate pair of lines the two nonnegative weights have fixed difference. The smallest pair has one zero weight. Thus $W_*$ has rank 11. In this case $F$ acts by a phase on each return line and also preserves $W_*$.

For the two-time kernel use $F^n W_*(F^m)^T$ in the moving frame, undoing both frame rotations when reading actual coordinates. Its skew part gives the entire normalized tangent commutator. Its real part supplies compatible fluctuations without choosing a finite observation window. Selecting this minimum is a mathematical prescription. A physical vacuum requires an independently justified state and energy ordering.

The simple elliptic region of Study 18 supplies examples of existence, with simple return away from aliases. If $x^3y<1$, an expanding multiplier excludes any invariant full covariance. At equality, the same study gives a simple kernel at multiplier $+1$ from the nonzero fixed-$y$ derivative of the pencil determinant. Reciprocity makes its algebraic multiplicity at least two. The resulting Jordan block persists after six updates, excluding the covariance there as well. No blanket stability inference follows on $x^3y>1$.

## 3. Three cuts exclude a free doublet on the generic returning readout

Use the specific target of a single, normalized real spatial mode on the linear Einstein branch. At the three physical times, suppose the two strain components $h_i$ have the free vacuum kernel

$$
\langle h_i h_j^T\rangle/\eta=a\,e^{-i(i-j)\theta} I_2,\qquad i,j\in\{0,1,2\}.
$$

Here $a>0$ denotes the target amplitude in these units, fixed by the represented normalization, and $\theta=\omega T$ uses the independently measured equal physical time $T$ between returns. No value is chosen. The exclusion works for every positive amplitude and every real phase, including aliases. We use a full canonical tangent state with finite second moments. **The state need not be return-invariant.**

Consider real linear readouts $h_i=O_i L B^i s$ where $L$ has row rank two and the $O_i$ are the known frame transports. The argument even allows any invertible real $O_i$. This assumes the same underlying pair at each return up to such output transformations. The target forces zero variance for

$$
h_2-2\cos(\theta)h_1+h_0 .
$$

Indeed the polynomial $z^2-2\cos(\theta)z+1$ vanishes at the two target phases. As in §2, full canonical pairing precludes any real nonzero row of $s$ from having zero variance. Consequently

$$
O_2 L B^2-2\cos(\theta)O_1 L B+O_0 L=0 .
$$

**Returning common frame.** When $O_i=I$, both rows lie in the left kernel of that polynomial of $B$. For $\sin\theta\ne0$, the target commutators among $h_0,h_1$ form an invertible four-dimensional skew matrix, so stacking $L$ and $LB$ gives rank four. All four rows are in that kernel. A simple return spectrum allows at most two. At $\sin\theta=0$ the target forces $h_1=\pm h_0$ in the same zero-variance sense, requiring a two-dimensional eigenspace at one sign. A simple spectrum excludes this too. This common-frame conclusion covers linear combinations of fields, bridges and their momenta.

**Rotating screen, configuration readout.** Suppose $L=(A,0)$ reads the simultaneous fields and bridges, allowing all mixtures of these eleven coordinates. In particular a derivative of a squared bridge strength at nonzero amplitude is linear in the bridge coordinate. The row space $\mathcal S$ of $L,LB$ has dimension at most four and is invariant under $B$ by the displayed identity. If $B$ has simple spectrum then $F$ and $F^{-1}$ are polynomials of $B$ by interpolation, since they commute with it. Hence $\mathcal S$ contains

$$
L=(A,0),\qquad LF^{-1}=(0,AM).
$$

These already span four dimensions. The condition $LF=(AM^T K,-AM^T)\in\mathcal S$ now requires the two-dimensional row space of $A$ to be invariant under both $M^2$ and $M^TK$. To see the first requirement, $\operatorname{row}(AM^T)=\operatorname{row}(AM)$ implies $\operatorname{row}(A)=\operatorname{row}(AM^2)$.

Both operators preserve the two parity spaces of the shift by three. Their dimensions are five and six after the mean removal. On each space the two operators generically generate the entire real matrix algebra, as verified in §4. Project the two-dimensional row space onto either block. Its projection is invariant under the whole matrix algebra there, so it must be zero or the full block. Neither block fits inside a two-dimensional image. Both projections would have to vanish, a contradiction.

This allows even different output rotations at all three cuts. Its additional restriction is the repeated configuration readout. Contributions from extra memory, phase momenta, a frequency-dependent detector or another physical sector need their own comparison.

**Unequal physical intervals.** The three-cut obstruction also holds for phases $z_i=\exp(-i\omega t_i)$ at any three physical times, with target $a z_i\bar z_j I_2$. If $z_1/z_0$ is real, then $h_1=\pm h_0$ in zero variance. This already makes the row space of $L$ invariant under $B$. It contradicts simplicity in the common frame and contradicts independence of $L$ and $LF^{-1}$ for the rotating configuration readout. Otherwise $z_0,z_1$ form a real basis of the complex plane. Write $z_2=\alpha z_1+\beta z_0$ with the uniquely determined real coefficients. Then $h_2-\alpha h_1-\beta h_0$ has zero variance. The same argument uses the polynomial $z^2-\alpha z-\beta$ in the common frame, or the invariant row space in the rotating frame. The physical clock must still be supplied to predict either observable.

## 4. Why the conditions are generic

Use the rational similarity $q\mapsto\operatorname{diag}(I,\sqrt{b/3}\,I)q$. The mixed blocks of the Hessian become $2D^TZ$ and $2b ZD/3$. The transformed $F$ and both configuration operators are rational functions of $x,y$. Simplicity of the reduced return follows wherever its characteristic discriminant is nonzero. On each parity space, finding a full rank list of matrix words at one specialization proves a corresponding minor is a nonzero rational function.

[orbit_check.py](orbit_check.py) uses the existing Study 18 algebraic witness $x=2,y=0$ **outside the physical domain** after rationalization. The specialization tests polynomial identities only. No coefficients are selected for the orbit. The calculation divides out $(z-1)^2$ for the free uniform field pair on the return, then verifies that the remaining degree-22 polynomial is coprime to its derivative for both six and eighteen updates. On each parity block it evaluates words of length at most five, with exact ranks 25 and 36. Thus the exceptions lie on a proper algebraic subset of the open admissible domain. The recorded table alone does not locate its physical parameters relative to that exceptional set. On a particular family constrained by extra equations the conditions must be checked again.

## 5. An independent stress response and fewer assumptions on hidden variables

For a general linear impulse from two stress inputs at a fixed phase, allow any insertion matrix $D_{\rm in}$ and any two-row observation $L$. At positive integral return lags let $R_j=LB^jD_{\rm in}$, absorbing the fixed placement of the impulse in the input map. This requires repeated unforced propagation after the impulse, a common returning physical screen, equal physical return intervals and no separate delayed source terms. It makes **no** assumption about a hidden covariance or conjugacy of source and detector.

When $B$ has simple spectrum, each coefficient $LP_\lambda D_{\rm in}$ in $R_j=\sum_\lambda\lambda^j LP_\lambda D_{\rm in}$ has rank at most one. The target response for a single mode is a nonzero fixed normalization times $\sin(j\theta) I_2$. For $\sin\theta\ne0$ its two coefficients have rank two. The two sequences cannot agree at 24 consecutive positive return lags. The difference contains at most 24 distinct nonzero multipliers, so an invertible Vandermonde system would force every coefficient to vanish. This is a prediction for a longer repeatable experiment, beyond the 18 recorded cuts. At aliases $\sin\theta=0$ the sampled response carries no such information.

A weaker version of the three-cut common-frame test also survives if only a possibly singular invariant commutator $J_0$ is known. A zero-variance row pairs to zero with every other observable in the same state by positivity. Pass to row space modulo the left kernel of $J_0$, which is invariant because $BJ_0B^T=J_0$. The nonaliased target still requires four independent directions in this quotient. Its induced return has a subset of the original simple spectrum, so the quadratic kernel cannot fit those directions. At aliases this quotient argument alone is inconclusive. The stronger rotating-screen argument uses the full canonical pairing.

**Interpretation.** The return-invariant covariance supplies an all-time tangent comparison under spectral conditions. It does not imply that the two graviton modes occupy that system. Several distinct oscillatory modes, a different fluctuation target or an actual native map outside the tested coordinates can all change the experiment. A periodic scalar comparison cannot decide the native physical coupling or indefinite nonlinear stability.

## Reproduce

Use Python with SymPy and the original input table beside the script in the input subdirectory. Run `python -I -B -X utf8 orbit_check.py`. The script checks the record, canonical pairing, polynomial certificates, vacuum recurrence and a positive covariance block. The general linear algebra proofs are above.
