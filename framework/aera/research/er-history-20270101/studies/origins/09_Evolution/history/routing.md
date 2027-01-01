# From a continuity input to a coordinated change of routing

**Result.** On a paired graph, the historical stress rule can generate *every cut* as a change of routing. The contacts being rerouted need no individual switching instructions. Their joint update follows from the incoming continuity field. In a stricter parameter range the change happens once and the graph settles. There is an exact common wave space if these affinities enter the wave equation as conductances. The actual continuity update on that same space is diffusive.

All source references use frozen r19 and the maintained GR/QMO (Q denotes line numbers in the canonical Markdown). This is a new family of solutions of a historical component law. Its placement, angles and initial data are test inputs. No physical coefficients have been chosen. The current laws have yet to select these inputs or identify affinity with a wave or metric weight.

## 1. What can change

Nature (N.2), (N.3), (N.4) and Chirality (7.7–10) distinguish transport, return to an identity class, a scalar product summed over depths, and a binary label. The scalar is class invariant where defined. A return to the same class gives zero net scalar change, even though the Road retains the word and intermediate actions (Q63273–95). Neither the scalar nor a T4 lock specifies a stress threshold. The supplied Helicon functional (32.295) is a separate candidate criterion.

The later Q66063–90 accepts the restricted frame construction, superseding the earlier provisional wording at Q65735–45. A re-expression conjugates loop transports and keeps separately bound geometric data. The synchronized global frame gives trivial loop holonomy. A gauge-invariant load cannot be driven by that change alone. The fixed sector (N.2a–c), Q66036–66116, retains actual local incidence, weights, paths and boundary conditions. R stages read inherited chirality. We therefore test the other explicit primitive, in the upstream changing regime of Nature §N.7. No post-lock sign rewrite is asserted.

On a closed finite symmetric interaction graph use (N.7b–c), Q66199–66241, fixed mismatch angles and simultaneous old-state evaluation. For continuity $C$, binary signs $c$, weighted Laplacian $L$, coupling $\kappa$ and threshold $S_c$, the equations are
$$
 a_{ij}=\tfrac12(1+c_i c_j\cos\theta_{ij}),\quad
 C^+=(I-\kappa L(a))C,\quad S_i=\sum_j a_{ij}|C_i-C_j|,\quad
 c_i^+=(-1)^{f_i}c_i,\quad f_i=\mathbf1_{S_i>S_c}.
$$
The dimensionless affinities give $S_i,S_c$ the units of continuity. The update parameter is a step. No physical duration follows. On every edge the affinity is complemented precisely for odd endpoint flip parity, with the midpoint unaffected. Therefore **preserving a designated set of affinity weights is equivalent to constant flip flags on each connected component of its non-midpoint edges**. Apply this only to weights the candidate actually identifies with affinity. Passing the test does not certify any other part of persistence.

## 2. Bound on the total number of individual site flips

Take $S_c>0$, $d_*$ an upper bound on the actual weighted degrees, $\Lambda$ an upper bound on all attained largest Laplacian eigenvalues, and $\kappa>0$, $\kappa\Lambda<2$. Both bounds can be obtained by maximizing over the finitely many sign patterns. Put $E=\|C-\bar C\mathbf1\|^2$ with $\bar C$ the conserved mean, and $Q_C=C^TL C$. Symmetry and $L^2\preceq\Lambda L$ yield
$$
 E-E^+=2\kappa Q_C-\kappa^2\|LC\|^2
 \ge\kappa(2-\kappa\Lambda)Q_C.
$$
Weighted Cauchy–Schwarz gives $\sum_i S_i^2\le 2d_* Q_C$. Sum over the whole trajectory, counting each flipped site each time it flips, to get
$$
 N_{\rm flip}\le \frac{2d_* E_0}{S_c^2\kappa(2-\kappa\Lambda)} .
$$
This bound covers noncommuting changes and needs no gap at zero. After the last flip each component converges to its mean since every positive eigenvalue then has $|1-\kappa\lambda|<1$. The bound does not specify the last step. For a closed unforced system under these assumptions an indefinitely sustained sequence of switches is impossible. At the endpoint or zero threshold this proof no longer supplies the bound.

## 3. A paired family with no imposed switch schedule

Take any finite connected simple regular bipartite graph of degree $d\ge1$ with vertex colors $b_i=\pm1$. Replace each vertex by two sites $(i,\sigma)$, $\sigma=\pm1$, with one internal link. For each original edge include all four links between its pairs. Here $\sigma$ labels a fixed site, distinct from the evolving sign. Choose the incoming signs all positive. To show the angles are mutually realizable, let the site directions be
$$
 v_{i\sigma}=\sigma u e_1+\sqrt{1-u^2}\,e_{b_i},\qquad
 e_{+}=e_2,\quad e_{-}=e_3,\quad 0<u<1,
$$
in an auxiliary orthonormal frame, using dot products for the mismatch cosines. These vectors only exhibit consistent angles, with no inference of physical spatial dimension. Write $\beta=u^2$ and $r=1-\beta$. If the signs on a pair coincide, denote the common sign by $z_i$. Direct substitution gives
$$
 a_{i+,i-}=r,\qquad a_{i\sigma,j\tau}
 =\tfrac12(1+\beta z_i z_j\sigma\tau).
$$
The rows and columns of every interpair block sum to one. A flip of exactly one pair swaps its two cross strengths. Every internal strength stays fixed. The labeled matrix changes by a permutation exchanging the two sites in each flipped pair. Thus all instantaneous spectra coincide. A comparison forgetting the site labels may erase the entire change. The retained order and fixed-site continuity values need separate comparison. Time-dependent permutation of a two-step wave also transforms the identification of its two successive states.

Use $C_{i\sigma}=C_0+\sigma x_i$ with common background $C_0$ as large as needed for positive continuity. Simultaneously reversing both layer labels preserves every affinity and every absolute difference. Thus the two sites of each pair feel identical stress and always flip together. This proves persistence of the paired sign pattern by induction. Writing $h=d+2r$ gives
$$
 x_i^+=(1-\kappa h)x_i+\kappa\beta z_i\sum_{j\sim i} z_j x_j,
 \qquad S_{i\sigma}\le h|x_i|+\sum_{j\sim i}|x_j|.
$$
Hence for $0<\kappa\le1/h$,
$$
 \|x^+\|_\infty\le\rho\|x\|_\infty,
 \qquad \rho=1-\kappa(h-d\beta)=1-\kappa(d+2)r\in[0,1).
$$
The actual site update is also a convex average since its degree is $d+r<h$.

**All subsets from the same law.** Take an arbitrary subset $U$ and incoming $x_i=\delta b_i\mathbf1_{i\in U}$, $\delta>0$. Let $n_i$ count neighbors in $U$. The two site stresses in each pair satisfy
$$
 S_{i\sigma}/\delta=
 \begin{cases} n_i&i\notin U,\\ h+\beta n_i&i\in U.\end{cases}
$$
An active neighbor of an active cell has opposite deviation by bipartiteness, contributing $1+\beta$ instead of one. Internal stress on an active site is $2r\delta$. Thus **one threshold interval** $d\delta<S_c<h\delta$ makes precisely $U$ flip, for every $U$. A fixed incoming field already determines its flip set. Each different cut gives a different labeled routing. Complementary subsets give the same routing and different sign records.

**A converse using loops.** Record each changed bond by $y_{ij}=1$ and each unchanged one by $y_{ij}=0$. Every pair-preserving update obeys $y_{ij}=f_i+f_j$ modulo two, where $f_i$ is the common flip flag on pair $i$. Thus the changed-bond count on each closed cycle is even. Conversely if every cycle has even parity, choose either root flag and propagate the equation along a spanning tree. Each remaining edge satisfies the equation by the cycle it closes with the tree. Connectedness leaves just the two complementary solutions. The construction realizes both. The $4^3$ torus therefore has exactly $2^{63}$ different first-step routing patterns out of $2^{192}$ independent bond subsets on this branch, including no rerouting. A lone changed bond lying on a cycle is excluded. This counts possibilities and gives no probabilities.

For all later steps $S_{i\sigma}\le(h+d)\rho\delta$. Consequently every such input has no flips after the initial step under the common sufficient condition
$$
 \max\{d,(h+d)\rho\}\,\delta<S_c<h\delta .
$$
For a given positive source threshold this is equivalently the incoming range $S_c/h<\delta<S_c/\max\{d,(h+d)\rho\}$. This interval exists exactly when $(h+d)\rho<h$. For the internal strength $r=1/2$ of Science 01 (source aera_8820, lines 33–47), the angle is then forced by $\beta=1-r=1/2$. At the upper step bound $1/h$, the inequality becomes $(2d+1)d/2<(d+1)^2$, true at every degree. It persists in an interval below that bound. No value of the actual coupling or threshold has been fitted.

For the earlier periodic $4^3$ example, $d=6$, $h=7$, $\rho=1-4\kappa$. The sufficient interval exists for $3/26<\kappa\le 1/7$, with $\max\{6,13(1-4\kappa)\}\delta<S_c<7\delta$. These are *derived conditions* on test inputs. The new strengths are $3/4$ and $1/4$, distinct from the earlier matching and mixing schedules.

**Robustness.** Under strict threshold gaps, perturb every initial site continuity by at most $\epsilon$. While the same signs persist, convex averaging preserves this error bound, and each stress changes by at most $2(d+r)\epsilon$. If that quantity is smaller than both threshold margins, induction retains the entire single-switch history for all future steps. Small pair-mean disturbances are allowed.

## 4. What the same history can carry

The following two tests use the affinities directly as conductances in the indicated equations. This is a declared comparison. No source identity equating transport, wave weights and metric weights is implied.

**Wave test.** Split a field into pair means and differences. In the two orthogonal sectors the Laplacians are
$$
 L_+=dI-B,\qquad L_-(z)=hI-\beta D_z B D_z,
$$
where $B$ is the original adjacency and $D_z=\operatorname{diag}(z)$. The mean space is exactly the largest space on which *all* attained first-step graphs act identically. Indeed each single-pair flip changes the difference operator on its incident edges. For a vector annihilated by that change, inspecting any neighbor forces the center component to vanish. Repeat at all centers. This proves maximality without a probabilistic law. On a connected $N$-cell graph the common space has $N-1$ nonconstant directions.

The protected wave equation of Science 01 and (2.2–7), applied on this common space, therefore retains the full base dispersion in 08_Roadmap/join/switching.md §4. For the $4^3$ periodic comparison the count is **63** positive-frequency directions provided $0<s^2<1/3$, compared with 83 for the previous *two-global-routing* example. These numbers count spatial modes. They do not determine polarization multiplicity. The upper end of the difference spectrum is $h+d\beta\le2d$ for $d\ge2$. For these degrees and $0<s^2<2/d$ both frozen sectors are strictly oscillatory apart from the constant. One switch is a product of two bounded-power evolutions on the nonconstant space with a finite bound. The full-support random-switching result does not apply here.

**The actual continuity step is different.** Its mean obeys $m^+=(I-\kappa L_+)m$. For a positive eigenvalue $\lambda$, the multiplier $1-\kappa\lambda$ is real and strictly inside the unit circle here. The wave roots have modulus one on the open oscillatory band. The same nonzero eigenamplitude cannot obey both equations at fixed steps. Treating the already diffusing continuity field as the propagating mode would erase this distinction. A separate field or a distinct time law is required.

**Metric test.** Use the attachment (2.16–19) with fixed covectors, nonzero gain $g_*$ and unchanged other channels. Let $D_i$ be the difference of the two column covectors in pair $i$. For the cut $U$, the metric change is
$$
 -g_*\beta \sum_{ij\in \partial U}(D_iD_j^T+D_jD_i^T).
$$
This follows by subtracting the interpair blocks. Require the same full Lorentz cone for all these outputs, with both metric and wave measured in a common chart. Metrics with the same cone are proportional (08_Roadmap/join/cones.md §3). A single-center cut gives a change of rank at most two. Any nonzero proportional change would have rank four, so each single-center change must vanish. For adjacent centers $i,j$, add their two single cuts and subtract the cut of $\{i,j\}$. The only term left is twice their shared bond. The latter matrix must also be proportional to the reference metric and has rank at most two. Thus $D_iD_j^T+D_jD_i^T=0$, equivalent over the reals to $D_i=0$ or $D_j=0$ by taking the quadratic form. Conversely that condition on every bond suffices. **The cells with unequal covectors must form an independent set.** In particular the fixed attachment itself cannot acquire any metric change from this family while keeping the same full cone. A varying clock, additional changing terms, or a smaller actual input family changes this test. ER200's reconstruction remains conditional.

The crucial inventory is now explicit. These inputs supply an upper-stage chirality event, changing labeled affinities, and a wave-compatible common sector. They supply neither a T4 admission proof, a selected gravitational Helicon, nor the evaluation of (32.174–178). The separate [orientation restriction](orientation.md) applies to proposed smooth selections. The input conditions here are independently testable without setting any physical coefficient.
