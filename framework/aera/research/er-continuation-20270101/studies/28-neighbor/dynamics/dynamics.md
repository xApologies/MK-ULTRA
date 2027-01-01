# Can opposite bridge motion arrive before the return?

**On the unforced six-cycle the answer is no for the current exchange.** The two orders first differ inside the round between cuts 1 and 2. The next $0\to5$ transfer uses the opening at 2. A change in opposite bridge 2 at that opening first affects the fields at sites 0 and 5 at cut **5**, and generically affects the amplitude of bridge 5 at cut **6**. A separate activation read would have to occur earlier. No conversion between one mark and one field update is assumed.

## Exact finite change

Use the [comparison rows](../input/joint_history.csv) at the synchronized cuts, $X=H/h$, $R=r/u$, $W_j=R_j^2$, $g_j=X_j-X_{j+1}$, and indices modulo six. Superscripts denote adjacent cuts. In the earlier homogeneous unforced D2 comparison,

$$
X_j^+=2X_j-X_j^--(W_jg_j-W_{j-1}g_{j-1})/3,\qquad
R_j^+=(A-yR_j^2-Cg_j^2)R_j-R_j^- .
$$

Here $c_A^2u^2=1/3$, $y=\nu u^2/I>0$, $A=2+\nu r_*^2/I=2/x+yx^2$, $C=c_A^2h^2/I=(A-y-1-x)/9>0$. Substitution of $R=x$ for zero gap and $R=1$ otherwise gives these reference relations, with $0<x<1$. No numerical amplitudes are selected.

Compare initial data at cuts 1 and 2 that differ only in $R_2[2]=z>0$. This independence test does not assert that a mark supplies that change or that both initial conditions follow from one fixed earlier D2 state. Write $\delta=z^2-1$. Propagation of the two outermost field differences gives

| Cut | First reached sites | Field changes in that order |
|---:|---|---|
| 3 | 2, 3 | $-\delta,\ \delta$ |
| 4 | 1, 4 | $-x^2\delta/3,\ \delta/3$ |
| 5 | 0, 5 | $-x^2\delta/9,\ \delta/9$ |

At cut 2 the gap is 3. The next outward weights are $W_1[3]=x^2$ and $W_3[3]=1$, then $W_0[4]=W_4[4]=1$. Each is unchanged when used because its amplitude reads the previous endpoint fields. Neither endpoint field at 5–0 can change earlier. The nonlinear interior updates cannot overtake this front. Thus $R_5$ agrees through 5. Since $g_5[5]=-3$ and $R_5[5]=R_5[6]=1$ on the reference, set $d=(1+x^2)\delta/9$ to obtain

$$
\Delta R_5[6]=C d(6-d),\qquad
\Delta W_5[6]=C d(6-d)\bigl(2+C d(6-d)\bigr).
$$

The field change is nonzero for every $\delta\ne0$. The squared gap misses the reflected value $d=6$. A sign reversal of the amplitude could also mask a weight difference off the positive branch. These are finite identities.

Changing only the weak $R_2[1]$ with the preceding slice fixed cannot alter the cut-2 field since $g_2[1]=0$. It can alter $R_2[2]$, with the earliest field effects above. Changes in the lagged amplitude at 2 influence only later propagation. More generally on the ring, if the preceding and current fields agree, equality of the following field requires $\Delta W_jg_j$ constant around the cycle. A single zero gap forces that constant to vanish. At the reference only the two zero-gap weights are invisible in that update. In particular neither strong weight 2 nor 5 can change at the opening while preserving the next field on this graph.

## Changing incidence

These are conditional graph comparisons. D2 itself uses a fixed allowed edge set and gives no reconnection scheduler.

- For one field step at cut 2 replace 2–3 by an anchored contact of normalized weight $v>0$. The old endpoints 2, 3 have fields $2,-1$ and 5, 0 have $2,-1$. Either 2–0 or 3–5 changes the returned gap at cut 3 by $-v$. If the original edge-5 equation and earlier data are retained, its first amplitude difference at 4 is $Cv(6-v)$. Either 2–5 or 3–0 gives zero direct gap change, although removing 2–3 still affects other sites. Neither case changes the opening field.
- A **paired** redistribution can hide a strength change at one step. Use rows $(2,5)$ and columns $(3,0)$ for the four high-to-low weights. Each field depends only on the corresponding row or column sum. With the other contacts fixed, all nonnegative matrices leaving this field update invariant are
$$
\begin{pmatrix}1-v&v\\v&1-v\end{pmatrix},\qquad 0\le v\le1 .
$$
Here $v$ indexes indistinguishable configurations, with no value proposed as a response. At $v=1$ the original returning bridge is absent. At interior values an admission and a subsequent D2 realization still need proof. The ring inverse cannot be applied unchanged if extra links are present.
- A **pre-existing additional** opposite chord 2–5 or 3–0 is invisible for the whole reference. Indeed $X_i=X_{i+3}$ at every cut. On a fixed enlarged graph the chord can remain at its existing equilibrium $r=r_*$, since $(A-yR^2)R=2R$ there. This is an exact solution of the enlarged exploratory equations. Such a chord would shorten the chain of shared endpoints between contacts 2 and 5 to two hops, but its zero field gap transmits no signal on the reference. Existence of this solution does not establish permission to add the chord or a native directed route.

## A quantitative pre-firing check

r19 (32.191) updates $a[n+1]$ from the inputs at $n$, whereas (32.194) tests $a[n]$ for the transfer at $n$. With that clock, a remainder first read at 2 cannot change eligibility at 2. If an actual update occurs between the informative mark and firing, its ordering must be supplied. A single (32.195) reconnect keeps an endpoint, so 2–3 cannot become 5–0 in one such operation. The bounded neighbor term has no specified range in (32.190).

Suppose the directed activation product is identified with $u^2W_5$ at a fixed base $\bar w$, and put $U=u^2/\bar w$. To go from $a[1]=Ux^2$ to $a[2]=U$ for $0<U<1$, the **required** pre-firing neighbor term is uniquely

$$
\mathcal R[1]=U(1-x^2)-(1-Ux^2)\Gamma^+[1]+Ux^2\Gamma^-[1].
$$

For $U=1$ this becomes a lower bound. For $U>1$ the identification fails. Thus at fixed propensities and interior output, distinct neighbor inputs cannot give distinct remainders while retaining the observed ring fields. A changed remainder must be compensated by the displayed propensity combination, or another assumption must fail. If the aim is to change eligibility itself, the two realized activations must straddle the threshold, with the lower one strictly below it. Two actual firings already exclude that particular outcome. This test inverts the required result and cannot be used to manufacture the input.

## Sources and checks

MK-ULTRA b64366b63976aba49dfb657ad3d87b3bd4ddfe14. See r19 edition chapters 0002-Gravity.md lines 38–60 and 0032-C17.md lines 2558–2622 and 3200–3225. The expanded MKUltra_ER_TimeShell_Integration_v0_1/REPORT.md lines 236–265 supplies D2. GR_QMO_API_CURRENT_CANONICAL.md lines 63307–63319 and 66262–66276 designate the exploratory scope and missing assembly. The [checker](check_dynamics.py) verifies the synchronized reference, exact propagation, instantaneous inverse, anchored replacements, paired exchange, equilibrium and remainder identity with Python and SymPy.
