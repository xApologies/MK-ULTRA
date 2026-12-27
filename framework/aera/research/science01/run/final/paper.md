# What a gravitational signal can reveal
## RESEARCH QUESTION    /    PRIVATE SUPPLEMENT TO AERA
!lead
A detector may see a perfectly regular wave while the network carrying it grows unstable. Under what conditions can the wave tell us how that network changed?
### Abstract
We study the gap between a law for propagation and a law for the connections themselves. Starting from the graph action and readouts in aera r19, we construct two ways of routing each bond between paired sites. They give exactly the same averaged wave for matched initial means and every drive with a common projection. For distinct oscillatory transfer coefficients, repeating a suitable finite sequence produces exponential growth in the difference for generic hidden data. Making the step arbitrarily small leaves this possibility open.
We then ask what extra information resolves the ambiguity. For one constant symmetric five-channel increment, full measurements on three distinct four-dimensional subspaces suffice. Two always leave an ambiguity. A signed perturbation of a single bond gives a separate test with a calculable response, but an instrument interaction can duplicate it.
### Physical scope
The calculations separate a recovered scalar propagation law, a represented metric theory and a free quantum radiation sector. A null gauge quotient supports two helicities. A reduced matter and radiation model shows why a leading coupling still leaves observable freedom at higher order. We identify where a microscopic symmetry, a physical clock and an independently specified measurement are needed.
!cover
: Internal mathematical investigation for Genesis and Vera. The examples are dimensionless unless units are given. The reader and QMO remain frozen. Independent review is pending.
# Where each inference starts
## 01    /    PREMISES AND SCOPE
A connection, a reading and a physical field answer different questions. We follow the information passed between them, keeping the inputs of each step visible.
### How to read the results
“Recovered” refers to a relation present in the private source. “Derived” describes a consequence on the stated domain. A test model supplies additional data for an example or a counterexample. Its existence alone cannot select it as a law of nature. Page references throughout are physical pages of r19.
!premises
: Table 1. The middle column gives the starting point of each argument. The right column names the extra input required for a stronger interpretation.
### A test for information loss
Let an observation C send two admitted states to the same record. At the level of sets, a target F is recoverable from that record exactly when it agrees on every such pair. Necessity follows by composition. For sufficiency, define the output at a record by evaluating F on any preimage. Agreement makes the choice immaterial.
> Cx = Cy    implies    F(x) = F(y)     on the admitted domain.
This is the factorization argument of Genesis L14 and §§10.75, 17.4 (pp. 836, 937, 1562). An inverse defined on recorded data may recover a coarse quantity even when the full history is lost. Every new test below specifies which of the two it asks for.
# Which links open?
## 02    /    ER FOAM AND LOCAL EVOLUTION
A rule for passing a disturbance along an open connection leaves a more basic question. Which connection opens next?
### Recovered law
Sections 12.47–54 (pp. 1075–85) introduce weights and allowed moves. A more specific candidate appears in §32.152, (32.190–192), p. 2068. For a dimensionless real activation a in [0,1], let p and q be opening and closing propensities per step and r the bounded reconnection input. Clip to the same interval.
> a′ = clip [ (1 − p − q) a + p + r ].
Fix both endpoints, the allowed chirality, local context and base weight. Permit either incidence state and zero currents on a closed boundary. Retain subthreshold weight in propagation. With r = 0 and p, q in [0,1], the argument is the convex combination (1 − a)p + a(1 − q). Every b in [0,1] is attained by p = b and q = 1 − b. Thus the reduced premises allow an entire interval across laws even though each chosen law is deterministic. This construction requires a link free to change.
### Even exact marginal histories can mislead
The separate binary candidate in §§32.304–308, pp. 2148–51, motivates a stronger countertest. Start two links as independent fair bits. Flip each alone at rate 1 − ρ and both together at rate ρ, using independent Poisson clocks in a common time unit, 0 ≤ ρ ≤ 1. Each bit flips at rate one. At ρ = 1 the dynamics are reducible. The uniform joint law remains stationary because every move is a permutation.
Only single flips change the parity sign. A Poisson count of mean m has expected alternating sign exp(−2m), by summing its series. The parity autocorrelation at lag t is therefore
> exp [ −4(1 − ρ)t ].
Changing ρ changes a two-time observation without changing a single marginal process. A joint transition law, its clock and its permitted simultaneous events are indispensable.
# The wave and the work of switching
## 03    /    DISCRETE PROPAGATION
A changing network can do work on a wave. Instantaneous positive weights alone give no bound on that work.
### Fixed histories and a prescribed graph
Use (1.46–48) and (2.2–7), pp. 70–72 and 201–03. At step n let U be a real amplitude on a fixed vertex set and W a symmetric nonnegative conductance array. The graph Laplacian L subtracts W from the diagonal of its row sums. Put A = s²L for dimensionless step coefficient s. Its quadratic form sums s² times the weighted squared differences over unordered bonds. Set two real initial histories and a known drive J, zero in the unforced case.
With endpoints fixed, sum half the squared forward differences minus half UᵀAU plus JᵀU. Vary the interior U, holding A and J fixed. The adjacent kinetic terms give twice the present value minus the two neighbors in time. Thus
> U(n+1) = (2I − Aₙ) U(n) − U(n−1) + Jₙ .
An independent variation of an interior bond gives minus half s² times the squared endpoint difference. Setting it to zero would force equal values or leave the bond undetermined. Feedback inside a varied action would also require its chain rule.
### Exact energy balance
Write U, V and Z for the present, next and previous amplitude. The energy assigned to this step is ½‖V − U‖² + ½UᵀAₙV. Subtract the preceding energy. Factor the kinetic difference against V − Z and insert the equation above. Symmetry cancels the fixed part of A.
> ΔE = ½ Jₙᵀ(V − Z) + ½ Zᵀ(Aₙ − Aₙ₋₁) U.
The driven three-site test closes to within 8 × 10⁻¹⁷ in amplitude squared. With zero drive the mean has zero second difference, so even a constant spatial mode needs compatible initial velocity for bounded motion.
# A stable average can hide growth
## 04    /    AN EXACT SWITCHING COUNTEREXAMPLE
Two sites per cell are enough to make different microscopic histories look identical at every step.
Take the periodic 18-neighbor control of the supplied model, with axial weight 1/3 and face-diagonal weight 1/6. Total weight is four. Join the two sites within each cell by weight 1/2. Route each external bond of weight w either to matching sites (A), or equally to both (B). These are supplied schedules. Let u and v be half the sum and half the difference of the sites.
On a Fourier mode of the cell Laplacian with eigenvalue λ, each routing gives u the same eigenvalue λ. The internal link adds one to the difference operator. Mixing cancels incoming differences. Thus v sees 1 + λ under A and 5 under B. Equal mean histories and projected drives give identical u by induction.
!growth
: Figure 1. Difference amplitude measured as the norm of two consecutive values, with initial pair (0,1) and zero mean. On the 9³ grid, mode (1,0,0), s = 1/2, the two schedules use equal numbers of each routing. Samples are taken after complete four-step cycles.
### Order matters
Let T(x) have rows (x, −1) and (1, 0). Use a = 2 − s²(1 + λ) and b = 2 − 5s². Each step has determinant one. Direct multiplication gives traces (ab − 2)² − 2 for ABAB and (ab)² − (a + b)² + 2 for AABB, latest step on the left. Here they are −1.3990 and −2.1787. Only the second trace lies outside [−2,2]. Its larger multiplier has modulus 1.52149 per cycle.
# Why a smaller step is insufficient
## 05    /    A FORWARD-ONLY INSTABILITY THEOREM
An unstable order need not disappear when the individual updates approach the identity in phase. The dangerous word may simply get longer.
### Proposition and proof
Suppose two allowed steps on the difference mode have matrices A = T(a), B = T(b) as on the previous page. Let a and b be distinct and strictly between −2 and 2. Permit all forward schedules. Some finite word repeated periodically has exponential growth on an open set of initial histories.
First multiply the matrices using the inverse with rows (0, 1) and (−1, x). Their commutator has determinant one and
> tr ( A B A⁻¹ B⁻¹ ) = 2 + (a − b)².
No backward step is needed in the schedule. Each matrix is diagonalizable over the complex numbers with conjugate unit eigenvalues. Either a positive power is the identity, or two positive powers have phases arbitrarily close by partitioning the circle into short arcs. The positive differences of their exponents then give powers approaching the identity. Decrease the exponents by one to approximate the inverse.
The trace is continuous, so a product of positive powers still has trace above two. Its two real reciprocal eigenvalues include one greater than one. Only histories on the contracting line avoid growth. Finite prefixes are invertible, so a cyclic shift cannot remove the growing multiplier.
### Consequence and exception
For any fixed λ other than four the hypothesis survives arbitrarily small nonzero s. Equal blocks of length 2, 3, 6 and 13 already fail on the preceding mode at s = 1/2, 1/4, 1/8 and 1/16 respectively. Uniformly randomizing the phase of a periodic word gives a stationary ergodic example with the same instability.
The result does not determine which schedules occur. For a specified period, check its trace and every prefix. At trace ±2 only the scalar matrices ±I avoid a growing generalized solution for arbitrary initial pairs. For changing resolutions one also needs uniform bounds on conditioning, forcing and initial velocities.
# Finding an unstable word directly
## 06    /    A SECOND DERIVATION
How can we find a forward sequence without waiting for a phase to return? Track the squares and product of the last two values. They evolve linearly even though their relation to the wave is quadratic.
### An independent construction
Let the current and previous values be u and v. On the column (u², uv, v²) the step T(x) induces the matrix S(x) with rows
> (x², −2x, 1)       (x, −1, 0)       (1, 0, 0).
For the search only, assign equal probability to a and b independently at each position. Let K be the mean of S(a) and S(b), m their mean input and V the input variance. Its first row starts with m² + V. Expansion gives det K = 1 and
> det (I − K) = −2V < 0.
The characteristic polynomial tends to positive infinity, so K has a real eigenvalue r greater than one. For even n the remaining two eigenvalues contribute a nonnegative sum of powers if real. If complex, each has modulus 1/√r since their product is 1/r. Hence tr(Kⁿ) exceeds three once n is even and rⁿ exceeds five.
For a determinant-one product P, the induced quadratic action has trace (tr P)² − 1, by expanding the squares of its two rows. Independence makes the mean quadratic action Kⁿ. If every forward word had |tr P| ≤ 2 the mean trace could never exceed three.
### Choosing each next step
Start with this strictly larger expectation. For a fixed prefix, multiply its quadratic action on the left by K raised to the number of remaining places. Its trace is the average over all suffixes. At least one next letter retains or increases that average. Choose such a letter until no places remain. The resulting word grows when repeated.
For the spatially constant difference mode at s = 1/2, a = 7/4 and b = 3/4. The three-step word ABB has trace a(b² − 1) − 2b = −145/64. The general search needs only different real coefficients. The search distribution helps prove existence. It has no status as a measured switching process.
# How much dimension can a wave reveal?
## 07    /    DIMENSION FROM RESPONSES
A wave can reveal a hidden grid if we can prepare it at each site. A single averaged curve may fail to distinguish even two small finite graphs.
### Recovering a product without its coordinates
Following the determination criterion in §16.129, p. 1406, supply two consecutive histories, zero and a unit pulse at j, zero drive and complete one-step readings. The off-diagonal rows of the response give s² times the incident weights. Positive scale suffices. Shuffle all labels. On an axial product of cycles of length at least five, opposite neighbors share just the central site. Other pairs share one further square corner.
An arbitrary ordering and orientation of opposite pairs at one root now propagates by the squares. Count returns along axes. Integrate the steps on a tree, then check every remaining edge, uniqueness of all tuples and the size of the box. This proves the product up to translation and signed permutations. A distant added chord failed the degree test.
!grids
: Table 2. Blind cyclic products, period 13. Volume slope uses balls of radii 2 and 5. Heat slope is minus twice the logarithmic derivative of return probability at diffusion time 4. Both vary with the measurement scale.
### A stronger ambiguity
On a four by four torus compare row-or-column adjacency with the six signed steps along (1,0), (0,1) and (1,1). Each graph is regular of degree six. In either case any two distinct vertices share two neighbors. The adjacency matrix therefore squares to 4I + 2J with J all ones. Trace zero then fixes the same eigenvalue multiplicities. Heat traces and all ball counts agree. Yet the first graph has eight four-cliques and the second has none.
Symmetric weights and constant histories exist in each tested dimension. A rule selecting three requires information beyond these generic conditions.
# Ordered time and calibrated distance
## 08    /    CONTINUUM LIMITS
The book supplies an ordered structure for time. A length in meters and a duration in seconds still require a comparison with physical standards.
### What the lift retains
Section 10.85, (10.157–10.159v), pp. 947–53, sends the signs to 1 and i. Squaring recovers the sign. Continuing to the circle is additional. In the finite Riemann chart with complex address ζ and unit phase η the ordered pair on the three-sphere is
> (A, B) = η (ζ, 1) / √(1 + |ζ|²).
The Hopf data (2A conjugate(B), |A|² − |B|²) forget the common phase. The ordered pair recovers ζ by A/B and η by B/|B| when B is nonzero. Use the reciprocal chart otherwise. For the suspension, multiply the four real entries by √(1 − ν²) and append ν. At |ν| = 1 all pairs collapse. A separate record would be needed there. The 3 + (1 + 1) interpretation keeps its ordered roles and chirality condition. Five embedding coordinates do not imply five independent dimensions.
### What the step measures
For symmetric offsets r of weight w, dimensionless phase q = hk and physical clock interval τ, the Laplacian symbol sums w[1 − cos(q·r)] over both signs. If half the sum of w rrᵀ is mI, the small-wave speed is sh√m/τ. The principal positive phase obeys (1.48) and (12.90).
> 4 sin²(θ/2) = s²λ(q) ,      ω = θ/τ ,      0 ≤ θ ≤ π.
For m = 1 choose units with τ = sh. Put Q = Σ w(q·r)⁴/24 and y = s|q|/2 < 1. Taylor’s inequality bounds |q|² − λ between zero and Q. Integrating the derivative of arcsine gives the following bound for q nonzero.
> |ω − |k|| ≤ [ Q / |q| + s²|q|³ / (12√(1 − y²)) ] / h.
At fixed band and matched branches the phase error through time T is at most T times this bound. On the 18-link grid at mode (1,2,3), successive frequency errors are 1.5814, 0.3965, 0.0991 and 0.0248. Doubling resolution does not select a physical clock.
# Where spin two enters
## 09    /    REPRESENTATION AND CONSTRAINTS
A scalar wave and two tensor polarizations can obey the same dispersion relation. To tell them apart we need to know how directions are read and which changes of field are redundant.
### From records to a metric
A common scalar update commutes with relabeling, and so do thirteen identical copies. Orthogonal mixing of those copies preserves the summed action. This upstream test precedes gravitational admission in §1.20. With a supplied orthonormal frame, take three axial readings and two normalized face readings per pair. A spatial quadratic form H exists exactly when each face sum equals the two axial readings added together.
> b⁺ + b⁻ = bᵢ + bⱼ ,      Hᵢᵢ = bᵢ ,      Hᵢⱼ = (b⁺ − b⁻)/2.
Expansion on the two unit bisectors proves both directions. The three sums are independent. Check them before projecting. The time-time and three mixed entries need separate data or constraints.
### The extra equivalence
Adopt a flat chart of signature (−,+,+,+), commuting derivatives, symmetric metric variation H and the boundary-allowed shifts of (1.122). In Fourier variables the shifts are pξᵀ + ξpᵀ. Let p be the covector, η the background, v = Hηp and d the metric trace. In the parity-even, self-adjoint two-derivative metric ansatz use
> p²H ,    pvᵀ + vpᵀ ,    ppᵀd + η(pᵀηv) ,    ηp²d .
Insert a gradient shift off the cone. A transverse ξ makes the first two coefficients opposite. Its longitudinal part makes the next two adjacent sums vanish. This fixes the ratio 1, −1, 1, −1. The scale 1/2 matches the linearized Einstein tensor of §§1.27 and 2.31–32. The divergence vanishes by self-adjointness.
This derivation uses metric gauge equivalence. Native graph relabeling alone supplies neither the equivalence nor a physical action of continuous rotations.
# Helicity and the massless branch
## 10    /    PHYSICAL STATES
Counting components before removing redundancy can turn a choice of coordinates into a spurious particle. The rank changes on the light cone.
### Solution space at a fixed momentum
At nonzero p the gauge image has dimension four. The divergence of the trace reversal shifts by p²ξ. Away from the cone it can be set to zero and the vacuum equation then kills the field. On the cone the equation forces that divergence to vanish. Indeed its trace first gives zero contraction with p and its remaining symmetric product with p then vanishes.
!ranks
: Table 3. Ranks on ten symmetric components, from independent connection variation and the symbol test. The last column subtracts the gauge image from the vacuum kernel. At the origin only constant Fourier coefficients are counted.
At nonzero null momentum solve first for the temporal gauge parameter and then for the three spatial ones to set the time row to zero. The divergence condition forces a traceless transverse screen with two independent entries and positive squared norm. Rotating its orthonormal axes mixes the diagonal difference and twice the off-diagonal component by twice the angle. The circular combinations have helicities ±2. Four initial constraints on nonzero spatial modes coexist with only three independent time-row equations at fixed frequency, because the divergence relates those rows. See §§1.28–29.
### Two separate mass tests
The bare principal phase vanishes for λ = 0. A continuous family of linear corrections annihilating all gradient shifts near zero also vanishes there. Divide the shift at tp by t and take t to zero. Symmetric dyads span the tensor space. This excludes a constant term under those assumptions. A healthy simple pole also needs kinetic control.
Drop continuity and introduce a preferred slicing. Adding half a mass squared times the spatial transverse traceless projector still annihilates shifts and has zero divergence, yet moves the pole. At spatial magnitude four and mass three the frequency is five. This nonlocal example fails the independent massless-branch requirement of (1.165).
# From stress to a soft wave
## 11    /    NORMALIZATION AND A LIMIT WITH RECOIL
A low-frequency pole can be calculated in a particular matter model. That calculation identifies the assumptions a microscopic derivation would have to recover.
### Stress and conservation
With physical action and time coordinate ct, (1.362–363) use −2c times inverse-metric variation divided by √(−det g). The gravitational coefficient c³/(16πG) gives 8πG/c⁴ in the field equation. Varying the determinant adds the metric times the matter Lagrangian. Retain the half potential, the plus sign in (1.118) and one mixed contribution in (2.28). In the divergence, commuting scalar derivatives cancel the paired second derivatives, leaving Euler residuals times gradients in (2.33). Conservation applies to the total on shell.
In units c = ℏ = 1, the linear insertion is half the metric change contracted with stress. Under a gradient shift, integration by parts leaves a divergence and a surface term. Conserved stress with nonzero boundary flux can still contribute.
### New check of the conditional example in §1.33
Supply a canonically normalized scalar of mass four with a nonzero quartic contact vertex. Take all momenta outgoing, signature (−,+,+,+), soft momentum tk with k = (1,0,0,1), and 0 < t < 1 in fixed energy units. Use unit polarization with xx and yy components ±1/√2. Choose the other momenta in pairs
> (−5, ±3, 0, 0)       and       (5 − t/2, 0, ±√(9 − 5t), −t/2).
Each square is −16 and the total with tk is zero. On an external leg the stress insertion gives twice the polarization contraction of p with itself. The propagator denominator is 2t p·k, with p·k = 5, 5, −5, −5. The metric insertion contributes a half. The trace contact vanishes. Summing gives the five-leg amplitude divided by the hard amplitude and insertion coupling,
> (18 / (5t) − 1) / √2 .
This remainder is exact at this tree order. Native path composition alone fixes neither these external residues nor the summed remainder. A universal argument would need the asymptotic states, the Ward identity and nonzero exchange across the species in question.
# What the quantum model determines
## 12    /    A FINITE INTERACTION TEST
A free quantum wave specifies possible excitations. Even a known leading exchange can leave the probability of transfer at a later time undetermined.
### The recovered boundary
Field A14 in §3.12 supplies stationarity for the conditional handoff in §3.14. No separate field L14 proof was recovered. The Genesis result on p. 836 concerns quotients. A12 supplies the probability rule. Orthogonality checks its normalization.
In §3.54 choose positive frequency on the admitted background. Use a periodic box, two unit transverse traceless polarizations per nonzero retained momentum and symmetric Fock space. On finite number vectors the raising and lowering factors √(n + 1) and √n give commutator one. Canonical normalization gives mode coefficient 1/√(2ωV) in box volume V and normal-ordered energy Σ ωN. A zero-frequency oscillator needs separate treatment.
### New reduced experiment
In units c = ℏ = 1 with one fixed energy scale, take box side 2π, a plus wave of momentum (0,0,1) and two mass-one scalar modes at (1,0,0) and (1,0,1). Call the annihilators a, b and d respectively. In the first-order interaction Hamiltonian from (3.157) the two scalar gradient orderings cancel the half and the polarization contraction gives 1/√2. The resulting coefficient g includes the coupling and all three mode normalizations with one volume integral. Add a free real coefficient χ at the next order.
> H = N_{a} + √2 N_{b} + √3 N_{d} + g(d†ab + a†b†d) + χg²N_{a}N_{b} .
Here each N is the occupation of its indicated mode. The sums for b with d and a with d commute with H. Fix both to one. The resulting Hermitian two-state block, after subtracting its mean, squares to Ω²I.
> Ω² = g² + (1 + √2 − √3 + χg²)² / 4 .
Starting with one a and one b, exponentiation gives transfer probability g²sin²(Ωt)/Ω². At g = 0.2 and t = 2 it is 0.12931 or 0.12419 for χ = 0 or 2. These are detuned finite-time alternatives. Neither the truncation nor the added coefficient is selected by the native theory.
# What crosses the Time Shell
## 13    /    OBSERVATION, MEMORY AND FEEDBACK
A boundary can retain evidence of earlier interior motion. Ignoring that memory can give a wrong next reading even with the correct equation on the boundary.
Section 1.18, (1.67), projects the persistent boundary through ShellProj and applies ResRead at the stated Resolution. The local aggregate, scalar pullback and retained history in (1.64–65, 1.70) have different domains. One fixed linear observation C of the two-history state has a common closed update precisely when equal records give equal successors, including across allowed schedules.
### Exact elimination in a partition
Split the field into shell h and interior b. Write B = 2I − s²L in blocks and put zₙ = (bₙ, bₙ₋₁). Let P take its first block. Define Mₙ by rows (Bᵢᵢ, −I) and (I, 0) at step n. With known drives J,
> zₙ₊₁ = Mₙ zₙ + (Bᵢₛ hₙ + Jᵢ, 0)
> hₙ₊₁ = Bₛₛ hₙ − hₙ₋₁ + Bₛᵢ Pzₙ + Jₛ .
Iterating the first line transports the initial z by all later matrices and each input by the shorter product after its insertion. Substitution gives (2.9–10) for fixed blocks and an ordered memory for changing blocks. In the seven-site test it reproduces 40 steps within 5 × 10⁻¹⁵. Removing interior coupling produces error up to 1.2274.
With known drive, six consecutive endpoint samples recover the six history coordinates of the fixed three-site path. The center misses the antisymmetric mode at both times and sees four. Moving frames need additional transport. A translated average commuted at each instant but produced a band error of 0.1752 at step three.
### Feedback is another equation
Equation (1.72) redistributes matter plus GravCorr of the unknown continuity state. For a contraction on a complete invariant set, successive errors form a summable geometric series and two fixed points must coincide. The readout derivative in (1.79) includes the inverse of identity minus the state derivative. Dropping feedback changes the test derivative by 0.29877 in Frobenius norm. Existence alone does not imply iteration converges.
# Three views of a five-channel field
## 14    /    SHARP RECOVERY WITHIN ONE READOUT MODEL
The graph average hides routing. A measurement of the weights themselves can see it. The crucial question is whether the same unknown is held fixed across measurements.
### The recovered map
In (2.16–19, 2.54–63), pp. 207–09 and 223–25, fix the reference, phase lift, chromatic change and nonzero gain. Subtract the other contributions and divide by the gain. For channel covectors X and symmetric weight increment H the residual is XHXᵀ. In the square invertible case undo both factors and check admissibility and signature. With five channels and four independent rows each setting restricts a quadratic form to one hyperplane.
### New minimality proof
For two planes choose nonzero normals a and b. The symmetric increment abᵀ + baᵀ restricts to zero on each. It remains invisible at arbitrarily small magnitude inside the strictly positive weight domain. Conversely a homogeneous quadratic vanishing on one plane has that plane’s linear form as a factor, by taking it as a coordinate. Vanishing on a second distinct plane forces the second factor. A third distinct plane kills the remaining scalar multiple.
!planes
: Figure 2. Exact ranks of restrictions on the 15-dimensional symmetric space. The example uses X = [I | t e₀] with t = 0, 1, −1 successively. The endpoint rank requires a common unknown.
The constant, odd and second-difference parts of the three samples determine the upper block, mixed column and last diagonal. Test the entire field separately. A cubic term t(t² − 1) escapes every sample.
### Resolution limit
For orthonormal frames with normals along e₀, e₁ and e₀ + h e₁, a unit off-diagonal exchange has last response 2|h|/(1 + h²) and zero first responses. At h = 0.0001 inversion can amplify error by over 5,000. Full rank alone cannot specify detector accuracy.
# Testing the represented field
## 15    /    SOURCES AND CLASSICAL RECOVERY
Recovering a metric does not ensure it solves the gravitational equations. A static mass is a particularly useful test because a radiation-only reader can miss it entirely.
The correspondence in (2.83), p. 232, transports residuals on compatible charts with invertible anchor, selected connection, faithful operations and matched matter and boundary data. The converse requires membership in the represented image. Keep the action and boundary prescription in (2.91). If the coupling varies, (2.90) retains the gradients of both coupling and cosmological term.
### A sourced solution before projection
Use x⁰ = ct, κ = 8πG/c⁴, a constant background coupling and trace-reversed perturbation H in harmonic gauge. Equations (2.99–102) give the wave equation with source −2κT. Its divergence obeys a homogeneous wave equation for conserved T. Zero divergence and normal derivative initially and compatible boundary data preserve the gauge condition by uniqueness.
At non-null covector p a particular Fourier solution is H = 2κT/p². Add homogeneous data. At resonance use the causal time integral instead. The static periodic zero mode requires zero mean forcing and a chosen mean field.
> p = (0, 2, 0, 0) ,      κT₀₀ = A ,      h = A I / 4 .
Here A is a small cosine coefficient in normalized units, all other stresses vanish and h undoes trace reversal. The spatial transverse traceless part vanishes. Yet the tidal component R₀₁₀₁ equals A/2 at the cosine maximum. A pure coordinate shift cannot create that curvature. Adding a conserved mixed stress also tests the shift. This signed contrast is a periodic test, distinct from an isolated body.
### Boundary and source checks
For an isolated uniform ball the regular interior potential is −GM(3R² − r²)/(2R³) and the decaying exterior is −GM/r. Their values and derivatives match at radius R. The slow geodesic accelerates inward. This checks normalization and sign. Neither the static test nor the mixed linear solution derives a matter source or nonlinear backreaction from the links.
# A prediction that can be challenged
## 16    /    FROM A HIDDEN PREPARATION TO A SIGNED RESPONSE
An observation channel determines which predictions can differ. When the recorded means are identical, adding more measurements of the same kind cannot reveal the route.
### The null result
The paired construction on p. 5 gives equal means for every common projected input. Integrate against the same law of inputs, conditional noise and selection. The observation measures remain equal. Every size-α test has power at most α against the matched alternative. This applies to the mean channel only.
For example, in (2.16–19) let the within-pair differences of the covector columns at endpoints i and j be f and g. Matching minus mixing on that bond contributes the gain times w(fgᵀ + gfᵀ)/2. Identical columns at either end erase it. With gain 0.01, w = 1/3 and differences along x and y scaled by 1 + t² and 1 respectively, the spatially uniform shear gives a linear tidal component −1/600. This additional measurement uses supplied covectors. No field equation for that shear was assumed.
### A falsifiable instrument model
The locked synthetic protocol instead perturbs the two matching links on one axial bond by opposite amounts ±ε in both snapshots. Write d = eᵢ − eⱼ and D = ddᵀ. The perturbation couples the sum and difference channels by εD. Use zero means and the same half-difference v = ±eᵢ at both initial times. Compare mixing then matching against matching twice.
The first means coincide. The difference channel at the first step changes by −s²(4I − L)v. Subtract at the second step, using the same final routing, to get
> Δu₂ = s⁴ ε D(4I − L)v .
At the positive preparation the bracket gives −wd after applying D. Reading −dᵀΔu₂/2 gives ws⁴ε, exactly ε/48 for s = 1/2. Reversing the preparation reverses the result. Simultaneously reversing both microscopic labels and the perturbation leaves it unchanged. The orientation and preparation are extra information.
# Detection is easier than attribution
## 17    /    HELD-OUT NUMERICAL EXPERIMENT
The detector usually found the imposed imbalance. It also responded to a competing effect with no imbalance in the graph.
In order B+, A+, B−, A−, take the contrast (1, −1, −1, 1)/2 of the four second readings. It removes a common offset and separate preparation and routing biases. The contrast vector has unit norm. Independent Gaussian noise of standard deviation 0.001 per channel gives standard error 0.001/8 after 64 blocks. Reject for absolute standardized contrast above 2.57583.
!power
: Figure 3. Rejection fractions in 12,000 simulations per arm on each periodic grid. “Rival” adds a detector interaction with no graph defect. Many 95% intervals are narrower than a dot. The measurement appendix reports the intervals. The vertical guide marks 90% power.
The standardized mean is 8ε/(48 × 0.001). Summing both normal tails gives 90% power at |ε| = 0.02314. At 0.025 we measured 93.80–94.48%. Three individual intervals on the nine-cell side missed nominal values. All 24 arms passed the predeclared numerical check. Smooth fixed-wavelength preparation loses sensitivity under refinement.
### The rival
A detector term proportional to routing sign times preparation sign lies in the retained direction. At ε = 0.05, a separate preparation offset of 0.0078125 removes the remaining difference between raw four-channel means. The same covariance then gives the same full law. Independent calibration of that interaction or a second upstream readout is essential.
# What the historical evidence tests
## 18    /    REPRODUCTION AND THE LIMIT OF INFERENCE
A good return score is evidence about one comparison. It cannot tell us which information the decoder used or whether the original process could be run again.
### Two reports, three citations
The Persistent Recursive Topology report, §5 p. 6, gives returned correlation 0.9999839380 and RMS 0.0019193722. Nature §N.13, p. 32, attributes the numbers to that trial. The Recursive Continuity Pipeline report, pp. 1–2, gives correlation 0.9631099269 and mean squared error 0.08520533. Sections 10.22 and 30.16, pp. 860 and 1810, cite the same second trial.
The historical search recovered the reports. Neither full set of original aligned inputs, intermediate records, returned arrays and producing code was authenticated. The synthetic controls in the recovery appendix test the inference from scores. They do not reproduce an original trial.
### A separating test
Take any finite input with a recorded output. A decoder that recognizes a unique endpoint in a codebook and one that uses a stored copy of the input can both emit that output. All original scores agree. Change the endpoint while keeping the stored input fixed. The two decoders can now disagree. If two required inputs share an endpoint, the triangle inequality puts the worst reconstruction error at least halfway across their separation. These are logical alternatives, with no assertion about which decoder was used.
### Astronomical evidence
Equations (11.16–18), p. 1001, require a calibrated response and a noise-weighted comparison. Recalculated central 90% intervals for all twenty supplied marginal phase samples include zero. They are reused summaries from the same prior evidence. Multiplying them as independent likelihoods would discard correlations and the original selection assumptions. The two-step intervention does not specify emission, strain, propagation to a detector or a physical length scale.
# What would change the conclusion?
## 19    /    CONCLUSIONS AND SOURCE GUIDE
The strongest new result is a test of what an observation loses. A mean that exactly obeys its wave law can hide a growing internal mode. Supplying additional views can restore a constant weight increment, provided those views are informative and calibrated.
### Decisions for the next experiment
First specify the joint update process and its admissible schedules. For the paired test, strict alternation at s = 1/2 has a uniform hidden bound, whereas ABB already has trace −145/64 at spatial zero. This is a checkable choice of dynamics. It cannot be inferred from occupancy alone.
Next identify the measured clock, covectors, source and feedback, with error bounds. At a minimum, distinguish an oriented graph contrast from an interaction in the instrument. Until then the new response is a prediction of an intervention model. No distinct astronomical signal follows from this test.
The conditional helicity, bare dispersion, represented correspondence, stress normalization, conserved coupling with its restricted soft example, and matched classical recovery all retain their scope. A native rotation action, protection against all admitted corrections and a microscopic amplitude remain distinct derivations.
### Private references and reproducible appendices
: 1   aera — A Transduction Framework. Frozen r19 private reader, 3,516 pages. Section references in this paper use its physical pages. The source map records passage identities and block hashes.
: 2   Native GR API and ER Attachment, derivation lines 70–156, 166–256. Regular Completion, theorem lines 16–36, 47–162. The latter assumes a total metric representation. See the field and gravity appendices.
: 3   Science 01 challenge model, paired extension and benchmarks. See the foam, switching, dimension and independent challenge appendices for exact assumptions and checks.
: 4   Source recovery appendix, two trial reports and the archived phase evidence. The measurement appendix includes the locked protocol, all arms and uncertainty. Exact local paths, file digests and replay instructions accompany this paper.
