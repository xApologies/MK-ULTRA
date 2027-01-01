# Which marginal ER rates can come from a joint local evolution?

**Result.** The binary matching alternative in dynamics/selection.md can be assembled consistently across a finite network while keeping the cycle parity of the historical sign rule. If a jump may toggle the cut of one cell or of two adjacent cells, feasibility reduces to inequalities in one number per cell. On a regular six-neighbor bipartite network the largest worst-case ratio of upper to lower prescribed switching rates that always works is $5/4$. Above it, some assignments still work. The exact criterion decides.

## 1. Scope of the question

Use the sign parity of (N.7c) and Q 66199–66241, the necessary matching-pair rate conditions of ../dynamics/selection.md §4, and r19 (32.354–361). On each bond of a finite connected simple graph put one of the two perfect matchings $D,X$. Take a starting configuration and its orbit under cuts. A cut of a cell set toggles exactly the bonds with one endpoint in the set. Thus products of the matching signs around cycles remain fixed. Cell signs here may be viewed simply as a coordinate for a cut. This construction does not flip inherited chirality in a read-only stage.

Assume all single-cell cuts and all adjacent two-cell cuts are permitted elementary transitions. This is a **comparison of a local event class**, suggested by the attainable first-step cuts of ../history/routing.md. It is not implied by the threshold rule. That example uses real affinities. Here the bond states are binary. In fact the unforced averaging theorem prevents the stationary historical sign rule from implementing a nontrivial persistent switching process on its own.

At frozen context require the opening and closing intensities of a diagonal contact on bond $e$ to be $\alpha_e,\beta_e$ respectively even conditional on the current *full* graph. The crossed contacts have exchanged rates. At each graph state $z$ let $r_e(z)$ be $\alpha_e$ if $e$ is crossed and $\beta_e$ if it is diagonal. All rates have inverse Markov parameter units. This conditional requirement is stronger than a stationary active fraction. We construct a continuous-time Markov generator for the entire graph, with no assumption of independent edges.

## 2. Exact criterion

At one state write $x_i\ge0$ for the intensity of the cut of vertex $i$ and $y_{ij}\ge0$ for the intensity of the cut of the adjacent pair $\{i,j\}$. Write $\nu_i=x_i+\sum_{j\sim i} y_{ij}$. Each incident jump toggles $ij$ unless both endpoints participate. Hence
$$
  r_{ij}=\nu_i+\nu_j-2y_{ij}.
$$
A solution exists precisely when there are $\nu_i\ge0$ such that
$$
 \nu_i+\nu_j\ge r_{ij},\qquad
 (d_i-2)\nu_i+\sum_{j\sim i}\nu_j\le\sum_{j\sim i}r_{ij}
$$
for all bonds and cells, where $d_i$ is the number of neighbors. Recover
$$
 y_{ij}=(\nu_i+\nu_j-r_{ij})/2,\qquad x_i=\nu_i-\sum_{j\sim i}y_{ij}.
$$
The inequalities are exactly their nonnegativity. If distinct cuts have the same effect on the graph, add their intensities. Empty effects can be discarded. If the test passes in every state, the off-diagonal entries and the negative row sums on the diagonal define the generator. On functions of a single bond it acts precisely as the prescribed two-state generator, since every jump that toggles that bond gives the same value difference. The matrix exponential preserves this function space, proving the full two-state Markov law for that bond from any starting distribution. No claim of joint uniqueness follows.

## 3. A sharp uniform window

Suppose the graph is $d$-regular, $d\ge4$, and $0<l\le r_{ij}(z)\le h$ throughout. Take
$$
 t_i=\max_{j\sim i} r_{ij},\qquad \nu_i=t_i/2 .
$$
The first condition holds. For the second, the right side is at least $t_i+(d-1)l$, whereas the left side is at most $[(d-2)t_i+dh]/2$. The difference of left minus right is bounded above by
$$
 [(d-4)t_i+dh]/2-(d-1)l\ \le\ (d-2)h-(d-1)l.
$$
Consequently $h/l\le(d-1)/(d-2)$ guarantees a local construction in every state. This formula is a certificate, not a proposed microscopic preference for these intensities. Strict inequality gives $x_i>0$ at every cell. Single-cell cuts generate the orbit, hence the joint finite chain is irreducible there and has a unique stationary law for this chosen generator.

**Sharpness.** On a graph with a perfect matching place the upper rate $h$ on that matching and the lower rate $l$ on every other edge, for both directions of each bond. The first inequalities summed over the matching require $\sum_i\nu_i\ge |V|h/2$. Summing all the second inequalities requires
$$
 (d-1)\sum_i\nu_i\le\sum_{ij\in E}r_{ij}
 =|V|[h+(d-1)l]/2 .
$$
These contradict one another exactly above the bound. An even periodic cubic lattice has a perfect matching by pairing successive cells along the first axis. Thus the six-neighbor example gives $5/4$, inclusive for existence. This is an optimal guarantee over all assignments, not a universal restriction on individual bonds, other allowed jump sizes, or non-Markov processes.

## 4. How this joins the smooth result

The orthogonal screen inputs of contacts.md §3 produce complementary rates when the mirror identity holds. If all bonds share a positive reference rate and the response is continuous, sufficiently small perturbations necessarily meet the strict window on a finite regular graph. A joint switching law then exists on the cut orbit and gives both independent directional contrasts when the derivative is strict. This uses neither a fitted matching frequency nor independent bond sampling. It requires admissibility of the stated cuts and the directional assignment.

The common wave on the paired graph is independent of every such matching. The number $5/4$ controls the existence of a rate realization, not its ability to modulate that wave. The hidden difference block still sees changing matrices. The earlier full-support result applies on its varying irreducible blocks when sampled at a fixed positive interval with the unforced two-slice equation. The joint construction supplies no damping, constraint on hidden initial data, physical step duration or coupling to the Time Shell. A law that admits only individual bond toggles on a cycle already fails the parity condition.

Run check_joint.py for exact reconstruction on the 64-cell torus, a small full generator, and the symbolic sharpness calculation. Intervals in the tests are code diagnostics.
