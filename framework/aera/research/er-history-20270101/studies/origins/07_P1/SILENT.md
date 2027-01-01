# Immediate or next visible? A sharp test for P1

**Derived under the full numerical comparison.** The word “next” matters. The proposed B transfers differ if the reader can ask what is possible in the very next primitive step. They agree on every possible future sequence of A changes if the reader misses intervening B transfers. Even a single extra B move, allowed before each visible change and hidden from the reader, suffices for this ambiguity.

Assume grid numerators 0 through 7, all feasible nonzero transfers along A, B, X or Y in either direction, with exactly one edge per event. Keep these rules at every receiving state. Restrict the observation to the ordered pair A = (s,t). The source of each prospective row is a fixed proposed receiver. A B event changes the hidden split but leaves A unchanged. Call it silent only for the reader who omits that event and its duration. The parent still retains its ordered History. There is no assumption that P1 admits such a reader or such dynamics.

## Which question distinguishes the proposed receivers?

From (1,1,2,5), transfer one or two units from the last slot into the third. At the receivers (1,1,3,4) and (1,1,4,3), respectively, the direct X move to (5,1) and the direct Y move to (1,5) can spend four units. Each fails at the other receiver. If one more B event can intervene unnoticed, either receiver can first become the other numerically. Both outcomes are now possible from both receivers. The extra event still changes the parent word.

| Data supplied separately for each receiver, always including current A | Distinct numerical classes on 4,096 states |
|---|---:|
| Set of possible next changed A values, with silent B allowed | 680 |
| Possible sequences through two visible changes, with silent B allowed | 960 |
| Possible sequences of every finite length, with silent B allowed | 960 |
| Complete set of next changed A values paired with whether any B intervened | 4,096 |

These counts concern **complete sets of possibilities**. They say nothing about how many observations on one trajectory identify the state.

## Proof of the delayed result

Write $H=b_0+b_1$ and $T=s+t+H$. Any two permitted splits of $H$ can be connected by zero or one B move. Before the next visible action, a reader missing B leaves all splits possible. The largest rises in $s,t$ are $\min(7-s,H),\min(7-t,H)$. The largest drops are $\min(s,14-H),\min(t,14-H)$. All intermediate positive amounts are feasible, by putting enough units or free space at the participating hidden slot. A moves depend only on $(s,t)$.

These four limits can distinguish every $H$ below $7-\min(s,t)$ or above $14-\max(s,t)$. Within the closed interval between these thresholds all four limits saturate. There are $8+|s-t|$ classes per ordered pair. Summing over all pairs gives 680.

The highest and lowest attainable visible totals, including the current reading, are

$$
U=\min(14,T),\qquad L=\max(0,T-14).
$$

Conservation and the bounds on each slot give the inequalities. To reach $U$, raise $s$ as far as possible through X, then $t$ through Y. Before either move redistribute B as needed. To reach $L$, lower the same slots in that order, making room in B as needed. Skip moves of size zero. Each extremum needs at most two visible changes. Since $L+U=T$, the complete possibilities to this depth recover $H$ exactly.

No longer sequence can distinguish the split. Two states sharing $(s,t,H)$ can match each other's silent moves by doing nothing and each other's visible moves by first adopting the same split. The latter requires at most one B move. After the visible step the numerical states can agree exactly. This supplies a weak bisimulation, a matching of visible actions in both directions that allows silent steps. The extrema prove that its $8^2\cdot15=960$ classes are the coarsest ones preserving A. At fixed known $T$, A already determines the class. Any numerical output inferred only from these possible traces must be constant over the hidden splits, and every such output factors through the complete trace family.

## What an intervention flag restores

Keep each reachable next visible outcome paired with a single Boolean reporting whether a B event occurred **after the proposal and before that outcome**. The same value may appear with both flags. The entries marked false give the entire immediate visible row. In that row use moves changing only one visible slot $i$, with hidden partner $j$. Let $R$ be the maximum rise of $i$ and $F$ the maximum drop, using zero when that direction is proven unavailable. The complete comparison gives

$$
R=\min(j,7-i),\qquad F=\min(i,7-j),\qquad j=i+R-F .
$$

This recovers $b_1$ from $s$ and $b_0$ from $t$. No count of intervening B events is required. This is a sufficient annotation per possible outcome, not one bit for the whole family. It fails as a decoder if unreported outcomes are silently counted as forbidden. On a single realized path, the two marked receivers can both alternate A between (1,1) and (0,2) indefinitely with no intervention. Even exact step counts along that path need not distinguish them. The marker also does not identify the original resident witnesses.

## A stronger adjunction test allowing silent steps

For parent and local trees of finite words ordered by prefix, let $R$ be any monotone restriction. Then $L\dashv R$ exists exactly when for every local word $w$ the set

$$
E_w=\{p:w\preceq R(p)\}
$$

has a least element. Indeed, the adjunction makes $E_w$ the upper set generated by $Lw$. Conversely take $Lw=\min E_w$. Nested upper sets give monotonicity and the required equivalence. No length assumption is needed. Equivalently, each $E_w$ must be nonempty and $R$ must preserve longest common prefixes. Necessity follows because $Lw$ lies below both parent words for every shared local prefix $w$. For sufficiency choose a shortest parent word in $E_w$. Its longest common prefix with any other member still lies in $E_w$, so must be this shortest word.

Consequently two branches that fork at $h$ cannot both produce a common local prefix extending strictly past $R(h)$. Erasing B and writing only A changes violates this condition. At the marked fork both receivers can immediately raise $s$ by one, displaying (2,1). Across all 37,632 same-source B proposal pairs, 37,590 share a direct visible outcome. All pairs share a possible first visible outcome when at most one more silent B event is allowed. Both receivers have a common split available and some mixed transfer exists from a suitable split because $0<H<14$. The failure concerns this tree restriction. A reader of possibility sets need not be a right adjoint, and other context categories may differ.

## Evidence and reproduction

The handoff pins source revision `b64366b63976aba49dfb657ad3d87b3bd4ddfe14`. Under `framework/aera/r19/edition/chapters/`, see `0016-C01.md` lines 2144–2154 and 5723–5745 for readability, History and selection, `0017-C02.md` lines 113–130, 196–210, 382–389 and 421–425 for question quotients, append and next events, and `0034-C19.md` lines 32463–32483, 32664–32749 and 32770–32791 for (34.1930), access, chirality, residue and traversal. The comparison extends `framework/gravity-and-er-foam/AERA_r19_ER200_20261230/studies/ER200/ER200_decision.md` lines 56–79 and 106–126 and the prior handoff’s `01_New_results/D_History/p1_probe.md` §§2–3. None of these sources stipulates a silent B interpretation at the marked contact.

Run `python3 -B silent.py` and compare the output with `silent.json`. The program generates all transfers, closes the silent relation, checks the extremum proof against graph reachability, tests the intervention decoder, and enumerates the prefix collisions.
