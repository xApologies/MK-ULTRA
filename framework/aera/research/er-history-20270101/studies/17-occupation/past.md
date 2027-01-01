# Does linked History itself populate the two angular amplitudes?

## Direct signed experiment

Use the [storage inverse](storage.md) at the saved scalar field. Let $q=H/h$ and use the existing Eulerian momentum difference, which compares the **same** site at two updates. Dividing by $q_j(n)-q_j(n-1)$ returns h everywhere. Even if this value is copied onto all members, the two contrast coefficients vanish. This evaluates a specified readout. A record without slot-resolved measurements does not establish that a different microscopic readout must vanish.

What if an individual compares its actual previous site instead? On arrival at j it came from $j+1$, or it waited at j. Its path difference is exactly
$$
 H_j(n)-H_{\rm prev}(n-1)
 =\pi_j(n)+{\bf1}_{\rm arrived}\,[H_j(n-1)-H_{j+1}(n-1)] .
$$
The correction is constant on the arriving triple. Each such indicator is a row of F. Consequently projection onto K kills the correction, even if divided by a known nonzero factor at that receiving site. The normalized path inverse therefore has zero global class contrast too. Before normalization the path and site momentum project to the same second direction of the [image test](image.md). More generally, any additive score common to the members of each particular crossing is killed, whatever the event weights. An unweighted global projection is different from normalizing by local class populations.

On the full periodic record, an even stronger statement follows from [the simultaneous shift](rotation.md). Suppose the scalar record alone determines a **unique**, aligned, time-independent class amplitude triple $f_t$ equivariantly, without an external time origin, absolute site labels or extra angular fields. The input is invariant under $(j,n)\mapsto(j+1,n+4)$ with its induced track permutation. The output must be fixed by the resulting three-cycle of starting classes. Therefore $f_0=f_1=f_2$ and its component in K vanishes. This fixed-point argument also covers nonlinear rules. It does not constrain an independent angular input, a nonunique choice, a frame set by additional physics, or an anchored History. The following test treats anchored time explicitly.

## How much could a local anchored reread distinguish?

At one cut, let a site use any scalar function of each member's previous d move-or-wait decisions. Allow an independent rule at each site and cut, and allow the already supplied angular inputs to enter that rule. The function is constant on identical words at the same site. A receiver in the first three tests can check the resulting means or outputs by class. This is a capacity test without any chosen parameters, not an assertion that the observer knows classes natively.

For class t and word w, N counts members currently at the site and M counts those about to depart, grouped by these two labels. Let $D=\operatorname{diag}(N\mathbf1)$. All three classes are present. At a moving site there is one departure per class.

- Arbitrary resident class means f can be represented exactly when $N a=D f$ can be solved for every f, equivalently rank N is three.
- Arbitrary outgoing class values require rank M three at each moving site.
- Requiring the **same** word values a for both observations requires equality of the ranks of $[N;M]$ and its augmentation by $[D;I]$, where the semicolon denotes vertical stacking. At an idle site use the first condition.
- To recover every member's class exactly, each occupied word column of N must meet a single class.

All tests include the constant vector automatically, so testing the full three-vector is equivalent to testing both contrast directions as well. The [checker](checks/check_past.py) uses the decision rules with the two saved initial steps, checks identical suffix structures up to live class rotations over all 18 cuts, and determines the smallest d for each test.

| Route | Resident means | Outgoing samples | Both at once | Individual class |
|---|---:|---:|---:|---:|
| 1 | 4 | 6 | 9 | 9 |
| 2 | 3 | 3 | 5 | 5 |
| 3 | 3 | 3 | 4 | 4 |
| 4 | 4 | 7 | 7 | 8 |
| 5 saved | 5 | 8 | 8 | 9 |
| 6 | 3 | 4 | 6 | 8 |
| 7 | 4 | 11 | 11 | 12 |

The tests use cyclic suffixes to characterize all starting phases. Each bound is also seen without wrapping on a cut with enough prior decisions. They give no permission to read preceding decisions before they exist. These counts concern sharply different tasks. Eight choices can support the current means and departures on the saved rule even though a ninth is needed for individual classification. Recomputing arbitrary word values at each cut is more permissive than transporting a fixed scalar on each occurrence across cuts.

The source requirement in r19 (8.3–5) is to pass a representative through transport, rereading and closure on an admitted History. Having enough words to address a class does not supply its signed physical value. A longer record can resolve where a supplied input belongs without producing a nonzero gravitational response.
