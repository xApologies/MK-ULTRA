# Two visits to the same bridge

## 1. The signed quantity that distinguishes them

Use the fixed-sign reference of [the saved History](../input/joint_history.csv) with the [energy convention](../balance/balance.md). Keep one edge j from j to $j+1$ through time. At residue $k=(j-n)\bmod3$, $H_j/h=(-1)^n(2,-1,-1)_k$, $r_j/u=(1,x,1)_k$, $c_A^2 u^2=1/3$ and $0<x<1$. The archive gives the high and low labels. The exact ratio x remains symbolic. We have not measured it. The direction of transport is the same at both strong visits.

Given positive r, signed force work $P=-c_A^2rg^2v$ where $v=(r^+-r^-)/2$, and the two successive strong visits in chronological order, define $M=\tfrac32 h^2(1-x)>0$. This size follows from the orbit, since $c_A^2 u(3h)^2 u(1-x)/2=M$.

| Visit | Residue | Previous, present, next amplitudes in units u | $v/u$ | Graph work G | Interaction work P | $B_n$ |
|---|---:|---|---:|---:|---:|---|
| First strong | 0 | $x,1,1$ | $(1-x)/2$ | 0 | $-M$ | $U(u)$ |
| Second strong | 2 | $1,1,x$ | $-(1-x)/2$ | 0 | $+M$ | $U(u)$ |
| Weak | 1 | $1,x,1$ | 0 | 0 | 0 | $U(xu)-Iu^2(1-x)^2/2$ |

**How to read this table.** At the first strong visit the interaction force opposes the centered motion. At the second it reinforces that motion. The sign refers to the work done by the **interaction force on the bridge**, not a sign of energy density. The restoring force also contributes. At both strong visits, $g$ agrees even with its sign retained, and the wave current is $-3h^2/4$. The current bridge strength, restoring potential, interaction potential, signed storage comparison B, instantaneous signed gap and current cannot distinguish those visits together. The incoming kinetic terms differ. The centered motion and its sign can be computed from past and present states, without measuring the successor. In particular the previous signed amplitude is one sufficient input.

G vanishes at every step of this wave. When strength changes, one gap in its time product vanishes. When both gaps are nonzero, strength stays fixed. The signed work P is not zero at the strong visits. The six instantaneous P values sum to zero. Over one three-step block a fixed edge has zero signed P and absolute total $2M$. This is a repeated exchange of force and motion in the model. It does not establish a net transfer to some hidden sector. It would be wrong to infer from the vanishing G that the bridge cannot move.

## 2. What can be read causally

With known D2 ratios and signed amplitudes, put
$$
 b=r-f/(2I),\qquad f=c_A^2rg^2+\nu r(r^2-r_*^2),\qquad v=b-r^- .
$$
Thus $r^+=b+v$. On a known positive branch and at $rg^2\ne0$, an independently available signed P would supply
$$
 \boxed{W^+=\left[b-\frac{P}{c_A^2rg^2}\right]^2.}
$$
Alternatively $B_n$ supplies
$$
 v^2=\frac2I\left(B_n-U(r)+\frac{f^2}{8I}\right).
$$
The right side must be nonnegative. The two candidates $(b+|v|)^2$ and $(b-|v|)^2$ differ by $4b|v|$. When that product is nonzero a sign or an equivalent restriction matters. The two strong visits are realized examples of this ambiguity. A stored signed $r^-$ plus the force already determines v, so defining P from that state and feeding it back would only re-express the same equation.

At a vanishing gap P loses sensitivity. For example take the reference weak edge at $r=xu$ with $g=0$, so $b=u$. Two possible positive predecessors $u\mp\epsilon$ give $v=\pm\epsilon$ for arbitrarily small positive $\epsilon$. They have equal $B_n$ and $G=P=0$ and the same two field slices $H^-,H$ (the earlier $H^{--}$ may differ), but the future squared strengths differ by $4u\epsilon$. Both give legitimate unforced two-slice D2 data with their own continuations. These are alternatives used to test uniqueness, not an intervention in a running trajectory. The [endpoint read](../readout/work_readout.md) instead uses retained data from the preceding strong passage and the surrounding field, never a division by the weak gap.

## 3. Does the wave's orientation mark the sign?

The earlier phase comparison can be made with only the incoming and current fields. The reference satisfies $H^+=H-H^-$. Define the two coordinates of the **edge gap phase** by
$$
 \zeta=\frac{g+i(g-2g^-)/\sqrt3}{2\sqrt3 h}=e^{i\phi}.
$$
This is the normalized difference between the two site phase records of the previous Helicon History construction. On the reference $g^2-g g^-+(g^-)^2=9h^2$, so $|\zeta|=1$. A direct product of its two coordinates gives
$$
 \sin(2\phi)=\frac{g(g-2g^-)}{6\sqrt3 h^2},
 \qquad P=-\sqrt3 h^2(1-x)\sin(2\phi).
$$
The first strong, second strong and weak readings give $\sqrt3/2,-\sqrt3/2,0$ respectively. This distinguishes opposite directions of passage through the same squared gap. It uses temporal order, since $g^-$ is an input. The sign of this expression alone predicts whether the next reference link is weak. It is not a new law for P. The two-slice phase does not fix $r^-$ away from this wave.

For a unit direction in the physical two-plane at fixed curvature, r19 (32.338) has the form $L(\phi)=\|X\cos\phi+Y\sin\phi\|^2$, where X and Y denote the curvature contractions there. Thus
$$
 L(\phi)-L(-\phi)=2\langle X,Y\rangle_H\sin(2\phi).
$$
The two strong gap phases are mirror images modulo $\pi$. If the phase-to-direction correspondence is actually realized in these axes, the first load minus the second is $\sqrt3\langle X,Y\rangle_H$. A vanishing cross term cannot resolve them in this comparison. A nonzero cross term gives distinguishable scalar inputs. It does not select the conversion from this load to a rate. Neither a post hoc rotation of axes nor a sign reversal $\mathbf n\mapsto-\mathbf n$ of the physical direction is such a correspondence. The latter leaves the squared load unchanged.

**Scope on the nearby tori.** Consider one of the smooth compact Lagrangian tori of the previous D2 result, observed at a fixed nominal strong phase. The canonical momentum in the bridge coordinate is proportional to $r-r^-$. At an extremum of r on the torus, the Hamiltonian vector of r is tangent by the Lagrangian property. In the physical two-slice chart this is a variation of the single preceding bridge coordinate, with current positions, all other previous bridge coordinates and both field slices fixed to first order. Along it
$$
 \mathrm dP=c_A^2rg^2\,\mathrm dr^-,\qquad
 \mathrm dW^+=-2r^+\,\mathrm dr^- .
$$
Both are nonzero sufficiently close to the positive strong phase. No locally Lipschitz function of these two field slices and the current positions alone can reproduce either response throughout the torus. Equality on one dense return orbit would extend by continuity. This excludes a nearby universal extension of the displayed gap-phase identity using those same inputs. It leaves open independent physical orientations carrying prior bridge information and other admitted domains.

## 4. The test for a native activation

If the native directed product really equals $r^2$ with a fixed positive base $\bar w$, write $a_H=u^2/\bar w$ and $a_L=x^2a_H$. At the two strong visits the incoming activation is the same. Denote the r19 proposal increment by $D=(1-a_H)\Gamma^+ - a_H\Gamma^-+\mathcal R$. For $0<a_H<1$ the reference requires
$$
 D_{\rm second}-D_{\rm first}=-a_H(1-x^2).
$$
For $a_H=1$ the difference is at most that negative number. Thus a rate evaluator seeing only the matched energy and current summaries fails. On the interior branch, division by the observed **work contrast** would require a secant of $-a_H(1+x)/(3h^2)$ between those visits. This is a constraint on actual outputs, not an assigned coefficient or evidence of a direct P input. Other inputs, including the local populations, can also change. A change in base requires comparison of the actual products. The next visit of a mode at an address does not establish native identity through an inactive interval.

[The checker](check_direction.py) verifies the two visits, the phase and work calculations on all available interior rows, and the sign and ambiguity identities. [The CSV](visits.csv) retains the exact relative signs. Sources are the [pinned ledger](../sources.csv), the earlier aera_Helicon_History.zip transport/transport.md §1 and the preceding aera_ER_Return.zip stability/stability.md §§1 and 5. The equations used here specify the normalization directly.
