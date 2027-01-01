# Which initial phases agree with a one-turn History?

**Result.** On the fixed uniform comparison of [the wave note](../sector/transfer.md), pure waves exist at every phase. All of them allow an exact 18-step all-moving flow decomposition. A further requirement selects only the three cyclic translations of the previous transfer table. Specifically, take the local fractions as transition weights, condition their products on one complete circuit, and require that conditioning to leave the site amounts and each signed transfer unchanged at every depth. This comparison is special to the declared projection and return class. The more general primitive weights in QMO are addressed in §5.

## 1. Coefficient-free variables

Use $s=j-n\bmod 3$. For the backward pure wave let $m_s$ be 36 times the fraction of total content moving out of a site, $c_s$ the corresponding incoming stock and $d_s=c_s-m_s$ the retention. The factor 36 just avoids denominators in the recovered pattern. It places no integrality requirement on a general wave. From the two incoming samples in [the phase derivation](../phase/phase.md) one has, with $|Y_0|=1$ and $\xi=e^{2\pi i/3}$,
$$
 m_s=2-2\Re(\xi^{s+1}Y_0),\qquad
 c_s=8-m_{s+1},\qquad d_s=2+m_{s-1}.
$$
In particular $0\le m_s\le4$, $\sum m_s=6$, $\sum m_s^2=18$ and $\sum_{s<t}m_sm_t=9$. The polynomial with these roots is
$$
 t^3-6t^2+9t-P,\qquad P=m_0m_1m_2\in[0,4].
$$
Indeed each $m_s(m_s-3)^2=P$ and $t(t-3)^2$ is at most 4 on $[0,4]$. The marked phases with $P=0$ have $\{m_s\}=\{0,3,3\}$. Equivalently $Y_0^3=1$. This leaves a cyclic translation and the already immaterial global field sign.

## 2. Existence alone does not select a phase

An 18-update path with one backward turn consists of six moves M and twelve waits W. In the moving triple M advances s by one, W decreases it by one. If $a_s$ counts moves from s, then $\sum a_s=6$. Balance around a closed path forces the wait counts $2+a_{s-1}$, and visits $8-a_{s+1}$. The numbers $m_s$ in §1 have exactly the roles of average move counts in a cyclically rooted path family.

For each s the word $(\mathrm{MW})^3\mathrm{WWW}(\mathrm{MW})^3\mathrm{WWW}$ starting there makes all six moves from s. Take its 18 cyclic starts at both antipodes, splitting that family's share equally. Mix the three resulting families with their **forced shares in this basis** $m_s/6$. This realizes the required move, wait and site fractions at every depth. A family with $m_s=0$ is absent. These are valid paths of the positive projected flow and the shared fractions sum to one. This existence proof makes no assertion about the products of primitive event weights.

## 3. The product measure gives an independent test

Use normalized move and wait weights $r_s=m_s/c_s$, $w_s=d_s/c_s$. Positive projected choices are all retained. A path product uses a factor $r_s$ or $w_s$ at every step. We test **all** words with six moves. This includes paths with repeated projected vertices. Write
$$
 R_s=r_s w_{s+1},\quad S=\sum R_s,\quad V=\prod w_s,\quad
 U=\prod r_s,\quad R=UV=\prod R_s.
$$
Let $T(z)$ have entries $r_s z$ at $s\to s+1$ and $w_s$ at $s\to s-1$. Direct expansion gives
$$
 \det(I-tT(z))=1-t^2zS-t^3(V+z^3U).
$$
Taking the coefficient of $t^{18}z^6$ in $-t\partial_t\log\det(I-tT)$ counts products over all roots in the reduced triple. This follows from the geometric series for the matrix inverse. The possible numbers of length-two factors, three-move factors and three-wait factors are $(6,0,2),(3,1,3),(0,2,4)$. Thus the total is
$$
 V^2 H,\qquad H=63S^6+360S^3R+45R^2.
$$
Equivalently the monomial of a word is $V^2\prod R_s^{a_s}$ by its wait counts. Doubling for the two antipodes cancels from probabilities. The global weighted mean of the move counts is therefore
$$
 b_s=R_s\partial_{R_s}\log H=(6-3D)R_s/S+D,\quad
 D=\frac{360\rho+90\rho^2}{63+360\rho+45\rho^2},\quad
 \rho=R/S^3 .
$$
At a vanishing weight the formula extends by continuity.

**Why this tests conditioning at each initial site.** The global rooted product law is invariant under cyclic shift of the root in the reduced trace. Its proportions of starts at each s are $(8-b_{s+1})/18$. Its conditional outgoing probabilities at s are $b_s/(8-b_{s+1})$. Conditioning on the initial site separately leaves these same conditional probabilities. Thus reproducing the supplied first-step fractions requires the distribution of starts of the global trace to be stationary for the local kernel. That kernel is irreducible because every wait has positive mass and the waits alone connect the residues. It has unique stationary distribution $c_s/18$, as direct substitution verifies. Hence $b=m$ is necessary. Conversely if $b=m$ then the starting distribution also matches, and cyclic shift plus antipodal symmetry gives the required amounts at all times. This avoids presuming a uniform initial site distribution.

## 4. The consistency equation fixes the phase

The polynomial in §1 implies
$$
 \prod c_s=200-P,\qquad \prod(2+m_s)=50+P,
 \qquad R_s=\frac{m_s(2+m_s)(8-m_s)}{200-P}=\frac{25m_s-P}{200-P}.
$$
Consequently
$$
 \rho=\frac{P(50+P)(200-P)}{27(50-P)^3},
 \qquad
 \boxed{b_s-m_s=(m_s-2)\frac{P-25D}{50-P}.}
$$
If $P>0$ then $0<D<6\rho$. The last inequality follows by cross multiplication of positive denominators. Hence
$$
 25D<\frac{25\cdot6\cdot54\cdot200}{27\cdot46^3}P<P .
$$
Since the three $m_s$ cannot all equal 2 by the sum of squares, the required equalities fail. For $P=0$, $D=0$ and every equality holds. This proves that, under the stated full-block comparison, **one residue must have zero transfer**. The departure fractions are $(3/5,3/8,0)$ up to cyclic order. The gate has now followed from this compatibility test instead of being imposed before counting paths. The stronger simple-loop restriction has been verified for the selected pattern separately. We do not apply the all-phase exclusion to that restricted family.

## 5. What happens if primitive acceptance varies?

QMO 65601–65660 and 65921–65945 distinguish a raw accepted mass from the row normalized after acceptance. Suppose these masses are $z_s>0$ and depend only on the residue. The block products now replace $R_s$ by $R'_s=z_s z_{s+1}R_s$ and V by $V'=z_0z_1z_2 V$. The trace reasoning still applies. A common z cancels. When $P=0$ the two positive $R_s$ must still agree after this replacement. With the zero at residue 2 this means $z_0=z_2$.

For $P>0$ there is a precise test of unequal survival. Write $D'$ for D computed with the primed weights. If the products reproduce the wave then
$$
 \frac{R'_s}{\sum R'_i}=\frac{m_s-D'}{6-3D'},\qquad
 0<D'<\min_s m_s .
$$
Define $f(r)=(360r+90r^2)/(63+360r+45r^2)$. The necessary scalar equation is
$$
 D'=f\left(\frac{\prod_s(m_s-D')}{(6-3D')^3}\right).
$$
It has a unique root in the stated interval. At zero the right side is positive and at the upper endpoint it is zero. The inner ratio decreases strictly by logarithmic differentiation and $\sum_s1/(m_s-d)>9/(6-3d)$ for unequal positive entries. The outer f is increasing by direct differentiation. Thus the actual admitted masses must satisfy
$$
 z_{s+2}\ \propto\ \frac{R_s}{m_s-D'}
$$
with one common factor across residues. This is also sufficient for the projected test by substitution. It is a check on independently supplied weights. It is **not** a license to invent acceptance rates. If the native masses do vary in this way, other phases can pass. If the primitive events depend on more History, the projected five- or six-weight tests must give way to actual path sums. Thus the original Bandwidth formalism alone does not select the phase.

[check_selection.py](check_selection.py) verifies the algebra, the extremal path construction and every coefficient of the weighted count by enumeration of all 55,692 reduced rooted six-move words before zero weights are removed.
