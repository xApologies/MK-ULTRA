# ER179 · Supplement to the common History test

The question is whether the original, ordered X record can be read with its witness. This supplement gives proofs and small counterexamples behind report pages 5–11. Each counterexample tests a specified loss of information. None asserts that two such evolutions actually occur at P1.

## 1. Distinguish a completed occurrence from its copies

Fix a single attained parent prefix and the X relation with its endpoint roles, depth, comparison and lifetime. Let $e_i$ be its i-th completed parent event. Use the parent's original position, where retained, to group evidence. Two roles in one joint event have one parent occurrence and two role records. Two uses of the same generator have two positions. No physical time coordinate is involved.

If cumulative histories are free words, an identity $H_{i-1}\,\Vert\,\Delta_i=H_i$ determines the increment by deleting the verified prefix. The same operation at the X restriction determines a local block only if this representation and these consecutive cuts are available. A block can include several internal effects. Concatenating cumulative snapshots would repeat old events. An equivalence class that forgets prefixes requires its own cancellation or witness rule.

Denote the X block by $\delta_i$. If the transaction is joint, retain the native internal path or its authorized comparison. The desired record is the concatenation of the blocks, with their boundaries and parent associations. Write $F$ for all positions with an X refresh, even where the final labels match their starting values. Let $S,D$ be actual changes of s and b₁. For a continuously admitted X at this depth, R34 gives $S\cup D\subseteq F$. Page 5 counts the distinct parent positions. Full recovery from a local observation also needs the effect at each of those positions.

For any read $V$ and a complete answer $A$ with undefinedness explicitly included, exact recovery is equivalent to

$$V(h)=V(h')\ \Longrightarrow\ A(h)=A(h').$$

This is the criterion in (17.6a–b) and §34.1738. It tests the set of admitted histories. A permitted read and an effective recovery procedure remain separate requirements. A richer parent could instead include X directly.

## 2. A compact certificate for order

Assume a common start and end and one record per affected relation per event. The records identify the affected roles. First align every u change across the two lists in order and verify the payloads. In the unrestricted comparison, u changes are shared separators. Additional witnessed common occurrences can serve that purpose as well. Compare the private portions between separators.

For $m$ changes at s and $n$ at b₁ in one gap, use S, D and J as on page 6. Here S, D are letters for single-sided effects and J is one event contributing on both sides. For every s entry i define $r_i$ as the number of prior b₁ changes and $j_i$ as the indicator of joint use of the next b₁ change. The necessary inequalities are

$$0\le r_i,\quad j_i\in\{0,1\},\quad r_i+j_i\le n,\quad r_i+j_i\le r_{i+1}.$$

The final inequality is imposed only where a next s entry exists. Starting with zero b₁ entries consumed, emit D until the count reaches $r_i$. Emit S when $j_i=0$. Otherwise emit J and increment the b₁ count. Finish the b₁ tail. This is the inverse to reading off ranks and joint flags. It works also for an empty side. Any observation that determines the full support word determines these data as functions of that word. This concerns information content, without a claim about the smallest encoding.

If an s update has a certified reference to the X prefix it consumed, that prefix can give $r_i$ by counting its b₁ changes. This requires an interpretable, complete prefix. A bare edge version with no correspondence to event roles need not do so. The joint contribution also needs evidence. No new prefix field or synchronization rule is inserted by this construction.

For a gap of lengths $m,n$, a word with j joint events contains $m-j$ letters S, $n-j$ letters D and j letters J. Its number of orderings is

$$\frac{(m+n-j)!}{(m-j)!(n-j)!j!}.$$

Sum over j and multiply over successive gaps. Shared changes where u also changes are already matched at the separators. Without a joint option the single-gap count becomes $\binom{m+n}{m}$. The free counts apply before restrictions from connected support, source and target states, applicable controls or internal path witnesses. A choice of one ordering does not prove it happened.

The enumeration in merge179.py checks all 121 possible local words of length zero through four on each side. It enumerates full parent support words up to length eight, stopping when either local length would exceed four. This avoids dropping legitimate serial alternatives merely because both local records were short. The calculation treats one event by its nonempty subset of the three affected roles. Other parent events are outside this count.

## 3. Arbitrary serial lengths in the conditional ER178 comparison

Use the archived R61 ordinal toy readout, with common k at the completed states. The four lower labels in order are $(a,b,c,d)=(s,t,b_0,b_1)$ in label notation. Hold b and c fixed. Allow only one changed s or b₁ label at a time, moving to a cyclic neighbor. The fixed value $k=\lfloor(c+b)/2\rfloor$ and $j=2k-b$ give a clipped line

$$(j,b+1)\ \leftrightarrow\ (j,b)\ \leftrightarrow\ (j+1,b)\ \leftrightarrow\ (j+1,b-1)$$

in $(a,d)$ coordinates. Delete out-of-range values. No wrap between 6 and 1 can satisfy these small coordinate ranges.

For a specified starting state and the lists of new a and d values, verify all ranges and the individual transitions. With no s change, there is at most one walk. Otherwise a must alternate between j and $j+1$. Every s crossing is on the middle edge, at $d=b$. If the initial d differs from b it must return to b before the first crossing. If the final d differs from b the last outward move must follow the final crossing. Check both partial excursions and remove them. The remaining d changes form excursions from b to $b+1$ or $b-1$ and back. No s crossing is possible at the outer endpoint.

Let $m$ count s crossings and let $\ell$ be the number of complete d excursions. Slot $h\in\{0,\ldots,m\}$ is the interval after exactly h crossings. The excursion through $b+1$ requires $a=j$, and the one through $b-1$ requires $a=j+1$. Each excursion therefore specifies the parity $\sigma_i$ of its slot relative to the starting a. For $\ell>0$, the earliest possible slots in order are

$$\alpha_1=\sigma_1,\qquad \alpha_{i+1}=\alpha_i+\mathbf 1_{\sigma_{i+1}\ne\sigma_i}.$$

Every valid placement is $h_i=\alpha_i+2z_i$ for nondecreasing nonnegative integers $z_i$. Indeed, successive slots must advance by at least the parity change and any additional advance is even. Conversely these choices place each excursion in a compatible slot in the correct order. The upper bound is $z_\ell\le\lfloor(m-\alpha_\ell)/2\rfloor$. Thus the number of walks is zero when $\alpha_\ell>m$, and otherwise equals

$$\binom{\ell+\lfloor(m-\alpha_\ell)/2\rfloor}{\ell}.$$

For no complete excursions the validated walk is unique. Ambiguity requires at least one full excursion and two crossings separating compatible slots. Hence the first serial ambiguity occurs at four local changes. Page 9 attains that bound.

## 4. If joint comparisons are allowed

In the same label test, each simultaneous pair of neighboring changes, one on each side, connects vertices at distance two on the line. There is exactly one compatible serial intermediate. A grouped endpoint comparison therefore expands uniquely into a serial label walk. Conversely any set of disjoint adjacent pairs of unlike moves on a serial walk can be grouped that way. This is a counting bijection for label comparisons. A native joint path remains one event with its own witness.

For a serial word $w$ define $P_i(z)$ to count groupings of the first i letters, with the exponent of z counting pairs grouped. With $P_0=P_1=1$,

$$P_i=P_{i-1}+\mathbf1_{w_{i-1}\ne w_i}\,zP_{i-2}.$$

Either the last letter is single or it joins the preceding unlike letter. The coefficient is an exact count and z is only a formal counting variable. No adjustable coefficient enters. For DSD, $P_3=1+2z$. Thus two parent events can appear as JD or DJ. Even knowing the number of parent events leaves a distinction. The script compares these counts with direct enumeration through nine local changes.

## 5. Inside a joint witness

The QMO joint-event definition retains $\Gamma_C$ on a connected operative support. If the two restrictions are supplied with the same path parameter $\lambda$, their ordered values give $(b_1(\lambda),s(\lambda))$ at every parameter. This is a projection of a witnessed path. It need not supply an additional relation field.

If each curve is known only up to independent increasing reparameterization, a constant u can hide their alignment. For $\lambda\in[0,1]$, compare $s(\lambda)=\lambda$ and $b_1(\lambda)=\lambda$ with $s(\lambda)=\lambda$ and $b_1(\lambda)=\lambda^2$. Both ordered local images agree under independent reparameterization. The two paired X curves differ at $s=1/2$. This example uses abstract coordinates only. An injective u curve with matching ranges and the required orientation would determine the alignment. More generally fix one admissible alignment h with $u_2\circ h=u_1$. Every other invertible alignment has the form $h\circ g$ where $u_1\circ g=u_1$. The requested answer must agree across the admissible choices.

## 6. Witness continuity accumulates over completed steps

Let $m$ be the original b₁ witness. The relevant question asks about m on this particular path. A whole-object identity test implies this answer if its comparison preserves the b₁ role and distinguishes the required witness classes there. Otherwise use the actual witness maps. Compare with the independent B receiver under (32.93) and the current X restriction of that same receiver. Every required composition must have matching intermediate data. The actual result of closure must be the one supplied to the next step.

At a prefix for which a later step leaves the complete permitted observation unchanged, every exact prefix decoder must return the same answer before and after the step. Thus a hidden witness failure defeats recovery at that prefix. An allowed change of representative within a certified class can satisfy the comparison. A separate accessible record of status could also change the observation. In the abstract two-mark example of §34.1741, two flips restore the initial mark while the first prefix fails. Report page 11 uses the stronger prefix test (30.15) because the question asks for preservation through closure.

All source ranges and the distinction between reviewed originals and these conditional deductions are indexed in ER179_sources.tsv and the main report.
