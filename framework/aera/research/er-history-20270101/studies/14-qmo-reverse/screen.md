# Testing the gravitational response independently of scale

Use the ER200 **three-dimensional spatial determinant branch** only. Let C be the aligned, positive cone matrix, n the squared lapse, S the positive spatial determinant and G the spatial metric. The shift is treated separately. The pinned ER200 code and its [replay](ER200_replay.txt) verify the original identities.

$$
 n=(S\det C)^{1/3},\qquad G=nC^{-1},\qquad
 \delta G=(\delta\log n)G-G(\delta C)G/n.
$$

On a fixed reference transverse screen with columns E such that $E^TGE=I_2$, take the trace-free part in two dimensions. The variation of the scalar drops out,
$$
 (E^T\delta G E)_0 = -[(GE)^T(\delta C)(GE)]_0/n.
$$
Use the reference screen for the perturbation. Re-orthonormalizing it separately for each target would set the comparison to zero by construction. If a physical frame changes, first identify the observations in the same chart and account for that transport. The determinant of a two-dimensional patch alone cannot be inserted as S.

Define the two-component shear of a real symmetric matrix H on the screen by $p(H)=((H_{11}-H_{22})/\sqrt2,\sqrt2 H_{12})^T$. For two allowed infinitesimal inputs on the same background, let $R_C$ contain the columns $p((GE)^T\delta C_i(GE))$, and $R_G$ those of the metric variations. Then $R_G=-R_C/n$ and $\det R_G=\det R_C/n^2$. A nonsingular response needs two independent cone shears. No scalar density or lapse adjustment can repair rank one. If working over complex Fourier amplitudes use rank over the corresponding field. Distinct phases of one input do not by themselves supply a second polarization.

Compare to the actual Time Shell differential, including every changing term in r19 (1.334). The variation of $\Xi W\Xi^T$ has three terms, including those from both outer factors. Both projected columns must agree with the independently predicted result. For a fully resolved origin also require the unprojected metric, gauge constraints and shift, the tensor action under rotation (r19 §1.42), a common physical propagation branch, positive pole strengths, and conserved source normalization. This necessary rank test proves none of those by itself.

## When unresolved labels can affect the metric

The full conditional ER200 metric depends on the cone, determinant and shift. If all candidate associations yield those same inputs at every required update, the reconstructed metric agrees even when labels are not recovered. Matching only the instantaneous site totals does not imply those equalities. A simultaneous permutation of channel indices and both weight axes cancels out of the tensor sum. A changed association at fixed endpoints is a different operation.

For a diagnostic symmetric off-diagonal pairing block with the same supplied nonzero weight w per link and fixed covectors, swap two receiver assignments. The change in the ER tensor, up to sign and the given gain, is $w(a b^T+b a^T)$, where a and b are respectively the source and receiving covector differences. On the screen its trace-free squared norm divided by the squared weight and gain is $2\|E^Ta\|^2\|E^Tb\|^2$. Thus an individual exchange is invisible if either projected difference vanishes. All six assignments give the same shear exactly when one side has three identical projected covectors, under these assumptions. This does not equate a continuity share with a physical edge weight. Varying strengths, background or frame requires recomputing the full differential.

The [symbolic check](checks/check_screen.py) uses a reference orthonormal chart for the first identity and arbitrary two-vectors for the second. The six-site comparison supplies neither a three-axis cone nor the physical screen.
