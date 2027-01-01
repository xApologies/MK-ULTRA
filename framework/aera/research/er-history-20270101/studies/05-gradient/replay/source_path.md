# Independent local reconstruction of the repository’s changing path

The [Science 01 work fixture](https://github.com/xApologies/MK-ULTRA/blob/b64366b63976aba49dfb657ad3d87b3bd4ddfe14/framework/aera/research/science01/run/foam/check.py#L277-L291) uses a driven three-site path with one changing weight. The [original table](https://github.com/xApologies/MK-ULTRA/blob/b64366b63976aba49dfb657ad3d87b3bd4ddfe14/framework/aera/research/science01/run/foam/results/work.tsv) records global work, not local currents. I transcribed its diagnostic inputs as exact decimal fractions, independently evaluated the update, and compared with the archived three global columns. The diagnostic uses a prescribed external probe and prescribed weights. It cannot be counted as a native prediction of bridge switching, a measured energy history, or a fitted coefficient for aera.

## What was tested

[The reconstruction](check_source_path.py) implements the two allocations in [the wave calculation](../forward/modal_current.md) without importing the archived program. For $n=1,\ldots,15$ it checks each site balance in rational arithmetic. Edge $i$ connects $i$ to $i+1$ for $i=0,1$. Write $P$ for the positive allocation on this path and $J'$ for its matched outgoing current. Both contacts are present throughout. The quantity tested at each update is
$$
 D_{i,n}=(P_{i,n-1}-P_{i+1,n-1})\,J'_{i\to i+1,n}.
$$
$D<0$ means the modal current runs from lower to higher **incoming stored amount** on that step. It is a density comparison only when equal measures or some other common increasing conversion preserve that ordering. The drive and work of changing weights are separate terms in the balance. This test is about an instantaneous downhill reading of the *entire current*. It does not rule out an additional downhill contribution or a response with memory.

## Results

| Test | Outcome |
|---|---|
| Three global terms on each of 15 updates | All 45 match the archived floating-point output with maximum absolute difference $7.171\times10^{-17}$ or less. |
| Three site balances per update, in each allocation | All 90 residuals are exactly zero. |
| Sign on the two edges at each of 15 updates, positive allocation | 20 downhill, 10 uphill, zero ties. |
| Robustness when using the original symmetric split | Nine uphill cases keep the same signs of both the current and the incoming contrast. These signs persist under any one fixed convex combination of the two allocations with their corresponding currents, by linearity. Some original symmetric site entries are negative. |
| Sums over the 15 updates in the fixture’s units | Modal change $-0.00884650$, probe work $-0.02297931$, graph work $+0.01413281$. Omitting graph work breaks the balance. |

At update 2 on edge $1\to2$, incoming positive storage is approximately 0.070496 at site 1 and 0.051686 at site 2. The signed transfer is approximately $-0.022133$, toward the larger amount. The [derived table](local_path.csv) gives the exact fractions. Each row is one edge. The final three global columns repeat for both edges of an update and must be summed only once per update.

The [independent ring example](../reverse/shell_inverse.md) removes the external probe and the changing coefficients entirely. It demonstrates why retaining the wave phase matters even when positive storage is known throughout.

## Provenance and replay

The source hashes at the pinned commit are SHA-256 `72c2dcbbfff37eb7b6d937d579f5cefae005d309a448a6f1020fc119cb79caa6` for the original check program and `4ae0ef9f239b3815f3b3c335a04818f6c8f065df604b9e98fe23b93345979f29` for the archived TSV. The optional argument to the replay is the path of that unmodified TSV. Without it the program regenerates all rational comparisons against the bundled derived table. It makes no network requests. A floating-point comparison tolerance in the replay is a software check and does not appear in the model.
