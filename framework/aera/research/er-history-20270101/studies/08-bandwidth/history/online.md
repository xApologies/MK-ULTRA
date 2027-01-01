# Can the retained path product determine the signed transfers?

**Result.** On the tested six-cycle an exact conditional derivation gives move fractions $3/5,3/8,0$ and predicts the full signed transfer table **without using the wave storage or current as inputs**. It uses the projected motion and phase, a one-turn return class, covariance under reflected reversal and a consistency test between block and local weights. The last two requirements need independent support. The general Unit-String equations do not select them. The same calculation also shows which extra information changes the online prediction.

## 1. Premises and domains

R19 chapter 0032, (32.380a–f), lines 5026–5087, retains event order, normalizes admitted one-step weights and forms an inherited product on ordered words. QMO canonical lines 65871–65944 explicitly distinguish normalization of the entire word from repeated local normalization. The frame re-expression alone can give a physical self-loop. Neither formula identifies its events with spatial transfers. See also QMO 65677 and 66250–66262 for limits on symmetry and assembly.

For this comparison, require the following.

1. The observable fields are those of the earlier sign-reversing orbit. Site $j$ is taken modulo six, update depth $n$ increases and $s=(j-n)\bmod3$. In units of their positive amplitudes the field and bridge patterns are $(-1)^n(2,-1,-1)_s$ and $(1,x,1)_s$ for $0<x<1$. The phase read from successive fields is $Z_{j,n}=\exp[-i\pi(2j+n)/3]$. Use its short-arc extension on the six-site, six-update readout torus. A closed path with signed spatial and temporal turns $(a,b)$ therefore has phase degree $-2a-b$.
2. Test paths with one primitive spatial circuit, one phase turn of degree $-1$ and forward traversal in depth. Then $|a|=1$, $b>0$ and $-2a-b=-1$ force $(a,b)=(-1,3)$. Thus the block length is 18. This is a topological selection premise. The general Helicon definition does not require every moving strand to have these degrees.
3. Permit retention W or a single step M along the selected orientation, with no backtracking. Forbid a transfer across the zero-field-gap bond. This gate is consistent with the wave flux, which contains the field gap as a factor. The allowed moves are $0\to1,1\to2$ in the moving residue, and waits are $0\to2,1\to0,2\to1$. A wait does not require inserting a spatial self-edge. Assume the relevant events have positive mass and no other choices in the tested row. A primitive realization must supply these facts.
4. Suppose every retained event at this resolution has the same projected weights when the current residue agrees, and all indicated word continuations are admitted. For a finer event model this assumption requires a product-preserving projection, including all allowed successor fibers. The section on prefixes below gives a test for violations.

Write $z_s>0$ for the admitted one-step mass and let $r,p$ be the unknown probabilities of moving from residues 0 and 1 **after** one-step normalization. The move probabilities are $(r,p,0)$ and the wait probabilities $(1-r,1-p,1)$. The primitive edge products use the corresponding probabilities multiplied by $z_s$. These symbols represent quantities to be tested. No physical rate is chosen.

## 2. Three first returns determine the block

Start at residue 1. Every first return to that residue is one of three words. The weights in the final column are before conditioning.

| Word | Actions | Updates | Moves | Inherited product |
|---|---|---:|---:|---|
| A | WM | 2 | 1 | $\alpha=z_1z_0(1-p)r$ |
| B | MW | 2 | 1 | $\beta=z_1z_2p$ |
| C | WWW | 3 | 0 | $\gamma=z_1z_0z_2(1-p)(1-r)$ |

A full 18-step return has six moves, hence six A/B words and two C words. If $k$ of those six are A, the path has product $\alpha^k\beta^{6-k}\gamma^2$. At root 1 the number of such words is $28{6\choose k}$ since the two C positions are chosen from eight. If the readout loop must be simple it cannot repeat a site at an offset of six or twelve updates. Six consecutive moves are impossible, so a repeat is equivalent to six consecutive waits on a cyclic interval. This occurs exactly when the C words touch cyclically. An isolated C has at most one extra wait from each neighbor. Excluding eight adjacent choices replaces 28 by 20, independently of $k$. This proves the counts analytically for both return families.

The visit counts per residue are $(k+2,8,8-k)$ and the outgoing move counts are $(k,6-k,0)$. To count rooted words at any other residue, mark a visit there and rotate. Counting the inverse marked choice at residue 1 contributes a divisor of eight. The argument counts marked positions even for words with shorter periods. Thus at type k the total number of words rooted at s, or beginning with an M from s, equals the count at root 1 times the respective visit or move count divided by eight. The two choices of antipodal site merely replicate the construction.

Set $t=\alpha/(\alpha+\beta)$. At root 1 the binomial weights have mean $6t$ for k. Taking ratios of the weighted counts separately at each root gives the block-conditioned first-move probabilities
$$
 \boxed{\left(\frac{3t}{3t+1},\ \frac{3(1-t)}4,\ 0\right)} .
$$
The formula holds for the full family of 8,064 rooted words and the 5,760 simple ones. It requires no prior made uniform by hand.

## 3. What selects the two fractions?

**First-step consistency.** Require the first observable transition predicted by the entire admitted block from each root to equal the separately normalized local transition. This is weaker than equality of the full path laws. It gives
$$
 r=\frac{3t}{3t+1},\qquad p=\frac{3(1-t)}4 .
$$
Substitution into $t=\alpha/(\alpha+\beta)$ reduces to $3t(1-t)z_1(z_0-z_2)/4=0$. For both moves present, the exact extra condition is $z_0=z_2$. The intermediate mass $z_1$ can differ. This distinction matters whenever the allowed subset has been cut out of a larger kernel.

**Reflected reversal.** The map on events reverses the order and sends each residue to $2-s$. It sends A to B and C to C. On the wave, reflection $j\mapsto -1-j$ and slice reversal $n\mapsto -1-n$ negate the field and preserve the reflected bridge amplitude (bond $j$ maps to $-2-j$). The corresponding storage interval entering step n maps to the interval entering step $-n$. This induces the stated residue reflection on the transfer path. Require the projected path products to respect this symmetry on the tested return family. It suffices that the mean counts of A and B agree at root 1. This forces $t=1/2$. Full product symmetry follows as well because $\alpha=\beta$. A symmetry of the field need not be a symmetry of the primitive event weights or of a retained boundary. This is a comparison of two histories, never an erasure of their differences.

Together the two tests give
$$
 \boxed{r=3/5,\quad p=3/8,\quad z_0=z_2.}
$$
With reflected reversal alone the block first-move fractions still have these values but the local probabilities need not. For example the local correction from residual continuation masses may survive. With first-step consistency alone there is a continuum $0<t<1$. Its normalized transition matrix and invariant residue distribution are
$$
 T=\begin{pmatrix}0&r&1-r\\1-p&0&p\\0&1&0\end{pmatrix},\qquad
 \pi=\frac{1}{18}(6t+2,\ 8,\ 8-6t),\qquad \pi T=\pi .
$$
This distribution is unique since the positive graph is connected in both directions by paths. It applies to the periodic projection, with no stationary probability implied on growing event lists. At $t=1/2$ equal occupation of antipodal sites gives incoming fractions $(5,8,5)/36$. The moved fractions per site are $(3,3,0)/36$ toward the preceding site, so the signed forward bond currents are $(-3,0,-3)/36$. These agree with the independent D2 wave table. The symmetry can therefore be tested against the **predicted** stocks. If it fails, even exact knowledge of mean speed does not identify the distribution of motion across sites.

## 4. An indefinite statistical implication under the local law

Suppose the normalized rows apply unchanged to every reached history, without conditioning each path on closing in 18 steps. This is a substantive hypothesis. Each return to residue 1 restarts the same three-word law. Substituting the first-step consistency family into the normalized probabilities gives
$$
 (\Pr A,\Pr B,\Pr C)=(3t/4,\ 3(1-t)/4,\ 1/4).
$$
Successive return words are independent by factorization. The average duration is $9/4$ updates and the average number of moves is $3/4$. The phase advances by $1/6$ of a turn per M and retreats by $1/6$ per W. Thus A and B carry no net phase and C carries $-1/2$ turn. By the law of large numbers for bounded independent words, dividing by the total elapsed updates, one obtains almost surely
$$
 \lim_{N\to\infty}\frac{\text{unwrapped site displacement}}{N}=-\frac13,\qquad
 \lim_{N\to\infty}\frac{\text{unwrapped phase turns}}{N}=-\frac1{18}.
$$
Initial and unfinished return words contribute bounded endpoints. The result holds throughout the t family. It is a statement about continuation under one projected law. It neither forces a particular 18-step return nor proves nonlinear orbital stability. A sequence of waits has positive probability for any finite horizon in this local law.

## 5. An exact online rule when the block is separately required

At a retained prefix H use the **actual** admitted suffix mass $B(H)$, summing products over completions of the selected block. At a leaf take 1 for a valid return and zero otherwise. Then
$$
 B(H)=\sum_e A(e\mid H) B(H e),\qquad
 \Pr(e\mid H,\text{return})=\frac{A(e\mid H)B(H e)}{B(H)} .
$$
Require $B(H)>0$. Multiplication along the prefix cancels intermediate suffix masses, recovering precisely (32.380f) on the declared block. These weights can be calculated before each actual event when the law and horizon are known. This uses an independently chosen return condition. Its native status still needs to be established.

For $\alpha=\beta$ all complete products in this class are equal. Let $N(s,d,m)$ count valid suffixes with d steps and m moves remaining. At $d=0$ require $m=0$. Invalid counts return zero. For $d>0$,
$$
 N(s,d,m)=N(s-1\bmod3,d-1,m)+\mathbf1_{s<2}N(s+1,d-1,m-1).
$$
The second term divided by the total gives the next move probability. For simple loops, also track the leading and trailing wait lengths, rejecting any six consecutive waits including the join at the closing edge. No expected future outcome is read from a recorded trajectory.

**Memory of winding.** For the unrestricted return family the pair $(s,d)$ alone is insufficient. At depth 1 and site 2, arrival by M from site 3 gives next move probability $5/14$. Retention at site 2 by W gives $27/70$. The two paths now share the same site, field, phase, absolute depth and local orientation. The frequency $3/8$ is their aggregate. At residue 1 after a first return from 1 by MW the next move probability is $5/14$, whereas after WWW it is $3/7$. Under the repeatedly normalized local law it is $3/8$ in both cases.

Exactly five distinguishable residual move counts can be required at fixed site and depth when the start may vary. After n steps the lifted change of residue gives $2(6-m)\le n+s$ and $2m\le18-n+2-s$. Hence at most five integer m values are possible. At $n=12,j=3$ all $m=0,1,2,3,4$ occur and have disjoint future support. Any statistic determining the full remaining path law must distinguish them. If the starting **site** is fixed and known, the displacement already determines moves modulo six. The ambiguous values 0 and 6 moves used cannot both be viable because each segment containing six moves needs at least ten steps and the total is only 18. Thus that fixed initial label plus current site and depth suffice in this unrestricted family.

**Memory of actual order.** For simple loops, from site 0 prefixes MWWW and WWMW end at site 5 after four updates with one move. Their next move probabilities are $1/2$ and $2/5$. Even retaining the initial site and move count is insufficient here. At a later depth the two prefixes MWMWMWMWMWWWW and WWMWMWMWMWMWW from site 0 require opposite next actions with certainty. They have the same depth, endpoint and move count. This is a test of genuine History sensitivity under an independently imposed simplicity requirement.

[check_online.py](check_online.py) verifies all first-step identities, the prefix rules against exhaustive rooted enumeration, the examples, the projected stationary distribution and the survival-mass constraint. The input counts and probabilities are left symbolic until the conditional tests determine them.
