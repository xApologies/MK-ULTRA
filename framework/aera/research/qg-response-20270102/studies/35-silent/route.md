# Which neighbor would have to respond?

We use the equal-length, six-channel phase projection of [Study 34](../34-stress/silent_link.md). We test **one step in the same physical screen**. We derive two different requirements. Equal singular values with the side rows fixed leave the detector rotation unspecified. The full metric response in the specified screen fixes the rotation as well. A nominally isotropic response in axes rotated to fit the result is insufficient.

## 1. A moving label preserves the actual tensor direction

Let physical edge $j$ join $j,j+1$ modulo six. Use $m$ for the source cut and $n=m+1$ for the observation cut. Define the unit tensor row $b_{m,j}$ by the real and imaginary parts of $\exp[i\pi(Z_{m,j}+Z_{m,j+1})/3]$. For the recorded $Z_{m,j}=-m-2j\bmod 6$,
$$
Z_{n,j}-Z_{m,j-1}=-3\bmod6,\qquad b_{n,j}=b_{m,j-1}.
$$
Each endpoint direction reverses. The tensor product is unchanged. The **same role one edge forward** thus retains the physical tensor direction exactly. This holds for 102 edge comparisons. A fixed edge instead turns its tensor by $-2\pi/3$. This statement concerns the recorded phases under the specified embedding. The phase rule alone does not establish a physical screen.

Index the three opposite pairs in observation order L, R, O (left, right, zero gap). Their edge indices are $c-1,c,c+1$ modulo three, with $c=n\bmod3$. Opposite members give identical tensor directions. Set
$$
 B=\begin{pmatrix}-1/2&\sqrt3/2\\-1/2&-\sqrt3/2\\1&0\end{pmatrix},
\quad S=\begin{pmatrix}0&0&1\\1&0&0\\0&1&0\end{pmatrix},
\quad B_-=S^TB=B\,\mathrm{Rot}(-2\pi/3).
$$
$B$ is the observation array. $B_-$ is the previous array in the **same physical edge order**, including the input tensor basis. $S$ copies the preceding edge into its next neighbor, so $SB_-=B$. The role pattern advances in the positive index direction. The recorded positive continuity payments travel from $j+1$ to $j$, in the other direction. A rotation of labels does not amount to proof of a routed occurrence.

At the prospective silent edge $j$, the neighbor $j-1$ was the old silent edge. This is a shared-endpoint contact. A structural redirect keeping $j$ fixed would use $(j,j-1)\to(j,j+1)$. The new orientation is opposite to the recorded payment convention on that edge. The old zero debit supplies no witnessed transfer. A symmetric metric pair does not establish an allowed reverse directed occurrence. Require actual incidence, admission, time and orientation through any R2–R5 lift.

## 2. The exact inverse for both components

Let $D$ be the three rows of effective weight response to two independent unit impulses in the original input screen, including the mean over opposite copies. Divide out the same known common scale as in Study 34. With the other metric terms and readout fixed, the observed response is $H=2B^TD$. With $\mathbf 1=(1,1,1)^T$ and $P=I-\mathbf1\mathbf1^T/3$,
$$
 B^TB=(3/2)I,\quad BB^T=(3/2)P,\qquad
 H=k I_2\quad\Longleftrightarrow\quad D=(k/3)B+\mathbf1 v^T.
$$
Multiply the response by $B$ to prove the forward implication. The converse uses $B^T\mathbf1=0$. The vector $v$ belongs to the invisible common row. It is unrestricted by this observation alone. The required physical $k$ is fixed by the measured clock, units and represented impulse response $16\pi G_N\sin(\omega\tau)/\omega$ divided by the actual common factor. It is not assigned a value. The two-point experiment requires independently checked signs, source normalization and other metric terms.

If $D=K B_-$ for a linearized transfer of the three scalar source projections to weight changes, the exact criterion is
$$
\boxed{P K P=(k/3) S P.}
$$
This form uses source projections in **weight** units with the common factor removed. It also applies to the compression of a six-edge response which duplicates the input on opposite edges and averages the output copies. Non-unique extensions away from the source plane are allowed. The oriented difference
$$
K_{L,O}+K_{R,L}+K_{O,R}-K_{O,L}-K_{L,R}-K_{R,O}=k
$$
follows by taking the matrix inner product with $S-S^T$. Common rows and columns cancel. In particular a symmetric $K$ fails at nonzero response. For a homogeneous nearest-neighbor array $K=aI+bS+cS^T$ this simplifies to $a=c,\ b-a=k/3$. These are constraints on computed derivatives, not proposed parameters. A pure channel permutation with equal positive scale and a positive response must be $S$. On the plane the other two cycles have a nonzero angle, and the three transpositions have determinant minus one. A symmetric map on **signed amplitudes** need not be symmetric in these weight coordinates. The next calculation addresses that distinction.

The one-step D2 result is $D=\operatorname{diag}(1,x,x)B_-$, so the oriented difference vanishes. In particular the second response row in the physical screen is $\sqrt3(b_R-x b_O)$ with nonzero first component $-\sqrt3(1/2+x)$. It cannot be repaired by any change of the silent row alone. In the turned input convention of Study 34 the corresponding first component is $-\sqrt3(1-x)/2$. The formulas differ because one rotates the source. Their conclusions agree for $0<x<1$.

## 3. An obstruction even for a nonlocal positive drift

Retain the signed D2 identification $W=r^2$ and its conjugate source coupling, with a common positive scale stripped. Allow **any** incremental linear map $T$ from a signed bridge momentum kick to the next signed displacement on the same physical edges, subject to $q^TTq\ge0$ for all real $q$. This includes a positive inverse inertia and its compression to equal opposite copies. It is a one-step hypothesis, not a property imposed on a general ER history. With the earlier and later amplitude factors
$$
D_-=\operatorname{diag}(1,x,1),\qquad D_+=\operatorname{diag}(1,1,x),
\quad H=2B^T D_+ T D_- B_-,
$$
define $q=(-(1+x),x,x)^T$. It is in both input and output planes. In fact take
$$
p=\tfrac23 B^T (-(1+x),x,1)^T,\qquad
v=\tfrac23 B_-^T (-(1+x),1,x)^T.
$$
Then $D_+Bp=D_-B_-v=q$. A positive identity response would require
$$
0\le2q^T Tq=p^THv=k\,p^Tv=\tfrac{2k}3(1-2x-2x^2).
$$
Consequently for $k>0$ the test fails at
$$
\boxed{x>(\sqrt3-1)/2.}
$$
At equality it fails for strictly positive drift. No conclusion of success follows at smaller $x$. This is a strict sign obstruction. It does not use a fitted physical clock. Positive $k$ is appropriate for the unaliased first impulse at $0<\omega\tau<\pi$. At a general phase one must check its sign. The quadratic condition is on the immediate displacement, not on all passive systems with memory.

In the D2 background, $b=(1-x)[1+2/x-y(1+x)]>0$. Study 18 established instability for $x^3 y<1$. On the remaining side $x^3 y\ge1$ the inequalities imply $x^3+2x^2-x-1>0$ and hence $x>4/5$. For $0<x\le4/5$, substituting $x^3\le(4/5)x^2$ and $x^2\le(4/5)x$ bounds that polynomial by $(31/25)x-1\le-1/125$. Thus the obstruction covers the entire region left by this particular stability test. The argument assumes the same D2 background even when testing a different local response. If the background dynamics change, its stability must be reanalyzed.

## 4. Why a neighbor action alone does not close the problem

- An unweighted role shift $S$ preserves the tensor directions. Applied to a signed momentum kick with common drift and the two amplitude factors, it gives $D_+ S D_- B_-=\operatorname{diag}(1,1,x^2)B$. Hence the gains in this normalization are $1+2x^2$ and $3$. Equality fails for every genuine weak bridge.
- For one incoming row per output with no other paths, positive gain and the indicated signed variables, exact matching would require $D_+ T D_-=(k/3) S$ on that routing pattern. The weak path would need a relative signed displacement gain $1/x^2$ compared with the two strong paths. This is a required ratio, **not a law**. A general transfer can have interference or invisible terms, so the full test is the projected condition in §2.
- A readout through independently evolving covectors, chromatic stress, phase, a resolved memory variable or the complete continuity feedback can contribute outside this calculation. A changing physical screen requires the corresponding measured transport on both input and output. The exclusion cannot be extended to these cases by changing a basis after the fact.

The archived data contain no source-on experiments. See [the activation comparison](activation.md) for what can be decided about the missing input and [the checker](route_check.py) for exact matrix and data tests.
