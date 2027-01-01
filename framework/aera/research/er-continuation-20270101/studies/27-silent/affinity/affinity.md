# A silent phase mark cannot always be a contact exchange

The QMO historical family in r19 Nature (N.7b–c) is an independently testable alternative to the fixed-frame controller. It can weight transfer and stress through the historical affinity $K_{ij}=(1+\chi_i\chi_j\cos\theta_{ij})/2$. Here test the proposed identification of the temporal phase difference with that angle. This is stronger than the source. Use the recorded outgoing amount on an isolated directed contact, with no cancellation of unrelated inflows. Let $g=3/36=1/12$.

| Signed graph marks | Gap | Cosine before mark | Observed outgoing amount |
|---:|---:|---:|---:|
| 144 | $g$ | $-1/2$ | $g$ |
| 60 | $g$ | $+1/2$ | 0 |
| 12 | 0 | $-1/2$ | 0 |

Both nonzero-gap rows have strictly positive affinity for either sign product. Thus a nonzero historical coupling that implements a full exchange cannot make the middle row silent by an orientation sign choice. On the [two matched words](../marks/clock.md), the gap when 0 moves silently is zero in A and $g$ in B. The second silent mark would be inconsistent with a compulsory isolated historical exchange on an enabled edge.

One possibility is a distinct phase event outside the selected transfer channel. Equation (32.194) also gives a sufficient reason for no transfer when the link is below threshold. A zero observation alone cannot diagnose which restriction applies. A History of positive transfer events only can miss an essential phase advance.

## Contrast in the historical stress, even with fixed signs

As a separate diagnostic, evaluate the source stress on the full nearest-neighbor ring at the one intermediate reading where the words differ. Do not apply six simultaneous fluxes to the archived stocks. In site order 0 to 5 the two stock rows in units of $1/36$ are $(8,5,5,5,5,8)$ and $(8,5,5,5,8,5)$. On the shared edge 5 the phase cosine is respectively $-1$ and $+1/2$. On the two exterior edges 0 and 4 it is $-1/2$ and $-1$.

Write $s=\chi_5\chi_0$. At endpoint 0 put $r=\chi_0\chi_1$, and at endpoint 5 put $r=\chi_4\chi_5$. With the same signs in the two comparisons, each endpoint's stress obeys
$$
 S_A=g(1/2-r/4),\qquad S_B=g(1-r/2+s/4),\qquad S_B-S_A=g(2-r+s)/4 .
$$
The last expression is nonnegative. This comparison uses weights from the historical family, not the normalized R4 score.

On the restricted branch with fixed signs through these events, common coupling, the same full-gap exchanges and the same firing cosine, the sign products on edges 0, 4 and 5 must agree. Indeed they have all fired or will fire with $1=\kappa(1-\chi_i\chi_j/2)/2$. With $r=s$ the contrast is exactly
$$
 \boxed{S_B-S_A=g/2=1/24}
$$
at **both** endpoints. This is expressed in the comparison's continuity units. It is a stress difference, not a new transferred amount, strength or response coefficient.

If the two endpoints use the same historical stress threshold, their decisions at this reading agree with each other within either passage. Both may flip, or neither. An isolated one-endpoint flip cannot occur under these conditions. Equation (N.7c) therefore preserves the product of the two endpoint signs at that reading. This eliminates a particular route from the extra stress to an affinity change through sign parity alone. It leaves the possibilities of a different angle, another neighborhood, a separately sign-sensitive rule or asymmetric incoming products. No such flip is inserted into R4–R6, where inherited chirality is read.

**Checks.** [Exact script](check_affinity.py) verifies the mark table and all 64 site-sign assignments. Sources are [listed here](../sources.csv), especially N-Nature.md 251–290 and 653–794, canonical QMO 66152–66276 and r19 C17 2592–2622.
