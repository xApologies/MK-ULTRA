# ER180 · Proofs and limits of the History read

This supplement distinguishes an operation at $s$ from a complete parent transaction containing it. The report takes the parent boundary as the default cut. If the relevant operation is a proper internal step, the same tests must be made at its own interface. The two prior records can differ.

## 1. Three claims about an input

Fix an admitted comparison, a particular parent occurrence $p$, an X key with the roles $(b_1,s)$, a depth and a declared lifetime. Write $R_X^-(p)$ for the actual current record before $p$. Let $U_X(p)$ list the X inputs actually used by the specified part of $p$, with their versions and roles. Empty, unavailable, ambiguous and rejected are different conclusions. A reader lacking evidence cannot infer that the list is empty.

* **State inclusion.** If the whole source contains or resolves $R_X^-(p)$, the actual-predecessor obligation of (31.34) rules out silently substituting another source. Under (34.1042) the previous output pair is passed forward. Matching the ledger to the X row is a separate hypothesis.
* **Necessary information.** Let $G$ be the decision required at the relevant stage, including definedness. Separate the candidate filter, the selected action, the completion predicate and the completed record. Each can require different information.
* **Use as a premise.** An actual use needs a typed instance and evidence of that input. A historical version might be consulted as well as the current one. If the rule and its instance certify exactly one X input and bind it to the live predecessor, then $U_X(p)=(R_X^-(p))$. The general rule for retaining used premises does not give this equality.

For the second claim let $V$ omit the candidate X data and keep the other effective decision inputs. On the attained domain, $G$ factors through $V$ exactly when it is constant on each fiber of $V$, counting an undefined decision separately. This follows by assigning each view the answer of any one of its preimages. A legal implementation additionally needs the authority and computation. If the remaining inputs already determine X, a factorization does not show that the actual implementation avoided consulting X.

In particular, at fixed other inputs the coarsest information needed to answer $G$ is the class of versions giving the same required decision. A single disagreement proves some dependence if the sole varying input is X. For exact version information to be necessary, every distinguishable version in that comparison must be separated. A literal read of a particular storage location does not follow from this argument.

For a fixed proposed action $a$, (8.3) asks whether $H\star a$ is in the available word family. Consider two attained inputs with the same candidates and Bandwidth family. If the test differs for the two histories, availability is sensitive to some distinction in those histories. If the same extension is admitted and selected in both, an operation can carry forward a different X prefix on each branch while the decision is the same. Neither alternative selects a physical rule at P1.

Even with identical input and output, a read of X to check a precondition that happens to pass can be indistinguishable from simply forwarding X to the writer. The executable diagnostic compares these possible descriptions after forgetting the use certificate. A missing premise is resolved by the actual rule or witness, never by comparing the outputs alone.

## 2. A sufficient read from a successful composite

The following is a conditional use of r19 (10.141–142), (12.390), (12.394), (17.9a–b), (34.1788–89) and A17B.

1. Fix the parent lineage, the original position of $p$ and its internal role. Resolve the R47 token to that occurrence. A second use of an edge type has a different position.
2. Check the actual source, required controls, D6 premise, D7 instance and D8 interface. Follow every cited X version, scope, role and authority. Compare against the live $R_X^-$ only where the rule requires that version.
3. Distinguish effects during transport, re-resolution and closure. A post-transport displacement at $b_1$ caused by a later repair does not by itself put that displacement into the selected lift. A typed coordinated witness on connected support must distinguish a native joint event from a serial composite.
4. Verify the actual target, closed successor, X update and History append. Check that closure retained the necessary stage records or a recoverable equivalent. In the raw archive $(d,q(d))$ of A17B the projection to $d$ is sufficient if $d$ contains those records. An archive of the endpoint alone does not acquire extra detail by pairing it with a quotient.
5. Show that the authorized observation at $u$ resolves these records on the relevant History class. If it does, project to the X premises and the active roles of the very same transaction. This constructs the answer even for a constant visible label stream.

For preservation, follow the original $b_1$ identity witness through each required prefix. Verify its agreement with both B and X, plus the independent $b_0$ occupant, the marked address $u$, the null tags, chirality and residue. A trajectory in the same basin does not discharge these obligations. An address can persist through a change of occupant.

If instead a reduced observation is proposed, use the exact test from L24

$$
O_u(h)=O_u(h')\quad\Longrightarrow\quad T(h)=T(h').
$$

The answer $T$ includes definedness, actual version use, role effects and joint status. Include the protected identity chain in $T$ when that is claimed too. A pair with different answers invalidates the reduced read only if both histories are in the domain being tested. None of the illustrative pairs below proves that both members occur at P1.

## 3. Framing and reversibility of an append

Let $W$ be a free word of X effects, with the prior and current states on the same key. If $W=P\Vert\Delta$ and the final block $\Delta$ is known, right cancellation gives exactly one $P$. If the block is unknown, its start is unique exactly when all admissible decompositions have the same cut. For example, a suffix-free family of distinct final block words suffices. Any two suffixes of a fixed word are ordered by length, so the shorter would otherwise be a suffix of the longer.

If $P\Vert v\Vert w$ can be cut as $(P,vw)$ or $(Pv,w)$ for a nonempty $v$, the flat word alone leaves the prior prefix open. This issue is independent of the number of bits stored for the endpoint. Recovery of the prefix still needs a starting snapshot and a faithful evaluation rule, or an independent premise lookup, to recover the whole prior relation. An identity quotient, a retired key or opaque replacement cannot be treated as a raw word.

In the page 8 comparison, let $L$ be the s excursion and $D$ the $b_1$ excursion. Permit only the parent blocks $L,LD,DL$. For $m\geq1$ the word $(LD)^{m-1}L$ admits exactly $m$ parses. Each D goes to the L immediately to its left or right. A right assignment followed by a left assignment would create the excluded block DLD. Hence all left assignments precede all right assignments. The switch has $m$ possible locations. Each selects a different unique solo L. The ordered movement word and all parent boundary labels remain the same. This is a statement about block membership. A serial realization of LD does not prove nonfactorization. The script checks all parses through $m=14$.

## 4. Reconstruction with and without X-only refreshes

Restrict to a certified interval. Parent positions with an X effect give one block each. More than one internal write is retained inside the corresponding block. A change at either endpoint of a live X triggers an X update. Count one appearance for each active role at a block, even if the role moves several times inside. Include label-preserving activity if that is the question. All counts must use that same definition. A count of distinct labels, a count of raw inner writes and a count of completed parent blocks are generally different.

Use S for s only, D for $b_1$ only, J for both and E for an X refresh with neither role active at the chosen level. Role J is an observation of shared membership. Requiring a native joint path is an additional question.

For the $i$th block carrying s let $k_i$ count preceding X blocks and $r_i$ preceding active $b_1$ blocks. Append the terminal cut $(k_{m+1},r_{m+1})=(K,n)$ after the $m$ occurrences of s. The ranks are ordinary finite cardinalities. They are neither clock times nor proposed physical fields. Compute them only from admitted complete records.

### No E

Counting the union of earlier s and $b_1$ positions yields $C_i=i-1+r_i-k_i$ shared blocks before cut $i$. Its first difference is

$$
j_i=C_{i+1}-C_i
=r_{i+1}-r_i-(k_{i+1}-k_i-1).
$$

The interval between cuts contains exactly one s block. Hence $j_i$ is its shared-membership indicator. All positions outside the given s slots must be D. Conversely, require valid increasing positions $0\le k_1<\cdots<k_m<K$, $r_1=k_1$ and each $j_i\in\{0,1\}$ for integral counts. Fill each s position as indicated and all remaining slots by D. Induction verifies every rank and the terminal count. When $m=0$, the only word is $D^K$ if $n=K$.

Without the $r_i$, the positions and total $n$ force only $m+n-K$ shared slots. Every choice of that many of the $m$ s slots works if unrestricted. Thus the number of role words is $\binom m{m+n-K}$, interpreted as zero for infeasible counts.

### E permitted

Let $g_i=k_{i+1}-k_i-1$ and $h_i=r_{i+1}-r_i$. The $g_i$ slots after the s block and before the next cut contain D or E. If $e_i$ of them are E, then $j_i=h_i-g_i+e_i$. When $e_i$ is unknown there are $\binom{g_i+1}{h_i}$ ways to assign the $b_1$ changes across all slots of this interval. Of these, $\binom{g_i}{h_i-1}$ put $b_1$ in the s block and $\binom{g_i}{h_i}$ omit it. These numbers count possibilities and carry no probability interpretation.

The initial $k_1$ positions contain D or E with exactly $r_1$ D entries. For a feasible view the number of full words is therefore

$$
N=\binom{k_1}{r_1}\prod_{i=1}^m \binom{g_i+1}{h_i}.
$$

For $m=0$ the initial cut is the terminal one and the formula gives $\binom K n$. Invalid positions, decreasing counts and counts outside capacity are rejected. For valid inputs in this unrestricted comparison the initial D placements and each interval's choices are independent. This proves sufficiency as well as necessity.

### Joint recovery of the prior role word and current membership

At the $i$th s slot, the number of possible prior role prefixes is

$$
P_i=\binom{k_1}{r_1}\prod_{\ell<i}\binom{g_\ell+1}{h_\ell}.
$$

The possible current flags form $B_i=\{b\in\{0,1\}\mid0\le h_i-b\le g_i\}$. Each prefix combines with every such flag. The number of possible answer pairs is exactly $P_i|B_i|$. Thus the previous role prefix and current membership are both forced if and only if the initial interval and all intervals through $i$ have either no $b_1$ slots or all slots active at $b_1$. With an independent witness of the prior prefix, only the current interval's ambiguity matters. Full version, payload and premise use are further questions.

For S D J E and J E S D the common observed data are $K=4,n=2,(k_1,k_2)=(0,2),(r_1,r_2)=(0,1)$. At the second s slot the first history has prior word SD and current flag one, the second prior word JE and flag zero. Even the total number of E blocks is the same. The full observation without that total permits four words. The test independently compares all observed prefix and flag pairs with the formula.

## 5. Interpretation of the checks

| Family | Assumption | Consequence tested |
|---|---|---|
| S, D, J through eight positions | All such role words allowed | Unique inverse with complete ranks and exact ambiguity count without the earlier b₁ ranks |
| S, D, J, E through eight positions | An isolated X update may be present | Multiplicity of full words, prefixes and membership pairs |
| All candidate rank tuples through four positions | Strictly ordered X positions and arbitrary in-range counters | Feasibility and multiplicity including rejected tuples |
| S or J at every position through ten operations | Fixed total number of active b₁ blocks | Placement counts and the flags compatible with a given prefix |
| ER179 truncated means | Labels in the indicated conditional chart | Two returns with different ordered prior X pairs and membership, and missing transaction cuts |
| R61 phase candidate | Finer motions inside fixed sectors | Equal label streams can hide different roles, with identical exact final points |
| R16 midpoint | Its stated affine representation | A changed X readout with b₁ fixed and an unchanged X readout with both moving |

The finite checks test the derivations on the indicated families. The proofs for arbitrary lengths use cancellation and counting. Restricting the permitted histories can remove ambiguities. More detailed operational records can also remove them. Conversely, missing rank observations, a failed attempt in a success log, multiple ungrouped writes or an untracked key change invalidate the stated counting model.

