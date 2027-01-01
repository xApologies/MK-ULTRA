# The moving triple and the angular information it could carry

## One balanced triple per transfer

Use the six-site [site record](input/joint_history.csv), [linked occurrences](input/strand_history.csv) and [seven reversible comparisons](input/decisions.csv). An occurrence either moves from $j$ to $j-1$ or waits, with sites taken modulo six. Write $p=j-n\bmod3$ for the shifting **site** residue at step $n$. The earlier D4 comparison grants a different, occurrence-specific **class** $r=k+n\bmod3$, where $k$ is the starting offset. The old index $2k+b$ distinguishes opposite copies solely for replay. The native initialization and survival of the classes are separate questions.

On all seven routes the class counts at any one site are the rows of
$$
 N_{pr}=\begin{pmatrix}2&2&1\\3&2&3\\1&2&2\end{pmatrix}.
$$
Let $M_{j,r}$ be the outgoing count of class $r$ at the current step. Every class advances by one even on a wait. Accounting for the residents and arrivals at site j gives
$$
 N_{p-1,r+1}=N_{p,r}-M_{j,r}+M_{j+1,r}
$$
with class and residue indices modulo three. A site at $p=2$ sends nobody. Thus at $p=1$ the equation gives $(1,1,1)$ for the outgoing counts. At $p=0$ it gives the same triple. The conclusion needs the class inventory and advance rule, but no choice between the seven routes.

The [checker](checks/check_quadrature.py) replays all 648 decisions per route. Each route has 72 transfers of three occurrences over 18 updates, and 36 positive-strength link times with no crossing. The saved route is row 5. At update 2 the movement from site 2 to site 1 carries labels 12, 22 and 32 with source classes $(2,1,0)$ and receiving classes $(0,2,1)$ in that order. The three classes are distinct within the arrivals. Residents can share a class with new arrivals. The rule needs an arrival witness or an independent way to subtract the residents before interpreting an incoming triple.

## Which angles are sampled?

Let $\omega=\exp(2\pi i/3)$. Suppose the class cycle is represented by three doubled-angle nodes $\omega^r$. One may shift the origin of the three angles or reverse the convention. Multiplying all nodes at site j by $\omega^{-j}$ gives the earlier frame comparison
$$
 \omega^{r-j}=\omega^k Z_j(n)^{-2},\qquad
 Z_j(n)=\exp[-i(2j+n)\pi/3].
$$
The relative multiplier is $\omega$ on a wait and $\omega^2$ on a move. The class shift and change of site together account for this factor. A gradient across two sites requires both endpoint data in the same axes, with the corresponding slots matched. Merely using the same class number in differently rotated frames need not give a physical difference.

In contrast, the recorded phase Z by itself is shared by all three senders on a given transfer. It yields only one sampled direction at that event. Across all six sites the doubled directions $Z_j^2=\omega^p$ are balanced at each update. But the sources of the moving triples have only $p=0,1$. Their doubled-direction mean is $(1+\omega)/2\ne0$ even over the full period, including when weighted by the squared recorded gap. The blocked residue has zero gap and contributes no such weight. The balance in the first calculation comes specifically from the **simultaneous class triple**. No temporal average or six-site mean is required.

## The exact quadrature and its hypotheses

Test an angular edge difference whose only physical angular orders are $0,\pm 2$. In a common angular frame let
$$
 f(\theta)=s+\sqrt2[a\cos(2\theta)+b\sin(2\theta)],\qquad
 f_r=f(\theta_0+\pi r/3).
$$
Here $s,a,b$ are the three components of the difference, with the same units. The factor $\sqrt2$ makes each angular basis function have unit mean square on one half-turn. The samples are a **comparison**. Three equal continuity shares alone do not define three values of an angular gradient or three equal ER conductances.

Since $\sum_r\omega^{mr}=0$ for m not divisible by three, the constant term is the only term retained from the square, whose doubled-angle orders are $0,\pm1,\pm2$. Hence
$$
 \frac13\sum_{r=0}^2 f_r^2
 =\frac1\pi\int_0^\pi f(\theta)^2\,d\theta
 =s^2+a^2+b^2.
$$
The normalized weights are forced if one requires a weighted sum of the three individual squares to agree with that integral for every input. The constant input fixes the sum to one, and the scalar–angular cross terms force $\sum p_r\omega^r=0$. Thus $p_0=p_1=p_2=1/3$. In the saved count, normalizing three equal shares of $1/36$ by their total $1/12$ gives these same weights. Identifying share fractions with energy weights still needs an independent law. The 36 nonmoving link times supply no transfer quadrature. The saved zero gap there makes the factorized wave contribution zero, which does not test the response to a new gap.

For higher harmonics the conclusion can fail. The physical order six profile $\cos(6\theta)$ yields squared sample mean $\cos^2(6\theta_0)$ versus the integral mean $1/2$. The half-turn condition of r19 (1.22) alone therefore does not suffice. For the actual second-order profile, averaging the differences **before squaring** gives $s^2$, losing both angular contributions.

## A scalar feedback value and an indexed receipt

Set the angular origin to zero for the following formulas, absorbing its rotation into the coefficients. Write $u=(a+ib)/\sqrt2$. Then
$$
 f_r=s+u\omega^{-r}+\bar u\omega^r,\quad
 e_r=f_r^2,\quad
 E_0=\tfrac13\sum_r e_r=s^2+2|u|^2,\quad
 E_1=\tfrac13\sum_r\omega^r e_r=2su+\bar u^2 .
$$
These are squared gaps. Where a common edge energy scale is known and nonzero one can divide it out. The term $\bar u^2$ comes from the fourth physical harmonic folding onto the opposite second harmonic at these three angles. Under the pure receipt shift $e'_{r+1}=e_r$, $E'_0=E_0$ and $E'_1=\omega E_1$. The corresponding site-frame factor must be applied if the site changes. Continuous rotations do not in general act on both terms of $E_1$ by the same phase. Recovering the signed coefficients before testing spin avoids misinterpreting that alias.

A sole value $E_0$ contains no orientation in the angular plane. At fixed s the real Jacobian determinant for the map from $(\Re u,\Im u)$ to $(\Re E_1,\Im E_1)$ is $4(s^2-|u|^2)$. Thus an **indexed** squared-gap triple has two independent angular sensitivities at an active scalar background $s\ne0,u=0$. This remains true to first order when $E_0$ stays fixed by varying s, since its differential there forces $\delta s=0$. At a zero background all energy-only derivatives vanish.

With three independent signed samples, the sampling matrix P with columns $1,\sqrt2\cos(2\theta_r),\sqrt2\sin(2\theta_r)$ obeys $P^TP=3I$. The signed inverse is $P^T/3$. For squared samples the full Jacobian in $(s,a,b)$ is $2\operatorname{diag}(f_r)P$, invertible exactly when no sample vanishes. In a neighborhood of a known nonzero pure scalar, use the inherited common sign to recover $f_r=\operatorname{sgn}(s)\sqrt{e_r}$ and apply the signed inverse. Without an indexed, sign-resolved branch the square roots need not specify a unique field. Preservation through re-resolution would require the actual source, transported and receiving witnesses of r19 (32.148) and a closure retaining this information. The stored occurrence association does not certify an energy packet.

## Separate scalar feedback at each node

There is a distinction between averaging before imposing the bridge equation and requiring each slot separately to generate the very same nonlinear bridge trajectory. Consider the factorized profile $H_j(n,\theta_r)=q_j(n) f_r$ in aligned axes with constant coefficients, where $q_j$ is the recorded signed wave divided by $h>0$. In this paragraph $f_r$ denotes the amplitude multiplying q, so the edge difference is $(q_i-q_j)f_r$. At any high edge $(q_i-q_j)^2=9$. The separate scalar bridge equations D2, with the same retained amplitudes and parameters, require $f_r^2=h^2$ individually. Conversely, each sign choice gives the same squared gaps and solves the linear field equation on those bridges.

The eight signed triples therefore give two uniform states and six discrete nonuniform states. The latter have $s=\pm h/3$ and $a^2+b^2=8h^2/9$ by the inverse and the norm identity. These choices give no continuous two-parameter family. Preserving the original signed mean $s=h$ leaves only the all-positive triple. For every angle on a continuous circle, a continuous sign choice must be constant. The discrete alternatives are an effect of three samples.

**Source boundaries.** See frozen r19 (1.22–23), (1.130–131), (32.148), (32.183–196), GR QMO canonical lines 63307–63319, 63962–63982 and 65543–65559, and the exploratory ER–Time Shell checkpoint §7.1, D1–D2. These tests establish a possible calculation, conditional on the angular and energy meanings of the slots. The prior D4 and Helicon studies supply the comparison data and hypotheses. No new activation coefficient or physical transfer rule was selected.
