# A whole family of closed Histories without selecting a preferred route

**Result.** Under the sign-reversing D2 comparison, every site amount and directed transfer can be recovered at every one of 18 updates by conditioning a path product on a single full circuit. This works for the entire projected path family and separately for its simple loops. The conditional calculation determines its own relative weights. Native admission of the paths and of the conditioning is a separate question.

Use the [flow calculation](../continuity/flows.md) and [phase transport](../transport/transport.md). An update is indexed by n. Let $j$ increase around the ring, $s=(j-n)\bmod 3$, and let M mean a backward move by one site, W mean retention. The next result concerns labeled fractions of the wave account.

## 1. A torus of observables over an ordered History

The field and strengths repeat on a six-site, six-update grid. The [continuous phase extension](../transport/transport.md) on its periodic cells yields a torus of observables. Write $u=j/6$ and $v=n/6$ modulo one. In the lifted record n continues to increase. A closed path of the readout is an ordered segment with the same projected endpoints. It never deletes past events. This distinction is required by r19 (32.380a–f) and the discussion immediately after (32.380f).

A return with six backward moves in 18 steps has coordinate turns $(-1,3)$, and the phase has degrees $(-2,-1)$. The pairing is $-1$. The matrix
$$
 B=\begin{pmatrix}-2&-1\\3&1\end{pmatrix},\qquad \det B=1,\qquad
 B\binom{-1}{3}=\binom{-1}{0}
$$
exhibits primitive integer coordinates. The first row is the phase class. The second is the primitive transverse class annihilating the returning path, with orientation fixed by determinant one. Thus the phase detects a single turn on the moving strand even though it records two turns around a static spatial ring. This is an explicit toroidal realization of the comparison. The physical path algebra need not identify the time periods or allow this torus. In particular this construction alone provides no embedding or Unit-String valuation in the native three-sphere.

## 2. Why the product law has no adjustable bias

The positive projected transitions are the two moves $0\to1,1\to2$ with weights $r,p$, and the three waits $0\to2,1\to0,2\to1$ with weights $w,v,q$ respectively. These five symbols now denote weights. One specific test uses the **measured fractions** leaving each residue from the wave account. This gives
$$
 r=3/5,\quad p=3/8,\quad w=2/5,\quad v=5/8,\quad q=1.
$$
The last value describes compulsory retention at residue 2. There is no new spatial edge at that site. These are the unique one-step conditional fractions if only the residue is used and there is no counterflow. Admitting these fractions as the primitive weights in (32.380e–f) would require a separate source identification. The proof also tests any supplied positive weights with the stated dependence.

Consider every allowed path with six M among 18 steps. Label each by the starting site and the ordered word. A path with $a$ moves from residue 0 has $6-a$ from 1. Balance of visits at the three residues and the total of twelve waits force the wait counts to be $(2,a+2,8-a)$. Hence the inherited product of (32.380f) has the form
$$
 A(P)=(wvq)^2(rv)^a(pq)^{6-a}.
$$
The wave fractions give $rv=pq=3/8$. Every such path then has the same product $(1/4)^2(3/8)^6$. A common factor disappears upon conditioning. No uniform path prior was inserted.

## 3. Count without choosing an identity schedule

Let $z$ mark a move and $t$ a step. The transition matrix and its determinant are
$$
 T(z)=\begin{pmatrix}0&rz&w\\v&0&pz\\0&q&0\end{pmatrix},\qquad
 \det(I-tT)=1-t^2 z(rv+pq)-t^3 wvq .
$$
The coefficient of $t^{18}z^6$ in $-t\,\partial_t\log\det(I-tT)$ equals the coefficient of $z^6$ in $\mathrm{tr}(T^{18})$, by expansion of the resolvent. It is
$$
 \frac{18}{8}{8\choose 6}(rv+pq)^6(wvq)^2
 =63(rv+pq)^6(wvq)^2 .
$$
Thus the count by $a=0,\ldots,6$ is $63{6\choose a}$ with three possible starting residues. Doubling for the two actual sites per residue gives **8,064 rooted paths**. A rooted path here has a designated initial site and update, even when its projection has an additional symmetry. The trace counts ordered words with these roots. It never divides a periodic word by an assumed orbit size.

The counts by starting residue are $1120,1792,1120$. To see the proportions without enumeration, rotate the word and its residue labels to the next step. This permutes the family. Reversing the sequence and replacing each residue $s$ by $2-s$ exchanges the two move types and sends $a$ to $6-a$. Thus the mean a is 3. The outgoing visit counts are $(a+2,8,8-a)$, averaging to $(5,8,5)$. The average counts for moves are $(3,3,0)$. Cyclic symmetry makes the corresponding fractions identical at every step. Antipodal symmetry divides each entry equally between its two sites. This proves the required incoming stock $(5,8,5)/36$ and the transfer $(3,3,0)/36$ at **each** step.

Equivalently start with those incoming stocks and condition the path product separately at each initial site on one circuit in 18 steps. There are $224(5,8,5)$ completions per site by residue. Every rooted path consequently carries $1/8064$ of the total content. The per-step fractions survive this block conditioning even though individual history-dependent choices can differ from repeated one-step conditioning.

## 4. Simple projected loops and a falsification test

A repeated projected vertex in a single word requires a separation of 6 or 12 steps. Six consecutive moves are impossible. Thus a repeated vertex occurs precisely when there are six consecutive waits, including across the root, by considering the complementary arc if necessary. For piecewise straight motion inside a time strip the separation of the paths at offsets six and twelve remains strictly between zero and six sites if it does so at the strip endpoints. This rules out interior intersections as well. The simple subfamily is invariant under both symmetries above, so the same marginal proof applies. Exhaustive integer enumeration gives **5,760 simple rooted paths**, $45{6\choose a}$ per reduced type before doubling, and $160(5,8,5)$ completions per site. This is a separate test if the carrier requires simple projected loops.

For either family suppose the five local weights are positive, depend only on the stated transitions and one conditions on the projected path family at each start with the observed initial stock. The only residual tilt is $R=rv/(pq)$. At a fixed starting site the derivative of the mean a with respect to $\log R$ is the variance of a, strictly positive because more than one a occurs. Taking the fixed positive mixture over starts preserves strict increase. The transfers demand a mean of exactly 3 over the block. Since $R=1$ achieves it, this is also **necessary**. For context-dependent primitive weights the check must use the actual ordered products and the admitted subset. The five-number test cannot be imposed on a finer law by fiat.

No unconditioned law on these residues alone forces every label to turn. For example, a full sequence of waits has positive product under the measured fractions. Repetition of a closed block on a periodic readout is possible on the comparison graph. For native repetition one needs continuation for the resulting full History after every block. The absence of a stationary distribution on finite append-only Histories is compatible with periodic observables.

See [check_paths.py](check_paths.py) for complete enumeration.
