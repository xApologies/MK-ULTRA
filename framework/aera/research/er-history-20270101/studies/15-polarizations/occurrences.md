# Can the recorded occurrences themselves carry an angular pair?

The saved comparison contains 36 linked occurrences on six sites over 18 updates. A class advances even when an occurrence waits. A rotation of the class coordinate therefore needs a separate test of what happens to two freely variable input amplitudes. Three such tests follow. They apply to **passive carriage** on this record. None assumes a new physical coefficient.

The seven [candidate rules](input/decisions.csv) share the [site record](input/joint_history.csv). Rule 5 reproduces the [linked paths](input/strand_history.csv). The [checker](checks/check_occurrences.py) restores the compact cyclic state from the first two motions, grants the prior class convention, and verifies the replay. Continuing the two-motion past cyclically is a comparison assumption. The occurrence numbers trace records only.

## 1. Can the polarization change while local power stays fixed?

Let $B_n[j,i]=1$ if occurrence $i$ is at site $j$ at the opening of update $n$, and zero otherwise. Stack the observed $B_n$ vertically to form $B$. Give every occurrence a freely variable scalar transported unchanged along its linked path. Prescribed unit phase factors drop out of local power. Use the counting norm, with local power the sum of squared magnitudes at that site.

Take two real input columns $u,v$ of length 36. The Gram matrix at each site and cut is the sum over the occupants of the outer products of rows $(u_i,v_i)$. If both inputs are components of an internal polarization plane whose rotations preserve local power for every linear combination, each such Gram matrix must be scalar. Even invariance under the observed $120^\circ$ rotation suffices. The real symmetric matrices commuting with that turn are scalar. Hence
$$
 B(u^2-v^2)=0,\qquad B(2uv)=0,\qquad B\big((u+iv)^2\big)=0 ,
$$
where powers and products are entrywise. Full column rank of B forces $u=v=0$. This excludes a nonzero real plane even if the rotations only act on the chosen inputs.

The cutoff is sharp for this local power test. Whenever $Bz=0$ for some nonzero real $z$, its positive and negative parts have equal nonzero total mass. Their entrywise square roots give disjoint, orthogonal columns with equal power at every measured site. They can be normalized together. This constructs a plane for the local power test alone. The wave equation and physical rotations require separate evidence.

| Route | 1 | 2 | 3 | 4 | 5, saved | 6 | 7 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Fewest consecutive cuts reaching rank 36 | 10 | 10 | 12 | 9 | 10 | 9 | 13 |
| Rank with one fewer cut | 34 | 34 | 34 | 34 | 34 | 34 | 34 |

The checker verifies every cyclic starting cut. For route 5 at openings 0 through 8, the kernel is spanned by $e_{22}-e_{12}$ and $e_{23}-e_{13}$ in occurrence coordinates. At opening 9 the pair 12 and 22 reaches sites 0 and 5, and the pair 13 and 23 reaches 3 and 2. The last ambiguity disappears.

**Complex scope.** For a two-column complex code $X$, equal local power for all normalized complex superpositions requires each local Gram matrix to be scalar as well. Left-inverting B entrywise on the traceless parts forces each occurrence row $x_i$ to satisfy $x_i^\dagger x_i=w_iI_2$. A single row has rank at most one, hence $w_i=0$. If an occurrence has an internal space of its own, the same argument allows a nonzero row block only when it has at least two independent components. Its resulting power profile must be $Bw$.

Rotation invariance alone on complex helicities is weaker. In the helicity basis the two sampled characters are distinct. Invariance forces $B(\overline{x_+}x_-)=0$, giving disjoint occurrence support by full rank. Equality of the two powers would then force both to vanish. Without that equality disjoint supports remain possible. The global image isometry in r19 (1.139)–(1.146) does not itself require local power invariance.

A stricter direct identification already fails at one step. Site 1 gets no arrivals during update 0, so its passively carried power cannot rise. The squared saved field there rises from 1 to 4 in units of $h^2$. This rules out identifying that local power directly with a nonzero constant times the squared field. An observation that mixes or discards amplitudes need not satisfy that identification.

## 2. How many alternating responses can a stationary key readout supply?

Use the shifting residue $s=(j-n)\bmod 3$ and pull the local frame back to common axes. The target is the recorded envelope times an independent polarization vector $c$,
$$
 Y_s(n)=(-1)^n e_s c,\qquad e=(2,-1,-1)^T.
$$
Each compact key $K=(s,\text{last two motions},r)$ occurs once at each of two opposite sites. The key permutation $f$ is fixed by the chosen route. Denote by $T$ its permutation matrix acting on carried strengths, $(TA)_K=A_{f^{-1}K}$. Average opposite copies, which any exact fit to the target must also fit. Take one independently transported scalar per occurrence and let $A$ contain their initial pair averages. Permit **any fixed linear readout** $G$ of the 18 key strengths in these coordinates. This even allows combining different keys and sites. Then
$$
 \frac1{18}\sum_{n=0}^{17}(-1)^n GT^n A=G\Pi_- A,\qquad
 \Pi_-=\frac1{18}\sum_{n=0}^{17}(-T)^n .
$$
Since $T^{18}=I$, this projects before readout onto the alternating eigenspace. On each even cycle there is one alternating sequence and on an odd cycle there is none. Routes 1, 2, 3, 5 and 7 have one 18-cycle. Routes 4 and 6 have two 9-cycles. The possible alternating image therefore has dimension at most one on every route, over either the real or complex input field. The target requires dimension two.

If the known update parity multiplies the entire readout separately, the test instead projects onto $\ker(T-I)$. On the saved route this still gives one direction. Routes 4 and 6 have two constant directions and require a further test. Independently changing the readout at even and odd times, retaining copy-dependent data, or mixing strengths dynamically goes beyond this test.

## 3. Does the sampled double-angle phase itself work?

Use $\eta=\exp(2\pi i/3)$ in this section. The passive comparison follows r19 (1.131) by reading the recorded phase increment as a frame angle. A wait gives multiplier $\eta$ and a move gives $\eta^{-1}$. In the site frames $F_j=\eta^{-j}$ both reduce to $\eta$ after pulling each input and output back to common axes. Thus an unrestricted initial complex strength $a_i$ on each occurrence gives the direct vector sum
$$
 y_j(n)=\eta^n\sum_{i:\ j_i(n)=j}a_i .
$$
This test allows independent starting phases, including the inherited class phase. The target on these axes is $(-1)^n e_s c$ with a single complex number $c$ encoding a real angular vector.

After division by $\eta^n$ the target has temporal multiplier $\tau=-\eta^{-1}$. Average opposite copies. Index each 18-cycle by $K_k=f^kK_0$ with $K_0$ the lexicographically first key and residue $s_k$. A scalar input $\tau^{-k}$ produces the temporal factor $\tau^n$ with profile
$$
 v_s=\sum_{k:\ s_k=s}\tau^{-k}.
$$
Every contribution at that temporal frequency is a multiple of this profile, since the Fourier character has multiplicity one on an 18-cycle. A 9-cycle contributes nothing since $\tau^9=-1$. For each 18-cycle the checker finds $v_1\ne v_2$. The required e has equal last entries. The full vector cannot match a nonzero copy of the target on any route.

For route 5 the exact profile and projection fraction are
$$
 v=(1+\eta,\eta,-1-2\eta)^T,\qquad
 \frac{|v^\dagger e|^2}{\|v\|^2\|e\|^2}=\frac{9}{5\cdot6}=\frac3{10}.
$$
**The minimum relative squared error is $7/10$** for this direct sum with equal counting weight over the 108 site readings. Distinct temporal characters and the opposite-odd part are orthogonal to the target. Taking the same initial strength $(-3\eta/5)\tau^{-k}$ on both copies gives the projection for $c=1$. The checker verifies all 36 complex normal equations and the exact error. This coefficient is a diagnostic projection, with no role in the dynamics.

Finally test the previous parity convention on the actual class contrast. Give each occurrence a real carried strength multiplying $\eta^{r(n)}$, and multiply the whole output by $(-1)^n$. After removing parity, the constant part from each key cycle C has profile $p_s(C)=\sum_{K\in C:\ s(K)=s}\eta^{r(K)}$, multiplied by the real mean strength on that cycle. For each 18-cycle the profile is $(1+\eta,-\eta,-1)$. For each route with two 9-cycles the two differences $p_1(C)-p_2(C)$ are independent over the reals, as checked in the basis $(1,\eta)$. In both cases imposing equal last entries forces every contributing mean to vanish. A single real projection can still recover the earlier signed scalar wave. Keeping both angular components for the vector wave imposes the stronger test above.

## What remains possible

These are separate obstructions under separate comparison assumptions. The global gravitational image in r19 §1.31, the frame rule (1.60), and the GR QMO quotient conditions AU-P4 and AU-P5 do not identify the physical state with one passively transported scalar per recorded occurrence. A native pair could use additional internal components, an actual interaction among occurrences, a different readout or richer retained History. Such a proposal needs its own propagation and physical rotation checks on the same admitted background.
