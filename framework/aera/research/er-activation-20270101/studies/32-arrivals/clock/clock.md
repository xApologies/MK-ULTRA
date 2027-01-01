# Can an arrival affect the next gate in time?

**There is a reading opportunity on every observed relay with a shared occurrence, provided each silent mark advances the ER update.** The relay count is already predictable from the projected orientation before arrival. At the synchronized second payment the inherited field also fixes the effective weight under the D2 identification. These are separate tests of timing, specificity and physical effect.

## Exhausting the interval

Choose successive positive payments $j\to i$ and $i\to i-1$, with $i=j-1$ modulo six. Stop at the first intervening payment anywhere. Let $A,B$ be the respective archived mover sets, $N=|A\cap B|$, and $k$ the number of intervening silent marks. The [checker](check_clock.py) uses the [projected graph](../input/all_steps.csv) and the [assigned occurrences](../input/strand_history.csv). It explores silent paths until the next payment and checks for silent cycles. Each row below counts distinct starting phases and intervening words per sender. Counts are independent of any sampling law.

| Intervening marks for $j=0$ | Phase paths | $N$ | Post-arrival reads before the gate, given one update per mark |
| --- | ---: | ---: | --- |
| None | 5 | 0 | None |
| 1 or 3 | 2 | 0 | Cut 1 |
| 5 | 4 | 1 | Cut 1 |
| 5 then 2 | 1 | 1 | Cuts 1 and 2 |
| 2 then 5 | 1 | 1 | Cuts 1 and 2 |

Rotate site names for other senders. All 78 phase paths occur within the finite 18-layer comparison, with 452 lifts counted by starting count vector and word. The separate cyclic comparison gives 468 lifts. In every case both sites start at the same local mark count and $N$ equals the number of intervening marks at $i$. This is a property of the assigned occurrence transport. It cannot be used to force a different admissible transport to conserve the same intersection.

Write $m_\ell$ for completed marks, $r_\ell=(-2\ell-m_\ell)\bmod 6$ and $p_\ell=\cos((r_{\ell-1}-r_\ell)\pi/3)$. On these paths,

$$
N=p_i+\tfrac12 \quad\text{before and immediately after the first payment},\qquad
p_i=-\tfrac12,\quad N=2(1+p_j)\quad\text{at the second gate}.
$$

Indeed the two directed differences in sixth-turns begin at $(2,2-N)$. The first mark changes them to $(3,2-N)$. Each local silent mark at $i$ adds $(-1,1)$, and all other intervening marks leave them unchanged. This also explains a matched-duration example. After prefix 14, use 055. After prefix 10432215054, use 035. The interval stocks agree at every cut and the overlaps are one and zero. The outgoing cosine already differs before either arrival. The historical affinity in r19 (N.7b) would be $3/4$ versus $1/4$ for a common positive chirality product **if** these angles realize that mismatch. The ER propensities in (32.192) have no such identification here. An overlap contrast by itself cannot isolate a new R5 read.

## Which information can enter the update?

Set local cut 0 immediately before the first payment, cut 1 after it, and $f=1+k$ immediately before the next payment. Under (32.191) and (32.194), if a mark advances one ER step and rates use pre-choice inputs, a fresh witness available at cut $r$ can first affect activation at $r+1$. Thus the allowed reads are exactly $1\le r\le k$. A witness generated **after** the silent mark at 5 can affect this gate only in the order 5 then 2. If a round gives one update using only the opening state of the round, any arrival within that round is too late for the gate at the next round boundary. An event-dependent update or a direct base-weight read needs its own ordering test.

A controlled comparison starts after prefix 143, phase 002202. Compare 0525 and 0255. Both use exactly the same mover sets and stock samples. The projected count states differ only at local cut 2 and rejoin at 201201 before the second payment. At cut 2 the outgoing cosines are $-1/2$ and $+1/2$, respectively. The unrestricted graph permits an immediate payment at 5 on the first branch, whereas 5 is still silent on the second. Under common pre-choice inputs through cut 1, activation on the two branches is equal at cut 2. If the shorter 055 payment is physically allowed there, **both** branches already meet the activation threshold at that cut. The order-dependent offer then needs more than the threshold alone. Taking that shorter payment after 143 would violate the one-mark-per-site round constraint.

Cut 2 is the sole differing projected state available to affect the cut 3 gate by that update. At equal activation $a$ the raw proposal difference is

$$
\Delta q=(1-a)\Delta\Gamma^+-a\Delta\Gamma^-+\Delta R.
$$

With a common positive base the strengths differ exactly if $\Delta q\ne0$, $\max(q_1,q_2)>0$ and $\min(q_1,q_2)<1$. If both payments occur, both clipped values must also meet the threshold. A contrast formed earlier survives one intervening common update only when its slope $1-\Gamma^+-\Gamma^-$ is nonzero and clipping does not merge the proposals. This follows by subtracting the affine proposals and checking the two constant regions of the clip. No rates are supplied.

## Synchronized field check

Exactly 100 of the inherited 400 two-round schedules contain this adjacent paid pair at sites 0 then 5. There are 40 intervals of type 055 and 30 each of types 0525 and 0255. The latter form 30 matched order swaps. Every second payment uses the gate after six completed marks, and all have $N=1$ under the archived assignment. No variation of $N$ is available within this particular synchronized test.

For the homogeneous unforced D2 comparison of study 27, put $X=H/h$, $g_\ell=X_\ell-X_{\ell+1}$ and $W_\ell$ equal to the normalized squared amplitude on contact $\ell,\ell+1$. The site 5 field equation is

$$
3(2X_5[n]-X_5[n-1]-X_5[n+1])=W_5[n]g_5[n]-W_4[n]g_4[n].
$$

At round cut 1 the [field rows](../input/joint_history.csv) give $(g_4,g_5)=(-3,0)$ and $(X_5[0],X_5[1],X_5[2])=(-1,1,2)$. At cut 4 both tuples reverse sign. Hence **$W_4[1]=W_4[4]=1$**. The same calculation gives one at cuts 7, 10, 13 and 16. The inverse uses no occurrence rule. It survives a reassignment of movers that preserves those fields, units and equation.

If the directed $5\to4$ ER product is identified with this symmetric weight in common units, no net strength difference can survive at those synchronized gates while the same fields are retained. A change in activation at a common positive base would contradict that joint hypothesis. A changed base can compensate an activation change. The field rows alone place no such restriction on the asynchronous intermediate cut, and the projected angle alone supplies no native activation law.
