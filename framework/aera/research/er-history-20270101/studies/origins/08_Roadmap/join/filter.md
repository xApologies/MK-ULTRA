# What can survive the recovered ER quantum filter?

**Source.** The Git-tracked ER_Foam_Reverse_Quantum_Model_v0.1.0 files are in the gravity-and-er-foam collection, at the pinned paths in sources/retrieval.csv. Keys 4603–4605 give the model and inverse, 4608–4610 the meanings and 4613 the original validation. The seven arrays at 4595–4601 are preserved byte for byte. This is a separate calculation from the two historical trials cited on roadmap p. 7.

## 1. What the arrays establish

The six indices label seven operations, three binary adjacency coordinates, chirality and persistence. The source explicitly distinguishes the eight adjacency addresses from a physical three-dimensional lattice. Destabilization is absent at rest. The supplied real tensor has 224 entries and 192 nonzero entries. The ideal weights on that support are the products of the archived persistence weights $(1,1.02)$ and chirality weights $(1.05,0.95)$ for inherit and stabilize or $(1,1)$ for the four other constructive operations. No values have been fitted.

The ideal forward weights, rounded once to float32, give the stored tensor exactly. The source validation marks exact factorization false in real-valued comparison. The maximum absolute discrepancy is $4.7684\times10^{-8}$ before rounding. The filter applied to a uniform positive amplitude gives a maximum discrepancy about $1.14\times10^{-9}$ from the stored amplitude. Reverse division and normalization agree with the uniform state to $1.13\times10^{-9}$. These observations reconcile the word “exact” in the earlier prose with the stored-precision tests. The registered vector is explicitly a zero placeholder.

## 2. The coherent and discarded records

Let $D$ be the diagonal square-root filter on the 192 supported states. For a nonzero input, normalized filtering is $q\mapsto Dq/\|Dq\|$. If the full complex representative survives, division and normalization return its input ray. Any component removed by the closure projector on the larger 224-space cannot be recovered this way. A normalized filter is generally nonlinear.

Even on the support the stored diagonal alone is insufficient. Take the stored nonnegative amplitude and multiply it pointwise by $(-1)^x$ for one of the binary address indices. The diagonal is unchanged. The two pure states are orthogonal, since exactly half the weight occurs at each value of $x$. The projector onto the first state distinguishes the two with certainty. No rule using only the common diagonal can reproduce it. This tests the probability requirement in roadmap M3 directly.

## 3. Exact maximal coherent subspace for the displayed ideal weights

**New result.** On the constructive support, a subspace with constant normalization for every incident ray has complex dimension at most **96**. This bound can be attained while retaining the archived zero-phase uniform input and all eight address amplitudes independently. It refers to an isometry after a single common rescaling of the given filter. It is not a count of physical gravitational states.

Let $P$ project onto such a subspace. Polarization of the norm condition gives $PD^2P=\lambda P$. The multiplicities of $1000D^2$ in increasing order are

| Weight times 1000 | 950 | 969 | 1000 | 1020 | 1050 | 1071 |
|---|---:|---:|---:|---:|---:|---:|
| Count | 16 | 16 | 64 | 64 | 16 | 16 |

The form $D^2-\lambda I$ vanishes on the entire subspace. The dimension is bounded by the nullity plus the smaller of the positive and negative indices, since projection away from either strictly definite subspace must be injective. The table gives the maximum 96 for $1\le\lambda\le1.02$. Including the uniform input forces $\lambda=1.01$ by averaging. Requiring the image to be the identical subspace with $D$ acting as a scaled isometry there would lower the maximum to 64, since the positive operator restricted to an invariant such subspace would be scalar.

For the construction work separately at one address. The shifted form has positive and negative blocks $A,-B$ of size twelve each. Write the uniform vector as $(u,v)$ in that order. Then $\|A^{1/2}u\|=\|B^{1/2}v\|$. Choose any unitary $O$ carrying the former vector to the latter. The subspace
$$
\{(A^{-1/2}z,B^{-1/2}Oz) : z\in\mathbb C^{12}\}
$$
contains the uniform input and its entire form is zero. Take the same construction across the eight addresses. The replay uses a reflection to build one such $O$. The choice is not evidence of native selection.

A useful completion specifying what must be recorded is a two-outcome quantum operation with $K_1=D/\sqrt{1.071}$ and $K_0=(I-K_1^*K_1)^{1/2}$. The denominator is the smallest common normalization making the first operation a contraction. Their squared operators sum to identity. On the constructed subspace their outcome probabilities are $1010/1071$ and $61/1071$ independently of the input. Each branch divided by the square root of its probability is an isometry there, so retaining the outcome and coherent output allows exact recovery by the corresponding inverse on its image. The operation is a mathematical realization, not an observed instrument. These numbers concern the printed ideal filter, not an empirical forecast.

A complete implementation must still supply a native operator preserving the intended input sector and a readable evolution that intertwines it, along with the physical interactions. The diagonal file, the proposed parent Hamiltonian in 4603, U1 dimension bounds and the formal common ancestry of qft-gr-bridge_352 do not jointly establish this. See reverse/reverse.md for a probability comparison and a nonzero gravitational target.

**Replay.** Run check_filter.py. The dimension bound and construction use exact finite-dimensional algebra. The archived byte comparison and the constructed orthonormal basis check use NumPy at the precisions indicated.
