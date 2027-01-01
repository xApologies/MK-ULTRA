# An order-independent forecast under explicit hypotheses

**Result.** On the comparison below, every continuing sequence from the synchronized opening of update 2 performs the marked transfer from 2 to 1 by the sixth mark. The amount is three of 36 units. Interleaving the next layer cannot avoid it. A test using the present pair of holdings and a single comparison of their advance counts reconstructs the entire set of continuing choices. It gives no proof that R2 uses those inputs.

## What is given and what is predicted

Use the oriented ring with steps from $j$ to $j-1$ modulo six. Keep the original two-phase stock comparison. If $m_j$ counts previous marked advances and $z_j=(j-m_j)\bmod 3$, the holding in displayed units is
$$
 x_j=B[z_j,z_{j+1}],\qquad
 B=\begin{pmatrix}8&5&5\\5&8&8\\5&2&8\end{pmatrix}.
$$
Counts start equal at zero. Each mark increases its count by one and requires its count no higher than either neighbor. This is the local compatibility condition from aera_ER_Event.zip, assembly/assembly.md §4. Neighboring counts then differ by at most one. An eligible mark changes only the two associated holdings, either by a debit and equal credit or by zero.

**Important dependence.** This table encodes the traveling wave and its directed transport comparison. The earlier derivation used the wave current or equivalent winding and order conditions. It is not a native R2 material equation. We ask whether continuing choices within this comparison are forced. The new information is the set of choices that can continue, the strictly local reconstruction and the bound on when a specific debit must occur. The magnitude is not an independent second derivation of the material transfer.

For a positive mark require the isolated historical law $k(1+p c)(x_j-x_{j-1})/2$ with a finite common positive $k$, fixed site signs with product $p=\chi_j\chi_{j-1}$ and the current cosine $c$ of the signed phases $-2j-m_j$ measured in sixths of a turn. This identification of live mismatch is a hypothesis. It requires the actual source stress and sign tests to pass. A phase-only mark is allowed without material exchange, including when the unrestricted gradient would be nonzero. Check the actual permission separately. No mark order, site priority, external clock, numerical rate, activation threshold or identity assignment is inferred. A sequence counts as continuing when it admits unbounded further advances in this finite projection. This is kinematic extendibility, distinct from stability or physical persistence.

## Why the live positive test is forced

From the initial five and eight, a nonzero forward exchange needs a positive difference. The only such pair is eight and five. Substitution into the table forces a debit of three for a moving mark, which interchanges the two numbers. Thus all ensuing holdings remain five or eight. This induction uses the table and the sign of the historical response. No bound on the size of $k$ was imposed.

Every site advances without bound on an infinite sequence, since the six counts stay within three of each other and their sum increases at every step. Each site must therefore fire at residue one. At such a firing the recipient cannot be one step ahead. Its residue would be two and its holding would be $B[2,1]=2$, already excluded. So the recipient has the same count. The cosine is $-1/2$ and the required product of coupling and affinity is one. Consequently $k=4/(2-p)$ on every edge. The sign products must agree on all edges, giving uniform or alternating signs. These equalities constrain supplied inputs. They do not fix a missing physical coupling by choice.

A positive mark with the recipient one step ahead would instead have $c=+1/2$ and gain $(2+p)/(2-p)$, either three or one third. It fails. Thus a positive mark requires equal prior counts. Silent marks are allowed to advance separately under the stated premise.

## A complete finite test

The difference $m_j-m_{j-1}$ is the unique representative of $1+z_{j-1}-z_j$ in $\{-1,0,1\}$. Hence profile alone determines the local compatibility and equal-count tests. From the seed $(0,1,2,0,1,2)$ generate every compatible mark, retaining a positive transfer only when its gap is positive and counts agree. There are 183 reachable profiles. Now repeatedly remove all profiles having no successor left. The successive sizes are

$$
 183,174,156,141,129,117,99,87,75,69,63.
$$

Each discarded state has a finite remaining lifetime by induction on the removal round. Each survivor has a surviving successor, so there is an infinite sequence from it. This proves necessity and sufficiency for extendibility within these projected rules. All 63 survivors are reachable from the synchronized update-2 opening in the surviving graph. Distinct ordered Histories are still distinct records.

## Forward reconstruction from current data

Initialize only the six opening stocks $(5,8,5,5,8,5)$, the orientation and equal previous counts. Call the two opening amounts low and high. At each address compare the sender to its recipient. Any enabled mark may go next. When it advances, increase its count and apply its debit. A waiting address does neither.

| Sender | Recipient | Prior counts equal | Prior counts unequal |
|---|---|---|---|
| Low | Either | Wait | Wait |
| High | Low | Send the entire difference and advance | Advance phase only |
| High | High | Advance phase only | Wait |

The difference is evaluated from the live pair. Equality of counts here is also equivalent to a live relative cosine of $-1/2$ under the stated phase assumption and nearest-neighbor count bound. Thus one bit of relational information suffices in addition to the two holdings. This does not make the relative phase a gauge-invariant physical observation without the appropriate reference.

The [checker](check_causal.py) first generates the forward graph using this table, before loading any observations or evaluating the earlier phase-to-stock table. It separately generates the compatibility graph and proves equality by comparing every state and every labeled successor. Across the 378 address tests there are 72 positive advances, 36 phase-only advances and 270 waits. Removing any one of the two amounts or the equal-count bit leaves identical inputs with different required results. Minimality is relative to those three features. Other measurements can carry the same information.

The distinction between enablement and execution matters. Eighteen profiles have one enabled mark. The other 45 have two. In every two-choice case both orders are possible, with the same individual debits and the same final projected profile. The two retained event words still differ. The test cannot select one of those words without further information.

## The first crossing at update 2

Start with $z=(1,2,0,1,2,0)$ and $x=(8,5,5,8,5,5)$. Only sites 0 and 3 can go first. Site 2 has to receive from 3 before it sends to 1. At that point the 2 to 1 pair has eight and five with equal counts. The receiver cannot preempt the transfer. The other side of the ring can delay it.

Count every prefix ending at the first mark of site 2. For each outgoing choice other than 2, add its successor's counts shifted by one. For choice 2 contribute one at length one. The recursion terminates because a cycle avoiding a site would contradict the bounded differences of advance counts. It gives

| First transfer rank in the mark sequence | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|
| Prefixes | 1 | 2 | 3 | 4 | 4 |

Every prefix gives $X_{21}=3/36=1/12$. If site 3 goes first, at most four intervening marks can precede the transfer. A longest prefix is $0,3,5,4,4,2$, including an overlapping advance. Even before dead ends are removed, the 183-profile graph with the forced gain conditions permits at most seven consecutive marks from this opening avoiding site 2. An unrealized or halted exchange remains possible if continued admission fails.

As a separate count, require exactly 18 advances at every site, with all compatible overlaps allowed. Starting with multiplicity one at zero counts, add each count vector’s multiplicity to every enabled increment that stays within this bound. The final vector has multiplicity 31,381,008,427,244,795,342,798,979,072. For each local layer and site the debit is the same throughout this enumeration, and all 108 agree with the [previous site record](../source/joint_history.csv). These are numbers of marked words, with no probability weighting and no identification of individual shares. Intermediate global states need not be synchronized wave snapshots.

## Source boundary

The historical flux and its admission limits are in r19 Nature (N.7a–c), canonical GR QMO lines 65946–65975 and 66215–66236. R2 and the source of surface permissions are in Nature §§N.16–17. The actual ER event must pass r19 (32.183–196). The frame branch in GR QMO 66063–66104 requires a separate physical correspondence. None of those citations makes the derived viability test an implemented R2 rule. To promote this comparison, the native operation must independently supply the carrier, directed marks, phase reference, equal-count comparison or equivalent information, silent operation, actual admitted exchange and surviving identities.
