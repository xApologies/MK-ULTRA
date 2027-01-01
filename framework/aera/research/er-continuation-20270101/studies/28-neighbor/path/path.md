# Can contact 2 reach 5 before the returning transfer?

The first separating sample in the matched pair is just after mark three in the compared round. Test the contribution *originating there at contact 2* with all other inputs held equal. The actual A/B comparison changes several inputs. A common normalization could write multiple contacts at once. Its presence alone would give no evidence of a signal traveling from one contact to another. The six H2 entries belong to a single paired object. Their identification with six ordered ER contacts is conditional throughout.

## Directed events and time

On the transfer convention $e_j=(j+1\bmod 6)\to j$, write $s=e_2=(3,2)$ and $t=e_5=(0,5)$. The ordered reconnection $R_{ijk}$ closes $(i,j)$ and activates $(i,k)$ subject to admission. Its **first site is invariant**. By induction any word of pure redirects starting at $s$ remains at donor 3. Even admitting all ordered pairs on six sites never produces $t$. Reversing the source contact would fix donor 2, also disjoint. Changing the first site requires another operation or a separate identification. This invariant concerns incidence ancestry. Whether information survives a redirect is another required witness.

The scalar $R_{ij}[n]$ in the activation proposal is a bounded input. The source does not specify its dependence on other contacts or equate it with the three-index operation. Under (32.191,194), an input at step $n$ contributes to activation at $n+1$. Transfer at $n$ tests activation at $n$. A first read inside the proposal at the firing step is too late for that step's activation gate. The converse of (32.194) need not hold. A zero debit leaves activation and closure undetermined.

For any actual execution, start the dependency set with $s$ when its differing datum is available. At each subsequent layer add each writable contact whose inputs include something already in the set. All writes in a parallel layer read the old set. Allow every reached contact to retain its information. This overestimates reach if a write erases its past. Induction gives a necessary test under the specified input restrictions. A contact outside the set has identical inputs in both executions. A reached contact can still agree by symmetry, cancellation or clipping. Include any shared variables explicitly if the source reads them.

## What the three remaining marks permit

Take one layer per remaining mark **as a timing test**. No equation here identifies the projection clock with the native one. With one hop per layer between contacts sharing an endpoint on the cycle, the only length-three paths are

$$
2\to1\to0\to5,\qquad 2\to3\to4\to5 .
$$

A directed rule requiring the head of each link to be the tail of the next leaves only the first path. Parallel updating of every contact can reach 5 in exactly three layers if the information is available before the first of them. Any extra conversion step or one layer of delay loses this window for that route.

If only the addressed outgoing contact can be written, mark $j$ writes contact $j-1$ modulo six. With retention and either-direction incidence reads the exact upper bounds are

| Compared round | Writable contacts after sample 3 | Reach by the boundary | Sites reachable via subsequent positive debits |
|---|---|---|---|
| 210543 | 4, 3, 2 | 2, 3 | 2, 3 |
| 215043 | 5, 3, 2 | 2, 3 | 2, 3 |

The only possible last write to 5 in B is too early. A has no such write. Neither reaches even 0 or 4, the neighbors of 5. Thus even one further nearest-contact read at the decision would miss this isolated source. For the debit column, grant the datum to both sites 2 and 3 at sample three and let any positive transfer copy it downstream. Neither site sends again before the decision.

Of all 20 legal synchronized rounds, only 543210 has a post-sample-three marked path to 5. Its suffix writes 1, 0, 5. The last write would have to occur on the **silent** mark at site 0. Requiring positive debits for all writes removes even this path. In the site-copy test only 543210 can bring information to site 0 and no order brings it to 5. The count tests structural reach for a putative datum available after three marks in each round. The datum need not have arisen the same way in every order.

## Changing the graph

With the same six distinct vertices, even the complete graph leaves $s,t$ disjoint. For undirected incidence reads a two-hop intermediary exists exactly when some edge joins $\{2,3\}$ to $\{0,5\}$. There are nine possible chords of the six-cycle, four of which join the two sets. Of the $2^9$ simple supergraphs, $2^5=32$ still need three layers and 480 need two. These are support counts. They supply no measured geometry or probabilities.

On ordered links two successive head-to-tail reads require the intermediary $2\to0$. A source redirect followed by a head-to-tail read instead requires $3\to0$. The latter would have to carry the retained information through the witnessed closure and new attachment, then supply an input to the target early enough. The two operations are a lower bound on dependencies. Closure and opening may require more native steps. Merely adding possible chords cannot repair the A/B marked-write schedules while the source, target and write times remain fixed.

In the QMO fixed local regime a change of retained incidence, weights or allowed paths fails literal preservation. A pre-existing permitted chord or a separately admitted exterior attachment needs its own witness. For an ambient shortcut test with a single new admissible edge between retained sites $u,v$, preserving restricted distances requires $1/W(u,v)\ge d_*(u,v)$. With no other new edges and unchanged ordinary shortest paths on the old graph this also suffices by replacing the chord with an old shortest path. Shorter dependency depth need not shorten metric distance. This geometric test gives no directed firing law.

## Evidence

MK-ULTRA b64366b63976aba49dfb657ad3d87b3bd4ddfe14. R19 0032-C17.md lines 2520–2622 and 3216–3225 define activation, the two different R objects, admissibility and the limit of clipping. GR_QMO_API_CURRENT_CANONICAL.md lines 38193–38201 index irreversibility from reconnection without a linked rule. Lines 66001–66020, 66051–66061 and 66107–66140 give the metric, restricted preservation and boundary tests. ER17-33.md lines 37–43 distinguish a joint attachment record from activity and a seven-site redirect control from a selected operation. The earlier silent-move studies marks/clock.md §3 and selection/opposite.md specify the schedule and the first separating sample. Run check_path.py for exact checks using the unchanged input/all_steps.csv. No contact law or coefficient is supplied by the checker.
