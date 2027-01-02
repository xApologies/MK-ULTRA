# The required direction is already encoded on the preceding cut

**Finding.** On the archived orbit one can locate the future zero-gap pair using only the prior incoming stocks. With the same phase interpretation and test stress as Study 34, the sum of three consecutive signed bridge momentum responses has exactly the required direction and relative magnitude in normalized coordinates. This algebraic equality does not turn the sum into a physical weight update. The existing drift would introduce an extra factor if it received the sum as a momentum.

## 1. A prior address, with no look ahead

Number a contact by its endpoints $j,j+1$ modulo six. Use the unforced synchronized cuts $t=0,\ldots,16$, asking which contacts are silent at $t+1$. Here *silent* means a zero field gap. A zero debit at a single local mark in the asynchronous comparison of Studies 27–32 is a different test. Let $C_i$ be the incoming stock and $E_i=(C_i+C_{i+1})/\max_k(C_k+C_{k+1})$ the gross exposure comparison of Study 30. The incoming stocks in units of $1/36$ repeat $5,8,5$ from the center at cut $t$. The minimum exposure occurs on the two contacts with stocks $5,5$. For either minimizer $j$ the earlier data and their later roles are

| Contact | Earlier stocks | Earlier exposure | Earlier role | Later role |
|---|---|---|---|---|
| $j-1$ | $8,5$ | $1$ | O, weak | R, strong |
| $j$ | $5,5$ | $10/13$ | L, strong | O, weak |
| $j+1$ | $5,8$ | $1$ | R, strong | L, strong |

This is also a local strict minimum. The magnitude of the site field at $j+1$ is twice the common reference, another prior locator in this ordering. The two adjacent exposures agree. To tell which neighbor was weak, use the ordered endpoint stocks or the zero field gap on $j-1$. The selector fixes a pair up to the opposite copy. It does not assign an individual share. There is no need to inspect the next field or realized payment in making the prediction. The table checks it afterwards on both copies and all 17 steps. The archived pattern could be recognized from a single prior slice, so success on this orbit cannot establish an independent causal effect of older order.

### Occurrences

On every one of the 34 selected contacts the three movers from $j+1$ on layer $t$ join five residents at $j$. The outgoing payment from $j$ on layer $t+1$ crosses $j-1$ and has three movers, exactly one of whom belongs to the former incoming triple. At this second cut the link $j$ has zero field gap. These assertions were checked from all 648 assigned strand actions. At $t=0$ choose $j=5$. The arrivals are $0,16,26$ and the next departure is $0,5,9$. The incoming triple can be identified after the first payment. The outgoing choice is a later check and may not be used as a prior input.

Studies 31 and 32 distinguish this particular assignment from the larger set of possible routings. The overlap is not forced by aggregate continuity or by the exposure minimum. The successful prior locator requires no personal identity test. Under one activation update per layer, a record formed only after closing layer $t$ cannot retroactively enter an opening-state evaluation on that layer. If intermediate marks are physical updates their actual order is needed.

## 2. The three existing kick rows

Use the equal-length phase projection, positive signed D2 branch and metric-conjugate impulse comparison of Study 34. Here $b$ denotes the **unit** tensor row after division by the common metric factor. Let $\zeta_i=\exp(i\pi Z_{t,i}/3)$ and identify a unit row with a complex number. In the declared screen the link row is $b_i=\zeta_i\zeta_{i+1}$. The three roles have rows
$$
b_O=(1,0),\qquad b_L=(-1,\sqrt3)/2,\qquad b_R=(-1,-\sqrt3)/2.
$$
The earlier endpoint squares satisfy $\zeta_{j+1}^2=b_O$ and $\zeta_j^2=b_R$. This comparison requires the physical identification of the screen with the recorded axes. The phase labels alone do not supply it.

Write $Q$ for the real rotation by $-2\pi/3$ on **columns**, so the impulse at the earlier time is expressed as $J'=QJ$ in the Study 34 convention. The row $b_R Q=b_O$. Thus the required signed change $-(1-x)b_R$ acting on $J'$ is exactly $-(1-x)b_O$ acting on $J$. It points opposite to the earlier weak neighbor's tensor in the original input convention.

On the same branch the derivative of the impulse on contact $i$ with respect to $J$, divided by the common strong amplitude and metric factor, is $K_i=(r_{t,i}/u)b_i$. This follows by differentiation of the squared bridge weight in the test matter coupling. The three earlier rows are $x b_O,b_L,b_R$. Since the unit directions sum to zero,
$$
\boxed{S_j=K_{j-1}+K_j+K_{j+1}=-(1-x)b_O,\qquad S_j Q^T=-(1-x)b_R.}
$$
No numerical choice of the unknown ratio $0<x<1$ is involved. Among scalar combinations $aK_{j-1}+bK_j+cK_{j+1}$ with weights independent of $x$, equality for the whole interval forces $a=b=c=1$. Compare the coefficient of $x$ and then use independence of $b_L,b_R$. In this restricted family the center term is indispensable. This uniqueness does not extend to evolving weights, other inputs or the choice of dynamics itself.

## 3. Two failed shortcuts

1. Every consecutive triple gives the same sum on a synchronized cut. Applying it as a common normalized weight change to **all** contacts gives zero metric change because the six tensor directions sum to zero. The location of the response matters.
2. Suppose only the selected pair were given the sum as an additional normalized momentum kick. In the signed drift, the normalized weight response to any kick row $K$ is $(r_{t+1,j}/u)KQ^T$ after removal of the common factor from Study 34. The selected pair has $r_{t+1,j}/u=x$. The extra response would be $xS_j Q^T$, leaving a residual $-(1-x)^2 b_R$. This trial fails for every interior $x$. It is a diagnostic, not a proposed extra kick.

The quantity on the left of the boxed identity is a sum of normalized momentum sensitivities. The comparison on the right is a required normalized weight sensitivity, with the two side responses held fixed. The algebra locates the information. Whether the native pre-gate operator actually reads, transports, selects and converts it at the required time is a separate dynamical question. A signed force on the bridge, the activation of a directed occurrence and the symmetric metric weight require their own maps.

## Reproduction

Run `python -I -B -X utf8 history_check.py` with SymPy. [Field and stocks](input/joint_history.csv) and [assigned occurrences](input/strand_history.csv) are the Study 32 inputs. The checker uses no wraparound between the last and first cuts. For prior scope see Study 30, `history/invariant.md`, Study 32, `ancestry/readiness.md` and Study 34, `stress_transfer.md` §3 and `silent_link.md` §§1–3.
