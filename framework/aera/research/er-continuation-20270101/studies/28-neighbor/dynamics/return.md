# Can older information reach the next firing?

**Yes in the unforced D2 comparison, if the information already resides in a different opposite strength sufficiently early.** It alters the amplitude on contact 5 one cut before the next chosen return. This is a transfer through the existing field and bridge equations. Whether the recorded order produces the required initial strength difference is a separate question.

## Choosing the return without a restart

Use [the previous derivation and notation](dynamics.md) and the [synchronized rows](../input/joint_history.csv). The reference phase for the first donor at 0 recurs at cuts 2 and 8 in the 72-mark comparison. The earlier silent swap is inside round 1. The second is inside round 7. One synchronized cut advances six projected marks. Those marks are not assumed to be native wave updates.

Compare two solutions initialized on consecutive slices 2 and 3. They agree in all fields and all other amplitudes. At cut 3 only, let $W_2[3]=1+\delta$, with $R_2[3]=\sqrt{1+\delta}$. Here $\delta$ is the difference being tested, not a new term or a physical coefficient. Both trajectories then follow the identical unforced D2 law. Invertibility allows distinct pasts. This is not an edit to a trajectory already fixed at both initial slices. It does not require or imply that the two projected words generate the difference. Work sufficiently near the positive reference for the finite interval in question.

## Exact propagation to cut 7

At cut 3 the field gap across 2 equals 3. At cut 4 the differences at sites 2,3 are $-\delta,+\delta$. At cut 5 the outer front at 1,4 has changes $-\delta/3,+\delta/3$, since both outward edges at 4 have unit normalized weight. At cut 6 the changes at 0,5 are $-x^2\delta/9,+\delta/9$, since the next weights at cut 5 are $x^2,1$. Each outward weight reads its preceding endpoint fields, so it cannot be changed by the front until after this use. At cut 6 the amplitude on 5 is still 1 on both solutions.

Write $d=(1+x^2)\delta/9$. The unperturbed gap on 5 at 6 is $-3$. On the other solution it is $-3+d$. Consequently at the **last opening before cut 8** the perturbed amplitude is exactly
$$
 z=R_5[7]=x+C d(6-d).
$$
Small nonzero changes therefore already separate the two amplitudes. A source difference first assigned at cut 4 on the opposite weak edge cannot beat this timing. Its current field gap is zero. The first possible change in its neighbors' fields is at 6 from the strength at 5, reaching the target gap at 8 and its amplitude at 9. This timing is for opposite-amplitude-only differences with the other incoming data matched. It is not a bound on other carriers.

## Exact response at the firing opening

Let $e=g_5[7]$ on the perturbed trajectory. Its reference value is zero. The reference relation $A=2/x+yx^2$ gives the exact finite difference
$$
\begin{aligned}
 R_5[8]-1
 &= (2/x+yx^2-yz^2-Ce^2)z-2\\
 &=\frac{2(1-x^3y)}{x}(z-x)-y(z+2x)(z-x)^2-Cze^2 .
\end{aligned}
$$
The gap e is determined by the same solution. It must be kept even though the reference gap vanishes. The first derivative with respect to the initial weight difference at zero is
$$
 \frac{4C(1+x^2)}{3x}(1-x^3y).
$$
For $x^3y<1$ the first-order change has the same sign as the input. For $x^3y>1$ it has the opposite sign. At **$x^3y=1$**, the linear response vanishes, but
$$
 R_5[8]-1=-y(z+2x)(z-x)^2-Cze^2<0
$$
for all sufficiently small nonzero inputs of either sign. Indeed $z>0$ and $z\ne x$, with a nonzero linear change at 7. Smoothness of the finite recurrence gives $e=O(\delta)$. The drop is of exact quadratic order. The effective normalized weight $R_5[8]^2$ has the same sign of change on the positive branch. These conclusions neither fix the physical parameter region nor prove stability.

**Boundary.** The calculation identifies an earlier input that can matter. A real contrast in the initial opposite strength would also alter the intermediate field record, starting at 4. The archived record is exactly the reference, so it provides no such contrast. No formula equating an H2 memory difference with $\delta$, or with an ER reconnection term, is used.

[Independent tangent and identity checks](check_return.py) propagate the coupled derivative on all sites and edges. See [the source ledger](../sources.csv) for the homogeneous D2 equations and their exploratory status.
