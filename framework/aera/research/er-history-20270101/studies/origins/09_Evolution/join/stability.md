# The one unstable curvature direction and the cost of fixing History

## Domain

Use the curvature term of r19 (32.295) on the round sphere, the SU(2) comparison (32.301–307), and the norms and coframe of 08_Roadmap/forward/atlas.md. Write $K=R^{-2}$, $s=2/R$, $A_*=\theta/2$, $*F_*=-K I$. Hold the reference geometry fixed. This note treats the curvature part first. The supplied chirality term is included separately below. It does not identify a minimum of the full model over all fields.

**Result.** For unrestricted smooth connection perturbations the curvature Hessian has precisely one negative direction in the sense of its index. After removing gauge tangents its sole negative eigenspace is the constant trace. Fixing the global Chern–Simons class of (32.306) removes it without removing any transverse trace-free (TT) tangent. This is a mathematical alternative to a sufficiently strong fixed chirality section. The source calls this class a History candidate in §32.255. Neither this name nor constancy under gauge transformations implies its conservation by physical evolution.

## The connection Hessian on all nine components

Write $A=A_*+Y$ with $Y$ an algebra-valued one-form, viewed in the coframe as a real three-by-three matrix (internal index first). The adjoint action of $A_*$ on the internal slot is the ordinary Levi-Civita action on the first tensor index, since both are $(s/2)e_i\times$ in the invariant frame. In formulas below, $D=D_{A_*}$ denotes the exterior covariant derivative and $\nabla$ the full tensor derivative. Curvature is parallel under this identification. Therefore $D^*F_*=0$.

The coefficient of the quadratic term in $\|F_{A_*+Y}\|_2^2$ is
$$
q(Y)=\|DY\|_2^2-2K\int\operatorname{tr}(\operatorname{cof}Y).
$$
Indeed $*F_{A_*+Y}=-K I+*DY+\operatorname{cof}Y$ exactly. Since $2\operatorname{tr}(\operatorname{cof}Y)=(\operatorname{tr}Y)^2-\operatorname{tr}(Y^2)$, the algebraic contribution is $K\langle Y,Y^T-I\operatorname{tr}Y\rangle$. The other contribution can be computed without a mode ansatz. In a normal frame, the second derivatives in $D^*D+DD^*$ give the rough Laplacian plus $\sum_j[\nabla_j,\nabla_i]Y_{aj}$. In the round curvature convention of the prior note this sum is $2K Y_{ai}+K(Y_{ia}-\delta_{ia}\operatorname{tr}Y)$. Thus
$$
 q(Y)+\|D^*Y\|_2^2=\langle Y,\mathcal L Y\rangle,\qquad
 \mathcal L Y=\nabla^*\nabla Y+2K(Y+Y^T-I\operatorname{tr}Y).
$$

Every smooth variation splits into $Y=Y_\perp+D\xi$ with $D^*Y_\perp=0$. The operator $D^*D$ on zero-forms is elliptic and has zero kernel because a parallel internal vector would commute with the three spanning curvature components. At a critical connection, differentiating gauge invariance shows that the Hessian has no pairing with $D\xi$. On the slice decompose into orthogonal tensor types. The derivative preserves type.

| Part | Algebraic shift in $\mathcal L$ | Lower bound |
|---|---|---|
| Constant multiple of $I$ | $-2K$ | Attained, and $D^*I=0$ |
| Mean-zero trace $fI$ | $-2K$ | At least $K$ by the first nonconstant scalar eigenvalue $3K$ on $S^3_R$ |
| Skew | $0$ | Positive gap since a parallel skew tensor gives a parallel vector, ruled out by the round curvature. Compactness gives the gap. |
| Symmetric trace-free | $4K$ | At least $4K$ |
| TT, curl eigenvalue $c$ | $4K$ | Exactly $c^2+K$ including the derivative term, by $C^2=\nabla^*\nabla+3K$ |

Individual type projections need not preserve the slice. The quadratic estimate only uses their orthogonality. The scalar gap also follows from the harmonic-polynomial calculation in the previous atlas note. Together these facts give index one, the bound $q(Y)\ge -2K\|Y\|_2^2$ on the full space and a strictly positive $H^1$ bound on the slice orthogonal to $I$.

## Fixed class is an actual local restriction

On the closed sphere, varying (32.306) gives the integral of the invariant trace of $Y\wedge F_*$ times $1/(4\pi^2)$. This is proportional to the spatial integral of $\operatorname{tr}Y$. For a nonzero winding normalization the proportionality constant is nonzero, as one can also see from (32.307) along $\theta$, with slope $-3N/2$. Locally choose a real lift of the class. For each small slice variation $Z$ with zero integrated trace, there is a unique small constant $u(Z)$ such that
$$
\mathrm{CS}(A_*+Z+u(Z)I)=\mathrm{CS}(A_*),\qquad u(Z)=O(\|Z\|_{H^1}^2).
$$
This follows from the implicit function theorem, since the first variation on $Z$ vanishes and the remaining terms are bounded by a constant times $\|Z\|_{H^1}^2+\|Z\|_{H^1}^3$ by Hölder and the three-dimensional Sobolev embedding. Inserting the correction costs only fourth order in the negative Hessian direction. The cubic and quartic curvature remainders are bounded by $O(\|Z\|_{H^1}^3+\|Z\|_{H^1}^4)$. The positive slice estimate dominates them. The curvature functional therefore has a strict local minimum on the fixed level in this slice. Near the background smooth connections can be put in this slice by solving the small gauge equation with linearization $D^*D$ on zero-forms. This is local, modulo gauge. It imposes no local CS density and no global dynamical selection.

## Including supplied frames without fixing the class

For the frame family of frames.md, after dropping constants independent of the connection, the actual test functional is
$$
 E_H(A)=a\|F_A\|_2^2+m\|A-H\|_2^2,\qquad m=bM.
$$
Here $M$ is the squared representation weight computed from the section, not a free mass. At $H=A_*$ the bound above gives a positive Hessian for $m>2aK$. A stronger exact identity at any stationary solution gives
$$
 E_H(A+Y)-E_H(A)=a\|*D_A Y+\operatorname{cof}Y\|_2^2+
 m\|Y\|_2^2+2a\langle *F_A,\operatorname{cof}Y\rangle.
$$
The last pairing is bounded below by $-\sup_x\|*F_A(x)\|_{\rm op}\,\|Y\|_2^2$ before multiplication by $2a$. The sum of pair products of the three singular values of $Y$ is at most their sum of squares. This proves strict global minimality against smooth connection variations whenever $m>2a\sup_x\|*F_A(x)\|_{\rm op}$. At equality at the midpoint, the cofactor trace identity forces any zero-cost variation to have $Y=fI$. The square then has skew part from $df$ and scalar part $f^2 I$, forcing $f=0$. Below threshold a small constant trace reduces the energy. These statements keep $\chi,\eta$ fixed. Equality does not give an invertible Hessian.

**Existence for perturbed frames.** For $m>2aK$, $H$ sufficiently close to $A_*$ in the indicated Hölder norm, solve the auxiliary equation
$$
 aD_A^*F_A +m(A-H)+aD_A D_A^*(A-H)=0.
$$
Applying $D_A^*$ gives $(m+aD_A^*D_A)D_A^*(A-H)=0$ since $D_A^*D_A^* F_A=0$ by the curvature commutator with itself. Positivity gives $D_A^*(A-H)=0$. The extra term is thus zero and no new energy or coefficient has been introduced. The derivative in $A$ at the background is $a\mathcal L+m$, positive and elliptic. On a closed smooth sphere, between Hölder spaces $C^{2,\alpha}$ and $C^{0,\alpha}$ for $0<\alpha<1$, elliptic solvability and the implicit function theorem give a unique nearby smooth solution for smooth nearby $H$. Its curvature stays within the strict bound above. Hence it is the unique global minimizing connection for these supplied data. The theorem concerns selection by the candidate functional. It gives no time-dependent relaxation rule.
