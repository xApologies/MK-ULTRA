# Independent challenges • 26 December 2026 • private

Both central calculations survive. This is a post-evaluation check, separate from the locked protocol and any new sample. I reviewed ../protocol.md, ../predict.py, ../infer.py, ../dimension.md and ../field.md. From the kit root run `python -B -X utf8 run/challenge/test.py OUTPUT` and compare [checks.json](results/checks.json). The test reads no prior code or trial files. Paths, relabeling, nuisance absorption, matrix ranks and collisions use exact rational arithmetic. Only sine evaluation (absolute error below \(10^{-15}\)) and a separate normal-tail design calculation use floating point.

## P1–P2 • Detector propagated backwards

Instead of evolving the full system or a reduced pair, place detector weights \((-1,-1,1,1)/4\) on the two copies at each endpoint, in order of increasing x. Propagate this row backward along individual microscopic edges, including the internal pair. The resulting row on the common initial history is
\[
 d^T[(2I-L_A/4)(I-L_r/4)-I],
\]
where \(L_r\) is the full first routing Laplacian with signed defect and \(L_A\) the full second one. Subtract the two rows for \(r=B,A\) and give the two copies opposite initial signs. Only two hops are needed. There are 28 contributing spatial sites for nonzero imbalance. Summed over transverse coordinates, the exact coefficients at \(x=-1,0,1,2\) are
\[
 \epsilon(-1,-1,1,1)/16 .
\]
For a pulse localized in all three coordinates the origin coefficient alone is \(\epsilon/48\). For a transverse-uniform sine of phase step \(q=2\pi/N\), the four coefficients give \(\epsilon(2+2\cos q)\sin q/16\), verifying the refinement distinction. Both identities hold on all three test tori. The backward rows have degree at most two in \(\epsilon\), so agreement of the rational coefficients at five distinct values suffices for polynomial identity. The physically admitted interval still requires nonnegative conductances. Swapping both copies throughout conjugates the matrices at opposite imbalances. An unlabelled pair cannot fix an absolute sign.

**Attribution check.** At \(+0.05\), before additive nuisance, the four pulse readings are \((1/120,7/960,-1/120,-7/960)\). The rival adds \((1,-1,-1,1)/1920\) to the balanced response. The contrast therefore agrees exactly. The raw vectors differ by \((1,1,-1,-1)/128\), which is absorbed by increasing the rival preparation bias from \(-0.004\) by \(1/128\), inside the stated bound. Equal covariances then give equal full Gaussian laws. With the same externally fixed bias only the contrast has this degeneracy. Independent normal tail bisection gives power 0.9441769090 at 0.025 and 90% sensitivity 0.0231442852. No empirical holdout was used for this calculation.

## T2 • Independent quadratic samples

For each normal construct four rational vectors spanning its kernel and add their six pair sums. Evaluating a quadratic form on those ten rays gives all its restricted entries by polarization. Rational elimination, using distinct oblique hyperplanes, yields ranks 10, 14, 15 whether the third normal is independent or is the sum of the first two. Repeating the first plane yields 10, 10, 14.

For \(a=(1,2,-1,1,2), b=(0,1,3,4,-2)\) add \((ab^T+ba^T)/100\) to \(2I+\mathbf1\mathbf1^T\). The perturbed minimum entry is \(49/50\). Both measured forms agree exactly on each of the first two planes. At normal \(a+b\) they differ by as much as \(49/50\) on the ten selected rays. The rank result concerns one constant symmetric increment with the other metric data held fixed.

**New precision limit.** Let the normals be \(e_0,e_1,e_0+h e_1\). At every tested nonzero \(h\) the rank is full. Yet the unit-operator-norm ambiguity \(e_0e_1^T+e_1e_0^T\) compresses to zero on the first two planes and has restricted operator norm \(2|h|/(1+h^2)\) on the third, since \(x_0=-h x_1\). For orthonormal plane frames and maximum operator norm of the three responses the inverse norm is therefore at least \((1+h^2)/(2|h|)\). At \(h=10^{-4}\) this exceeds 5,000. Exact uniqueness alone gives no uniform noise tolerance.
