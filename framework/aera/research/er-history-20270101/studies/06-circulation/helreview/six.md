# A circulating amplitude that survives the Helicon half-turn test

**Result.** In the ring comparison, the four-site wave that circulates is odd under a geometric half-turn. If this is the Atlas involution, the even projector removes its linear amplitude. Six sites suffice to generate a circulating, even amplitude from a standing input. In this case a ratio of three actual continuity transfers predicts the change of signed circulation without a choice of transfer strength. The contact strengths, admissibility of the mode and identification of the half-turn still have to be checked on the same History.

## 1. Why the size of the ring matters

Frozen r19 (1.11–12), (32.405–414) and QMO 65230–65260 distinguish the structural Helicon record from its representations. On an admitted configuration set the optional half-turn reduction uses $P_+=(I+R_\pi)/2$, (32.419–428), (32.452–453), QMO 63826–63837. Test the geometric half-turn $j\mapsto j+N/2$ on an even nearest-neighbor cycle. This is one proposed embedding of that condition. In the earlier four-site solution $H_{j+2}=-H_j$, so $P_+ H=0$. The signed bilinear current can nevertheless be even. The even four-site sector has only the two alternating values $a,b,a,b$. These retrace one segment in consecutive-sample space, and for uniform wave weights the signed currents cancel around the ring. With fixed **positive** alternating weights the two-value sector has only one nonconstant oscillation and no sustained mean circulation on a bounded free solution. Two sites cannot form a simple cycle. Thus **six** is minimal here for a nondegenerate even polygon and persistent free circulation under fixed uniform final weights. No assertion about all Helicons follows.

On six sites take $H_{j+3}=H_j$. Label the three antipodal pairs by residues $0,1,2$. Edges $01,12,20$ in that quotient stand for the bonds numbered $0,1,2$ and their repeats three positions later. The opposite-site pairs form an equitable partition whenever the strengths repeat. With $Qx=(x,x)$, direct multiplication gives $L_6Q=QL_3$ and $T_6Q=QT_3$ for the ordinary Laplacian $L=D-W$ and normalized transition $T=D^{-1}W$ with positive degrees. These use (32.432–444), (32.475a) on a proposed carrier. They hold at every step below. The lift is fixed, so there is no extra transport term between successive slices. An actual ER site need not itself be a Unit-String configuration.

## 2. A gradient selects one pulse

Apply the historical simultaneous law (N.7b–c), QMO 66199–66239, to the six candidate bonds. Use a common fixed orientation mismatch $\theta$, initial signs all equal, $p=(1+\cos\theta)/2$, $q=1-p$, $0<p<1$ and $p\ne q$. Equal *mismatch* does not mean identical orientation. Three unit vectors with pairwise dot product $2p-1$ exist near $p=1/2$ since their Gram matrix is then positive definite. Repeat the three vectors. If the mismatch is instead the principal angle between full $SO(3)$ frames, three unit quaternion lifts with pairwise dot product $\sqrt p$ realize it, since their Gram eigenvalues are $1-\sqrt p,1-\sqrt p,1+2\sqrt p$. These are comparison geometries. The historical angular input alone does not select the orientation transports.

Use continuity $C_*+d(1,-1,0)$ repeated twice, $C_*>d>0$, and the source $\kappa>0$, $S_c$ for transfer and stress. Define $s=\kappa p$, $A=1-3s$, $B=1-\kappa(1+p)$ and $h=S_c/d$. Require $A,B>0$ and the averaging bounds $2\kappa p,\kappa,2\kappa q\le1$. The table uses the old state for both transfer and threshold. Stress is in units of $d$.

| Incoming depth | Affinity block | Continuity deviation in units of $d$ | Stress at 0 and 1 | Stress at 2 |
|---|---|---|---:|---:|
| 0 | $(p,p,p)$ | $(1,-1,0)$ | $3p$ | $2p$ |
| 1 | $(p,q,q)$ | $A(1,-1,0)$ | $(1+p)A$ | $2qA$ |
| 2 | $(p,p,p)$ | $AB(1,-1,0)$ | $3pAB$ | $2pAB$ |

For example the loss from site 0 in the middle step is $\kappa d A(2p+q)$ and the two currents into site 2 cancel. The rule flips sites 0 and 1 with their antipodes on the first two updates, then stops, if
$$
 \max(2p,2qA,3pAB)<h<\min(3p,(1+p)A).
$$
Thereafter the deviation decays by $A$ at each update. For $p=1/2$ and $0<s<1/9$ the upper endpoint is $3A/2$ and the lower terms are $1,A,3A^2/2$, all strictly smaller. Continuity of the inequalities proves a nonempty open range on each side of $p=1/2$. The exact midpoint does not produce a pulse. No threshold value or schedule was picked. These are upstream sign changes only. P1 and all read-only chirality stages remain untouched.

### Which gradient measurement predicts the change?

At depth 1 the three oriented net **continuity** transfers along $01,12,20$ are
$$
 (J_{01},J_{12},J_{20})=\kappa d A(2p,-q,-q),\qquad
 I_J=\frac{J_{01}+J_{12}+J_{20}}{J_{01}}=\frac{p-q}{p}.
$$
An independently established common increasing affine energy conversion preserves this ratio. No such conversion is implicit. The numerator is a sum over three consecutive directed edges on the six-site ring, equivalently once around the quotient. It doubles on the whole ring. It is a transient contrast. Its resistance-weighted version $J_{01}/p+J_{12}/q+J_{20}/q$ vanishes exactly because the driving differences telescope. The high and low sites have nonzero net export and import. The ordinary sum returns to zero once uniform affinity is restored. **This historical current never supplies a lasting directed throughflow here.**

## 3. A persistent response on the same ring

Test the following additional conditions. LinkAct equals historical affinity with a positive threshold no larger than $\min(p,q)$, the simultaneous switches are permitted by (32.183–196), and a common base wave weight $w>0$ multiplies that activation. The propensities in (32.191–192) have to implement the pulse on the changing bonds and preserve the other bonds. In particular, without neighbor forcing, the required propensity difference on a changing bond is $\Gamma^+(1-p)-\Gamma^-p=q-p$, reversed on return. None of these identifications is implied by QMO 66229. Use (1.46–53), QMO 53635–53683, with the instantaneous graph on stable vertex labels as a comparison, $U=c_A^2wp$, $V=c_A^2wq$, $0<U,V<1$. Here $c_A$ is the source graph speed. A free wave on the final sector is oscillatory and one exceptional step cannot cause asymptotic instability. Initial data must already supply the wave.

Let $X_n$ be the three values of the even wave at depth n and $X_1=(a,b,-a-b)$ with $X_0$ also zero-sum. Define
$$
 \Omega_n=X_{n,0}X_{n+1,1}-X_{n,1}X_{n+1,0}.
$$
The zero-sum plane is preserved by the unnormalized symmetric Laplacian. All three cyclic adjacent determinants at a given depth are therefore equal. Uniform weights act as $3U$ on this plane. The residual of the exceptional step relative to the uniform recurrence is
$$
 X_2+X_0-(2-3U)X_1=(U-V)(2a+b,a+2b,-3a-3b).
$$
Take the determinant with $(a,b)$ in the first two entries. For an independent unpulsed phase $\omega$ obeying $3U=2(1-\cos\omega)$ this yields
$$
 \boxed{\Omega_1-\Omega_0=(U-V)(a^2-b^2)
 =\frac{2(1-\cos\omega)}{3}\ I_J\,(a^2-b^2).}
$$
The final formula eliminates the common strength, transfer factor and baseline. It requires the specified ordering of the edges and sites. A zero observed contrast, equal squared amplitudes, or absent wave gives no conversion. The individual residuals above are stronger controls than the determinant alone.

For a standing input $X_0=\ell X_1$ the incoming determinant is zero. In the nonzero case the subsequent uniform recurrence gives $\Omega_n=\Omega_1$ for all $n\ge1$. For $n\ge2$ put $v=(X_{n+1}-X_{n-1})/2$. The symmetric wave current $J^{\rm wave}_{j,j+1}=U(X_{n,j}-X_{n,j+1})(v_j+v_{j+1})/2$ then has **spatial mean** $U\Omega_1/2$ at every update. To see this, telescope the diagonal terms and use the three equal adjacent determinants. The same mean holds on the full ring. The corresponding two-slice points $(X_{n,j},X_{n+1,j})$ form a nondegenerate triangle centered at zero. Straight interpolation winds once with sign $\operatorname{sgn}\Omega_1$ on the quotient and twice with that sign on the six-site polygon. The mode is half-turn even. The polygon orientation is measurable without an overall energy scale. It is not automatically a spatial spin or a topology class of the underlying native configuration.

## 4. Which quotient and normalization would survive?

**Descriptor classes.** To retain both post-event slices in the class-constant sector of (32.448–452), no descriptor class may mix two of the three distinct pairs of sample values. Each class must therefore lie within an antipodal pair. With positive nearest-neighbor weights, splitting one pair into singletons forces its two neighboring pairs to split under equitability. The two representatives of either neighboring pair have different weight into a given new singleton, one positive and one zero. Thus the only equitable partitions retaining both slices are all six singletons or exactly three antipodal pairs. A single global loop descriptor shared by all six cannot recover this amplitude as a class-constant field. This statement concerns the six-label embedding, without assuming that these are the actual descriptor classes.

**A discriminator for the preferred transition convention.** Equations (32.475a), §32.383 and QMO 65418–65458 distinguish $D-W$ from $I-D^{-1}W$. If the latter is used directly in a two-step wave comparison on the same labels, take $G$ as its multiplier. Matching the uniform phase forces $3G/2=2(1-\cos\omega)$. The middle transition rows on the triangle are $(0,p,q),(p,0,q),(1/2,1/2,0)$. Let $P$ subtract the ordinary mean. Subtracting the baseline response from the normalized update $X_2^N$ gives
$$
 \overline{X_2^N}=G(p-q)(a+b)/2,\qquad
 P X_2^N+X_0-(2-3G/2)X_1=G(p-q)(b,a,-a-b)/2 .
$$
The centered determinant jump is $G(p-q)(a^2-b^2)/2$, exactly **p times** the previous prediction at equal baseline phase. When this jump is nonzero the uncentered mean has acquired a nonzero step velocity, which drifts linearly on the subsequent free uniform graph. A centered observable may discard this drift. Bounded unprojected data on this particular normalized recurrence cannot. The normalized statement tests a direct substitution without a changing measure transport, new feedback or projection. It does not reject the Atlas transition as an admissibility operator. The simultaneous averaging matrix $I-\kappa L$ is itself stochastic under the historical bound and retains diagonal persistence. Its defect is $\kappa L$, unlike normalizing only the off-diagonal weights. There is no authority to equate these three operators universally.

## 5. What remains to qualify as a structural Helicon

| r19 obligation | What the example establishes | What still needs independent data |
|---|---|---|
| Loop support | The six contacts stay active through a weighted switch. | An admitted closed path, invariant valuation one, and the actual compatibility predicate in (32.406–410). |
| Orientation holonomy | Relative angles can be consistent. If actual transports are pure site frame differences, their product telescopes to identity. | An admitted transport along the loop. Local angles do not determine that product. QMO 66150–66192 explicitly separates these inputs. |
| Continuity circulation | The historical transfer contrast predicts a persistent modal current in the comparison. | The inherited edge-flow account of (32.408) must show what survives. An instantaneous historical cycle sum returns to zero. |
| Winding class | The interpolated wave polygon has nonzero, even winding on six labels. | A map preserving this class in the declared topology. A bare loop on a smooth defect-free simply connected base does not supply it. |
| Readability | The measured amplitudes are even and pass two specific equitable partitions. | The actual descriptor assignments, scalarized weights, admissible lift and spectral correspondence of §§32.349–358, 32.383–404. |

The same absorbed sign changes returning to their initial state do not by themselves erase History. The current response still needs graph work and its compensating energy account. The conditional metric construction, P1 hold and frozen r19 remain unchanged. Run `python3 -I -B check_six.py` for the algebra, strict-window check and exhaustive partition test.
