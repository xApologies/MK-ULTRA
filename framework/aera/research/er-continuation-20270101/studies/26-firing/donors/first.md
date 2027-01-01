# The first donor is enough to test an unchanged opening angle

**Decision.** In the prior angular comparison all four strong firings per round were constrained. It suffices here to constrain **one of the two initial donors**, with a free choice of which one at each round. On a segment of the certified resonance, four such readings rule out the growing cone. Twenty-two rule out all nearby variations, including ones that respect opposite-site equality. The longer result also holds for generic fixed reference laws. A fixed first donor identity, simultaneous exchange, or a presumed proportionality between affinity and bridge strength is unnecessary.

## 1. The timing hypothesis

Use the unforced homogeneous six-site D2 comparison of [the preceding instability proof](../prior/resonance.md), with the constant field and its drift removed. Normalize $X=H/h$, $R=r/u$ where h and u are the original strong field and bridge scales. The previous proof uses $\sqrt{3C}X$ instead. Write
$$
 0<x<1,\quad y=\nu u^2/I,\quad A=2/x+yx^2,\quad
 C=c_A^2h^2/I=(A-y-1-x)/9>0,\quad c_A^2u^2=1/3 .
$$
On the ring let $(DX)_j=X_j-X_{j+1}$, $g=DX$. Then
$$
 X^+=2X-X^--D^T(R^2g)/3,\qquad R^+=(A-yR^2-Cg^2)R-R^-.
$$
All powers are componentwise. At the reference $X_j=(-1)^n(2,-1,-1)_{(j-n)\bmod 3}$ and $R_j=(1,x,1)_{(j-n)\bmod 3}$. Form the chronological phases and the adjacent mismatch cosine
$$
 Z_j=X_j+i(X_j-2X_j^-)/\sqrt3,\qquad q_j=\cos(\arg Z_j-\arg Z_{j+1}).
$$
The reference gives $q_*=-1/2$. These functions are smooth in a neighborhood. This phase is a candidate for an **opening** observation. Identifying it with a physical transporter is an explicit additional hypothesis.

In the [saved record](../input/joint_history.csv) the two disjoint chains have initial loads $(8,5,5)$ in the direction of transfer, in units of $1/36$. Under isolated successive exchanges the relay has zero gap at the opening. The first positive movement is from 8 toward 5, across edge $j=n$ or $j=n+3$ modulo six, and moves the full difference $3/36$. In a nearby comparison assume the same eligibility pattern, common coupling and a full nonzero gap for the first exchange. The remaining transfers may change. Neither the stepping order nor eligibility follows from D2.

At a historical N.7b firing let f be the signed amount delivered divided by the signed gap at the instant of the exchange. Then $f=\kappa K$ with $K=(1+\sigma q_{\rm fire})/2$, $\sigma=\chi_i\chi_j\in\{-1,1\}$. On the negative cosine branch
$$
 q_{\rm fire}=-|2f/\kappa-1|.
$$
Assume the same coupling implements the reference full transfer at $q_*$. No numerical coupling is assigned. Whenever $f=1$, the firing cosine is fixed at $q_*$. If the first donor uses its opening cosine unchanged, that one reading has to equal $q_*$ each round. A flip of chirality signs cannot evade the absolute value. More generally
$$
 |q_{\rm open}-q_*|
 \le |q_{\rm open}-q_{\rm fire}|+2|f-1|/|\kappa| .
$$
For equal f the same reasoning works with a shared, possibly partial, reference fraction. A cutoff on LinkAct is a separate condition.

## 2. Exact derivatives of the donor readings

Move the two slices by their own reference shifts. Split variations into even and odd parts under shift by three, with signs $\epsilon=+1,-1$. On one triple take $P(a,b,c)=(\epsilon c,a,b)$, $D=1-P^T$, $M=\mathrm{diag}(-P,P)$, $r=\mathrm{diag}(1,x,1)$ and $g=\mathrm{diag}(3,0,-3)$ in the following matrix only. The derivative in each sector is
$$
 L=\begin{pmatrix}M^TJ&-(M^T)^2\\I&0\end{pmatrix},\qquad
 J=\begin{pmatrix}
 2I-D^Tr^2D/3&-2D^Tgr/3\\
 -2CrgD&\operatorname{diag}(1+x-2y,2/x-2yx^2,1+x-2y)
 \end{pmatrix}.
$$
In the even sector the third field coordinate equals minus the sum of the other two on each slice. This leaves dimensions ten and twelve. The angle derivative is proportional to $(X^-\delta X-X\delta X^-)/(X^2-XX^-+(X^-)^2)$ with denominator three at the reference. Take the first row N of
$$
 D\,\big(\operatorname{diag}(1,1,-2),\ 0,\ \operatorname{diag}(2,-1,-1)P^T,\ 0\big)
$$
in the corresponding coordinates. This gives the donor cosine derivative up to a common nonzero factor. The previous field is $-P^T$ times the previous moving-frame field. The sine of the relative phase is nonzero. Observing either donor at step k gives the row
$$
 \left(N_+L_+^k,\ e_k N_-L_-^k\right),\qquad e_k\in\{1,-1\}.
$$
Taking $j=n$ as the first choice absorbs any sign from the cyclic reindexing into $e_k$. Every sign sequence is allowed in the test.

## 3. Why 22 are sufficient and sharp for an arbitrary choice

[The exact certificate](check_donor.py) proves that all $2^{22}$ square observation matrices are nonsingular at the resonance section and generically. The two individual stacks of 10 even and 12 odd rows are also invertible there. Here are details of the algebra.

1. Set $x=49/50$ solely to work on the section of the preceding proof. The reduced characteristic polynomials are reciprocal. For $t=z+1/z$ form their monic trace polynomials $F_+(t,y)$ and $F_-(t,y)$ by dividing by the middle power of z and using $z^k+z^{-k}$. The certified odd and even traces obey $t_{\rm even}=t_{\rm odd}^2-2$. Consequently the exact y is a zero of the resultant in t of $F_+(t^2-2,y)$ and $F_-(t,y)$.
2. Clearing denominators and taking the primitive part gives an irreducible polynomial of degree 39 over the rationals. The checker confirms its sign crossing in the previous bracket. At the prime $2147483647$ it has a root $1681849730$ and all matrix denominators are units. These integers test an identity only. If any determinant vanished at the real root, that primitive polynomial would divide its cleared numerator and the modular determinant would vanish at the modular root.
3. Reversing all donor choices simply negates the odd columns. Fix the first choice and check $2^{21}$ remaining words. For each prefix the program eliminates the selected row from both candidate rows at every later time, interchanging columns as needed. Pivots are checked nonzero. Each reduced entry is a difference of two products of residues, within signed 64-bit range. The leaves check all final pivots. No optimization based on apparent physical symmetry of later marks is used.
4. Nonvanishing persists by continuity on a short segment of the resonance curve and shows that each rational determinant is nonzero generically. A finite union of exceptional polynomial zero sets cannot fill an open set. The proof gives no uniform conditioning estimate.

For each word the inverse function theorem gives a neighborhood where the all-reference readings force the exact reference state. Intersect the finitely many neighborhoods. The conclusion survives a state-dependent choice of first donor. For any 21-row prefix the derivative has rank 21 by extension to 22, so fixing those readings leaves a curve of distinct solutions. Its nonzero tangent has both parities, since neither single sector can be invisible for 21 cuts. The count is sharp for the stated observations alone. The finite record has only 17 rounds with predecessor data. It was not extended.

## 4. Four rounds suffice for the actual instability

On the resonance the odd multiplier is $\mu$ and the even multiplier is $\bar\mu^2$. The row N is nonzero on each eigenvector of its block by the preceding stack ranks. Restrict the four donor derivatives to the resonant four-real-dimensional plane. In conjugate coordinates, up to nonzero column factors, the rows for $k=0,1,2,3$ are
$$
 (e_k\mu^k,\ e_k\mu^{-k},\ \mu^{2k},\ \mu^{-2k}).
$$
The certificate verifies all 16 determinants by polynomial division. For a nonzero z the only possible roots have trace $t=z+z^{-1}$ equal to $0,\pm1,\pm2$ or satisfying $t^2\pm t-4=0$. None lies in the certified odd interval $0<t<1$. This argument does not require infinitely many returns or exact matching of a real eigenphase.

Thus the largest absolute donor deviation over four rounds is bounded below by a positive multiple of the size of the resonant component, uniformly over the 16 choices, for pure linear resonant inputs. The bound persists on the exact nonlinear outward cone of the earlier proof after reducing its aperture and radius. The nonresonant component contributes at most a constant times the aperture times the resonant size, and the four-step Taylor remainder is quadratic in size. The earlier local coordinate changes have invertible linear parts and uniform phase rotations, so both errors can be made smaller than half the linear bound. All constants here are comparison bounds, never inputs to the evolution.

**Operational consequence.** In each sufficiently small four-round segment of that cone at least one round has **both** candidate donor cosines separated from $q_*$ by order at least the disturbance size. Otherwise choose the closer donor at each time, contradicting the uniform bound. If full-gap transfer still occurs with the phase correspondence, even the earliest donor must change its relative angle between the opening read and firing in such a round. Waiting for a preceding transfer in the same round cannot explain this first change. The alternatives are independently varying transfer fraction, a different observable, an additional pre-firing operation or failure of admission. This is a necessary distinction. It does not prove that any such operation occurs, or that a recorded orientation is later read by LinkAct.

Sources at the [pinned revision](../sources.csv) are the ER–Time Shell D1–D2 report lines 236–265, GR QMO lines 63307–63319 and 66152–66276, and r19 Nature N.7a–c. The earlier 22 readings at a **fixed edge** are a different theorem. Here the observed address can switch every round.

## 5. Combining the two admission tests

Suppose [the comparison of strong centers](../admission/admission.md) applies on the same rounds. At each round require equality of the two opposite ratios and the one unchanged opening donor. The ratio equation can be written as $R_jR_{j+2}-R_{j+3}R_{j+5}=0$ for $j=n\bmod6$. Its derivative vanishes on the even sector. On the odd sector it is twice the sum of the first and third current amplitude variations.

**Eleven joint observations suffice, and ten do not.** Append eleven consecutive ratio rows to the eleven donor rows. The certificate eliminates those ratio rows first. It checks all $2^{11}=2048$ donor choices at the same algebraic root. The same nonvanishing and local inverse arguments apply. This gives exact rigidity on a common neighborhood for generic fixed laws and on a short segment of the resonance curve.

For ten rounds the ten ratio rows are independent on the odd sector and the ten donor rows are independent on the even sector. The joint rank is twenty. There is a two-dimensional smooth family of exact solutions to those twenty observation constraints through the reference. Its nonzero tangent directions must have an odd component, since a purely even variation with all ten donor readings fixed would vanish. This sharpness statement only concerns the indicated two measurements per round. It does not impose unverified native admission conditions on the comparison solutions.

If actual field or actual weight pairing is known for five consecutive cuts as in the admission note, evenness already follows at this resonance. On that paired sector the two donors have the same angular reading and the invertible ten-row even stack gives rigidity after ten rounds of the unchanged opening test. In contrast, paired evolution alone admits nonconstant paired solutions.
