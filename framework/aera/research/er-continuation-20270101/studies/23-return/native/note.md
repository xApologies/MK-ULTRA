# Does a returning current meet the same active event?

## 1. Three threshold regimes

Use the [matched reference](../input/joint_history.csv). Let $j$ label the bond from $j$ to $j+1$ on the six-cycle. At $s=(j-n)\bmod 3$, bond strengths in units of the strong value $u^2$ are $(1,x^2,1)$ and the signed exports in units of $1/36$ are $(-3,0,-3)$, with $0<x<1$. A negative export requires positive transfer on the ordered relation $(j+1,j)$. A zero export allows both no transfer and simultaneous counterflow. For the calculation use the saved realization without counterflow.

Assume the ordered pair remains addressable on successive cuts and its effective strength equals the D2 product with a fixed positive base $\bar w$. Then $A=u^2/\bar w$ and $L=x^2A$ must satisfy $0<L<A\le1$. At a fixed bond the successive residues are $0,2,1$, giving $A,A,L$ cyclically. In r19 (32.185–187, 32.194), a finite event is a maximal consecutive run above or at threshold. Nonzero transfer requires activity. The reverse implication is absent.

| Threshold $\theta$ | Consequence in the periodic reference |
|---|---|
| $\theta>A$ | Both required transfers fail the activation test. |
| $L<\theta\le A$ | Exactly two active cuts between successive inactive cuts. They constitute one event when both boundaries are observed. At each third cut in this direction there is no transfer. |
| $\theta\le L$ | The gate is always open. There is no complete finite transient event in the indefinitely extended pattern. |

The endpoints matter since equality passes. A label completing a directed winding with at most one edge per update needs at least six updates between uses of the same directed bond. In the middle regime its two uses necessarily belong to different link events. The same current could persist if its identity and relevant state survive the gaps. A subthreshold positive activation is allowed, so a gap alone does not force erasure. In the last regime the constant gate carries no order contrast by itself. Analog data can still vary. This does not assert that all Helicon returns require a single continuous link event. At fixed base the reference also implies the **same strong product** at every transfer by this directed label. Observing only its transfer cuts cannot establish a change of strength there.

If the base varies, the pointwise conditions are $\bar w[n]\ge w[n]>0$ and, for activity at positive threshold, $\bar w[n]\le w[n]/\theta$. An uninterrupted run must pass the latter test at every cut in its interval. For threshold zero all admissible activations pass. Address changes require a separate correspondence. Both ordered directions require separate checks even when their products coincide.

## 2. A support check using the previous field

A distinct question is whether the transfer gate deletes a subthreshold product from the symmetric field operator. Equation (32.194) only restricts transfer. To test an **additional** deletion hypothesis, retain all strong bonds and $m$ of the two weak ones at cut $n$, for $m=0,1,2$. Here $m$ is a count. Assume the symmetric support convention is specified before comparing. Let $K_n^{(m)}$ denote the graph Laplacian with strong weight $1/3$, retained weak weight $x^2/3$ and deleted weight zero. These are the reference products including $c_A^2$. Set $H_j[n]=h(-1)^n(2,-1,-1)_s$, $h\ne0$.

Every mask gives $K_n^{(m)}H_n=H_n$ since the two current weak gaps vanish. On the full six-site space, deleting both weak edges splits the graph into two three-site paths and changes the rank from five to four. Even a single deletion changes the operator despite keeping its rank. To distinguish the masks, use the preceding field as a test vector on the current cut. No new trajectory is prepared.

$$
\frac{H_{n-1}^{T}K_n^{(m)}H_{n-1}}
     {H_{n-1}^{T}K_{n-1}^{(2)}H_{n-1}}
=\frac12+\frac{m x^2}{4}.
$$

Indeed, at the previous cut the four nonzero gaps all have magnitude $3|h|$ on strong bonds, giving denominator $12h^2$. This denominator is unchanged under weak deletion there. Of those four gaps, two remain on current strong bonds and two fall on current weak bonds. The numerator is $6h^2+3m x^2 h^2$. The vector $(K_n^{(2)}-K_n^{(m)})H_{n-1}$ has magnitude $x^2|h|$ on the two endpoints of each omitted edge and zero elsewhere, identifying which edges are omitted.

Thus the observed field trajectory can agree even when the proposed operators fail to agree on the span of two consecutive fields. This is an algebraic consistency check on the supplied products. D2 itself applies the current Laplacian to the current field. There is no premise that activation evaluates this extra quadratic form, and historical field snapshots alone do not measure it. The check does not establish a threshold, supply rates or infer a physical correspondence.

## 3. Source audit

Paths below are relative to MK-ULTRA revision b64366b63976aba49dfb657ad3d87b3bd4ddfe14. These conclusions apply to the reviewed sources.

- **r19** in framework/aera/r19/edition/chapters/0032-C17.md lines 2520–2622 and 3186–3225 supplies ordered activation, a threshold, an event definition, a local mode and an update with unspecified propensity functions. Lines 4696–4747 separately average a binary process. The stationary fraction does not recover the event order.
- **GR QMO** in api/gr-qmo/api/GR_QMO_API_FULL_CURRENT/GR_QMO_API_CURRENT_CANONICAL.md lines 66061–66087 and 66125–66141 keeps any bound intrinsic ER weights fixed on the restricted frame action while appending History. Lines 66262–66276 distinguish upstream changes in weighted compatibility from metric strength and identify the missing assembly. Lines 66290–66304 give the symmetric instantaneous form. Lines 63307–63319 distinguish the exploratory branch of api/gr-qmo/checkpoints/expanded/MKUltra_ER_TimeShell_Integration_v0_1/REPORT.md lines 236–265. Its signed second-order edge variables provide a mathematical return mechanism if separately admitted.
- **History extension** in framework/dark-energy/collections/out-58fdd2ad54cc59d4b72f12842d1a3472__518eebfa32f7/01_MATH/13_NATIVE_UPDATE_LAW.md lines 11–100 explicitly recomputes availability after a unique admitted continuation. This reads History for admissibility. It supplies no numerical activation evaluation. In framework/astraeus-supporting-frameworks/collections/out-dd5f2e0f5bcd545bac4217403d326140__ee4819595f94/sources/ATLAS_V36/171_V26_SOURCE_CONSTRAINED_HISTORY_STRENGTH_RULING.md lines 21–84, reinforcement and trace decay coexist. A traversal count cannot be substituted for strength on that basis.
- **E050** in framework/astraeus-supporting-frameworks/collections/out-78e5d92931dc53db9ba6fb27398cd91c__8e66e9f33cc7/ASTRAEUS_DM_WIND_TUNNEL_E050_LOCAL_CORRIDOR_STRESS_COMPOSITION/RUN_R_WITH_LOCAL_CORRIDOR_STRESS.py lines 10–71 and 142–169 changes an R4 candidate after R2. The next R1 reads unchanged shell and persistence fields and R2 uses that surface and inventory. The environment affects subsequent candidates without entering this inventory recurrence. No stress amplitude was supplied here.

The [exact checker](check_native.py) verifies the transfer supports, all threshold-mask runs on the periodic record, and the four operator masks at all 18 cuts with $x$ symbolic. The interval argument is analytic. No propagation coefficient has been selected.
