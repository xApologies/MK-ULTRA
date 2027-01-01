# Six earlier angles can remain readable with four fixed firing angles

**A positive but conditional result.** The two chains in the saved round share sites within each chain. Separate one-contact examples might require incompatible directions at the shared sites. Here one direction per site satisfies all four firing constraints simultaneously. With fixed relative transports, every sufficiently small change of the six earlier cosines can be represented locally. The firing directions retain enough information to recover these earlier values. Under a further explicit condition the six existing directional loads do too. No evolution or propensity is chosen.

## 1. Data, conventions and hypothesis

Use the historical N.7b rule at actual firing and test the three-dimensional unit-direction interpretation of r19 (32.337–338). Let $v_j$ be the firing direction at site j and $U_jv_j$ its earlier direction, in consistently transported comparison frames. The rotations $U_j$ denote inverse transport along actual paths if available. The test assumes frame identifications in which the relevant mismatch cosines are dot products. A nontrivial edge connection still needs its own consistent identification. The construction cannot substitute for the compatibility in (32.167–168).

Write
$$
 p_j=(U_jv_j)\cdot(U_{j+1}v_{j+1}),\qquad q_j=v_j\cdot v_{j+1}.
$$
The first record is taken before the angle is constrained by the transfer. At the firing stage use a single set of directions throughout each chain for this test. The four active edges in the comparison have indices $0,2,3,5$ at phase zero. They form paths $5,0,1$ and $2,3,4$. Cyclic shifts give the other phases. The saved early cosine is $-1/2$. We examine the branch where the same cosine realizes every active firing with compatible binary sign products. Its magnitude comes from the reference phase. The signs and the common coupling must independently pass the actual full-gap condition. Nothing is inferred about the two omitted contacts from a low label alone. A phase advancing during the two transfers would have to be checked at both instants.

If all $U_j$ coincide, $p_j=q_j$. The [first-donor obstruction](../donors/first.md) then applies if p is the chronological phase cosine. The following construction uses genuinely different transports relative to fixed comparison data. Simultaneous changes of coordinates and connections do not achieve this.

## 2. Keep all four active scalar constraints

Choose a common plane, unit normal n and its oriented unit directions $e_j$ at angles $2\pi j/3$. Reflection changes the orientation convention without changing a cosine. At the firing reference $v_j=e_j$. For each site give its direction a small independent normal component $\xi_j$ and write
$$
 v_j=\sqrt{1-\xi_j^2}(\cos\phi_j,\sin\phi_j,0)+\xi_j n .
$$
In coordinates with third axis n, fix one initial azimuth per path and solve for the following azimuths along that path using
$$
 \cos(\phi_{j+1}-\phi_j)
 =\frac{-1/2-\xi_j\xi_{j+1}}{\sqrt{1-\xi_j^2}\sqrt{1-\xi_{j+1}^2}} .
$$
The branch through the original directed angle is smooth since its sine is nonzero. There is no loop of imposed strong constraints, so the recursion is consistent. All four q remain exactly $-1/2$. All first derivatives of the azimuths vanish at zero, so $\partial_{\xi_j}v_j=n$ and every cross derivative between different sites is zero there. These are derivatives of configurations, not a time law. The two anchor azimuths fix a family for a rank test. They are not fitted physical rates.

## 3. A condition that retains six independent readings

Set $Y_j=U_j e_j$ and $Z_j=U_j n$. In this six-coordinate family,
$$
 \mathrm dp_j=A_j\,\mathrm d\xi_j+B_j\,\mathrm d\xi_{j+1},
 \quad A_j=Z_j\cdot Y_{j+1},\quad B_j=Y_j\cdot Z_{j+1}.
$$
Only two permutation terms contribute, hence
$$
 \boxed{\det(\partial p/\partial\xi)=\prod_j A_j-\prod_j B_j .}
$$
This is a test for measured or derived transports. When it is nonzero the inverse function theorem supplies a smooth local inverse. In particular an early mismatch difference across opposite sites is compatible with all four fixed scalar firings. This does not by itself supply an odd ER strength. If both cosines and actual activations are scalar and fixed, a separate mechanism must still carry the additional data.

**Why the test is attainable near the recorded cosines.** The following whole family of geometric configurations uses no fitted angle or physical coupling. Pick any sufficiently small nonzero tilt h as a coordinate of a proof configuration. It is unrelated to the field unit h in the D2 notes. Put
$$
 k=-\frac{h}{2+\sqrt{3-3h^2}},\quad
 a=\sqrt{1-h^2},\quad b=\sqrt{1-k^2},\qquad
 Y_j=\begin{cases}ae_j+hn& j\ \text{even},\\be_j+kn&j\ \text{odd}.\end{cases}
$$
The expression for k solves $h^2+k^2+4hk+3h^2k^2=0$, which gives $ab=1+2hk$ on the positive branch. Every neighboring dot product is therefore $-ab/2+hk=-1/2$, including the two weak positions. These vectors are a three-dimensional realization of the six cosine data. Equating the actual vectors to six prescribed planar phases would be an additional condition.

Take $Z_j$ to be the normalized $Y_{j-1}\times Y_j$. Each pair $(Y_j,Z_j)$ is orthonormal, so an orientation-preserving $U_j$ sending $(e_j,n)$ to that pair exists. These rotations approach identity with h. Hold them fixed in the variation of §2. All $B_j$ vanish by construction. The triple products giving the numerators of $A_j$ are, in the two parities,
$$
 \frac{\sqrt3}{2}b(bh+2ak),\qquad \frac{\sqrt3}{2}a(ak+2bh).
$$
They have nonzero derivatives at zero since $k'(0)=-1/(2+\sqrt3)$, so all six $A_j$ are nonzero for sufficiently small nonzero h. This establishes full rank while the two sets of reference cosines coincide. The inverse becomes badly conditioned in the common-transport limit. The [symbolic checker](check_lift.py) verifies the identities.

## 4. Can a firing observable retain the earlier variation?

For the screened r19 test connection, the directional load has the [derived form](../retention/retention.md)
$$
 L_j(v)=2\alpha_j^2+t_j^2\big(\|z_j\|^2+(z_j\cdot v)^2\big),\qquad z_j=\nabla k_j .
$$
Here the connection coefficient field k has no relation to the tilt symbol of §3. All scales are inherited. At the reference the derivative in the six selected directions is diagonal with entries
$$
 2t_j^2(z_j\cdot e_j)(z_j\cdot n).
$$
If the actual gradients have both components nonzero at all six sites, this map is locally invertible too. The earlier cosine changes can be reconstructed from the vector of six loads **on this family**. This rank result does not establish local access to every site's load or a single-site inverse outside the stated family. A gradient perpendicular to either argument loses that first-order response. A simultaneous rotation of each gradient with its direction would preserve the load.

Only four scalar mismatches were fixed throughout the variation. If all six have to stay fixed, a loop equation remains and independent normal components can fail. Expansion of the sum of all six azimuth advances on the branch with the same winding requires
$$
 \sum_j (\xi_j^2+2\xi_j\xi_{j+1})=O(\|\xi\|^4).
$$
Thus a general independent six-tilt prescription would be invalid there. Even on that stricter ring a partial variation exists. Rotate sites 1 and 2 jointly around $e_0=e_3$ while keeping the other four sites fixed. All six firing cosines remain fixed and opposite directions need not agree. That example is a geometric comparison, with no choice of a force or rate.

## 5. What survives the test

A fixed scalar affinity and a changing earlier direction are compatible even with shared endpoints. Section 3 proves a local capacity to represent any sufficiently small early cosine perturbation at a known phase. It does not assert that arbitrary prescribed cosine records are chronological D2 data. In particular on the D2 record the planar angle sum gives an additional relation. No entire winding was assembled by independently choosing new configurations each round.

The [one-itinerary analysis](../retention/retention.md) gives a separate result on repeated transport without a restart. Its smooth connection permits local rotations when suitable paths are freely available. Binding six such paths to a single native re-resolution requires actual geometry, elapsed steps, edge comparisons, inherited occurrence identities and pre-decision access. A history with only the scalar at firing cannot use this inverse. No rule in this construction identifies these loads with the ER activation or supplies its propensities.

**Sources.** See [pinned sources](../sources.csv), N-Nature.md 251–290, 0032-C17.md 2283–2365, 4434–4456 and 4608–4647, and GR QMO canonical 65746–65940 and 66152–66276. The chain structure and cosine normalization follow the [reference record](../input/joint_history.csv).
