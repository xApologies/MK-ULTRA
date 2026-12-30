# aera · ER187 · Exact availability and a marked continuation

30 December 2026 · Frozen r19 · Following ER186

The [research note](aera_ER187_Exact_Portal_and_Marked_Departure.pdf) gives the findings and the complete graph table. The [page index](ER187_sources.tsv) identifies the source lines. Symbols introduced below describe observations or tests on an inherited realization. No symbol specifies a new physical rule.

## 1. Which portal question is being answered?

Keep the two registered Genesis parents at $q=[A[01,0]]=[B[00,0]]$, the null label $N$ and the Fusion reference. The mark is $u=A[01,1]$. The two B residents are tracked separately at $b_1=B[10,0]$ and $b_0=B[01,0]$. The proposed mixed X row has ordered arguments $b_1,s$ with $s=A[00,0]$. Admission of X and a common current parent are premises to verify at P1. The registration alone supplies neither a mixed generator nor an arrow from $u$ to $s$.

Let $z_i$ be the decorated parent at decision $i$, $x_i$ its actual pair state when defined, and $p$ a specified portal. Three questions have different domains.

1. **Presented generator.** When $p$ is a primitive of this presentation, is $p\in\mathrm{StateGens}_{B_i^X}(x_i)$ under (28.5)? This question includes its source. A composite or a portal held in another alphabet needs a typed interpretation first.
2. **Admissible extension.** Does a current parent candidate implementing that portal pass the retained-word rule (8.3) and the applicable lift guards? The same R63 edge can have several parent implementations. Requiring the entire R47 token is a finer predicate. It includes the declared token identity, source, selected lift, actual target and distinguishing provenance.
3. **Realized occurrence.** Did a particular admitted transaction take place? A completed witness can certify the earlier permission. Before selection, one can test admissible proposed completions using already available evidence. A later output cannot authorize its own earlier selection.

For a specified candidate interpretation, the second question is an existence test over all parent representatives matching the requested token. Without that interpretation even the set being tested is unspecified. A missing witness in an incomplete search is not a proof of absence.

Write $Z_i^v$ for the permitted observation at $v\in\{b_1,s,u\}$. Compare all admissible alternatives at the same decision under the same scope. For any one of the above questions $F$, extend its answer by a separate undefined value. Equations (17.6a–b) and §34.1738 give

$$
F=f\circ Z_i^v \quad\Longleftrightarrow\quad
Z_i^v(z)=Z_i^v(w)\ \Rightarrow\ F(z)=F(w).
$$

For necessity substitute equal observations. For sufficiency assign to each realized reading the common answer of its preimage. This is a mathematical factorization. The reader also needs an authorized implementation to use it. A joint read tests equality of the ordered pair of observations. Sufficiency of that pair does not imply sufficiency of either member. A before-and-after comparison available after use does not establish that the pre-use answer was available in time.

### What the native sources supply

R61 gives each tile a local $B_i$ and ordered $H_i$. R34 records the incident ordered pair, History and provenance. The pair presentation in R63 is a separate object. Neither the field list nor the obligation to refresh incident relations gives an equality $B_{b_1}=B_X$ or $B_s=B_X$. A projection preserving the particular answer would suffice. Such a projection need not copy the full presentation. In the R65 interpretation the admissible operations can be defined on a global section. Restriction must then be shown to preserve the question.

For $u$, access to the shared $s$ argument does not identify the other endpoint's current permission. R09 can retain an exact route word under its declared convention. That word records the choices made. At a fixed previous word two current filters may differ on the next named edge. A successful transduction view under (10.20) retains provenance to its formal source, but a source reference requires permission and sufficient data to evaluate the question. Equation (34.2106) explicitly requires an action on lift families for the stated overlap test. A chart transition by itself does not supply that action.

The included S37 runtime reports that instance generators have to be loaded for its transformation query. Its History method returns a model and its transport method performs no mutation. This is a finding about that query surface. It does not establish impossibility in another implementation. The cited History-to-mask QMO labels the route conditional and leaves the actual incidence change to be tested. The GR QMO preserves the ordered word without identifying every physical generator.

## 2. The strongest small read on the archived graph

Let $P$ be the eight names in the [R63 record](records/FINITE_RELATIONAL_QUOTIENT_MODEL.json). Each name has one source $s_p$ and one target $t_p$. A filter $F\subseteq P$ gives the possible immediate moves

$$
A(x,F)=\{p\in F\mid s_p=x\},\qquad M(x,F)=\{Q(t_p)\mid p\in A(x,F)\}.
$$

Here $Q$ reads the three classes of fine states. $M$ is the complete set of **enabled** target readings for the question being tested. A geometrical neighbor list, a past route or a read of all formal target states cannot substitute for it. The calculations quantify over all filters to avoid choosing a physical one.

**Decoding lemma.** Let $\sigma$ be a source statistic. Across all filters, the pair $(\sigma(x),M(x,F))$ decides membership of a particular $p$ exactly when no other portal has the same ordered label $(\sigma(s_p),Q(t_p))$.

If the label is unique, check that the observed source statistic agrees and the target reading occurs in $M$. Any token supplying that reading has the same label and must be $p$. Conversely, for colliding names $p,r$, compare the singleton filters $\{p\},\{r\}$ at their respective sources. The readings agree and the answers differ. This necessity uses the availability of both test cases. If a native realization admits fewer cases, apply the test of Section 1 on its actual domain.

With the fine source, all eight labels are distinct. With $\sigma=Q$ the only collisions are $p_{01},p_{10}$ and $p_{23},p_{32}$. Of twelve possible observations, the two ambiguous ones are $(0,\{0\})$ and $(1,\{1\})$. Any extra enabled target in either group resolves the source. In the first group $r_0$ has one outgoing edge and $r_1$ has two. Thus $2^7+2^6=192$ state and filter cases are ambiguous. In the second group both sources have two outgoing edges, giving $2^6+2^6=128$. This leaves $6\cdot2^8-320=1,216$ cases with a determined set. These are enumeration counts, with no probability interpretation.

A source statistic refining $Q$ must split both colliding pairs. The two states with reading 2 may stay together because only one has an outgoing edge. Five source classes are necessary and sufficient among refinements of this particular read. An additional two-way distinction only in the ambiguous cases also suffices. No extra binary variable has been assigned to a tile.

### Earlier evidence and actual closure

Assume one observation per decision and precisely one portal between successive readings, with no hidden transitions. An empty target set ends the walk. A nonempty unambiguous observation certifies the fine source. A known fine source and the next coarse state determine the traversed edge by the graph's outgoing labels. A coarse crossing uniquely identifies the responsible edge. Therefore the present menu is ambiguous only when the entire observation sequence consists of one repeated exceptional observation. Conversely, enabling just the two opposite edges inside the relevant pair yields two alternating paths, starting at opposite states, that agree at all cuts. The proof works for every finite length. The verifier computes the closure of sets of possible sources, allowing a new filter at each cut.

An authenticated prior target is enough to anchor the present source if the handoff preserves it. In the same domain a used nonloop portal $p:x\to y$ is unavailable immediately at $y$. It cannot belong to the menu from a distinct source. This proof does not remove $p$ from the global presentation. If closure or an intervening step returns to $x$, the old source matches again, but the permission must be recalculated. A genuinely new occurrence can have the same generator name and different provenance.

## 3. What (8.3) tests

For the deciding domain let $h_i=\mathrm{HistKeep}_i$, $D_i=\mathrm{NextOptions}(\mathrm{DecorState}_i)$ and $\mathcal W_i=\mathrm{WordFamily}_{\mathrm{StepBand}_i}$. Then

$$
A_i=\{g\in D_i\mid h_i\star[g]\in\mathcal W_i\},\qquad
h_{i+1}=h_i\star[a_i],\quad a_i=\mathrm{ContPick}_i .
$$

The second equality holds for an admitted completion under (8.5). Induction using (17.9a–b) yields $h_m=h_n\star[a_n,\ldots,a_{m-1}]$ with the initial inherited prefix intact. The candidate $g$ is tested provisionally. It has no place in the retained prefix until picked. Equations (17.32–33) recompute the admissible family from the resulting occurrence. Across interfaces, (10.151) requires the same retention convention to reuse the result directly.

If $p$ is the parent pick, the next test is $(h_i\star[p])\star[g]$. If $p$ is internal to a witnessed joint event $J$, the test is $(h_i\star[J])\star[g]$ with the internal path retained by the joint witness. Do not append $p$ a second time. An automatic re-resolution of X is part of the state update unless independently witnessed as another completed event. Intermediate picks, including declared recorded idles, enter in actual order. The pair subword, parent prefix, HistLog and a local HistRead are equal only under the corresponding comparison maps. Equation (30.44) collects image values and can lose multiplicity.

**Continuation test.** A next move requires $h_m$ to be a prefix of a word in $\mathcal W_m$. This is necessary and insufficient. The required one-step extension must itself be admitted and belong to the candidate list. If a new family excludes every word containing an already recorded name, no literal extension of that prefix survives. By contrast, $p_{10}$ from $r_1$ cannot occur next at $r_0$ while $[p_{10},p_{01}]$ is a valid walk. Losing permission to repeat a step does not imply erasing its earlier occurrence. See §27.97 and (28.13).

For two equally long returns $[p_{10},p_{01}]$ and $[p_{12},p_{21}]$, retain both words and all prefixes. There are four one-step extensions at the common endpoint $r_1$. Each subset gives one comparison family common to the two histories. Each possible pair of answers about the next $p_{10}$ occurs four times. This is a counterexample to deducing a particular response from the append law alone. No family in this calculation is selected for P1.


## 4. Exact generators, classes and actual arrows

For a fixed quotient $\pi$, (10.20a–b) gives $A\subseteq\pi^{-1}\pi(A)$. Equality holds precisely when each class meeting $A$ lies wholly within $A$. Thus the class test for an exact representative is sound when the class is uniform for that test. A mixed class needs more information. Even uniform admission need not identify which representative was used.

At the original fine types, the congruence of §27.140 only compares parallel transformations and requires agreement on composite definedness. All eight graph arrows have distinct ordered fine endpoint pairs. The only permitted equivalence **restricted to those names** is therefore equality. One can recover the menu from the image of the designated available generators under this comparison. A quotient of an entire algebra may include other parallel composites. The argument does not label those as primitives. Section 28.14 and the rotations example following (28.21) also exclude recovery of a generator presentation from closure alone.

If only the ordered coarse endpoints are kept, a successor after $p:x\to y$ in the same displayed class must have $Q(x)=Q(y)=Q(z)$ for its target $z$. The reverse identifications are the only possible substitutions in the archive. With both merges allowed, each of the four possible names needs both members of its pair enabled. Each therefore occurs with its class still present in $2^6$ filters, giving 256 of 1,024 static uses. With fine types, none survives by reversal. Neither comparison automatically supplies the identity rule of (8.3).

The graph labels do not settle the R47 case with parallel tokens. Under §31.17 a selected target determines an admitted arrow only if the corresponding admitted arrow set is a singleton. The lift, target, History and transaction comparison must all use the same types. If a coarse read cannot distinguish source and target to the required degree, further transaction Resolution is necessary. The finite graph grants no such read at P1.

## 5. Transport of the distinction through (34.2075)

Use the actual post-closure state under (8.5). The candidate connection update is

$$
C_{n+1}=\mathrm{ConnStep}(C_n,\mathrm{HistLog}_{n+1},E_{n+1},B_{n+1}).
$$

There are three independent checks. Does the accessible input contain the distinction? Does ConnStep respond on the relevant lift family? Does that response survive the marked continuation test? A complete answer to one is insufficient for the next. A central update may use more than the local reader does. Conversely, a change of $h$ can alter (8.3) directly with the connection unchanged.

For a precise test, let $c$ index a decision or one of two matched histories. When the source supplies a correspondence, take the witnessed pairs $(g,\ell)$ in which

- $g\in A_c$ in the deciding domain and its declared action is compatible with this departure,
- $\ell$ is an available horizontal lift over the specified step from $u$ to $s$, or over its identified composite, at the actual source and the updated controls,
- the two records agree at the interface, including the marked primitive address, original $b_1$ witness through B and X, separate $b_0$ resident, chirality, invariant residue, ancestry, receiving attachment and required stage witnesses.

Require the (30.15) identity witness at every relevant prefix and the (17.5) compatibility of composed stages. For a *possible* continuation use admissible witnesses or the inherited predicate on proposed completions. Claim an actual output only with its realized witness. Equation (34.2058) passes the actual selected target and updated controls. A selected lift immediately before closure cannot substitute for that handoff.

Let $S_c(K)$ be those pairs in the same identified marked class $K$. The mark must be well-defined on the comparison or retained explicitly with its witness. A class that mixes marked and unmarked actions does not answer the marked question on its own. The exact contrast for two comparable cuts is

$$
[S_-(K)=\varnothing]\ \mathbin{\mathrm{xor}}\ [S_+(K)=\varnothing].
$$

New permission is the empty-to-nonempty direction. Losing an X token is relevant to loss of $K$ only if all representatives of $K$ fail afterward. A known surviving representative refutes loss. A changed representative with nonempty support on both sides can still matter to provenance and later tests. If the correspondence is missing the comparison is undefined, rather than an empty set of admitted actions.

**Pure deletion theorem.** Take the same universe of supported candidate identities, quotient, marks and comparison rules. Suppose the after set is obtained solely by deletion. Its set of classes is a subset of the former class set by direct image. No absent class can become permitted. A class that was permitted among several becomes uniquely available exactly when at least one of its representatives survives and every rival loses its last representative. If exactly one witness is deleted, it must be the sole member of the sole rival class for this to happen. The comparison must include all competitors of the actual gate. A singleton still needs a legitimate selection witness or representative independence under (8.4–5).

In a four-witness diagnostic with two representatives per class there are $2^4\cdot2^4=256$ ordered pairs of supports. There are $3^4=81$ pure restrictions, since each witness may be absent, deleted or retained. For a given class to be the newly sole survivor, its two witnesses have $3^2-2^2=5$ patterns with a survivor and the rival has $2^2-1=3$ nonempty preceding patterns with none left. The product gives 15. This verifies the general distinction without assigning four representatives to the physical system.

The inclusion in (34.2230) compares operative and formal possibilities at one cut. It does not impose deletion across time. To attribute a difference to X through the connection, compare admissible alternatives with a common starting connection and matched controls outside the claimed causal route. Supply the actual change of connection support or selection, and show how it affects $S_c(K)$. When both the prefix and the connection change, the before-and-after contrast alone cannot isolate the contribution of the connection.

## 6. Result and next test

The reviewed laws determine the admissibility question and the ordered prefix on an identified parent. They supply neither the actual first completed P1 word nor a certificate that $b_1$, $s$ or $u$ can evaluate the pair permission at both cuts. No exclusion of all possible native realizations follows. The physical status remains unresolved under (31.32).

For ER188, seek the specific Prime-to-Bandwidth assignment called for near (34.475a). For one actual parent, trace its primitive source, admissible alternatives and authorized view. Match the internal X witness to the retained pick and compare the entire marked class and its rivals after closure. That calculation would distinguish first permission, loss, unchanged permission and selection from previous multiplicity without fitting a coefficient.

