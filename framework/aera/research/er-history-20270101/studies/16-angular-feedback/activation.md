# What the incoming gradient can predict

**Result.** On the saved six-site comparison, the incoming spatial contrast predicts which bonds will be strong at the next step. The previous net inflow gives exactly the same prediction. Resolving the three classes separates these two mechanisms. The net inflow assigns equal weights to all three transported classes. The spatial contrast of the resident populations generally does not. Both conclusions use the actual counts. A physical rule that attaches angular energy to each class and chooses which contrast the bridge reads is still needed.

## 1. Reconstruct the scalar observations

Fix positive bond orientation from $j$ to $j+1$, with sites modulo six. Write $p=(j-n)\bmod 3$. A superscript $+$ or $-$ advances or retreats one update at fixed site. Use the sign-reversing solution from the [archived record](input/joint_history.csv),

$$
 H_j/h=(-1)^n(2,-1,-1)_p,\qquad r_j/u=(1,x,1)_p,\qquad
 K_j=c_A^2r_j^2,\qquad c_A^2u^2=1/3,\quad 0<x<1 .
$$

The archived column $Q$ is $d_j[n]=(H_j-H_{j+1})^2/(9h^2)$. Its values 1 and 0 indicate the higher and lower bridge strengths. The lower strength is positive. These bits do not specify LinkAct.

The exploratory D2 equations use $D_j=H_j-H_{j+1}$ and the centered second time difference,

$$
 \Delta^2 H_j=-K_jD_j+K_{j-1}D_{j-1},\qquad
 I\Delta^2r_j=-c_A^2r_jD_j^2-\nu r_j(r_j^2-r_*^2).
$$

At a peak the field equation fixes $3c_A^2u^2=1$. The bridge equation has two independent rows. For $y=\nu u^2/I>0$, substitution gives

$$
 r_*^2/u^2=x^2+\frac{2(1-x)}{xy},\qquad
 9c_A^2h^2/I=(1-x)\big[1+2/x-y(1+x)\big]>0.
$$

These are restrictions on the inputs. The check keeps the parameters symbolic.

For the symmetric split of r19 (2.7), define $T_j=K_jD_jD_j^+$ and $v_j=(H_j^+-H_j^-)/2$. The outgoing modal storage and current are

$$
 E_j[n]=\frac12(H_j^+-H_j)^2+\frac14(T_j+T_{j-1}),\qquad
 J_j[n]=\frac12 K_jD_j(v_j+v_{j+1}).
$$

In this solution each varying-weight work term $(K_j-K_j^-)D_j^-D_j$ vanishes and $\sum E_j=9h^2$. Use the earlier comparison $C_j[n]=E_j[n-1]/(9h^2)$ and $F_j[n]=J_j[n]/(9h^2)$. This yields the following table, repeated twice around the ring. Define $z_j[n]=12(C_j[n]-C_{j+1}[n])$ and $g_j[n]=|z_j[n]|$.

| $p$ | $36C_j[n]$ | $36C_j[n+1]$ | $36F_j[n]$ | $z_j[n]$ | $d_j[n-1]$ | $d_j[n]$ | $d_j[n+1]$ |
|---|---:|---:|---:|---:|---:|---:|---:|
| 0 | 5 | 5 | −3 | −1 | 0 | 1 | 1 |
| 1 | 8 | 5 | 0 | 1 | 1 | 0 | 1 |
| 2 | 5 | 8 | −3 | 0 | 1 | 1 | 0 |

The 36 is a common denominator. The 12 is the reciprocal of the nonzero fractional contrast $3/36$. Directly,

$$
 \boxed{d_j[n+1]=g_j[n]=12|C_j[n]-C_j[n-1]|
       =12|F_{j-1}[n-1]-F_j[n-1]|.}
$$

Indeed $C_{j+1}[n]=C_j[n-1]$ on this traveling pattern, and the last equality is continuity. Thus a causal signal from the preceding transfer is available before update $n$. It uses the net change at a site, including its outgoing flow. A single arrival count will not do. On this orbit the previous bridge bit is recoverable as $2-d_j[n]-g_j[n]$. The **outgoing** spatial contrast gives that previous bit by period three. The **centered** storage $\widehat E_j=(E_j[n-1]+E_j[n])/2$ instead gives $4|\widehat E_j-\widehat E_{j+1}|=K_jD_j^2/2$, proportional to the present bit. The sampling interval matters.

The historical QMO flux into $i$ is $\kappa a^{\rm hist}_{ij}(C_j-C_i)$ with chirality and orientation in the affinity. Its sign convention is the reverse of an export from $i$ to $j$. At $p=2$ the signed current on the positive bond is $-1/12$ despite equal incoming stocks. No finite affinity or coupling can reproduce it from that difference alone. The affinity stress sums absolute differences at a site. It is distinct from the signed flux, the D2 force and current ER LinkAct.

Here $E$ is a two-slice modal quantity in amplitude-squared units. The fractional assignment to continuity is an explicit comparison. QMO History Energy uses a Persistence difference divided by its native scale. Physical density also needs a specified volume and realization of its factors. None of the equations above identifies these quantities, converts them to calibrated energy or proves Unit-String valuation.

## 2. A test that distinguishes the two gradients

For the [recorded occurrences](input/strand_history.csv), let $r=k+n\bmod3$ denote a live class, with $k$ the constant class in aligned coordinates. Here $r$ without a bond index labels a class. The bridge amplitudes remain $r_j$. Under the [phase comparison](quadrature.md), the live direction is $\omega^{r-j}=Z_j^{-2}\omega^k$. Comparing aligned classes at different times therefore keeps $k$ fixed. The measured stocks in live class order are

$$
 N_{pr}=\begin{pmatrix}2&2&1\\3&2&3\\1&2&2\end{pmatrix}.
$$

The same matrix applies on all seven replays. Substituting $p=j-n$ and $r=k+n$ into this table gives the exact class inventory

$$
 \boxed{N_{j,k}[n]=2-\mathbf1_{k+j\equiv 2\pmod3}+\mathbf1_{p=1}.}
$$

This decomposes the counts into a site-dependent constant and one common changing part. The constant counts do not identify permanent residents. Every occurrence can move.

Consider a **test assignment** of a fixed dimensionless energy $e_k\geq0$ to each occurrence in common class $k$. Let $\bar e=(e_0+e_1+e_2)/3$ and $B_j[n]=\sum_k N_{j,k}[n] e_k$, in the table's integer units. One moving triple carries $3\bar e$ at every transfer. Summing the preceding identity gives

$$
 B_j[n]=36\bar e\, C_j[n]+\bar e-e_{2-j}.
$$

Subscripts of e are modulo three. The time-independent offset cancels out of every temporal difference. Its spatial difference remains,

$$
 \begin{aligned}
 B_j[n]-B_j[n-1]&=3z_j[n]\bar e,\\
 B_j[n]-B_{j+1}[n]&=3z_j[n]\bar e+e_{1-j}-e_{2-j}.
 \end{aligned}
$$

**Temporal readout.** Each aligned class contributes exactly $z_j[n]$ units of count change. Therefore $|B_j[n]-B_j[n-1]|/3=g_j[n]\bar e$. This is a sum with equal weights imposed by the resolved continuity history. If the three class energies are the squared samples $e_k=f(\theta_0+\pi k/3)^2/h^2$ for the fixed profile multiplying the wave, the calculation in [quadrature.md](quadrature.md) makes $\bar e$ the rotational mean square divided by $h^2$ on physical orders $0,\pm2$. At $\bar e=1$ the predictor is unchanged for every such profile. This supplies a conditional way to compute the desired scalar from one-step memory without assigning a rotation weight. A changing $e_k$ contributes additional terms from the residents.

**Spatial readout.** At $p=2$ the original contrast vanishes. Preserving it requires $e_{1-j}=e_{2-j}$. Every bond sees this case once per three steps, so $e_0=e_1=e_2$. With $\bar e=1$ all equal one. This permits discrete sign choices and removes the continuous pair at fixed bridge intensity. Even with equal energies, summing the three absolute class differences first would give $(3,3,2)$ instead of $(3,3,0)$. At the last residue two opposite class differences cancel in the signed sum.

**Reverse test.** If $B_j$ is independently available alongside $C_j$, the offsets can be read back. Summing over six sites gives $\bar e=\sum_j B_j/36$. For any $j\equiv 2-k\bmod3$,

$$
 e_k=(36C_j[n]+1)\bar e-B_j[n].
$$

The two opposite copies must agree. At fixed $\bar e$ there are two independent offsets per triple. For the profile $f(\theta)=s+\sqrt2(a\cos 2\theta+b\sin 2\theta)$ at $(s,a,b)=(h,0,0)$, the two offsets indexed by $k=0,1$ have a Jacobian determinant $4\sqrt3/h^2$ with respect to $(a,b)$ in the stated angular convention. The scalar temporal signal can therefore be insensitive to orientation while an independent spatial record retains both first variations. This test assumes that the class axes and $B_j$ are known. The offsets are time independent here and alone demonstrate no angular propagation. The recorded scalar data supply no independent $B_j$.

There are two distinct meanings of an equal energy record. The temporal readout permits the static site offset. If the weighted resident stock itself must equal the saved site storage everywhere, that offset must vanish and the same equality of all three energies follows. Alternatively, for the factorized aligned field $H_j(\theta)=q_j f(\theta)$ with $q_j=H_j/h$, evaluating the **wave expressions** separately at each angle multiplies every $E_j,J_j,D_j^2$ by $f(\theta)^2/h^2$. A common linear averaging functional then multiplies each by the same scalar. Normalizing by the resulting positive total cancels that scalar. Holding the D2 bridge force fixed requires that scalar to be one. Scalar storage and current alone consequently cannot determine which functional was used. Wave energy per direction and energy per resident are different assignments.

## 3. What ER activation must do

For an ordered transfer incidence, test the additional identification $w=r_j^2=A\bar w$ with a time-independent positive base on that bond. Its reverse must be treated consistently if the graph is symmetric. Put $U=u^2/\bar w$ and $L=x^2U$, so $0<L<U\leq1$. Here $U$ is a high activation, distinct from $c_A^2u^2$. The table demands

$$
 A[n]=L+(U-L)d_j[n],\qquad A[n+1]=L+(U-L)g_j[n].
$$

The veto in (32.194) requires $\theta_{\rm ER}\leq U$ for the transfers from $j+1$ to $j$. If the lower links must also be active then $\theta_{\rm ER}\leq L$. If exactly the high links are to be active then $L<\theta_{\rm ER}\leq U$. The veto alone never mandates transfer and does not specify its magnitude or which occurrences cross.

Let $\delta=\Gamma^+(1-A)-\Gamma^-A+R$ in (32.191). For $U<1$, the required increment is exactly $(U-L)(g_j[n]-d_j[n])$. At $U=1$ a target $U$ only requires $\delta\geq1-A$. The target $L$ remains interior and the equality still applies. In particular, the two high rows have the same present activation, squared wave gap and signed current. Their next targets differ. A rule seeing only these present scalars cannot realize the orbit. At fixed high activation the increment for $g=1$ must exceed that for $g=0$ by at least $U-L$.

If both propensities and the remainder on a fixed bond depend only on $g$, the two $g=1$ rows start at $L$ and $U$ and end at $U$. For $U<1$, the raw update is affine in $A$ and the difference of its two outputs is $(U-L)(1-\Gamma^+-\Gamma^-)$. Hence necessarily

$$
 \Gamma^++\Gamma^-=1,\qquad \Gamma^++R=U
 \quad\text{at }g=1.
$$

At $U=1$ both proposals must reach the cap. No zero slope follows. The $g=0$ row only constrains the proposal at $A=U$ to equal $L$. The native list of inputs in (32.192) is wider. These equations constrain a restricted realization and determine no individual rates. If the base varies independently, observed strengths alone cannot even fix $A$. The separate stationary binary process (32.354–361) gives an occupation fraction at fixed context and no prescribed discrete sequence.

**A nonlinear ordering test.** The unique affine interpolation through the observed targets at contrasts 0 and 1 is $L+(U-L)g$. Extending this beyond the two observations is a hypothesis. Under that extension the low target for the spatial readout in §2 still forces the offset difference to vanish, since $L$ is strictly interior. For a unit input contrast with $\bar e=1$, averaging first gives $U$. Applying this affine proposal and clipping separately in each slot before averaging gives

$$
 \frac13\sum_k\operatorname{Clip}_{[0,1]}(L+(U-L)e_k)
 =U-\frac13\sum_k [L+(U-L)e_k-1]_+ .
$$

The lower cap cannot act. At $U=1$ equality requires all three $e_k=1$. For the normalized input $(3,0,0)$ the clipped mean is $(1+2L)/3<1$. Thus clipping can invalidate an inference from an averaged scalar even with perfectly equal weights. Neither the interpolation nor the order of operations is specified by the saved two levels.

## 4. A counterexample to a universal predictor

At $j=n=0$, the present amplitude is $u$, the preceding amplitude is $xu$, and the next amplitude is $u$. The preceding wave gap on this bond vanishes. Change only its preceding amplitude to the already observed high value $u$. D2 allows both two-slice inputs. This change leaves $H^-,H,r,H^+$ intact. In the preceding storage the changed weight multiplies the zero preceding gap. All incoming and outgoing modal stocks, present currents, gradients and current bridge strengths are therefore identical.

Yet the D2 formula for the next bridge contains $-r_j^-$. The new result is $u-(u-xu)=xu$. Both amplitudes are positive. Inverting D2 supplies the earlier slice. The preceding field is unchanged even one slice further back because the altered preceding force also multiplies the zero gap. Thus the preceding incoming modal stocks agree as well. This is an alternative bridge History, with no claim that it implements the same occurrence word or continues periodically. It shows precisely why the predictor is an identity on the saved solution and why retaining the actual bridge memory matters.

The constructive temporal test needs the transported classes, an additive directional energy assignment, fixed aligned samples and the specified readout of net changes. The saved scalar orbit does not select those assumptions. Re-resolution must still retain the indexed class or signed field information. The scalar that can drive a bridge discards the orientation.

## Source and verification notes

At MK-ULTRA revision b64366b63976aba49dfb657ad3d87b3bd4ddfe14 the relevant sources are

- [r19 Gravity](https://github.com/xApologies/MK-ULTRA/blob/b64366b63976aba49dfb657ad3d87b3bd4ddfe14/framework/aera/r19/edition/chapters/0002-Gravity.md#L39-L103), (2.2–7), for the fixed-graph modal equation and invariant.
- [r19 Nature](https://github.com/xApologies/MK-ULTRA/blob/b64366b63976aba49dfb657ad3d87b3bd4ddfe14/framework/aera/r19/edition/chapters/N-Nature.md#L251-L290), (N.7a–c), and GR QMO 66199–66239 for the historical signed continuity law.
- [r19 C17](https://github.com/xApologies/MK-ULTRA/blob/b64366b63976aba49dfb657ad3d87b3bd4ddfe14/framework/aera/r19/edition/chapters/0032-C17.md#L2520-L2622), (32.182–196), (32.241–242) and (32.354–361), for activation, event balance and the separate occupation process.
- [GR QMO canonical](https://github.com/xApologies/MK-ULTRA/blob/b64366b63976aba49dfb657ad3d87b3bd4ddfe14/api/gr-qmo/api/GR_QMO_API_FULL_CURRENT/GR_QMO_API_CURRENT_CANONICAL.md#L63274-L63319), lines 63274–63319 and 63608–63630, for History Energy, density and the exploratory status of the local-edge equations.
- [ER–Time Shell checkpoint](https://github.com/xApologies/MK-ULTRA/blob/b64366b63976aba49dfb657ad3d87b3bd4ddfe14/api/gr-qmo/checkpoints/expanded/MKUltra_ER_TimeShell_Integration_v0_1/REPORT.md#L236-L265), §7.1, D1–D2, for the two-slice equations.

The [exact checker](checks/check_activation.py) replays 108 site records and the 648 saved occurrence decisions. It verifies the symbolic orbit conditions, the contrast and memory identities, the activation constraints and the static offsets. The [quadrature checker](checks/check_quadrature.py) independently replays all seven routes.
