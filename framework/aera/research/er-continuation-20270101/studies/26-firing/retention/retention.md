# What can a firing direction remember?

**Finding.** A fixed firing affinity constrains a scalar. A unit direction in three dimensions can still carry a changing earlier orientation. The screened Helicon test connection allows the requisite rotations geometrically. The fixed-frame QMO implementation retains raw orientation histories but keeps the transported mismatch invariant. The correspondence between the curved motion, a native event and its subsequent ER update remains open.

## 1. Which part of the direction is free?

On a nonzero full-gap firing, historical rule (N.7b) requires $\kappa K=1$ with $K=(1+\sigma q)/2$ and $\sigma=\chi_i\chi_j\in\{-1,1\}$. Thus $q=\sigma(2/\kappa-1)$. This is conditional on a full isolated exchange using that rule. No coupling is selected. Work on a branch of constant sign product at firing. If it varies, compare events with the same product separately.

Test the geometric interpretation in which q is the dot product of two unit directions in one comparison frame. Moving data between addresses requires declared transports. At an earlier observation let the directions be $u,w$. From that observation to firing let their norm-preserving transports be A and B in oriented orthonormal coordinates. At firing put

$$
 v=Au,\qquad b=Bw,\qquad a=Aw.
$$

Then $q=b\cdot v$ and the earlier cosine is $p=w\cdot u=a\cdot v$. All three dot products are independent of coordinate choices if both arguments are transported consistently. The affinity need not use a dot product of these particular physical directions. That binding is an explicit hypothesis.

For $|q|<1$, the allowed v form a circle about b. Put $d=\sqrt{1-q^2}$ and $c=a\cdot b$. Then

$$
 cq-d\sqrt{1-c^2}\le p\le cq+d\sqrt{1-c^2}.
$$

Every value in the interval occurs by rotation on the circle. This gives a sharp test at fixed A, B and w. A changing earlier cosine can survive precisely when $|c|<1$ and the admitted directions actually sample different projections. A single synchronized transport $A=B$ forces $p=q$. A direction constrained to a single plane with b in that plane has at most two choices. Two independent fixed partner directions at the same instant with both dot products prescribed likewise leave at most two unit directions, since two independent planes intersect in a line. Sequential firings can have different data.

## 2. One repeated itinerary without a reset

Suppose the comparator returns by $B^{-1}$ after firing and the first direction follows return transport $A^{-1}H$, with H a fixed rotation in the firing frame. Both observations then recur on the same itinerary, with $v_{n+1}=H v_n$ and $w_{n+1}=w_n$. These are transport conditions on a candidate pair of paths. There is no new law for their selection. An event that changes direction on contact would have to be included in the actual transport and tested independently.

For three or more distinct firing directions on this orbit, constant q forces $Hb=b$. Indeed the directions lie on the same circle in the plane $b\cdot v=q$. Three distinct points on the circle span this affine plane. Its image under H has the same plane since the next three points are distinct. At $q\ne0$ the offset fixes the sign of b. At $q=0$, the alternative $Hb=-b$ would make H a half turn and give at most two points.

Let $\omega$ be the angle of H about b. It must be measured or obtained by transport. In any orthonormal coordinates on the transverse plane write $a=(g,h,c)$ and $v_n=(d\cos\phi_n,d\sin\phi_n,q)$, with $\phi_{n+1}=\phi_n+\omega$. Then

$$
 p_n=cq+d(g\cos\phi_n+h\sin\phi_n),\qquad
 p_{n+2}-cq=2\cos\omega\,(p_{n+1}-cq)-(p_n-cq).
$$

Three distinct returns force a change of p whenever $|c|<1$, because a fixed p allows at most two points. Conversely, two successive earlier readings recover the transverse components of $v_n$ with rows $(g,h)$ and $(g\cos\omega+h\sin\omega,h\cos\omega-g\sin\omega)$. Their determinant is

$$
 -(1-c^2)\sin\omega .
$$

This is an exact recovery criterion using the transported comparator and return rotation. The firing cosine alone cannot do the same. The recurrence also restricts this mechanism. For fixed geometry, any finite window lies on the image of one circle. A regular decoder of that window alone cannot cover an open set of higher dimension. For instance it cannot explain a dense orbit on the prior eleven-dimensional tori if the observed windows must reconstruct the entire state there. A smooth observation map with a smooth local inverse would require rank eleven there. An actual change of route or additional channels would need source evidence.

## 3. Can the r19 Helicon produce and read such turns?

Use the smooth screened test family of (32.351–353) and §32.301. In the round Maurer–Cartan frame write $z=\nabla k$ and $\mathcal B=*F=\alpha I+t[z]_\times$. Here $\alpha$ is the bracket contribution proportional to $k(k-1)$, distinct from the source amplitude in (32.351). The scale t is fixed by the coframe. Neither is adjusted. The existing direction load (32.338) is

$$
 L(v)=2\alpha^2+t^2\big(\|z\|^2+(z\cdot v)^2\big).
$$

For a fixed nonzero transverse component of z relative to b, five distinct firing directions on the circle necessarily include different loads. A fixed load lies on at most two planes $z\cdot v=\pm r$, each meeting the circle in at most two points. A gradient parallel to b leaves this load constant.

**A sufficient retained signal.** If the existing comparator and gradient satisfy $z\ne0$, $b\perp z$ and $a\parallel z$, then

$$
 L(v_n)=2\alpha^2+t^2\|z\|^2(1+p_n^2).
$$

Thus the firing load retains the magnitude of the earlier cosine. A known negative-cosine branch fixes its sign locally. This is an exact example of distinguishability conditional on the stated alignments. No curvature direction was inferred from the recorded scalar wave. In general a scalar load need not recover p.

**Geometric availability.** In the r19 $S^3\simeq SU(2)$ test, the adjoint action preserves the invariant inner product. The scaled Maurer–Cartan identification with the tangent spaces consequently gives norm-preserving transport as required by (32.332–333). This is one possible representation of the internal action. Its use for the physical Helicon needs a source identification. At a point where $k\notin\{0,1\}$,

$$
 \det \mathcal B=\alpha(\alpha^2+t^2\|z\|^2)\ne0.
$$

In the smooth nonconstant family such a point exists with $z\ne0$. A nonzero derivative persists on an open neighborhood where k takes more than two values. The three curvature values on coordinate area planes give independent infinitesimal rotations in the adjoint representation since the Lie algebra has zero center. To make this finite, take three small rectangular loops based there, one per plane, with common small first side r and respective signed second sides $s_i$. Smooth parallel transport depends smoothly on both side lengths. At $s_i=0$ the loop is identity. By the mixed area derivative in (32.273), its derivative in $s_i$ is minus r times the corresponding curvature action plus $O(r^2)$. Thus the derivative of the product in all three widths is invertible for small positive r. The inverse function theorem gives an open neighborhood of the identity in $SO(3)$. Finite concatenation reaches the connected rotation group by subdivision of a path from identity. The proof uses geometric loop dimensions, never propagation constants.

Accordingly the earlier alignment and return constraints are realizable **as smooth transports** when paths may be composed freely. At a single base address one may use separate loops realizing A and B to send w to the two specified directions and return loops realizing the two stated inverse compositions. This does not establish the required physical corridors, elapsed time, normalized Unit-String valuation, transfer eligibility, winding, or survival of any particular occurrence. Appending loops to a protected path is not justified by this construction.

**Chirality and mode tests.** Equations (32.162–168) distinguish a chirality orientation map and a joint action on a mode. A two-sign input alone at a fixed address has at most two outputs under a fixed map, so it cannot encode three distinguishable directions. A larger chirality fiber or an independently transported mode is needed. Check the full action intertwiner (32.168), compatibility up to the actual orientation equivalence, and the germ or evaluation requirements (32.179–181) on the supplied realization. A single unchanged global section evaluated repeatedly at the same address has a single value. Here transport acts on the incoming fiber state along a path.

If an exactly transported self-adjoint spectral operator S on this same real vector representation is claimed to equal the quadratic load operator, it must commute with H at a return by (32.172). Then $v^TSv$ is constant under H. It cannot be the varying load above. R19 already distinguishes load and spectral operator. The local ER signature (32.309) does not itself evaluate a propensity.

## 4. An executable control for what History stores

The [source replay](check_retention.py) reuses the earlier exact rational six-phase frame example. On its declared support each primitive state has one successor, so row normalization forces its mass to one. The schedules of marked sites are $(0,1,2,3,4,5,2)$ and $(1,0,2,3,4,5,2)$. We supplied the successive corridor labels R1 through R7 to the same fixed-frame row. This tests preservation in that implementation. It does not execute the complete physical stage sequence or assign any transfer to a mark.

The [replay receipt](source_run.txt) records 14 successful conditional steps. After the first mark, the relative **coordinate** rotation on the marked pair has cosine $1/2$ on one history and $-1$ on the other. Both end at $-1/2$ with identical displayed endpoints and distinct histories. Reversing each retained primitive path recovers the earlier coordinates exactly. Yet $\rho_v^{-1}G_{uv}\rho_u=I$ on every edge at every step. The pure frame action preserves that residual by cancellation. Equating the raw coordinate angle to the physical mismatch would manufacture a change.

The implementation appends an event's primitive path and frame word. For a fixed kernel, relation, protocol and future schedule at identical endpoints, the next event enumeration and masses coincide by inspection of the state read in the row evaluator. Validation checks earlier records. It does not quantitatively feed the differences back into this row. A history-sensitive kernel would be a different supplied input.

The separate H2 reconstruction at lines 370–535 uses scalar chirality. Its R1 alignment contributes to the weighted R4 assessment and R5/R6 gate. R2 computes exchange from surface and stocks and writes an environmental chirality record. The R loop has no explicit transported angle or Helicon mode supplying this comparison. This is a source limitation and says nothing about all possible kernels.

## Sources and reproduction

[Source ledger](../sources.csv), MK-ULTRA b64366b63976aba49dfb657ad3d87b3bd4ddfe14. R19 N-Nature.md 251–290, 0032-C17.md 2283–2365, 2418–2449, 2474–2492, 3392–3459, 3588–3673, 4141–4159, 4376–4456, 4608–4647, 5025–5149 and 5432–5469. GR_QMO_API_CURRENT_CANONICAL.md 65746–65940, 66061–66142 and 66152–66276. QMO configuration_lift.py 21–115, native_configuration_correspondence.py 36–196 and corridor_geometry.py 14–17, 78–166. H2 MK43U_H2_concurrent_traversal_reconstructed.py.txt 370–535. The six-site control is adapted from the preceding activation study's frame replay.

Run the checker with no arguments for symbolic identities and the saved receipt, or with a pinned source checkout to repeat all three controls. The geometric existence proof is analytic.

~~~sh
python -I -B retention/check_retention.py /path/to/MK-ULTRA
~~~

## 5. Bind the two projected examples to the replay

The checker also supplies the [two addressing sequences](../marks/marks.md) to the same unchanged fixed-frame evaluator. Each step uses the R2 corridor declaration. The designation is a permitted label in this evaluator and does not run the physical R2 exchange. In the frame convention the site rotation is the fixed sixth-turn matrix raised to minus the signed phase index. Thus the shown cosines match the scalar phase comparison. The projected event graph supplies the schedules. QMO supplies the frame update and the retained event path. The two tests call the source 77 and 72 times respectively, without a restart inside either test.

For the stricter synchronized test the earlier input History is exactly the length-12 prefix of the length-48 input History. Select donor 0 at both next decisions to compare what the same marked row receives. The last earlier edge endpoint, found in the retained records, is 5 then 0. Reversing the final 72-event History recovers the cosines at steps 9 and 45 as minus one and one half. With 12 and 48 steps completed both read minus one half. All displayed input fields, including the selected next address, agree. The checking program compares the full kernel rows and the next displayed endpoints and finds them identical. All transported residuals are identity in both tests. The earlier 77-step test compares the analogous reads after 10 and 46 marks, where selecting the next address matters because the two immediately previous site labels differ.

This resolves the storage question for the supplied fixed-frame realization. Neither conditional replay infers native eligibility of a supplied silent mark. Transferring this result to a physical Helicon would require persistence of its identity and a nontrivial orientation observable before the transfer decision.
