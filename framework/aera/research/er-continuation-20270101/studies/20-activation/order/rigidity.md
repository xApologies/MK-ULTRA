# Seven partially fixed bridge snapshots force local rigidity

**Statement.** Keep the same positive parameters of the six-site homogeneous, undriven D2 comparison. Use the positive reference signs after a fixed sign convention on each edge. On seven consecutive cuts suppose the bridge magnitudes agree with the wave on the two residues $i=(j-n)\bmod3$ equal to 1 and 2. Only residue 0 is allowed to vary. In a neighborhood of that wave the whole solution must agree with it up to a spatially uniform affine change of the field. There is no assumption of opposite-edge equality on the variations. This concerns nearby exact trajectories with fixed law. It neither demonstrates Lyapunov stability nor excludes distant solutions.

The [ordered correspondence test](lag.md) leads to just these partial constraints. They can also be checked independently. Use the dimensionless field F, bridge R and constants A,B,C in [the paired analysis](../symmetry/paired.md). Number the seven cuts from 0 to 6 by shifting the spatial and temporal origins together, adjusting the overall field sign if necessary. The reference has $R=(1,x,1)$ in residue order and gaps $g=DF$ with magnitudes $(3,0,3)$. At all interior centers,
$$
 R_{j,n-1}+R_{j,n+1}=(A-BR_{j,n}^2-Cg_{j,n}^2)R_{j,n}.
$$

**An exact preliminary bound.** At residue 1 the old residue is 2 and the future residue is 0. Therefore $R_{j,n+1}=1-Cxg_{j,n}^2$ there by $(A-Bx^2)x=2$. It cannot exceed one in the positive convention. This already excludes a strong-amplitude excess of the type required by the paired precursor when the preceding constraint is present. In any case the paired weak reduction contradicts the fixed weak magnitude directly.

## Differential of the constraints

Let $r,f$ be the first variations of R and F in the kernel of all given observations. Remove the two spatial means of the initial field pair. The mean is affine in time, so every f is now mean-free. All measured r vanish since the reference has nonzero amplitudes.

1. On cuts 1 through 5 the residue-1 center has zero gap. The preceding bound gives $r_{j,n+1}=0$. Together with the measured components this forces **all six** r to vanish at each cut 2 through 6.
2. At centers 3, 4 and 5 both neighboring bridge variations and the current one vanish. The only remaining term in the bridge differential is $-2CRg\,Df$. Both strong gaps are nonzero, so $Df$ vanishes on the four strong edges. These form two connected triples. Their mean-free field is $f_n=a_n u_n$, where $u_0=(1,1,-1,-1,-1,1)$ and $u_n$ is its cyclic right shift by n.
3. Use the field differential at cut 4. The r contribution vanishes. Let $L_n=D^T\operatorname{diag}(R_n^2)D/3$ and $k=x^2/3$. Direct evaluation on the two weak boundaries gives $L_n u_n=k(2u_n-u_{n-1}-u_{n+1})$. Hence
$$
 a_3u_3+a_5u_5=(2-2k)a_4u_4+k a_4(u_3+u_5).
$$
The three vectors are independent. The absolute determinant on their first three sites is 4. Since $0<k<1/3$, all three coefficients vanish.
4. At cuts 3 and 4 both f and r therefore vanish completely. Reversibility of the two-cut linearized recurrence forces the entire initial variation to vanish.

## From the differential to actual local uniqueness

The two-cut state has 24 real coordinates, reduced to 22 after fixing the two field means. Map it to the four recorded squared strengths per cut on seven cuts. This is a polynomial map into 28 coordinates. The argument proves its derivative has rank 22. Select a nonsingular 22-row minor and apply the inverse function theorem to those outputs. Thus exact agreement on the stated observations isolates the reference locally. The proof works also at the stability threshold. Far from the reference, changes of amplitude sign and other solutions require a new analysis.

**Consequence.** Under this restricted reading, a perfectly free history of the unused opening affinities still cannot produce nearby informative motion. More chronological words alone cannot repair that defect. An actual change must enter a constrained value or leave the assumptions of the comparison. This conclusion is specific to the proposed delayed proportional correspondence. Native ER rules do not require that correspondence.

[Algebraic and discrete checks](check_order.py)
