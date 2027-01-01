# Recovering the two directions without assuming the class labels

## What information is used?

Fix the saved six-site itinerary (comparison 5). A row is one moving triple, with simultaneous crossings at different bonds counted separately. The matrix $F$ has 72 rows and 36 columns. Entry $F_{ei}=1$ if occurrence i moves in event e, and is zero otherwise. Each row sums to three. The original linked [occurrences](input/strand_history.csv) suffice to construct F. A full sequence of anonymous scalar totals does **not** specify F.

Give each occurrence one passively carried real value. Define $B_n$ as the six by 36 matrix of site membership before update n. Then $Fz$ gives crossing sums and $B_nz$ gives resident sums. These are linear diagnostics on a fixed itinerary. They are independent of any ER energy or spin interpretation. See the [exact calculation](checks/check_crossings.py).

## A two-dimensional kernel and an intrinsic triangle

On the saved record, exact rational elimination gives rank 34. Therefore all values invisible to every transfer sum form a real plane. Let W be any basis matrix of that kernel. The orthogonal projector in equal occurrence counting is
$$
 P=W(W^TW)^{-1}W^T .
$$
The 36 rows of P take just three distinct values, each twelve times. Their lengths squared are $1/18$ and the mutual dot products are $-1/36$, since $P^2=P=P^T$. Their normalized pairwise cosine is $-1/2$. This recovers an equilateral triangle up to axes and reflection. The clusters coincide with the old starting classes $t_i=\lfloor i/2\rfloor\bmod3$. Explicitly,
$$
 P_{ik}=(3\,{\bf1}_{t_i=t_k}-1)/36,\qquad
 \ker F=\{z_i=u_{t_i}\ :\ u_0+u_1+u_2=0\}.
$$
The formula also follows from the [balanced crossings](quadrature.md), inclusion of the two class contrasts and the rank. Conversely, even if the class names are hidden, the projector recovers the partition using the crossing memberships alone. A known successor supplies the later class shift $r=t+n\bmod3$. Orientation of that shift, physical spin and the identification of an occurrence across re-resolution are additional data.

| Rule | 1 | 2 | 3 | 4 | 5 saved | 6 | 7 |
|---|---:|---:|---:|---:|---:|---:|---:|
| rank F | 34 | 34 | 34 | 34 | 34 | 34 | 32 |
| kernel dimension | 2 | 2 | 2 | 2 | 2 | 2 | 4 |
| shortest full-rank window in updates | 9 | 9 | 11 | 9 | 9 | 9 | 13 |

The window count means attaining that rule's full recorded rank. All 18 cyclic starting positions give these same lengths. Rule 7 has six clusters of six. Its projected rows form two orthogonal triangles. The extra dimensions disappear when opposite copies are required to have equal values. The common kernel across all seven rules is exactly the plane above because they all contain it and rule 5 has dimension two. These seven comparisons are distinct routings of the same inventory, not independent physical experiments.

## Why this matters for feedback

Consider a linear perturbation $s+X_i v$ of a nonzero common amplitude s, where $v=(a,b)^T$ and the two columns of X are carried on the 36 occurrences. Require each moving triple's mean square to be unchanged **to first order** for every v. Differentiating gives $FX=0$. On the saved rule every row must therefore depend only on t and the three different rows sum to zero. Call the three-row matrix R. For **each** crossing the exact quadratic response is
$$
 \frac13\sum_{i\in e}(s+X_iv)^2=s^2+\frac13 v^T R^T R v .
$$
If the columns are orthonormal for the inherited equal-share mean square, $R^TR/3=I_2$ and $RR^T=3I_3-\mathbf1\mathbf1^T$. This is the same triangle, scaled by $\sqrt2$. Every crossing now has the same quadratic response. This normalization can always be used for coordinates on the plane. A physical identification with prescribed plus and cross units needs the corresponding energy inner product. The first-order condition alone does not calibrate that metric.

There is a useful exact classification. To leave every transfer total fixed, an additive **energy** change must have the form $u_t$ with zero sum. For amplitudes $f_t$ near a common $h>0$, this means $u_t=f_t^2-h^2$ and $\sum_t f_t^2=3h^2$. The positive square roots give a local two-parameter family. Across the resulting family every crossing samples the full angular norm even though individual members exchange partners. A single additive total cannot tell which member of the family was used.

## The crucial distinction between current and stock

Continuity implies $B_{n+1}z=B_nz$ whenever $Fz=0$. In fact the inventory in the transported class t at site j is
$$
 N_{j,t}(n)=2-{\bf1}_{t+j=2\bmod3}+{\bf1}_{j-n=1\bmod3}.
$$
Hence $(B_n z)_j=-u_{2-j}$ with indices taken modulo three. Two independent, **absolute** site comparisons suffice to reconstruct the plane on rule 5. Its image is static. A temporal difference erases both components. One absolute cut or its adjacent spatial differences is injective on the whole kernel on all seven rules. Thus a record fixing both every transfer and the site totals has no passive scalar change at all. A time-independent nonconstant offset by itself also fails the wave equation on a connected graph with positive weights, whose Laplacian has only constant zero modes.

This result distinguishes three claims. The moving sums can be identical. The tagged state or its site offsets can distinguish two changes. The existing occurrence scalars alone cannot keep all resident energy readings fixed and also carry that pair. This is a constraint on a precise passive representation. Dynamical internal degrees of freedom or a separately witnessed store would need a different test.

## A capacity obstruction even if values can be reassigned

The [modal calculation](energy.md) gives incoming energy in each class, in units of that class's own crossing energy, as $5/3+{\bf1}_{j-n=1\bmod3}$. A moving class sends exactly one such unit. At residue zero and current class $r=2$, only one occurrence is present and it departs. Its prescribed outgoing energy leaves $5/3-1=2/3$ to stay, with **no waiting occurrence of that class**. This happens 36 times per rule, twelve times for each transported class. It applies to a class with nonzero energy.

This last statement assumes a departure, a retained part and an arrival with the recorded move and wait identities, no interim borrowing or rerouting, and a classwise modal inventory supported entirely on those identities. Even arbitrary redistribution before departure cannot put positive retained content on an empty set. A local field storing energy during the update, a distinct within-event exchange or a redefinition of how modal energy is localized can evade this obstruction. The missing witness is the carrier of the retained part and its readout on the next slice. It is not an ambiguity in the factor $1/3$.
