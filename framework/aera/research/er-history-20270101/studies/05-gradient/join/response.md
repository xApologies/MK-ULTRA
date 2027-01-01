# A decaying gradient can leave a delayed directional ER signal

**Main result.** In the four equivalent frame comparison, tetrahedral symmetry fixes the entire first-order *shape* of any instantaneous smooth tensor response to four local scalar imbalances, up to a common scale that could vanish. One realization through the existing candidate persistence minimum has a nonzero response. Its direction-sensitive ER evolution has a test using the first three readings after the input, with no fitted time constant. This is an implication for a specified class of transductions. The repository does not yet establish membership in that class.

## 1. Input supplied by a closed, simultaneous comparison

Take the four axes $n_i$ of the previous calculation (09_Evolution/join/frames.md §§1–4), in a shared orthonormal frame. They point along $(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)$ divided by $\sqrt3$. They sum to zero, $n_i^Tn_j=-1/3$ for distinct axes, and $\sum n_i n_i^T=4I/3$. These constants follow from balance for four equivalent homogeneous rotating frames. Neither Chat 00 nor QMO requires this carrier. A four-angle measurement alone cannot supply it.

Use QMO 66199–66239, (N.7b–c), with the same axes as mismatch data, all signs equal, and the complete set of six pair comparisons. Work in the no-flip neighborhood of a common continuity for positive source threshold. With common $\kappa>0$ each affinity is $1/3$, and $L$ acts as $4/3$ on the zero-sum subspace. A common *increasing affine* conversion to stored energy gives
$$
 U_i[n]=\bar U+b_i r^n,\quad \sum_i b_i=0,\quad
 r=1-4\kappa/3,\qquad
 J_{ij}[n]=(\kappa/3)(b_i-b_j)r^n .
$$
Here $J_{ij}$ denotes signed export to j. The maximum incoming stress decreases by the factor $|r|$, so the no-flip condition persists if initially satisfied. Take $0<r<1$ for a non-oscillating relaxation. The ratio of any two consecutive nonzero contrasts determines $r$ independently of ER output. For $r=0$ the input is a single pulse. The averaging bound also permits $-1/3\le r<0$, for which the sign alternates. Test the [active contacts and ordering of densities](balance.md) separately. The four-site history labels are an input to the smooth comparison below. Its responding stochastic ER contacts are a different output. Identifying their changing occupations with the fixed $1/3$ input affinities fails whenever the response is nonzero.

## 2. Shape and direct rejection tests

Put $B_i=n_i n_i^T-I/3$ and $Q(b)=\sum_i b_i B_i$. Any linear map from zero-sum inputs to a symmetric trace-free matrix that respects the proper rotations of the tetrahedron must be a scalar multiple of $Q$. In fact the centered coordinate $e_i-\mathbf1/4$ is fixed by a rotation by $120°$ about $n_i$. An invariant real symmetric matrix has no mixing with this axis and must be scalar on its orthogonal plane. Zero trace leaves just the line through $B_i$. Transitivity makes the multiplier common, and these centered coordinates span. This argument requires full tetrahedral equivalence of the **whole reference**, including the relevant readout and controls. Extra labels or a preferred direction can break it.

Since $\operatorname{tr}(B_i B_j)=(n_i^Tn_j)^2-1/3$,
$$
 n_i^T Q(b)n_i=\tfrac89 b_i,\qquad
 \|Q(b)\|_F^2=\tfrac89\sum_i b_i^2.
$$
In the displayed frame $Q$ has zero diagonal and spans the entire three-dimensional off-diagonal subspace. For $b\ne0$ and a nonzero response $Y$ check zero diagonal and $b_j n_i^TY n_i=b_i n_j^TY n_j$ for all pairs. These are also sufficient for proportionality on this subspace. If $b=0$, require $Y=0$. No gain is inserted. A measured zero response would exclude a strictly responsive realization at nonzero input, and is consistent with symmetry alone.

A screen normal to any one coordinate axis sees only one independent traceless pattern. Every other normal sees two. Otherwise a nonzero trace-free symmetric tensor confined to the screen would be orthogonal to the whole off-diagonal subspace. Such a tensor is diagonal and must annihilate the normal. At least two diagonal entries are nonzero, so at least two normal components vanish. This proves the rank statement. In particular a screen perpendicular to $n_4$ sees both patterns from suitable inputs. A *single* fixed input traces just one shape. A sphere with full antipodal symmetry has a different selection rule, as shown in [the polar comparison](../original/polar.md).

## 3. A concrete route through the existing Helicon functional

Use the prior round three-sphere, left-invariant coframe, curvature weight $a$, fixed total chirality strength $M$, derivative weight $b_{\rm H}$, $m=b_{\rm H}M$, $K=R^{-2}$ and $s=2/R$. Use r19 (32.295), (32.301–307), (32.335–346) and the earlier strict condition $m>2aK$, $a>0$. The chirality section is held fixed during each minimization. The following compares separately supplied upstream records without changing inherited signs in a read-only stage.

Let $p_i=M_i/M$ be the four fractions of chirality strength, $M_i=2\|r_i\|^2$ in the earlier matrix-frame convention for scalar amplitudes $r_i$. The homogeneous mean is $\sum_i p_i O_i$ with rotations $O_i$ through the same angle of cosine $1/4$ about $n_i$. At $p_i=1/4$ it equals $I/2$. Vary the fractions at fixed total, holding axes fixed. Rodrigues' formula gives
$$
 X=\operatorname{sym}\sum_i\delta p_i O_i=\tfrac34 Q(\delta p).
$$
The skew change corresponds to a constant internal rotation to first order and gives zero curvature-load change. The constant symmetric trace-free part has zero divergence in this coframe.

Here is a check of the gain. For the homogeneous coefficient $A=s B$, the dual curvature is $s^2(\operatorname{cof}B-B)$, with $B_*=I/2$. Its derivative on a trace-free symmetric $Y$ is $-3s^2Y/2$. Expanding its squared norm, the quadratic coefficient is $(5/2)s^4\|Y\|^2$. The supplied frame energy contributes $m s^2\|Y-X\|^2$ up to terms independent of $Y$. Thus the minimizing first variation is $Y=m X/(m+10aK)$. The previous stability calculation justifies this homogeneous derivative for the smooth branch. For the directional load $L(v)=\operatorname{tr}(F_*^TF_*)-v^TF_*^TF_*v$, where here $F_*$ denotes dual curvature, differentiation at $-KI$ gives $\delta L(v)=-3Ks^2 v^TYv$. Integration with (32.344) gives
$$
 \delta M_2=-\frac{3\pi s^3}{5R}\frac{m}{m+10aK}\,Q(\delta p),\qquad \delta M_0=0.
$$
The integral uses $\int(vv^T-I/3)(v^TYv)d\Omega=(8\pi/15)Y$. The sign refers to the given orientation convention and load. No new parameter enters the formula.

**What joins the two calculations?** If the energy shares and frame strengths are independently shown to be the same normalized measure on these four slots, then $\delta p_i=b_i/(4\bar U)$ at the initial update. That equality follows, for example, from extensive local strength proportional to the same energy with a common zero. It has not been obtained from the mere name Persistence. More generally any smooth memoryless equivariant change of normalized fractions has a derivative proportional to the identity on zero-sum perturbations. The stabilizer of $i$ forces the other three coordinates of its image to agree. Thus the shape test above survives without a choice of scale. Constant fractions give a concrete null alternative. A fully admissible history must still decide between the two. This analysis uses the derivative at zero perturbation, not a finite-amplitude substitution or a claim about a sub-unit primitive step.

## 4. ER contacts under successive updates

For a finite set of output contacts use (32.354–361) with fixed other controls and fixed squared weights $w_e^2$. At a balanced reference the load $L_0=2K^2$ is isotropic. Let $a_e,d_e$ denote the positive opening and closing rates, and primes their load derivatives at this reference. Require the same eligible list, squared weights and rate functions in every direction at fixed load, $a'_e\ge0$, $d'_e\le0$. Initialize at equilibrium and **propagate** through consecutive contexts, holding each fixed for the same unknown positive interval $h$ in the rate parameter. This is an extra scheduling hypothesis. It does not equate native update depth to proper time. Take the instantaneous smooth response of §3 at each input. The occupancy obeys $\dot p=a(1-p)-d p$ within an interval. The differentiated one-step equation is
$$
 \delta p_{e,n+1}=t_e\delta p_{e,n}+(1-t_e)\chi_e\delta L_n,\qquad
 t_e=e^{-(a_e+d_e)h},\quad
 \chi_e=\frac{d_e a'_e-a_e d'_e}{(a_e+d_e)^2}.
$$
Here $p_{e,n}$ is an occupation probability, distinct from a frame share. The derivative of $t_e$ multiplies the zero initial equilibrium mismatch at the reference. If $\delta L_n=r^n\delta L_0$ (subscript 0 now means the first input variation), the trace-free moment of the **expected** change in $\sum w_e^2 p_{e,n}$ is
$$
 Y_n=\delta M_2[0]\sum_e c_e\sum_{j=0}^{n-1} t_e^{n-1-j} r^j,
 \qquad c_e=w_e^2(1-t_e)\chi_e\ge0,\qquad Y_0=0.
$$
The inner sum is $(t_e^n-r^n)/(t_e-r)$, or $n r^{n-1}$ at equality. Each responding term is positive for $0<r<1$ and tends to zero. A single decaying input gives a delayed transient. It cannot maintain a new stationary mean here. No independent sampling of links is assumed. This expected ER moment precedes the coefficients of (32.363) and the metric operation of (32.366). A single switch history need not obey the expectation formula.

### Remove the strengths and all chosen time scales

Use any fixed linear measurement $y_n$ of $Y_n$ with $y_1\ne0$ and define
$$
 m_n=\frac{y_{n+1}-r y_n}{y_1}
   =\frac{\sum_e c_e t_e^n}{\sum_e c_e}.
$$
Thus $m_0=1$ and whenever at least one weighted pair responds,
$$
 0<m_1<1,\qquad m_1^2\le m_2<m_1,\qquad
 (-1)^k\Delta^k m_n>0.
$$
The variance of $t_e$ gives the lower bound, and the finite difference averages $t_e^n(1-t_e)^k$. Equality $m_2=m_1^2$ holds exactly for one common active relaxation factor. In that case the first two nonzero readings predict the third via $y_3=r y_2+(y_2-r y_1)^2/y_1$. For unequal rates $m_2-m_1^2$ is their weighted spread in **one-interval retention**, not an absolute lifetime. The Hankel matrix $[m_{i+j}]_{i,j=0}^{d-1}$ is an average of outer products of $(1,t,\ldots,t^{d-1})$, positive semidefinite with rank the lesser of $d$ and the number of distinct responsive factors by the Vandermonde determinant. These tests have no fitted rates. Exact equality is a mathematical criterion. A noisy empirical comparison would require independently established uncertainty.

## 5. Where the signal stops

For $0<r<1$ the first-order shape is on one fixed ray and decays after its transient. A nonzero fixed shape $v$ with amplitude $f_n=r^n$ cannot solve the unforced (1.48), even with symmetric positive semidefinite Laplacians varying by update. The inner product of its residual with $v/f_n$ equals $(r+r^{-1}-2)\|v\|^2+c_A^2 v^TL_n v>0$. More generally any nonnegative fixed-ray amplitude tending to zero would have to be concave, $f_{n+1}-2f_n+f_{n-1}\le0$, wherever the free recurrence holds. A negative slope would then persist and force a negative value. This also excludes the entire positive ER transient on that ray as an unforced mode, assuming the same fixed field representation and time indexing. A projection of a larger wave need not obey a closed recurrence.

The actual candidate for measured geometry must independently pass the transduction in (1.75–83), or the relevant (32.366) prescription with its own domain, and an independent metric comparison. The result does not set the response equal to gravitational wave amplitude. The [wave calculation](../forward/modal_current.md) shows a complementary way of moving energy on that branch.
