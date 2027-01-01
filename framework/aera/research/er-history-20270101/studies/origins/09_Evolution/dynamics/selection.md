# Which changing contacts can coexist with a persistent wave?

Four deductions use the same distinction. A change in chirality can change an affinity. A separate identification must carry that affinity into a wave weight. Even a changing wave weight can be invisible to a particular field.

* At the inclusive averaging bound, the historical chirality mechanism cannot sustain a stationary process of changing affinities in a finite closed system.
* The same equations do give an exact changing example without a prescribed switching calendar. Two independent oscillations survive in a six-site comparison. The number follows from the chosen geometry.
* In the separate stochastic ER model, a contact whose stationary occupation responds strictly to a common Helicon load must have equal endpoint amplitudes in a specified stable wave sector. Correlation between contacts cannot by itself remove this restriction.
* For a changing pair of two-site cells with binary contacts, the exact coordination and marginal rates for a protected common field can be specified.

All proofs below concern the pinned [MK-ULTRA source](https://github.com/xApologies/MK-ULTRA/tree/b64366b63976aba49dfb657ad3d87b3bd4ddfe14). Q refers to lines of the canonical GR QMO. Numbered equations refer to frozen r19. The calculations extend [the earlier stability comparison](../../08_Roadmap/join/switching.md). They introduce no fitted numerical constants.

## 1. Even the averaging boundary cannot sustain stationary affinity changes

**Domain.** Use (N.7b–c) and Q 66199–66239 on a finite closed set of fixed candidate pairs with symmetric fixed angular mismatches. Take simultaneous updates, common positive coupling $k$ (FluxPair), common stress threshold $S_c\ge0$, no drive, scalar continuity $C$, signs $\chi_i$ and historical affinity
$$
a_{ij}=\tfrac12(1+\chi_i\chi_j\cos\theta_{ij}),\qquad
d_i=\sum_j a_{ij},\qquad k d_i\le1 .
$$
The degree bound holds at every step, including each successor. Set $P=I-kL(a)$, $C^+=PC$. The matrix is nonnegative, symmetric and row stochastic. Incoming stress is $S_i=\sum_j a_{ij}|C_j-C_i|$. Precisely the vertices with $S_i>S_c$ flip.

**Result.** For any invariant probability law of this joint state, affinities are almost surely unchanged at every step. This includes periodic histories by using the uniform law on their shifts. It need not imply that all signs or continuity labels freeze.

**Proof.** The uncentered squared norm $V$ satisfies the exact row-variance identity
$$
V(C)-V(C^+)=\sum_i\sum_j P_{ij}\left(C_j-(PC)_i\right)^2\ge0 .
$$
Both stochastic sums equal one. Stationarity makes the decrease vanish almost surely, as is seen by applying the bounded strictly increasing function $V/(1+V)$ first. Thus each row sees a single value among all its positive entries. In the undirected positive graph of $P$, with diagonal entries included, sites joined by any even walk have the same value by comparing neighbors successively. A component with a loop or an odd cycle therefore has constant $C$. Otherwise it is bipartite and each side is constant. On a component with two different values $u,v$, every diagonal must be zero, every degree equals $1/k$, and all stresses equal $|u-v|/k$. The sides interchange values. The common threshold makes the entire component flip together or stay together. Constant components have zero stress.

Every currently positive pair hence retains its affinity. Could a zero pair open? By (N.7c) this requires one flipping endpoint. That endpoint was already saturated at $d_i=1/k$ and has lost none of its positive weights. Any new positive bond would violate the next degree bound. Hence all zero pairs also remain zero. The countable intersection over steps still has probability one.

At equality a pair with affinity one and $k=1$ exchanges its two values indefinitely, with both signs reversing whenever their absolute difference exceeds the threshold. This tests the boundary and shows why constant affinities suffice for the conclusion. No uniform bound on transient counts is asserted at the inclusive boundary. A stationary law for a derived observation alone would not be a stationary law for the whole state.

## 2. An autonomous switching example with an exact invariant wave sector

**A family of historical states.** Use a hub 0, quiet neighbor 1 and intermediate site 2, with candidate contacts 01, 02 and 12. Attach $m\ge2$ additional leaves to 0 only. At 0 and 1 take parallel orientations. At 2 and on each leaf use directions perpendicular to that common orientation. There are no other candidate pairs. These geometries are test inputs. The historical formula forces affinity $1/2$ on all contacts except 01, whose affinity $b_n$ is a bit set by the sign product. This keeps every site at positive degree even when 01 is closed. Choose any allowed
$$0<k\le 2/(m+3)$$
so the inclusive bound holds at either bit. Start sites 0, 1 and 2 at a common continuity $x$, leaves at $x+z_j$, with $\sum z_j=0$ and positive $D=\tfrac12\sum|z_j|$. Take $x$ large enough for nonnegative content if needed.

**Explicit evolution.** With $r=1-k/2$, the three central values stay fixed and leaves have $C_j[n]=x+r^n z_j$. The hub sees cancelling signed flux but positive stress $D r^n$. Site 1 sees zero stress. The other sign changes do not affect any half affinity. Therefore
$$
b_{n+1}=b_n\mathbin{\mathrm{xor}}\mathbf1_{\{D r^n>S_c\}} .
$$
If $0<S_c<D$, the bit switches exactly $M=\lceil\log(S_c/D)/\log r\rceil$ times, on updates $0,\ldots,M-1$. Equality at the threshold stops switching. For $S_c\ge D$ it never switches. If zero threshold is admitted it switches forever although the stresses tend to zero. The latter orbit has transient continuity values at every finite depth and does not give a stationary joint law. The positive-threshold count follows directly by taking logarithms of the strict test. The induction for continuity uses the same incoming affinities at each step. No switch times were added.

**Checking the interface.** Test the additional identification of LinkAct with $a$ and of wave conductance with $w a$ for a common symbolic fixed positive base weight $w$. This is a comparison, expressly unresolved by Q 66229 and (N.7a). For (32.183–194), any $0<\mathrm{LinkThresh}\le1/2$ makes all nonzero fluxes legal. In the outgoing convention use $\Phi_{ij}=k a_{ij}\max(C_i-C_j,0)$, whose incoming minus outgoing equals the signed flux sum. With zero neighbor input and propensities in $[0,1]$ as in [Science 01 E1](../../08_Roadmap/sources/aera_8817.md), (32.191) requires the used propensity on 01 to equal the hub indicator, opening on a zero input and closing on a one input. The other propensity is unused. On half affinities the rule requires equal opening and closing propensities. If local inputs expose the hub stress this gives an exact implementation constraint. The interval bound matters here because larger inputs could clip to one. This argument does not derive that read from HelMode, or supply the remaining ER state, admission or Unit-String valuation. The binary trajectory here follows the historical deterministic rule. It is not a finite-rate Markov embedding of deterministic alternation.

**Which fields survive?** Let $L_b$ be the ordinary Laplacian with weights $wa$. The subspace
$$
H=\{f:f_0=f_1=f_2=0,\quad\sum_{j\,\mathrm{leaf}} f_j=0\}
$$
has dimension $m-1$ and $L_b f=(w/2)f$ for both bits. The hub sum vanishes and each leaf sees only its own drop. The degree-normalized defect $I-D_b^{-1}W_b$ on the same graph has eigenvalue one there, since only degree-$w/2$ coordinates are nonzero. This is the operator comparison of [the recovered Helicon report, §2](../../08_Roadmap/sources/aera_8699.md). A true configuration lift, the HelFitModes test of (32.507–510), and the quotient hypotheses of (32.514–515) remain independent.

In fact $H$ and the constants exhaust the largest invariant subspace on which both ordinary Laplacians act identically. Their difference is $w(e_0-e_1)(e_0-e_1)^T$, so every surviving field has $f_0=f_1=y$. For $g=L_0 f$ the same equality forces $\sum_{j\,\mathrm{leaf}} f_j=my$. Hence $g_0=g_1=w(y-f_2)/2$, while the sum of the leaf entries of $g$ vanishes. Applying the same sum condition to $g$ forces $f_2=y$. Conversely any such field belongs to $H$ plus the constants. This maximality concerns identical action under arbitrary switching. Additional modes may be stable for particular schedules.

Q 53636–53703 and [Science 01](../../08_Roadmap/sources/aera_8820.md) lines 10–25 give the comparison recurrence. For two histories in $H$ it reduces exactly to
$$q_{n+1}=(2-c_A^2 w/2)q_n-q_{n-1},\qquad 4\sin^2(\omega/2)=c_A^2w/2 .$$
The nonconstant shared sector oscillates independently of the entire schedule for $0<c_A^2 w/2<4$. Endpoints have repeated roots. With three leaves there are precisely two independent positive-frequency amplitudes in this sector, even while a contact changes. A different leaf count changes that number. The wave uses separate histories from $C$. For instance the leaf continuity contrasts decay while these amplitudes oscillate. This construction supplies no rotation law, large-scale spatial propagation or physical count of gravitational polarizations.

## 3. When a monotone Helicon response forces a wave to be blind to a bond

Now use the separate binary stochastic comparison of (32.354–361). At a fixed address and direction vary the common scalar Helicon load $h$ on an interval with every other control held fixed. Let $a_e(h),b_e(h)>0$ denote the on and off rates on edge $e$ in reciprocal parameter units. The stationary fraction $p_e$ and its derivative satisfy
$$
p_e=\frac{a_e}{a_e+b_e},\qquad
p'_e=\frac{b_e a'_e-a_e b'_e}{(a_e+b_e)^2}\ge0
$$
under the candidate $a'_e\ge0$, $b'_e\le0$. Either strict inequality gives $p'_e>0$. No independence between edges is required.

Take a fixed finite site set and fixed positive wave weights $w_e$ when on. Graph $i$ has bits $B_{ie}$ and ordinary Laplacian $L_i$, possibly plus a fixed background. Suppose a field $f$ has identical $L_i f$ for every realized graph at the tested load. This applies, for instance, to the bounded common sector in [the full-support theorem, §§3–5](../../08_Roadmap/join/switching.md), when the wave samples an autonomous irreducible finite joint continuous-time chain at fixed positive intervals. Every pair of states then has positive sampled transition probability, since a finite connecting path can occur within the interval. The earlier proof gives a growing second moment on irreducible varying blocks. Its use requires the instantaneous two-history recurrence, without compensating transport or feedback.

**Finite test.** If the same support of graphs occurs at two loads $h_1<h_2$, the two mean quadratic forms on $f$ are equal. Subtract to get
$$
0=\sum_{e=(u,v)} w_e [p_e(h_2)-p_e(h_1)] |f_u-f_v|^2 .
$$
Every term is nonnegative. Every edge with increased stationary occupancy must therefore have equal endpoint amplitudes. A connected set of such edges forces a spatial constant. If an edge carries nonzero drop, both its rates must have remained constant over the interval by positivity and opposing monotonicity.

**Local test.** At an interior load the same conclusion follows for $p'_e>0$ when stationary probabilities of the finite candidate graphs are differentiable. A graph absent at the test point has zero probability derivative by nonnegativity. All supported graphs give the same quadratic form on the fixed test field, so their probability derivatives cancel by normalization. This proves the zero derivative of the form even under this type of varying support. For load-independent support, differentiability of individual graph probabilities is unnecessary.

**Consequence.** The scalar observable $\mathrm{AdjLoad}$ in (32.358) can increase through these edges, even though they contribute nothing to wave stiffness on $f$. For a concrete sharp case, let the quiet bond 01 of §2 alone switch with any positive load-dependent rates satisfying the candidate signs and retain the other weights as fixed background. Its stationary contribution to AdjLoad changes by $w^2\Delta p_{01}$, while the whole oscillating sector $H$ is unchanged on every sample path. This replaces the deterministic selector solely for this comparison. No rate magnitudes are chosen. The result does not preclude directional changes of opposite sign across edges, changing base weights, additional controls, mean-graph propagation, or a different update law. Those require separate tests. The scalar derivative constraint is strongest where the same controlled load applies to all tested incidences.

## 4. The precise coordination required for two layers of binary contacts

The following classifies a local stochastic alternative to the real-valued matching and mixing comparison of Science 01, lines 33–47. In two adjacent cells with two sites each, put four possible cross-cell contacts of the same fixed positive base weight $w$. Let the $2\times2$ bit matrix $B$ select open contacts. Keep all other cross-cell contributions fixed and assume they separately preserve common fields. Ask for the local Laplacian to preserve fields that equal $x$ on the first cell and $y$ on the other, with the **same action** in every allowed contact state, for all $x,y$.

The two outputs on the first cell are $w(x-y)$ times the row sums. On the second they are $w(y-x)$ times the column sums. Hence all row and column sums must have the same state-independent integer value. Conversely this condition suffices. The possible values are 0, 1 and 2. The first and last leave a single state. For changing contacts the value must be one. The only states are
$$
B_D=I_2,\qquad B_X=\begin{pmatrix}0&1\\1&0\end{pmatrix}.
$$
Thus a transition must exchange all four bits at once at the resolution of the wave. A rule restricted to one bit per observed update cannot do this. The half-filled mixing matrix of the earlier comparison is the *mean* of these two states only under equal weights in probability. It is not a binary state.

**Exact rate condition.** Assume the projected bits at fixed context each have the two-state law (32.354–357) with positive rates. Each diagonal bit is the indicator of $D$, each off-diagonal bit its complement. Denote the diagonal opening and closing rates by $a,b$. Both diagonal bits must have this same ordered pair. Both crossed bits must have $(b,a)$. These conditions suffice as well. Run the two-state process with $X\to D$ rate $a$ and $D\to X$ rate $b$, changing the four bits as one event. The entire law of this local array is then fixed by one diagonal process and its initial state. Joint timing between different cell pairs is still free. Actual permission for the simultaneous reconnection needs an independent event rule under (32.189–196).

**Two distinct ways of varying the input.** Under one common directed change of load on all four contacts with other controls fixed, (32.361) forces both $a$ and $b$ constant because each is both an opening and a closing rate. Alternatively take opposite changes in two directional loads $h_0+t$ and $h_0-t$, for example the two opposite variations of the diagonal entries of a traceless screen tensor along its principal axes. If the same rate functions apply on every bond, the exact necessary and sufficient compatibility on a symmetric interval is
$$
 a(h_0+t)=b(h_0-t).
$$
Replacing $t$ by $-t$ gives the other equation. In particular the rates must agree at the midpoint and the derivatives there must be opposite. The monotone signs now permit a nonzero response. The diagonal stationary probability at $t$ plus that at $-t$ equals one. Summing (32.358) over all four contacts with the same squared weights gives the constant $2w^2$, even while the directional difference between diagonal and crossed sums is $2w^2(a-b)/(a+b)$ with $a,b$ evaluated at $h_0+t$. These are two sums across the chosen groups, with no identification of the difference as a metric or a polarization.

This criterion adds no such rate functions to the source. It tells precisely what a supplied rate law, assignment of directions and event permission must satisfy for this routing. On a paired lattice of these permitted contacts the argument applies bond by bond, even with dependence across bonds. The common field sees the fixed ordinary cell graph. Nothing here makes the difference field stable or supplies a second polarization.

### Can the historical chirality rule perform this exchange?

There is an exact extra test if the binary contacts themselves are identified with (N.7b). Let each cell $i$ contain opposite signs $s_i,-s_i$ and give its two sites the same orientation. Suppose every neighboring cell has parallel or antiparallel orientation with cosine $c_{ij}=\pm1$. The two possible matchings are then forced by the sign $m_{ij}=c_{ij}s_i s_j$, with $+1$ denoting the diagonal. To preserve a perfect matching on each bond after the update, the two flags in each nonisolated cell must be equal. Indeed, if the two new signs agree, the rows at that cell become identical and cannot form a permutation. Conversely equal flags $f_i$ preserve the opposite signs and
$$
  m'_{ij}=(-1)^{f_i+f_j}m_{ij}.
$$
Thus the toggled bonds are exactly the cut between flipping and stationary cells. Every cycle has even toggle parity. Conversely that cycle test suffices for some assignment of flags. Take parity along a path from a root to each cell, well defined by cycle parity. The actual stresses must still realize those flags. In particular independent single-bond switches around a cycle are incompatible with this historical identification even if the individual rates look permissible.

On a single isolated pair of cells with no other incident interactions, each matched edge gives equal stresses at its two ends. They flip together, so no exchange ever occurs. There is a sharp alternative on a network. Take a center cell with two neighboring cells, the two labels in each cell having equal continuity. Use $x$ at the center and $x+d,x-d$ at its neighbors, $x\ge d>0$. With only the two matching bonds the offsets become $\pm d(1-k)^n$ for $0<k\le1/2$. The center stress is twice the neighbor stress. Hence *both* bonds exchange exactly on steps satisfying
$$
 d(1-k)^n\le S_c < 2d(1-k)^n.
$$
Outside that window no bond exchanges. This is a second six-site deterministic comparison. Here even an oscillation with nonzero drops along the switched bonds is preserved on the common fields. The quotient is the fixed three-vertex path with nonzero wave eigenvalues $w$ and $3w$, both oscillatory when $0<3c_A^2w<4$. This example needs neither a stationary rate assumption nor a prescribed calendar. Its two frequencies are distinct. It does not establish a pair of polarizations.

**Replay.** Run `python3 -I -B check_selection.py` with SymPy. The checks use symbolic data and discrete test cases, with numerical values restricted to code verification. No clock, threshold, physical speed or base strength is inferred.
