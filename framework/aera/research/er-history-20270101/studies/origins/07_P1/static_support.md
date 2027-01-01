# Static gravity sets a minimum support on the three-mark control

**New comparison result.** The static tidal test already requires a distributed change under the endpoint memory rule. On the archived unit cell, no collection of five or fewer signed transfer bonds, even disconnected, produces the full static cone perturbation. Six suffice if arbitrary signed incidence flows are allowed. The gradient form of historical flux needs exactly ten nonzero differences, as established in the companion proof in [reach.md](reach.md). These are first-order tests of the specified trial readout, with the marks and the overall clock conversion held fixed.

## Common calculation

Use the 24-site, 33-bond cell and the third mark of the handoff’s traveling comparison. On each bead use the nine-ring, spokes $(0,9),(2,10),(4,11)$ and core triangle $(9,10,11)$, adding 12 on the second bead. The bridges are $(12,0),(14,2),(16,4)$. Let $B$ be incidence with positive tail. Place three columns of unit marks $d$ respectively on $(14,2),(16,4),(0,1)$.

In this coordinate system write $L=BB^T$, $R=d-B^TL^+Bd$, $C_0=R^TR$. Take the six symmetric entries in order $(11,22,33,12,13,23)$. Let $c$ collect the entries of $C_0$ and let row $e$ of $M$ contain the entries of the dyad of row $e$ of $R$. For fixed marks, differentiation of the minimized energy gives

$$
\operatorname{vec}(\delta C)=M^T\delta w=A p,\qquad
A=M^T|B|^T/2,
$$

where the last equality assumes $\delta w_{ij}=(p_i+p_j)/2$ from site memory increments $p$. The static target $-2bI$ in the calibrated frame becomes $-2bC_0$ in the return frame. For nonzero $b$, testing its support therefore amounts to testing $c$ in a linear span. This does not determine $b$, supply the independent density change or show that matter excites the response.

## Exact minima without a connectivity requirement

| Adjustable inputs | Row vectors used to test the target | Minimum number of positions | Minimal groups of directions |
|---|---|---:|---:|
| Individual bond strengths | Rows of $M$ against $c$ | 5 | 56 |
| Site increments with zero sum | Rows of $[A^T\;\mathbf1]$ against $(c,0)$ | 5 | 1 |
| Signed transfers on the 33 bonds, $p=Bf$ | Rows of $B^TA^T$ against $c$ | 6 | A basis is displayed below |

These are different problems. A transfer changes two site amounts, and each such change affects all the incident strengths under the assumed readout. The sign convention makes a positive entry of $f$ an increment at the first listed endpoint and a decrement at the other.

**Proof by exact enumeration.** A minimum collection spanning a nonzero target is linearly independent, since a redundant vector can be dropped. Remove zero vectors and identify proportional directions. The lists contain 15, 18 and 27 directions respectively. For each subset of size $k$, test that its rank is $k$ and the rank after appending the target is also $k$. The replay uses rational matrices and integer row reduction. It examines all subsets in increasing size through five, including all 80,730 five-direction transfer subsets. There are no passing transfer subsets. Conversely the six transfers

$$
(0,1), (1,2), (2,3), (3,4), (4,5), (0,9)
$$

give a nonsingular six-column submatrix of $AB$. This proves the minimum and simultaneously demonstrates linear coverage of both full tensor variations and the static cone response by the same six locations when signed inputs can vary freely.

The unique minimum zero-sum site pattern uses sites $2$, one of $5,6,7,8$, site $14$, one of $17,18,19,20$, and site $22$. For the target $c$ the respective increments are

$$
4,\quad 115/8,\quad 396/29,\quad 17449/232,\quad -3110/29.
$$

They sum to zero. These numbers are a solution of a reachability test only. A proposed motion must generate its own coefficients before comparison.

## Additional restriction on a historical gradient

At fixed positive unit affinities, the historical update has $p=-\kappa L x$ with $x$ the incoming continuity perturbation. Under the further hypothesis equating this increment to memory, its actual transfer vector is $f=-\kappa B^Tx$. This has vanishing signed sum on every cycle. There is a strict distinction between a six-transfer incidence solution and a gradient solution.

**Six cannot suffice for a gradient.** Suppose exactly six bonds have nonzero differences in $x$. Remove them, leaving $q$ connected components. The potential $x$ is constant on each such component. The original cell has no bridge, verified in the replay by deleting each bond and checking incidence rank 23. Each proper component consequently has at least two crossing bonds. Hence $2q\le12$. The space of differences supported on the specified six edges has dimension at most $q-1\le5$. For this fixed partition the image under $AB$ is rational, but a dimension count alone would not rule out one prescribed static direction. To finish the argument one must test that direction against the allowed gradient subspace.

The exact test needs only the 27 bonds with nonzero response columns in $AB$. If a six-bond solution used a zero column, the unrestricted transfer test would succeed on at most five bonds. For every six-element subset of these 27, reject a support meeting a basis cycle in precisely one edge, since gradients have zero circulation. Also reject a selected edge whose endpoints still lie in the same component after deletion of the selected bonds, since then its difference vanishes. Exactly 472 subsets survive. In each case form the component indicator matrix $S$, one column per component. A gradient supported on that subset contributes through $ALS$. In all 472 cases adjoining $c$ strictly increases its rank. Thus at least seven nonzero bond differences are necessary even for the single static target.

For an initial upper bound, take potentials supported on $0,1,8,9,10,11$. The corresponding six columns of $AL$ are invertible. The potential differences then use at most eleven bonds, sufficient to reach every cone entry at first order. Neither a fresh potential at each step nor a freely selected flow is justified by this test.

## Sources and reproduction

* Earlier handoff, `01_New_results/A_Winding/geometry.md` L7–18 for the differential and marks, `travel.md` L5–14 for the third mark, `static.md` L7–15 and 17–38 for the target, and `winding.py` L5–19 for graph order.
* Bundled repository at `b64366b63976aba49dfb657ad3d87b3bd4ddfe14`, `framework/aera/r19/edition/chapters/N-Nature.md` L265–290, (N.7b–c), and `api/gr-qmo/api/GR_QMO_API_FULL_CURRENT/GR_QMO_API_CURRENT_CANONICAL.md` L66199–66239 for the actual conditional continuity rule.

Run `python3 static_support.py` with Python 3.10 or newer, SymPy and assertions enabled. The file rebuilds the graph without importing archive code. All support statements use the component hypotheses above. No physical identification between P1 and this cell is presumed.
