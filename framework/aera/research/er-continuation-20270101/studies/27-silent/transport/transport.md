# Does the silent swap turn the same direction?

The synchronized comparison has local words $(1,0,5,4)$ and $(1,5,0,4)$. Mark 0 is silent in the continuity ledger. Mark 5 transfers to 4. At the intermediate cut the signed phase cosines on edge 5 are $-1$ and $+1/2$. They coincide after both marks. This is a comparison of the ordered inputs. A physical test has to identify the same carried direction, its path and comparison frame. Throughout, compare equal incoming physical data to isolate the effect of order. Equal projected openings alone do not guarantee that condition.

## 1. Two cancellation results

**QMO frame updates.** On edge $0\to5$, with arbitrary initial $G$, the site actions send $G$ to $G h_0^{-1}$ and $h_5G$. These commute even when the two matrices fail to commute in common coordinates. At every cut the cancellation

$$
(h_5\rho_5)^{-1}(h_5G h_0^{-1})(h_0\rho_0)=\rho_5^{-1}G\rho_0
$$

holds, including cuts with either $h$ equal to identity. The same substitution telescopes along every fixed path. This proof needs no initial flatness. The implemented synchronized case is flat. Giving its initial edge symbols arbitrary values in this algebraic test makes no claim about QMO admission. GraphHist keeps the two words distinct. Genuine but independent local rotations on two different site vectors also commute on the product space, since their actions are block diagonal. Intermediate local states can still be different.

**One direction moving on a fixed ring.** Suppose instead that the addresses are visits on a cycle with one specified arc per edge, inverse transport on reversals and no additional action at a mark. The unique shortest unweighted completions between the displayed visits give

$$
(1,0,5,4),\qquad (1,0,5,0,5,4).
$$

At the intermediate comparison the second direction is at 5. Carry it back to 0 along the inverse arc. It agrees exactly with the first direction there. At the final comparison the extra $5,0,5$ also cancels. This is an explicit test of a possible interpretation of addresses. A visit in transit is not an additional scheduled mark.

More generally, cancel each immediately reversed edge. A reduced walk on one cycle goes entirely in one sense. Its signed displacement on the integer cover determines the remaining word. Thus fixed endpoints and equal relative winding force identical transport, even for noncommuting edge matrices and nontrivial full-loop holonomy. The same conclusion holds for a connection curved away from those fixed arcs. An evolving connection, distinct parallel routes, local transduction or a read while the walks differ lies outside this proof. Graph winding in this test has no automatic identification with the protected Helicon winding of (32.408).

## 2. Exact test for a shared action

Suppose source evidence identifies a *single* mode receiving both physical rotations $S$ at 0 and $A$ at 5 on those arcs. A silent transfer alone does not imply either a rotation or its absence. Write $C=P_{0\to5}$, $X=CSC^{-1}$ and $Y=A$. For input $u$ at 0 before any local action, put $v=Cu$. Immediately after the two actions, aligned at 5, the outputs are

$$
v_1=ACSu=YXv,\qquad v_2=CSC^{-1}ACu=XYv .
$$

Any identical remaining isometric transport preserves their separation. A difference survives exactly when $(YX-XY)v\ne0$. Even a nonidentity commutator can fix the particular direction. If the comparator follows the same rotations as the mode, their dot product is preserved in either order. With a common fixed comparator $b$, equal firing readings require $b\cdot(v_1-v_2)=0$. All comparisons use one frame, pulling that comparator back through any common suffix.

For a unit vector and the induced operator norm,

$$
\|v_1-v_2\| \le 2\|Y-I\|\,\|X-I\|,
$$

by expanding $(Y-I)(X-I)-(X-I)(Y-I)$. If each turn is first order in a small disturbance, the difference due solely to swapping is at most quadratic. Any fixed smooth local scalar read obeys the same order bound near the reference. This mechanism alone cannot account for a required first-order **difference between orders**. Individual turns, an intermediate read or a finite background turn need separate tests. For actions depending on the preceding History the comparison becomes $Y_{\mid X}X-X_{\mid Y}Y$. Its extra terms $(Y_{\mid X}-Y)X-(X_{\mid Y}-X)Y$ need not be quadratic.

## 3. A positive geometric control already in r19

Figure 32.122 uses right-handed quarter turns $X,Y$ about the first and second axes on one carried vector $e_3$. The outcomes are $v_1=-e_2$, $v_2=e_1$. Solving both firing equations at the saved comparison value and imposing unit length gives exactly

$$
b=(-1/2,1/2,\ \pm 1/\sqrt2).
$$

Thus both outcomes can share the firing cosine $-1/2$. On the round screened test branch write $z=\nabla k$ and $*F=aI+t[z]_\times$ in the corresponding orthonormal frame. The two scales are inherited from the bracket and coframe in (32.352). Equation (32.338) gives $L(v)=\|*F\|_F^2-\|(*F)v\|^2$ and therefore

$$
 L(v_1)-L(v_2)=t^2(z_2^2-z_1^2).
$$

The two orientations become distinguishable by that load exactly for $t\ne0$ and $|z_2|\ne|z_1|$. This combines two geometric tests. The illustration supplies no physical event-to-turn assignment, admission or ER propensity. To certify this mechanism one must recover the actual actions or differing paths on a surviving occurrence, then evaluate the native reader before the next decision. No parameter is fitted.

## Source and verification

Pinned MK-ULTRA b64366b63976aba49dfb657ad3d87b3bd4ddfe14. See r19 0032-C17.md lines 3588–3646 (especially Figure 32.122 at 3611), 4376–4389, 4428–4456, 4610–4633, 5026–5065, 5091–5095, 5121–5139 and 5428–5469. GR_QMO_API_CURRENT_CANONICAL.md lines 66061–66089 and 66134–66141 delimit the frame interpretation. The implemented action and history are in native_configuration_correspondence.py lines 90–100 and 125–147. The matched schedules are given in [the clock test](../marks/clock.md). Run check_transport.py with Python and SymPy for free-word and symbolic identities.
