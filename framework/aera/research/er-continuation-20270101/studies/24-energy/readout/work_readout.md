# Can a returning bridge read signed work in time?

**Conditional result.** On the unforced positive six-cycle D2 branch, the two endpoint work balances from the last completed update and a four-site field record recover the preceding strong pair of bridge amplitudes. The same recurrence then predicts the next weak amplitude and its successor. With present activation and fixed base known, even one appropriately located work balance suffices locally. The network total loses the relevant information. These results do not establish that the native propensities read the balances.

## 1. Work convention, scale and clock

Use the symmetric endpoint split of r19 Gravity (2.7) and the D1–D2 system of the ER–Time Shell integration report §7.1, lines 236–265. GR QMO canonical lines 63307–63319 give this model exploratory status. On a fixed cycle take edge $i$ from site $i$ to $i+1$ modulo six. Use the same field and strong bridge units $h,u$ on the entire History, with $X=H/h$, $R=r/u$, $c_A^2u^2=1/3$ on the reference branch. Let $g_i=X_i-X_{i+1}$. Superscripts $-,+$ indicate neighboring cuts at the same address. Set
$$
 \phi_i=R_i^2g_i,\qquad z_i=3(2X_i-X_i^- -X_i^+)=\phi_i-\phi_{i-1}.
$$
This $\phi$ is a scaled field force, distinct from a directed continuity transfer. In units of $h^2$ let $G_i$ be the signed edge contribution to changing-graph wave work, the unscaled G of the [balance note](../balance/balance.md) divided by $h^2$. Then
$$
 G_i=\frac16(R_i^2-(R_i^-)^2)g_i^-g_i
    =\frac16(g_i^-\phi_i-g_i\phi_i^-),\qquad
 S_i=(G_{i-1}+G_i)/2 .
$$
$S_i$ is the change of local wave storage plus signed net outgoing wave current at site i for this split. It is not gross exchange, a source set by hand or necessarily the physical energy of a link. The factors come from the reference relation and the symmetric split. We assume an independent record of this quantity or a source-level way of evaluating it. Computing it from the very weights being predicted would test only consistency.

At decision time $t$ put $n=t-1$. All unmarked data in §§1–3 refer to n. Read $S(n)$ and fields no later than t. This includes the endpoint values needed to complete the work balance and $z(n)$. The target strength is at $t+1$. If the physical evaluator runs before the field at t is available, the test cannot be used at that instant.

## 2. Why the total is insufficient, and two endpoints suffice

Summation by parts gives
$$
 6\sum_i S_i=(X^-)^T z-X^Tz^-.
$$
Thus four field snapshots already determine total work. Moreover the separate field balances allow the addition of any spatial constants $d,d^-$ to the two force vectors. This leaves their divergences unchanged. Write $b_i=g_{i-1}+g_i=X_{i-1}-X_{i+1}$. The local balances change by
$$
 12\delta S_i=b_i^- d-b_i d^- .
$$
Their sum is zero. The missing information is precisely the two undetermined force offsets when all gaps are nonzero and the adjacent rows below are independent.

Eliminate the two neighboring forces using the measured divergences at both endpoints of the same bridge. The result is
$$
 \begin{pmatrix}b_i^-&-b_i\\ b_{i+1}^-&-b_{i+1}\end{pmatrix}
 \begin{pmatrix}\phi_i\\\phi_i^-\end{pmatrix}
 =
 \begin{pmatrix}
 12 S_i+g_{i-1}^- z_i-g_{i-1}z_i^-\\
 12 S_{i+1}-g_{i+1}^- z_{i+1}+g_{i+1}z_{i+1}^-
 \end{pmatrix}.
$$
Only the four sites $i-1,i,i+1,i+2$ enter. At times $n-2,n+1$ only sites $i,i+1$ are needed. The determinant
$$
 \Delta=b_i b_{i+1}^- - b_{i+1} b_i^-
$$
is an oriented area in two-slice scalar field data. On $X_j(n)=(-1)^n(2,-1,-1)_{(j-n)\bmod 3}$, direct substitution gives $\Delta=9$ at every phase and edge. This is a rank test. It does not identify these vectors with native physical orientations. All amplitudes used here refer to one physically bound pair or to the corresponding fixed D2 address. Identifying the two requires separate evidence.

Take a nominal weak visit at $t=n+1$. At the preceding two strong visits $|g_i|=|g_i^-|=3$ on the reference. These denominators and the determinant stay separated from zero nearby. Read
$$
 R_i^- = \sqrt{\phi_i^-/g_i^-},\qquad R_i=\sqrt{\phi_i/g_i}.
$$
This uses independent grounds for the positive sign branch. With $A=2+\nu r_*^2/I$, $y=\nu u^2/I$ and $C=c_A^2h^2/I$, define $P_s(r)=(A-yr^2-Cg_i(s)^2)r$. D2 now gives the forecast
$$
 R_i(t)=P_n(R_i)-R_i^-,\qquad
 W_i(t+1)/u^2=[P_t(R_i(t))-R_i]^2 .
$$
No division by the weak gap or current occurs. On the exact reference $S_i=0$ everywhere. The zero gaps already fix both force offsets there. This record cannot demonstrate the use of a changing work signal. On a [sufficiently close all-time trajectory](../stability/edge_work.md) of the previous D2 return analysis the same calculation is available at each nominal weak visit if the specified data are retained.

## 3. One recorded endpoint when activation is independently known

Assume an independently justified fixed common base, so that activation equals $U R_i(t)^2$ with $U=u^2/\bar w>0$. For the backward circulation on the reference, site $i+1$ is the source endpoint. Keep only its signed work and the present activation alongside the fields. Put $r=R_i(n)$ and let $Y=R_i(t)$ be known. The second row becomes
$$
 f(r)=b_{i+1}^- g_i r^2-b_{i+1}g_i^-[P_n(r)-Y]^2
 =12 S_{i+1}-g_{i+1}^- z_{i+1}+g_{i+1}z_{i+1}^- .
$$
At a reference weak visit, $b_{i+1}=0$, $b_{i+1}^-g_i=9$, $r=1$ and $f'(1)=18$. The inverse function theorem therefore gives a unique solution near that branch for consistent nearby data. Only the source and opposite endpoint and one further source-side neighbor are needed. Earlier signed input can provide useful information even though the last transfer alone was insufficient in the previous return test.

At fixed field inputs and current activation, the required response of a differentiable interior activation realizing D2 is
$$
 \frac{\mathrm d a_i(t+1)}{\mathrm d S_{i+1}(n)}
 =-\frac{24U R_i(t+1)}{f'(r)}\ \longrightarrow\ -\frac{4U}{3}.
$$
This is a **limiting diagnostic in the stated units**, never a gain to insert. When changes in other inputs accompany the work change, compare the full change in the r19 proposal $(1-a)\,\mathrm d\Gamma^+-a\,\mathrm d\Gamma^-+\mathrm d\mathcal R$ along the same comparison. It is not a partial derivative of a single propensity. With varying bases test products directly. At clipping boundaries use the raw inequalities.

**Are there actual matched alternatives?** On a nearby branch with every $g_j,g_j^-$ nonzero, change the two force offsets by sufficiently small $d,d^-$. Recover positive bridge amplitudes separately from each shifted force divided by its gap. This preserves all four field slices by the field equation at n and $n-1$. These are legal adjacent D2 data since both bridge slices may be specified and the dynamics is reversible. To preserve the marked current activation, set
$$
 r'=\sqrt{(\phi_i+d)/g_i},\qquad
 d^-=g_i^-([P_n(r')-Y]^2-(R_i^-)^2).
$$
Then $P_n(r')-Y>0$ locally. The marked next amplitude $P_t(Y)-r'$ varies, and so does the source work since $f'$ stays nonzero. The network total agrees exactly. This comparison proves an information loss for total work plus these four field snapshots and the marked present activation. Other bridge histories can vary. These alternatives are distinct unforced solutions, not an intervention inside a single trajectory or evidence that both are natively admitted. At exact zero gaps the offset freedom can disappear. No nonzero effect has been measured on the reference.

## 4. Alternative when only signed edge work and gaps survive

This test does not require a measured present activation, endpoint balances, neighboring fields or a current record. It uses two strong-to-strong changes of the same edge. Index the amplitudes near $(1,1,x,1,1)$ by 0 through 4. Record the signed works at cuts 1 and 4. Each gives
$$
 D_j=6G_j/(g_{j-1}g_j)=R_j^2-R_{j-1}^2,\qquad j\in\{1,4\},
$$
where indices now refer to time on the one marked edge. Hold the observed gap sequence fixed and map $(R_0,R_1)$ to $(D_1,D_4)$ by the recurrence. At the reference the strong and weak derivatives of P are $1+H$ and k with $H=x-2y$, $k=2(1-x^3y)/x$. Indeed the reference obeys $A=2/x+yx^2$ and $A-y-9C=1+x$. The determinant of this map is
$$
 -4H(kH-2).
$$
For example on the kernel of the first row the starting variation is $(1,1)$, giving $\delta R_2=H$, $\delta R_3=kH-1$ and $\delta(R_4-R_3)=H(kH-2)$.

For the earlier candidate sector $s=x^3y>1$ with $0<x<1$, $H<0$ and $C>0$ implies $s<x^2(x+2)/(1+x)$. Then
$$
 2-kH=2y(x^4+2-2s)/x>0
$$
since replacing s by its upper bound gives $x^4+2-2s=(1-x)(2+4x-2x^3-x^4)/(1+x)>0$ at that bound. Hence the two successive signed work readings and the gaps through cut 4 determine the amplitudes locally by the inverse function theorem. In particular, they predict the weak strength at 5. This route requires ordered, separately addressable work samples. A nonzero determinant does not prove that native activation uses them. It gives no uniform conditioning bound over the whole parameter region.

## 5. Reproduction and limits

[The calculator](local_predict.py) implements §§1–2. Its function predict(X,work,coeff) uses integer time keys $-2,-1,0,1$ relative to n, with site keys $-1,0,1,2$ relative to the edge. Supply independent signed balances $(S_i,S_{i+1})$ at relative time zero and the existing ratios $(A,y,C)$. The two returned values are normalized squared strengths at decision and successor. [The checks](check_work_readout.py) verify the algebra, all 36 reference edge/phase positions and both local rank tests. Exact arithmetic does not address noisy data.

Sources are MK-ULTRA at b64366b63976aba49dfb657ad3d87b3bd4ddfe14, framework/aera/r19/edition/chapters/0002-Gravity.md lines 38–106 and 0032-C17.md lines 2520–2622, api/gr-qmo/checkpoints/expanded/MKUltra_ER_TimeShell_Integration_v0_1/REPORT.md lines 236–265 and api/gr-qmo/api/GR_QMO_API_FULL_CURRENT/GR_QMO_API_CURRENT_CANONICAL.md lines 63307–63319. The reference and stability restrictions follow the earlier aera_ER_Return.zip. The native History evaluator, order sensitivity, physical orientation response and general indefinite stability remain open.
