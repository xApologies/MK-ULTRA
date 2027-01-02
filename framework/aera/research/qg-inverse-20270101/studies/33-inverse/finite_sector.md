# Can a finite native sector carry a quantum experiment?

The old paper's projected evolution requirement (46.1), r19 §3.54, and the GR QMO isometry and U0–U3 conditions leave a specific comparison. Here are two results that separate finite data, finite quantum dynamics and the native correspondence. All Hilbert spaces in the first calculation are finite or use fixed finite subspaces.

## 1. Exact transport or loss of information into the environment

Let $V_n$ isometrically lift the targeted reduced quantum space at cut $n$ into the *physical* native space, including whatever matter and dressing are claimed to belong to the sector. A supplied QMO isometry in the opposite direction can be inverted on its image. Let $U_n$ be the actual native unitary update. Define $B_n=V_{n+1}^\dagger U_n V_n$ and $L_n=(1-V_{n+1}V_{n+1}^\dagger)U_n V_n$. Orthogonal decomposition yields

$$
I-B_n^\dagger B_n=L_n^\dagger L_n .
$$

If $B_n$ equals the target unitary propagator $G_n$ on that whole space then $L_n=0$. Conversely vanishing loss and equality of the projected update with $G_n$ give $U_nV_n=V_{n+1}G_n$. Induction gives the full time-ordered product. A corresponding intertwining relation for each inserted physical source operator (including how it connects sectors) gives the same inserted words. Checking a single orbit, a norm or a bare dispersion relation is insufficient. No requirement was imposed that one-particle occupation survive physical emission.

The same idea covers an inaccessible environment. Purify any fixed initial environment and expand the joint isometry in an orthonormal outgoing environment basis as $\sum_\lambda K_\lambda\otimes|\lambda\rangle$. The reduced channel equals $\rho\mapsto G\rho G^\dagger$ for all inputs exactly when $K_\lambda=c_\lambda G$ for every $\lambda$, with $\sum|c_\lambda|^2=1$. Indeed every pure input must have a pure output in the line of $G\psi$. Hence $G^\dagger K_\lambda$ maps every vector into its own span. Applying it to sums of basis vectors makes each multiplier constant. The converse follows by substitution. The $c_\lambda$ are determined by the map, never fit. For a correlated memory across steps use the full process including inserted operations, or retain that memory in $V_n$.

**Application to the archived ancestry distinction.** Suppose two orthogonal encoded histories keep their respective signal amplitudes, and the unobserved register ends in normalized vectors $e_1,e_2$. The off-diagonal coherence is multiplied by $\langle e_2,e_1\rangle$. A perfectly distinguishable record kills it. An unresolved common record preserves its magnitude. The 14 projected transports in study 32 agree at the tested H2 output. Those classical equalities cannot determine this overlap. If the proposed quantum sector does not superpose these routes, this particular test does not apply. For genuine interference the direct quantity to evaluate is the overlap or the channel, not a count of eligible shares.

## 2. Exact finite experiment for the **nonlinear** comparison

The infinite-coordinate signed D2 unitary in [the response note](qmo_note.md) has a common invariant domain of Schwartz vectors for $U,U^\dagger$ and the coordinate and momentum operators. Select finitely many such input vectors and a finite alphabet of those operations, closed under adjoints. A polynomial observable can be included directly with its adjoint if the same domain is preserved. For $m\ge1$ let $K_m$ be the span of all vectors obtained by at most $m$ letters from the inputs. Its dimension is finite, at most the number of inputs times $\sum_{j=0}^m |\mathcal A|^j$.

**Claim.** One finite unitary and fixed compressed probes reproduce exactly every matrix element of every word of length at most $2m$ between the selected inputs, including nonlinear interactions at the sampled times.

* Put $D=K_{m-1}+U^\dagger K_{m-1}\subseteq K_m$. The restriction $U|_D$ is an isometry onto $UK_{m-1}+K_{m-1}\subseteq K_m$. Both orthogonal complements in $K_m$ have the same dimension. Extend the restriction unitarily on the complements. Every extension agrees on the specified experiment.
* The resulting unitary and its inverse act exactly on $K_{m-1}$. Compress all other letters with the orthogonal projector onto $K_m$. The compression also preserves adjoints on this finite space. On $K_{m-1}$ each letter has its original action.
* Every word of length at most $m$ therefore has its original action on the input vectors by induction. Split a word of length at most $2m$ into two parts and move one to the bra by taking its adjoint. Both vectors in the resulting inner product are exact.

Here $m$ is an experiment length, not a physical cutoff or parameter. Count each step and its inverse explicitly. The extension outside the measured span has no physical assignment. This argument applies even to an interacting kick. It strengthens a finite two-point comparison by admitting a single time step and higher words within a prescribed window. It does not build a native local tensor product, enforce the U0 bound, or provide one finite model valid for arbitrarily many insertions. An exact finite-dimensional canonical commutator $[Q,P]=i\eta I$ is impossible by taking the trace.

## 3. Concrete stopping rule

To claim the matched quantum sector, supply the independently derived native update on a physical subspace for the actual matter and gravitational source insertions. Compare the projected matrix and loss above on a common set of states. If the hidden history is traced out, use the reduced channel test or, for an interacting environment under repeated interventions, the corresponding full time-ordered process. Include the independent metric residual and the measure comparison in [the chart calculation](metric_quantum.md). A branch with missing native inputs is conditional. A branch with nonzero loss has failed the specified closed-sector test. Neither outcome justifies assigning amplitudes by hand.
