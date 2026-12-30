# aera · ER160 · Two mixed relations, one response

29 December 2026 · Frozen r19 · Roadmap priority 1 · Following ER159

**Result.** With complete prefix evidence, equality of fresh support sets characterizes synchronized first changes. A common History argument alone cannot turn independent filters into a coupled constraint. Under the older conservative transfer model, two different comparison rules imply opposite conditions on the signed transfers. Neither rule supplies a nonzero drive.

## Support, timing and jointness

Let $X=(b_1,s)$ and $Y=(b_0,t)$ as in ER159. Grant the actual mixed edges at one depth of an admitted parent. The support order in (34.19–20) compares admissible invariant-preserving traversals. Its use for updates needs an actual correspondence between events and R34 increments. A traversal, a refresh, a change of basin and an active transfer are different facts. For this test attach to every event its certified subset of affected mixed edges. No edge is inferred from its name.

Start at the cut h following the marked append. Let L contain all tested finite continuations, including every prefix with the required invariant witnesses and the inherited initial effect records. Define $S_e(h)$ to be the words with at least one new recorded effect on e after h. An earlier visit is not a new effect.

1. $S_X(h)\subseteq S_Y(h)$ exactly when every first X is accompanied or preceded by Y whenever X occurs. Necessity follows by cutting the word at the first X. For sufficiency a word containing X then contains Y.
2. Equality holds exactly when the first mixed event, whenever one exists, affects both. Apply both inclusions. Equal empty sets permit no inferred response. Immediate activation further requires an effect at the very next event.
3. Equality after every reachable restart is equivalent to equality of the two flags at every event. Test the single-step continuation immediately following each restart. The converse follows by taking the union of flags along any continuation.

The prefix qualification matters. With only a completed word XY, both supports contain that word even though the events are separate. Comparing all prefixes removes this ambiguity. A single joint effect followed by X alone still has coincident first hits, which explains the stronger restart test. Invariant recovery only at the terminal state need not certify every prefix.

## Common cause and a repeated choice

Fix the full common input h, including any shared path restrictions, the marked witness and source version. Let F be the actual relation between admissible X and Y path fragments at this input. Then

$$
F=\pi_X F\times\pi_Y F
$$

if and only if, for every $(x,y),(x',y')\in F$, both $(x,y')$ and $(x',y)$ belong to F. One direction follows from the product. Conversely obtain witnesses for any two projected values and cross them. This includes the empty relation. A single missing cross proves nonfactorization of the tested choices. It does not by itself rule out a serial, ordered dependency.

If the incoming domain is a product and the tests are only $g_X(x,h)$ and $g_Y(y,h)$, the filtered domain remains a product at fixed h. Common input can make both outcomes change at once. A mixture over different h can mimic a correlation absent at every fixed h. Conversely even a singleton product of observed effects does not prove that an underlying hidden path was independent. Check the constrained path domain and the actual joint witness, with connected operative support. A generator for X and another for Y do not automatically constitute one J.

## Conditional two-channel calculation

Use only the R16 working model on real White values in its allowed interval. Assume X and Y themselves are admitted signed transfer channels, with all other contributions to these four sites absent. This has not been derived for P1. Use $s,t,b_0,b_1$ also for the exact coordinates of the keyed endpoints, keeping their tags. Positive x and y transfer from B to A. A negative amount requires a permitted reverse direction. No coordinate is assigned to q.

$$
(s',t',b_0',b_1')=(s+x,t+y,b_0-y,b_1-x).
$$

Let $I_X=[\max(-s,b_1-1),\min(1-s,b_1)]$ and define $I_Y$ by replacing $(s,b_1)$ by $(t,b_0)$. These intervals enforce only the coordinate bounds. Source permissions must further restrict them.

- In the ER148 host comparison, preserve $s=t$ and $b_0=b_1$ at both ends. Subtracting the two initial equalities from their final counterparts gives $x=y$. Conversely equal transfers preserve both. The common value lies in $I_X\cap I_Y$ before other guards. A nonzero effect would give A the net change $2x$.
- In the additional ER153 pointwise comparison at u, the upper order reads the X and Y pairs as $R[s,b_1]$ and $R[b_0,t]$. Equality of exact coordinates requires $s=b_0,t=b_1$. This is a role alignment, not equality of the two raw edge tokens. The residuals $s'-b_0'$ and $t'-b_1'$ now both equal $x+y$. Thus $x=-y$ is necessary and sufficient, with $x\in I_X\cap(-I_Y)$. The net change at A is zero. Two forward-only channels admit only the stationary case here.
- Requiring both comparisons at both cuts forces $x=y=-y$, hence $x=y=0$. This says nothing about paths returning to their initial coordinates with changed History. It also fails as a scalar argument if only coarse color bins have to agree.

When either equality is required at each admissible intermediate stage, apply the same proof to every prefix. An isolated nonzero first move would violate the constraint. With continuous paths it applies to cumulative amounts at each parameter. When closure allows a defect and later repair, two serialized updates can achieve the same final coordinates. The evidence must distinguish these cases. The structural gluing rule on actual overlaps does not impose the pointwise hypothesis.

## Counting check

On n equally spaced formal levels, signed changes of index d have $n-|d|$ possible starting levels for each participating coordinate with its stated sign. For either two-coordinate comparison there are two independent starting labels. The number of initial and final configurations satisfying that comparison and both sum laws is

$$
M(n)=\sum_{d=-(n-1)}^{n-1}(n-|d|)^2.
$$

There are $n^2$ stationary cases for each comparison. The two mixed pairs without any cross-comparison give $M(n)^2$ cases. Both comparisons together leave n stationary cases. For six levels the replay obtains 21,316, 146, 110 nonzero and 6 respectively. The eight-level control gives 118,336, 344, 280 and 8. The replay also checks 83,521 prefix families and every one of 512 relations on two three-element sets. These are finite logical controls.

**Continuation.** ER161 tests the explicit historical affinity law for a possible physical input change. It retains its own continuity variables and does not identify them with White coordinates.

