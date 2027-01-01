# An exact unitary representation of the fixed ER recurrence

## What is being reconstructed

The force-free r19 equations (2.2–2.7) use a symmetric, nonnegative fixed ER network. Put $A=c_A^2L_{\rm ER}$ and $P=I-A/2$. The unforced field satisfies
$$
 q_{n+1}+q_{n-1}=2Pq_n .
$$
For a finite graph with the QMO U0 and U3 bounds, $2c_A^2D_*<4$. The off-diagonal entries $P_{ij}=c_A^2W_{ij}/2$ and the diagonal remainder $1-\sum_{j\ne i}P_{ij}$ are nonnegative. The diagonal is strictly positive. Symmetry gives the same row and column sums, equal to one. Self-weights cancel in A. P is derived from the recurrence and has no presumed equality to the primitive transition weights or the selected Unit-String kernel.

## Existence and how much is forced

Apply the standard reflection construction of [Higuchi, Segawa and Suzuki, Eq. (1.2)](https://arxiv.org/abs/1506.06457) to this P. Give each ordered pair with positive P an orthonormal basis state, including a hold for each vertex. Define
$$
 T|i\rangle=\sum_j\sqrt{P_{ij}}|i,j\rangle,\qquad
 S|i,j\rangle=|j,i\rangle,\qquad U=S(2TT^\dagger-I).
$$
The square roots implement the Euclidean isometry in this construction. They are not a new native amplitude rule. The supports for distinct starting vertices are disjoint, $T^\dagger T=I$, and $T^\dagger S T=P$ by symmetry. Both factors of U are unitary involutions. The reflection acts locally among records leaving one vertex, then S exchanges the two ends. One update therefore takes at most one graph hop.

For **every** input $\psi$ set $q_n=T^\dagger U^n\psi$. Direct multiplication gives
$$
 T^\dagger(U+U^\dagger)=2PT^\dagger .
$$
The recurrence follows. U preserves the full arc norm. The vertex observation by itself may discard norm. No incoming packet or extra history is selected by this formula.

For an initial vertex preparation $\psi=Tv$, $q_0=v$ and $q_1=Pv=q_{-1}$. For an arbitrary desired pair of initial readings on an eigenspace $Pv=pv$ with $|p|<1$, the inverse on the span of $Tv,STv$ has Gram matrix
$$
 G_p=\begin{pmatrix}1&p\\p&1\end{pmatrix}.
$$
For a unit v the coefficients are $G_p^{-1}(q_0,q_1)^T$ in scalar mode coordinates. The squared state norm is $2\,\mathrm{StepInv}/(1-p^2)$ for real modes by (2.7). Complex modes use the Hermitian form. At $p=1$ only the constant-in-time solution lifts this way. A bounded observation of a unitary cannot realize unbounded affine drift. U3 excludes $p=-1$.

The minimal realization is unique up to unitary equivalence **if** the vertex preparation is isometric, the observation is its adjoint, every prepared response satisfies the recurrence, and the first compression is P. Indeed all compressions $T^\dagger U^n T$ are then fixed by the recursion with initial pair I and P, including negative times by adjunction. They determine every inner product between $U^m Tv$ and $U^n Tw$. Matching generators of these spans therefore defines a well-defined isometry intertwining both evolutions. The unused orthogonal complement is unrestricted. The first compression is the symmetric initial-velocity choice. The recurrence alone does not require that choice.

For an N-site connected graph with nonzero speed and the strict band margin, each eigenvalue other than $p=1$ contributes two dimensions per eigenvector. The constant contributes one, giving $2N-1$ on the generated span. The [exact rational check](checks/check_fixed.py) uses r19 Figure 2.1's own 32-site example with the printed inputs. It checks all 160 directed records, their weighted inner product after a basis change and the 63-dimensional generated span. The example parameters were not applied to the six-site moving comparison.

## A second construction with a generator

On vertices and one orientation per undirected edge, use the weighted incidence matrix B with rows $c_A\sqrt{W_{ij}}(e_i-e_j)^T$. Define
$$
 D=\begin{pmatrix}0&B^\dagger\\B&0\end{pmatrix},
 \qquad K_{\rm step}=2\arcsin(D/2),\qquad U'=e^{-iK_{\rm step}} .
$$
Then $B^\dagger B=A$. By spectral calculus $U'+U'^\dagger=2I-D^2$, so its vertex component obeys exactly the same recurrence. Odd powers of D have zero vertex block, hence the one-step vertex compression is P. These two constructions agree on their generated subspaces by the uniqueness argument. They may differ on unused states.

With $\rho=\|D\|/2<1$, the power series of $2\arcsin(D/2)$ has nonnegative scalar coefficients summing to $\pi$ at unit argument. At incidence-graph distance r the lower powers vanish. The matrix entry is bounded by $\pi\rho^r$. This one-particle bound in hop distance does not establish summable many-body interactions on a growing graph. The generator has signed frequencies. No positive-energy vacuum, many-body tensor product, or physical time calibration is constructed.

## What a native source must still pass

The QMO distinguishes the adopted finite UV model (U0–U3) from a particular generator. Its actual generator, each allowed term, sector projectors and physical readout must satisfy the stated contracts. Here a mathematical representation exists on a fixed graph. Neither the directed records nor the incidence states have yet been identified with that constrained tensor product. A matrix logarithm alone cannot establish U2. No interaction, Fock commutator or scattering claim follows.

A direct reverse test for any proposed finite physical step U uses eigenphases $U|j\rangle=e^{-i\phi_j}|j\rangle$. A scalar mode observable $X_n=U^{-n}XU^n$ obeys the unforced r19 recurrence with eigenvalue $a=c_A^2\lambda$ exactly when
$$
 X_{jk}\ne0\quad\Longrightarrow\quad
 a=4\sin^2((\phi_j-\phi_k)/2).
$$
This is obtained by substitution of each matrix element. It is a test of the actual generator **and** the observable, distinct from representing a vertex amplitude. A candidate pair must supply two independently measurable physical responses, with the same dispersion and the requisite rotation laws, source residues, constraints and correspondence.
