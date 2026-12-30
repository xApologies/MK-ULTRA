# ER182 · Occurrence recovery and returning paths

This supplement follows the numbered pages of the ER182 report. The source index links each page to frozen r19 and the QMO. The symbols below describe tests on represented data. They prescribe no new physical variables or coefficients.

## 1. A comparison with a fixed source · pages 1–5

Keep the registered contact q and both origin tags. In the ER177 chart convention the filled lower roles s, t, b₀ and b₁ have labels a, b, c and d when those labels exist. The proposed X has lower order (b₁,s). Its reverse presentation has upper order (s,b₁). R01 alone supplies neither this mixed chart nor access to its History. Assume for the following tests that X is admitted over the interval and has a declared comparison across any change of depth or chart.

R34 attaches to a relation at least its two basin roles, ordered History and provenance. The chromatic lift E016 produces both ordered profiles with simultaneous History. Two different types of equality must be tested.

* **Value equality** compares the ordered pair in a fixed role convention.
* **Occurrence equality** compares the designated lower relation and its use, including the original occupant and the witnessed path to the version under test. A changed version can descend from the original instance. Its pre-state and post-state need not be identical.

On the label part let $\tau(d,a)=(a,d)$. On a finite word $w$ apply $\tau$ to each pair in place, obtaining $\tau_*w$. Then

$$
\tau_*^2 w=w,\qquad
\tau_*(w\,v)=(\tau_*w)(\tau_*v).
$$

Both statements follow coordinate by coordinate. A reversal of chronological order would reverse the two blocks in the second equation. The slot map alone has no such effect. The map has six fixed label pairs and exchanges the other thirty in fifteen pairs. Even on a diagonal, s and b₁ are distinct occurrences. A directed token with fixed source and target cannot acquire the reversed endpoints unless the endpoints coincide. Re-presenting the same lower row is a different operation from choosing a new directed token.

### What a successful witness recovery would prove

Let $W_X(h)$ collect the answer-relevant data of the actual restriction of an admitted completed operation to X. It includes its occurrence within the parent, the versions on both boundaries, component roles, stage witnesses and interfaces, and the restricted path or other evidence needed for the chosen question. These are comparison requirements. No particular storage format or synthetic identifier is imposed.

Let $L_-(h)$ denote the reverse presentation and accompanying History when assigned, $C$ the actual completion including re-resolution and closure, and $O_u$ the authorized post-closure observation. To avoid assuming that a reverse presentation evolves autonomously, form the view from the completed parent,

$$
V_u(h)=O_u\big(L_-(C(h))\big).
$$

Here the arguments stand for decorated records, including accessible witness references. An independently evolved local view can replace this expression only with an intertwining witness as in ER181. Use the actual comparison class $[W_X(h)]$ rather than identifying two uses by endpoint equality.

A decoder on attainable views exists precisely when

$$
V_u(h)=V_u(g) \ \Longrightarrow\ [W_X(h)]=[W_X(g)].
$$

Necessity follows by evaluating the decoder. Sufficiency follows by assigning to each attained view the common class of its preimages. The argument also works for individual questions and includes an undefined answer as its own value. An empty candidate family supplies no occurrence. Apply the test only after establishing existence and read authority.

A constructive sufficient case is an accessible raw parent with the X restriction, role map and compatible stage evidence. Locate the same parent lineage and original word position. If the two raw X histories share a certified prefix $H_X^-$ and $H_X^+=H_X^-\,\Delta_X$, delete that prefix to recover the unique increment. This uses cancellation of finite words. Verify coverage even for an empty increment. Resolve every relevant suboccurrence in that increment to its stage and the required interface evidence, retaining the ordered lower role identities under the slot swap. Check the target version and both occupant witnesses. This constructs the decoder, also when compatible pieces are read from different locations. A17B gives the raw projection if the original record accompanies its quotient. An arbitrary quotient of histories need not admit prefix cancellation or such a projection.

### What the native references supply

The complete (17.5) composite must contain stage witnesses and compatibility information. The joint-event rule retains the internal coordinated path. The retention requirement applies to the distinctions protected by the actual contract. The occurrence and stage binding must be shown on that record. A declared loss cannot certify preservation of the lost distinction. A refusal of local access need not imply loss in the parent.

In R09, reading a full Fusion source record differs from reading its subsequent route. With unreduced words the latter read distinguishes two different words and a nonempty loop from the empty word. In the archived verifier its route alphabet consists of identifiers stored as strings. Equality of strings at different positions need not identify the same use. R47 types a portal as $(id_p,x,\ell,y,h_p)$ with transaction identity and the History needed to separate same-endpoint transactions. The lookup from a route occurrence to the parent certificate, stage restrictions and original X role must still be supplied. The transport target $y$ is the actual selected output. Compare it explicitly to the re-resolved and closed states.

These observations give two compatible information patterns. Keeping a raw stage certificate beside the presentation suffices. Keeping that certificate only at the parent and authorizing a pair-only observation at u need not suffice. Both patterns can retain History upstairs. The contrast establishes a limit of inference from the structural lift alone. It does not assert two physically admitted realizations of P1.

## 2. The movement question · page 6

Fix an actual component path $\gamma$ and a common comparison of its b₁ values at the requested level. When values live in changing charts, use the admitted identifications first. Define $M(\gamma)$ by existence of two path points with unequal projected b₁ values. A return also requires equal extreme values. A claim that the same occupant returned additionally needs the identity witnesses.

For composable pieces with coincident intermediate value,

$$
M(\gamma\Vert\eta)=M(\gamma)\lor M(\eta).
$$

If either piece varies, so does the composite. If both are constant, their shared value makes the composite constant. Induction gives the stage-by-stage result for any finite number of pieces. Include a change at an interface as an actual witnessed step. For a joint event project the coordinated path, without imposing an order on components.

A total answer about motion can therefore survive even when a full path cannot be recovered. A class of joint paths supports this answer only when constancy has the same truth value for every permitted representative. If a path is quotiented by deleting retracings, check that requirement before evaluating $M$.

To establish an independent X refresh, require positive evidence for a write and for its independence under the actual dependency rule. At the comparison level an X-only write leaves s and b₁ fixed throughout. This necessary condition does not determine its cause. An induced write can leave those values fixed too. A parent can contain a returning motion and an additional independent write. Assess the two questions separately before classifying the parent.

### An independent check from the incident row

Suppose b₁u remains active and that every b₁ change of the tested kind must refresh that row under R34. Suppose also that the aligned increment records each such change faithfully, including internal ones if these are at issue. Then

$$
\text{b₁ change} \ \Longrightarrow\ \Delta_{b₁u}\ne\epsilon.
$$

A certified empty increment rules out a change in that scope by contraposition. A nonempty increment can also arise from u. A missing observation is compatible with either answer. If the row receives just one outer event for a joint path, look inside that event's witness before applying the test to internal motion. Apply the same argument at su for s if its coverage is established.

The finite checks distinguish the full record, a route position, an exact value trace and a missing observation. They also verify the implication on all 3,906 words of lengths zero through five with five diagnostic letters for b₁, u, joint activity, a separate row refresh and no entry. These are tests of the stated implication, independent of P1 admission.


## 3. What one hidden cut costs · page 7

Use the six positive integer labels of the R61 toy comparison. With $a=c=2$ and $b=4$, the common readout requires $\lfloor(2+d)/2\rfloor=3$, equivalent to $d\in\{4,5\}$. Each of n ordered entries is either T, which switches the current value, or E, a stipulated X-only write which keeps it. Fix the starting label at 4.

A complete sequence of post-entry labels determines all letters. At each entry choose T exactly when the label changes and E otherwise. The inverse works on every sequence in this two-value alphabet, so there is a bijection. It uses the known entry positions, including writes with unchanged labels.

For $n\ge1$ and final label 4, the $n-1$ interior positions vary freely. There are $2^{n-1}$ returning words including the quiet one. For any selected observation positions, let r be the number of hidden interior positions. Every consistent set of readings has exactly $2^r$ completions. If a 5 is observed, all completions moved. If all observations are 4, one completion has only E and the other $2^r-1$ moved. In particular TT and EE are indistinguishable after removal of the single interior cut. Their R34 role histories would distinguish them if accessible and complete.

If the three stages have entry counts $n_1,n_2,n_3$ and each boundary value is 4, the number of compatible words is

$$
2^{\,\sum_{i=1}^3\max(n_i-1,0)}.
$$

The choices in each stage are independent given their common endpoint. Empty stages contribute one possible word. The empty parent also has a single empty word. These counts apply to the stipulated alphabet. They are neither probabilities nor claims about the number of physical choices at P1.

## 4. Removing the chart names · page 8

At each matched cut use the three ER177 upper pairs $(a,b),(a,d),(c,b)$. With multiplicities, the multiset of first coordinates determines a as the unique value of multiplicity at least two. Removing two copies leaves c. The identical operation on second coordinates recovers b and then d. This recovers a label assignment even when the occurrence giving a repeated value is ambiguous.

### What changes when repeated pairs disappear

Consider the ordinary set of these same three pairs, with each repeated pair collected once. This is a conditional model of (30.44) when HistRead returns just those pairs and an assigned slice has exactly those contributions. If History, stage or chart tags are included, the full returned objects must be compared before deduplication.

* If $a=c$ and $b=d$, all pairs coincide. The 36 singleton sets determine all labels.
* If $a=c$ and $b\ne d$, a two-pair set has the same first coordinate twice. It cannot tell which second value is d. There are $6\binom{6}{2}=90$ such sets and two assignments per set.
* If $a\ne c$ and $b=d$, the transposed count is also 90 sets, each with two assignments. Here d is fixed by the common second coordinate.
* If $a\ne c$ and $b\ne d$, all three pairs are different. Their set retains the multiset and hence all four labels. There are $6^2\cdot5^2=900$ such sets.

Consequently there are 1,116 different sets from 1,296 assignments. Exactly 90 sets admit two answers for d. The common toy color restriction reduces the four set counts to 36, 15, 15 and 25. To see this, two unequal second coordinates giving the same truncated mean at fixed a must be consecutive, with the smaller plus a even. There are 15 choices. The first-coordinate comparison is symmetric. When both coordinates vary, take the central pair $(a,b)$. For even sum the alternatives are $c=a+1,d=b+1$ if both fit. This gives 13 choices in the first five labels. For odd sum the alternatives are $c=a-1,d=b-1$ if both fit, giving 12 choices in the last five. Thus the last case has 25 choices, yielding 91 sets from 121 assignments.

### Stability of the shared t role

Let $V_i$ be the set of second coordinates at cut i. For one fixed b, equality $\{b,d_i\}=\{b,d_j\}$ implies $d_i=d_j$. If one set is a singleton both are, with d equal to b. Otherwise each has the same unique member unequal to b. The converse is immediate. Hence, with certified stability of b, the sequence of sets determines the equality pattern of the d sequence without the value of b. The test still requires ordered coverage of the path at the level in question.

Without that stability, take $a=c=2$. One history has $b=4$ with d following 4,5,4. Another has $d=4$ with b following 4,5,4. The observed sets in both are successively $\{(2,4)\}$, $\{(2,4),(2,5)\}$ and $\{(2,4)\}$. This example concerns movement of t versus b₁. The independent-refresh comparison is the separate TT versus EE test of section 3.

## 5. Cyclic, finer and recursive comparisons · pages 9–10

In a diagnostic restriction of the R41 axes keep s fixed and let each entry be a positive b₁ step, a negative step, or E. Index the six labels cyclically. Successive differences modulo six are respectively 1, 5 and 0, so the ordered values and known entry positions determine the word. This argument fails if unobserved compound steps or other events with the same differences are added.

For n entries with equal numbers of positive and negative steps, choose the $2k$ non-E positions, then the k positive positions among them. The number with zero lifted displacement is

$$
Z_n=\sum_{k=0}^{\lfloor n/2\rfloor}\binom{n}{2k}\binom{2k}{k}.
$$

For label return use all nonnegative p and m with $p+m\le n$ and $p-m$ divisible by six. Sum $\binom np\binom{n-p}{m}$ over those choices. A missing interior cut at position j permits a positive and a negative step at j and j+1 in place of two E writes, agreeing elsewhere. This proves the sampling obstruction at every finite length admitting an interior cut.

For a continuous comparison, an interior arc followed by its reverse varies at the fine level while every sector value remains fixed. The counterexample is conditional on this geometry and path family. It works even with all sector readings. It does not require the path to be a legal P1 generator. If inverse transport is admitted, the composite action is the identity while a raw traversal word may be nonempty.

In the R71 comparison of coherent threads, two thread values differ exactly when one of their coordinates differs. Thus the thread path varies if and only if at least one projected path varies. To conclude absence of underlying variation requires joint separation of the relevant states, compatible projections and full path coverage. The initial and final threads alone can agree through every level on a nonconstant returning path.

## 6. Decision for the registered contact · pages 11–12

ER182 establishes conditional decoding and examples of failed decoding under specified information loss. The source audit identifies no P1 assignment resolving the particular X restriction, route position, stage evidence and original b₁ witness together at u. It establishes neither nonexistence nor a witnessed branch of admitted P1 lifts.

Apply (30.8–10) and (30.15) on the B and X restrictions to the original occupant and preserve b₀ as well. Check the marked address, shared null, origin tags, chirality, invariant residue, environment and Bandwidth. A return of displayed values alone supplies none of these comparisons. A completed append is eligible as evidence for a later connection only under the next source's input rule. The proposed ER183 is the specific lookup problem on page 12.

