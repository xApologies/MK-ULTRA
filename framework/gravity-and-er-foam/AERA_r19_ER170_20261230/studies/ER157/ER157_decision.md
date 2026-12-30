# aera · ER157 · Mixed profiles and ordered History

29 December 2026 · Frozen r19 · Roadmap priority 1 · Following ER156

**Result.** Matched ordered relations at u recover both mixed basin pairs in the stated domain. They force some updates. A complete but undated list of boundary transitions can recover the remaining placement without arbitrary choices in precisely the unique cases below. These are derivations about observations, with no identification of a physical trajectory from mere profile data.

## Matched profiles

Retain the ER156 notation. The four arms are $s=A[00,0],t=A[11,0],b_0=B[01,0],b_1=B[10,0]$. Only consider actual admitted mixed edges $X=(b_1,s)$ and $Y=(b_0,t)$ at the same depth and version as the four spokes. ER154 found the proposed faces unavailable in the original product. Existence in a larger parent is conditional.

Write $c(a)$ for the basin of the keyed occurrence $a$ at a common cut. If $S_a=(c(u),c(a))$, then

$$
P_X=(\pi_2 S_{b_1},\pi_2 S_s),\qquad P_Y=(\pi_2 S_{b_0},\pi_2 S_t).
$$

The second coordinate is the required arm value by substitution. Reversing a spoke presentation requires the corresponding endpoint-role map. Equality of the four u labels checks only one common field. The shared copy of each arm must be identified by provenance and occurrence, including the appropriate overlap maps. Distinct same-color occurrences need not coincide.

Apply $\Lambda_R(a,b)=(a,b,R[a,b],R[b,a])$ on its realized inputs. The two output pairs are independent of the central label at the level of this projection. On the unrestricted six-symbol alphabet each of $6^4$ outputs has six preimages. Removing any arm fails uniform recovery because it can be changed while all three other arms and the center stay fixed. Additional restrictions on admissible states can alter that necessity result. The calculation supplies no mixed edge identity, History, direction of motion or permit to read the edges.

## Changes and flags

At fixed depth, with a fixed basin interpretation and stable participating endpoints, define $M_e=\{i:P_e(i)\ne P_e(i-1)\}$. Every member forces an update by R34. The actual set $A_e$ contains $M_e$. Equality requires further premises because an endpoint can change within a basin, a path may return, or a dependency may update a relation.

For a separate diagnostic assume every spoke flag reports exactly whether an endpoint belongs to the changed set D. If any flag is false, u is unchanged and the true flags give precisely the changed arms. If all are true, the four connected sets $\{u\},\{u,s\},\{u,t\},\{u,s,t\}$ give every possible pair of mandatory mixed flags. Requiring exactly one changed site would distinguish the five spoke patterns. That restriction and the converse flag rule have not been derived at P1.

## Placing an ordered stream

Assume k intervals, at most one log record per edge per interval and one synchronous entry for each update on that edge. The stream is complete over this span and its entries remain ordered. Let $d_e=|M_e|$ and let $m_e$ be its length. If $m_e<d_e$ or $m_e>k$, no placement satisfies this model. Otherwise there are exactly

$$
N_e=\binom{k-d_e}{m_e-d_e}
$$

placements subject only to the mandatory slots. Choose the remaining slots and fill them in stream order. The occupied subset recovers the choice. The count equals one exactly when $m_e=d_e$ or $m_e=k$. The two-stream count is the product if the placements are unrestricted relative to each other. Common IDs, local powers, overlap, admission or a joint witness can reduce it. A projection collision is no proof of two physically admitted solutions.

For a control with no mandatory slots, m X records and n Y records, the number having exactly j shared intervals is

$$
\binom{k}{j}\binom{k-j}{m-j}\binom{k-m}{n-j},
\qquad \max(0,m+n-k)\le j\le\min(m,n).
$$

Choose shared, X-only and Y-only slots successively. A shared interval denotes co-occurrence at this resolution and has no assigned internal order. Summing gives $\binom{k}{m}\binom{k}{n}$ by counting independent subsets. At $k=2,m=n=1$ these are X then Y, Y then X, both first or both last.

## Stronger before and after data

Suppose a record additionally supplies the ordered profile before and after its update. For one edge let $P_0,\ldots,P_k$ be the cut profiles, and let the stream be an ordered list of transitions. The nonstationary transitions in the cut sequence and stream must be identical in order. Each consumes one forced entry. Their positions partition both sequences into matched gaps with constant profiles. A gap with $r_g$ unchanged slots and $t_g$ entries requires all its entries to be loops at its actual profile and $t_g\le r_g$. Failure gives zero. Otherwise the number is

$$
\prod_g\binom{r_g}{t_g}.
$$

Every valid placement is reconstructed by filling the selected slots in order. Thus all nonempty choices must be forced for uniqueness. For cuts P,P,Q,Q with $P\ne Q$ and entries $(P,Q),(Q,Q)$, only slots 2 and 3 work. Just the mandatory position and total count would also have allowed 1 and 2.

## Extension to several entries per interval

Allow arbitrary consecutive blocks without inserting any new events. Let $D_i(j)$ count placements of the first j entries through cut i. Start with $D_0(0)=1$ and zero elsewhere. For a proposed block from entry $r+1$ through j, require its transition chain to start at $P_{i-1}$, join consecutively and end at $P_i$. An empty block requires equal cuts. Denote this logical test by $K_i(r,j)$. Then

$$
D_i(j)=\sum_{0\le r\le j,\ K_i(r,j)}D_{i-1}(r).
$$

The last assigned block has a unique start. Removing it yields one prefix placement counted in the sum. Conversely each such prefix and accepted block give a valid placement. This proves the recursion by induction. Restricting $j-r\le 1$ recovers the preceding theorem. A unique solution can be recovered by following the contributing predecessors backward. This calculation counts edge placements only. Add constraints shared between edges before inferring any joint answer. Where admission depends on previous hidden context, the counts alone cannot replace that context.

The replay compares the one-entry formula, recurrence and direct enumeration on 99,822 binary-profile cases. It compares the general recursion with a separate monotone block enumeration on 10,230 cases. The two labels only represent equal or unequal profiles in the finite check. No physical parameter was set.

**Continuation.** ER158 tests what the accepted fixed-frame action can force and where the supplied execution evidence runs out.

