# Orientation and phase on the same moving paths

**Result.** The sign-reversing D2 solution admits a phase and a closed-path transport derived from consecutive real field samples. Under the extension below its spatial winding is −2, its six-update temporal winding is −1, and every strand in the specified 18-update flow refinement has winding −1. The corresponding full-frame transport has identity return. In a double cover the 18-update return has negative sign. Which data a native Helicon retains is an independent question.

## 1. The phase follows from the oscillation

Use the same ordered six-site ring as in the previous orbit calculation, with positive direction $j\to j+1$ and field scale $h>0$. On the sign-reversing solution,
$$
 H_j[n]=h(-1)^n f_{j-n},\qquad f=(2,-1,-1)\ \text{repeated periodically}.
$$
The recurrence gives $H_j[n+2]=H_j[n+1]-H_j[n]$. Its roots are $e^{\pm i\pi/3}$. Choose increasing sample order as the positive orientation in the plane of consecutive samples. The coordinate that rotates by $-\pi/3$ in time is
$$
 Z_{j,n}=\frac{1}{2h}\left(H_j[n]+i\frac{2H_j[n+1]-H_j[n]}{\sqrt3}\right)
 =\tau^{2j+n},\qquad \tau=e^{-i\pi/3}.
$$
Indeed the three values at update zero are $1,\tau^2,\tau^4$, and the recurrence multiplies each by $\tau$. The real-linear change from the two readings to the real and imaginary parts has positive determinant. It preserves the original sample polygon's winding. The sign convention reverses under complex conjugation. The factor $2h$ is the measured common modulus before division. No new coupling enters.

This construction realizes the phase comparison in r19 (12.55–56), (12.108–110). Those passages explicitly leave the upstream meaning of phase open. Temporal periodicity here refers to the repeated field and strengths. The append-only History still distinguishes every occurrence.

## 2. A continuous extension and its protection

Take the six-site and six-update periods of the observable as a torus. On a cell beginning at $(j,n)$, linearly interpolate in both coordinates $s,v\in[0,1]$. The four actual corner samples give exactly
$$
 Z(s,v)=Z_{j,n}(1-s+s\tau^2)(1-v+v\tau).
$$
The squared moduli of the factors are $1/4+3(s-1/2)^2$ and $3/4+(v-1/2)^2$. Hence $|Z|\ge\sqrt3/4$ everywhere. Dividing by its modulus gives a continuous circle-valued map. Along a spatial edge the phase advances by $-2\pi/3$, along a forward temporal edge by $-\pi/3$. These are also the unique shortest angular increments. Thus on any closed torus path with signed coordinate windings $(p,q)$, the phase degree is
$$
 w=-2p-q .
$$
The field descends through $j\sim j+3$, giving degree −1 on the spatial quotient. The six-site support covers that quotient twice. This is consistent with half-turn symmetry and preserves the distinction between the two loops.

An independent check follows for nearby fields. If the errors in each real sample are at most $\delta h$, then $|\Delta Z|\le\delta$ using the same reference normalization. Bilinear interpolation preserves this bound. For $\delta<\sqrt3/4$ the straight deformation from the reference field to the perturbed field avoids zero on every cell. The spatial winding persists throughout such a strip. A temporal or mixed winding needs an actual closed return or an explicitly declared closure. This criterion gives no unlimited time bound on the errors.

The interpolation is an explicit comparison. Discrete endpoints alone permit extra turns on edges. Requiring the phase to remain in the shorter arc along each edge fixes the same degree. A nonzero degree also precludes a continuous nonvanishing extension across any disk filling that loop, since contraction would give degree zero. This leaves the restricted domain or its defects to be specified for a native interpretation. A winding in this phase circle is distinct from the class of the bare support in a smooth defect-free $S^3$.

## 3. Transport follows the actual flow

Use outgoing wave energy and current on this same solution. In units $h^2/4$, the storage entering a step at $k=(j-n)\bmod 3$ is $(5,8,5)$. Motion from $j$ to $j-1$ carries $(3,3,0)$ and waiting at $j$ carries $(2,5,5)$. These records come from the symmetric discrete wave balance. Their interpretation as native continuity still requires admission.

For a move M the path follows the backward spatial diagonal while time advances. Dividing the interpolated value by its starting phase gives
$$
 \frac{[v+(1-v)\tau^2](1-v+v\tau)}{\tau^2}
 =(1-v)^2+v^2/\tau,
$$
because $\tau+\tau^{-2}=0$. Its phase advances by $+\pi/3$. Waiting W advances phase by $-\pi/3$. Consequently the actual progress of a packet can differ from both the bare spatial and fixed-site temporal loops.

For a return after $6t$ steps with $6m$ moves, the strand has $(p,q)=(-m,t)$ and $w=2m-t$. This class obeys a stronger restriction on the allowed directed graph. With $k$ represented by the integers $0,1,2$, M raises it by one since motion out of 2 is forbidden. W lowers it by one except for $0\to2$, which adds three to that change. Around a closed path the changes sum to zero. If $N_0$ counts waits at 0, then
$$
 0=6m-(6t-6m)+3N_0,\qquad w=-N_0/2\le0 .
$$

The 18-step word is `MMWMWMWWMWWWWMWWWW` starting at $(0,0)$. Its pre-step residues are `012121210102101021`. Its 18 cyclic starts, each on both sites with the required initial residue, give 36 strands of weight $h^2/4$. Every one takes six moves and twelve waits, so every strand returns with degree −1. Each makes a full reverse circuit. The packet size is an exact common unit of the flow entries. It has no asserted microscopic quantization.

For comparison, two stationary units per site leave three moving units at each of residues 0 and 2 and six at residue 1. At 0 start with M and at 2 start with W. At 1 split equally into three beginning with each action. Then alternate the two actions. The entire edge and storage record remains identical. These moving strands close after 12 steps with zero degree, and the stationary strands close after six with degree −1. The integrated phase turn weighted by flow over six updates is $-3h^2$ in either case, as follows directly from six steps with moving amount $3h^2$, waiting amount $6h^2$ and increments $\pm1/6$ of a turn.

Thus the Eulerian record permits a realization carrying both kinds of winding on every strand. It does not force that refinement. Ordered strand identities in the full History could distinguish them. Both realizations are checked across 36 steps by `check_transport.py`.

## 4. The return map and its limits

Use the phase plane with its oriented normal as a comparison frame. An oriented edge carries the planar rotation with complex factor $Z_{\rm end}/Z_{\rm start}$, extended by one on the normal. This is an $SO(3)$ realization. The ordered product along a path telescopes. Its endpoint return on **every** closed loop is identity, exactly as in QMO 65815–65869 for a globally transported frame. Traversing the continuous edge rotations retains the accumulated angle $2\pi w$ prior to reduction modulo $2\pi$.

If a lift through the rotation double cover is admitted, the continuously lifted rotation starting at identity is represented by the unit quaternion $\cos(\alpha/2)+\mathbf k\sin(\alpha/2)$ where $\alpha$ is the accumulated angle and $\mathbf k$ is the oriented normal. At closure it equals $(-1)^w$. This formula follows by conjugating planar vectors by the quaternion. There is no tunable half-angle coefficient. The double cover is an additional representation choice.

| Loop for the reference orientation | Phase degree | Frame return | Lifted return |
|---|---:|---|---|
| Full six-site spatial ring | −2 | Identity | +1 |
| Three-site spatial quotient | −1 | Identity | −1 |
| Six updates at fixed site | −1 | Identity | −1 |
| 18-update moving strand | −1 | Identity | −1 |
| 12-update alternating moving strand | 0 | Identity | +1 |

The integer is retained in a marked phase circle with the given extension. A free change of local phase frames can change it by the degree of that change. For example, multiplying by the inverse phase field makes all phases constant. Ordinary rotation holonomy remains identity. Only frame changes preserving the declared class can support an invariant of this kind. A closed single-valued lift of all frames around an odd loop would contradict the negative return. A change of basis acting consistently in a given lift preserves the central endpoint sign.

**Source decision.** R19 (32.399–401), (32.405–410) requires specified transport and admissibility. It does not impose a universal test of nonidentity return. If identity return together with marked phase circulation is permitted, the calculation supplies those particular descriptor entries conditional on the carrier and phase map. If an independent nonidentity ordinary return is required, the frame construction fails that test. QMO 65770–65869 limits the frame-reexpression proposal to an admitted fixed geometry. It cannot by itself authorize the moving D2 strengths. R19 §§32.98–99 exclude nontrivial flat topological holonomy on the full smooth simply connected base. A native Helicon claim still needs the allowed path, orientation fiber, equivalence, typed events and continuity flow on one ordered History. No spin, curvature, binding or physical clock is inferred.

## 5. Testing whether this very frame also generates the historical strengths

There is a direct incompatibility for a specific combined reading. Suppose the historical mismatch in r19 (N.7b–c), QMO 66199–66239, is the principal angle of the relative rotation between the frames just constructed, measured in their common trivialization. Suppose also that the ER strengths are one positive common base times those historical affinities at each step. QMO leaves both identifications open.

All neighbor rotations have angle $2\pi/3$ and hence
$$
 a_{j,j+1}=\tfrac12(1+\chi_j\chi_{j+1}\cos(2\pi/3))
 =\tfrac12-\tfrac14\chi_j\chi_{j+1}.
$$
Weak edges must join like signs and strong edges opposite signs. The required successive products are $(-1,+1,-1)$ twice at update zero. Their product is $+1$, the necessary and sufficient condition for signs on the ring, since one may recover consecutive signs from the preceding one and the product. The two solutions are $\pm(1,-1,-1,1,-1,-1)$. They repeat under the half-turn. Rotate the sign patterns by the same shift at subsequent steps. This checks only instantaneous parity, with no assertion that a historical stress update realizes these signs. The two distinct strengths force
$$
 x^2=\frac{W_{\rm weak}}{W_{\rm strong}}=\frac{1/4}{3/4}=\frac13 .
$$

The prior weak-edge D2 stability calculation requires $x^3y>1$ for linear boundedness, while nonzero real wave amplitude requires $b=(1-x)[1+2/x-y(1+x)]>0$. Here $0<x<1$ and $y=\nu u^2/I$. Combining them forces
$$
 1<x^3y<\frac{x^2(x+2)}{1+x},\qquad
 P(x)=x^3+2x^2-x-1>0.
$$
The polynomial has a unique positive zero $x_c$ in $(0,1)$. Its derivative $3x^2+4x-1$ changes sign once there at $(\sqrt7-2)/3$, and $P(0)=-1$, $P(1)=1$. Thus $x>x_c$ is necessary. At the inferred $x=1/\sqrt3$, $P(x)=-(1+2x)/3<0$. Consequently $x^3y<1$ even before any further dynamical constraints. The positive-parity mean-free characteristic polynomial for the sign-reversing orbit satisfies
$$
 f_+(2)=48U^2(x-1)^3(x+2)^2(x^3 y-1)
 [yx(x+1)-x-2]/x^3<0,\qquad U=1/3.
$$
By monicity it has a root $t>2$, so $z+1/z=t$ has a multiplier $z>1$. The perturbation already occurs in the half-turn-even sector.

**Conclusion.** The relative modal frame angle, common historical strength law and a linearly bounded weak-edge orbit cannot all hold simultaneously. This rejects a particular identification without ruling out other admitted orientation data or strength laws. The same-angle frame hypothesis is extra because QMO 66145–66192 leaves the relative orientation data independent in general.

### Nonlinear consequence for this excluded identification

Inside the mean-free, half-turn-even **D2 dynamics**, this expanding multiplier gives Lyapunov instability. To see this directly, use the moving frame in which the orbit is fixed. The update is polynomial and its derivative splits into a real invariant subspace of maximal spectral modulus $R>1$ and the complementary generalized eigenspaces of strictly smaller modulus. Choose a norm on the first block giving minimum expansion $a>1$ and on the remainder giving operator norm at most $d<a$. Such norms follow by scaling Jordan chains to make the off-diagonal terms as small as needed, using real rotation blocks for complex pairs. If the complement is empty retain only the first block.

Use the maximum of the two block norms. On a sufficiently small ball the nonlinear remainder in either block is bounded by $\eta$ times that maximum, with $\eta<\min(a-1,(a-d)/2)$. These are proof bounds, independent of physical parameters. In the cone where the first norm dominates the second, the next first norm is at least $a-\eta>1$ times the present first norm, and the next second norm is at most $d+\eta<a-\eta$ times it. Arbitrarily small nonzero data in this cone must therefore leave the ball. Returning to the laboratory labels makes only bounded periodic changes of frame.

The perturbations are allowed by the homogeneous D2 equations. Additional native predicates could restrict them. This excludes stability for the forced ratio in that dynamical model and leaves the different, weakly modulated regime near $x=1$ undecided by this argument.
