# Orientation and the first donor

**Decision.** The implemented frame changes cannot alter transported mismatch. A true change of orientation can alter the historical affinity, but the cited rules do not give its evolution or its conversion into an ER strength. Two new restrictions below test explanations based on the opening affinity. Both apply even if the relay can change orientation before it fires. They concern the saved six-cycle comparison, not every possible ER activation law.

## 1. Frame motion and physical change

In GR QMO canonical lines 65748–65865 the frame and connection transform by $\rho'_v=h_v\rho_v$ and $G'_{uv}=h_vG_{uv}h_u^{-1}$. Thus $\rho_v^{-1}G_{uv}\rho_u$ is exactly invariant. No function of this mismatch alone can change under that action. A record of the changes can still be read by a separate History-dependent rule. The fixed-geometry correspondence is conditional.

In r19 Nature N.7a–c, lines 251–290, and GR QMO canonical lines 66152–66239 the historical affinity is $K=(1+\epsilon\cos\theta)/2$ with $\epsilon=\chi_i\chi_j$. With fixed signs, $2|\Delta K|=|\Delta\cos\theta|$. A real rotation can leave the cosine unchanged. Neither the convention relating this angle to a transported frame nor the orientation update follows from the displayed scalar rule. r19 C17 lines 2520–2622 specify a separate clipped activation.

## 2. Why the first donor matters

Retain the isolated pair comparison of the previous activation checkpoint, order/lag.md. At opening n, edges j with $i=(j-n)\bmod3=0$ carry the two first transfers on the separate chains. The donor sends the full gap, so at firing $\kappa K_{\rm fire}=1$. Write $h=1/\kappa$. No value of the historical coupling is selected.

Test a **hypothesis** under which the next strength of a donor is a fixed function of its opening affinity alone, calibrated by the original wave at h. If it fires on that opening value, its next normalized strength must be one. At the next cut this is residue 2. The conclusion also holds for a fixed read delay of one modulo three, with the observation shifted accordingly. No injectivity, proportionality or common calibration across different edges is needed, only repeatability at h on each edge. It also covers a rule using other inputs if those inputs are unchanged on each donor comparison. Variable bases, order-sensitive propensities or differing prior states can invalidate the premise.

For the more restrictive proportional hypothesis $w=W^+/W_H=K_{\rm open}/h$, with endpoint signs unchanged until firing,

$$
 \cos\theta_{\rm fire}-\cos\theta_{\rm open}=2\epsilon h(1-w).
$$

Thus any independently required $w\ne1$ gives a quantitative target for a pre-firing change. It cannot be attributed to a re-expression of the same transported mismatch. A prescribed $w$ that gives $hw>1$ is impossible even with free angles. This identity supplies a test, never a rule setting the angles.

## 3. Even one fixed donor per round excludes the paired recovery signal

Use the undriven homogeneous D2 comparison from the ER–Time Shell integration report, lines 236–265. In strong amplitude units use R, normalized field F and gap $g_j=F_j-F_{j+1}$. In the reference $R=(1,x,1)$ in residue order, $0<x<1$, and $g=(-1)^n(3,0,-3)$. The branch has fixed bridge signs after time-independent edge sign choices. With $D F=g$, the equations are

$$
 3(2F-F^--F^+)=D^T\operatorname{diag}(R^2)DF,\qquad
 R^-+R^+=(A-yR^2-Cg^2)R .
$$

The last equation acts componentwise. The wave requires $A=2/x+yx^2$, $9C=A-y-1-x>0$, where y is the original dimensionless nonlinearity and C is the original dimensionless field coupling. Restrict to the prior stability candidate $s=x^3 y>1$ (weak-bridge checkpoint, response/stability.md). Then

$$
0<9C<3/x-1/x^3-1-x\le 1-x<1/5.
$$

Indeed $2-3/x+1/x^3=(x-1)^2(2x+1)/x^3$ and the positive upper bound requires $x^3+2x^2-x-1>0$, whose unique positive root exceeds $4/5$.

Recall the paired reduction of the preceding checkpoint, symmetry/paired.md. The opposite triples agree. At cut zero $R_1(0)=xa=x-M$ with $0<a<1$, $M>0$. The incoming bridge at $-1$ has amplitude one on edge 1. The fields agree with the reference from $-2$ to 1. At cut 1 the bridges are $(1,q,x)$, with

$$
 q=2a-1+s a(1-a^2),\qquad p=q^2-1 .
$$

The changed field at 2 is the reference plus $p(0,1,-1)$ on both triples. Thus $g_2(2)=3-p$. Also $R_2(2)=1$ and $R_1(2)=q(1+x-yp)-xa$ by D2. Positivity of C gives $s<x^2(x+2)/(x+1)<3/2$. Therefore $-1<q<1+1/\sqrt3$ by maximizing $a(1-a^2)$, and $-1\le p<3/2$.

* If $p\ne0$, the next edge-2 equation gives $R_2(3)=1+C p(6-p)$. This is positive since $1-7C>0$, and differs from one.
* If $p=0$, then $q=1$ and $R_1(2)=1+M>1$.

In either case the affected edge has residue 2 on the stated cut. Its opposite does too, and both strengths differ from one. This contradicts **even one** unchanged donor reading per corresponding opening. In particular, if the earliest donor fires at opening and its successor strength is determined by its opening affinity, changing the later donor and both relays cannot produce this signal. This finite result needs neither small perturbations nor spectral simplicity. It rules out the stated route to that signal, not the signal under other activation laws.

## 4. Two fixed donor readings also constrain general nearby solutions

**Theorem.** Keep the same D2 law with $s>1$. Suppose the reduced moving-frame linearization has all multipliers on the unit circle and each eigenspace within each half-turn sector is one-dimensional. If both residue-2 strengths equal the reference on twelve consecutive cuts, the only sufficiently nearby exact trajectory is the reference up to a uniform affine field shift. No assumption of equal opposite perturbations is required. For perturbations restricted to the symmetric sector ten cuts suffice, with only one donor reading at each cut. These are sufficient window lengths.

**Linearization.** The mean of F is affine, so fixing two field means removes two coordinates. Use field gaps for the rest. Split perturbations into triples extended to their opposites with sign $t=+1$ or $-1$. Let $S(v_0,v_1,v_2)=(tv_2,v_0,v_1)$, $L=2I-S-S^T$, $N=\operatorname{diag}(1,0,-1)$, $V=\operatorname{diag}(1,x^2,1)$ and $B=\operatorname{diag}(1+x-2y,2(1-s)/x,1+x-2y)$. The gap map $I-S^T$ has rank two in the even sector and three in the odd sector. At two times, including bridges, the dimensions are 10 and 12.

For a moving-frame multiplier z write the gap variation as $(-1)^n z^n d_{j-n}$ and the bridge variation as $z^n r_{j-n}$ using the signed triple extension. Put $Z=zS+z^{-1}S^T$. Differentiating both equations gives

$$
 3(2I+Z)d=L(Vd+6Nr),\qquad (Z-B)r=-6C N d .
$$

These gap equations capture the full mean-free field variation because its mean equation is fixed. The moving frame gives a constant two-cut linear map on each sector.

**Reflection.** Let J reverse the three entries. Then $JSJ=S^T$, $JNJ=-N$ and J commutes with L, V and B. Since $|z|=1$, conjugation followed by reflection sends $(d,r)$ to $(-J\bar d,J\bar r)$ at the same z. The transformed gap remains admissible, including the zero-sum restriction in the even sector. A one-dimensional eigenspace makes these vectors proportional. If $r_2=0$ then $r_0=0$. The middle bridge row gives $2(1-s)r_1/x=0$, so all bridge variations vanish. The outer bridge rows force $d_0=d_2=0$. The middle gap row gives $(6-2x^2)d_1=0$. No nonzero eigenvector can be invisible.

**Finite observations.** At the wave the derivative of either measured squared strength is twice the amplitude variation. Sum and difference of the two opposite readings separate the sectors. In a sector of dimension m, invisibility for m successive readings under a constant linear map implies invisibility forever by Cayley–Hamilton. A nonzero invariant kernel over the complex numbers contains an eigenvector, already excluded. Thus the twelve-cut derivative has rank 22. Selecting a nonsingular minor and using the inverse function theorem proves exact local uniqueness. In the even sector the same argument gives rank 10.

This theorem tests a fixed law at each reference meeting the spectral hypotheses. It does not show that the archived wave satisfies them, that the inverse is well-conditioned, or that any orbit is indefinitely stable. The physical questions remain the source of a genuine change before the earliest donor and whether the activation reads other retained data even when affinity repeats.

[Exact symbolic checks](check_orientation.py) cover the algebraic bounds, both paired cases, the linearization and the reflection argument. The checker does not instantiate a physical sector.
