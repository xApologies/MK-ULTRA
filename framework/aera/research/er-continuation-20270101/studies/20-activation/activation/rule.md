# What activation has to distinguish

**Finding.** A single earlier bridge label distinguishes which strong contacts will weaken on the recorded orbit. The coarse relative phase does not. The historical simultaneous chirality rule can advance the label pattern under a sharp threshold condition, but its continuity equation fails on the same data. Even allowing six independent affinities and dropping the proposed label correspondence, the historical rule with fixed mismatch cannot realize two successive load updates. The activation law in r19 leaves the required rate functions unevaluated.

## 1. The first missing evaluation

All claims below refer to MK-ULTRA revision b64366b63976aba49dfb657ad3d87b3bd4ddfe14.

- **r19, 0032-C17.md, lines 2437–2449 and 4141–4165.** The local Helicon transduction requires an admitted section germ and chirality state. Equations (32.176) and (32.309) specify a proposed ER readout, with additional arguments still to be declared. There is no evaluation on the saved six-site state. The sixth foam entry has no prescribed value.
- **C17, lines 2520–2622 and 3216–3225.** On an admitted ordered pair the weight is $w=a\bar w$. Here $a$ denotes LinkAct. Write $\mathcal R$ for the bounded neighbor or reconnection term. The candidate step (32.191) is
$$
 a^+=\operatorname{clip}_{[0,1]}(a+D),\qquad
 D=(1-a)\Gamma^+-a\Gamma^-+\mathcal R.
$$
Equation (32.192) permits dependence on a local mode, endpoint chirality, Bandwidth, Resolution, invariants and further inputs. It supplies no values or evaluators for these propensities or the remainder. Which ordered occurrence data the functions actually read is also unspecified. A nonzero transfer requires an active contact. The converse and the amount are not supplied by this gate. The binary model at lines 4652–4676 has a separate specification.
- **C17, lines 5026–5065, and 0016-C01.md, lines 5320–5364.** The retained frame construction appends an ordered primitive event and context to GraphHist. It preserves the declared path, metric, incidence and protected data within its scope. The witness construction retains distinct histories even where a quotient identifies them. Neither construction specifies how those histories change $\Gamma^\pm$ or $\mathcal R$.
- **r19, N-Nature.md, lines 251–290, and GR QMO canonical, lines 66152–66239 and 66241–66268.** An actual site update and a schedule are needed for the successor incidence. The historical chirality family supplies a partial numerical rule, tested below. Its affinity, Boolean compatibility, site activation, LinkAct, and the metric-defining strength are different typed objects. A direct correspondence to any D2 amplitude is an extra hypothesis.

Thus alongside missing observations there is a missing mathematical map. Reading more entries of an existing History cannot by itself supply the absent functions.

## 2. A necessary activation contrast

Use edge $j$ from site $j$ to $j+1$ on the ring. At time $n$ put $r=(j-n)\bmod 3$. The following entries are read from [the saved History](../input/joint_history.csv). The bit $Q$ marks the high or low bond, with 1 for high. Loads and oriented exports use the table's units of $1/36$.

| $r$ | Incoming load | Next load | Export | Previous $Q$ | Current $Q$ | Next $Q$ |
|---|---:|---:|---:|---:|---:|---:|
| 0 | 5 | 5 | −3 | 0 | 1 | 1 |
| 1 | 8 | 5 | 0 | 1 | 0 | 1 |
| 2 | 5 | 8 | −3 | 1 | 1 | 0 |

On a fixed edge the first strong cut, at residue 0, is followed by the second strong cut, at residue 2. The two signed field gaps agree, the relative phase is four sixths of a turn on both, and the two outgoing labels differ. Even a rule using the fixed edge identity, present label, signed gap and this relative phase has a collision. In contrast, $Q^+=2-Q-Q^-$ on this orbit. The ordered previous bit suffices for the label prediction. So does the current test of whether the endpoint loads differ. These coincidences describe the trajectory. They neither select the mechanism nor establish variation away from it.

For one fixed positive base on this edge assume the D2 comparison $w=r_{\rm bridge}^2$ with strong magnitude $u$ and weak magnitude $xu$, $0<x<1$. Set $A=u^2/\bar w$ and $L=Ax^2$, so $0<L<A\le1$. Compare the three increments in (32.191) with the required successor activations. The second strong step must satisfy $D_2=L-A$ exactly. The other two must give $D_0=0$, $D_1=A-L$ when $A<1$ and at least these values when $A=1$. Therefore, taking differences between the first and second strong inputs,

$$
 (1-A)(\Gamma_0^+-\Gamma_2^+)-A(\Gamma_0^--\Gamma_2^-)
     +\mathcal R_0-\mathcal R_2
 \ \ge\ A(1-x^2)>0.
$$

Equality holds for $A<1$. This is the minimum contrast even to repeat the reference. Identical rate inputs and identical neighbor terms fail. A varying base changes the calculation and requires its own observed values.

Conversely, the displayed candidate step alone cannot choose a response. For any already specified target activation $T\in[0,1]$, the algebraic assignment $(\Gamma^+,\Gamma^-,\mathcal R)=(T,1-T,0)$ sends every incoming $a$ to $T$. Taking $T=A$ or $L$ gives different values on the same input under two different completions of the unspecified functions. This is a nonuniqueness witness for (32.191) alone. It is not a physical rate prescription, a pair of continuations under a single deterministic law or evidence that either completion passes the native admission tests.

## 3. A synchronized chirality switch can match the labels

Write $d$ for the actual incoming high-minus-low continuity difference. It is $3/36$ in the table normalization. A common positive scale change rescales d and the native stress threshold together. In the historical (N.7b–c) comparison, hold orientation mismatches fixed during the component update. Suppose the symmetric affinities per triple are $(p,1-p,p)$, where $1/2<p<1$. This tests one candidate interpretation of the labels.

The stresses are $d(p,1,1-p)$. A site flips when its stress strictly exceeds $S_c$. To advance to $(p,p,1-p)$, precisely the edges of residues 1 and 2 must complement. The possible flip sets are nested by stress. Only flipping residues 0 and 1 per triple does the job, requiring precisely

$$
 d(1-p)\le S_c<dp .
$$

This tests one step on a supplied state. Simultaneous continuity transport on those same affinities would take $(5,8,5)$ to $(5+3\kappa p,8-3\kappa,5+3\kappa(1-p))$ in table units. Requiring $(5,5,8)$ forces $\kappa=1$ and $p=0$, incompatible with the assumed high affinity. No threshold repairs it.

## 4. The obstruction survives arbitrary historical affinities

Use a closed six-cycle with one old-state evaluation per step, common coupling $\kappa$ and symmetric historical affinities $a_j^{\rm hist}\in[0,1]$. All six affinities are independent for the first step. No equality of opposite affinities or identification with ER strengths is needed. Positive historical export from site j to its successor in table units is

$$
 J_j=\kappa a^{\rm hist}_j(C_j-C_{j+1}),\qquad C^+_j-C_j=J_{j-1}-J_j .
$$

At each residue 2 the outgoing gap is zero, so $J_2=0$ in each triple. Load balance at residue 0 then forces $J_0=0$. Balance at residue 1 forces $J_1=3$. Consequently

$$
 (\kappa a^{\rm hist}_0,\kappa a^{\rm hist}_1,\kappa a^{\rm hist}_2)
       =(0,1,\text{undetermined}),\qquad \kappa\ge1.
$$

An index here names the corresponding edge in either triple. The equal-content contact at residue 2 need not have zero affinity. If the separate nonnegative averaging bound $\kappa\sum_j a_{ij}^{\rm hist}\le1$ is imposed, the saturated contact at residue 1 also forces its other incident affinities to vanish.

**What the loads miss.** The forced export $(0,3,0)$ and the archived export $(-3,0,-3)$ differ by $(3,3,3)$ per triple. This is one constant circulation of $1/12$ around the ring, invisible to the discrete divergence. Matching the loads alone loses exactly that current. This is a statement about this synchronized comparison, not a new calibration of the physical transfer.

**Two consecutive steps.** Both endpoints of the forced transferring contact see stress $d/\kappa$. The other incident terms vanish by a zero affinity on one side and a zero gap on the other. The endpoint signs therefore flip together or stay together for every common threshold. At fixed mismatch the contact retains affinity $1/\kappa$. On the next step the same contact has residue 0 and must have affinity zero. This contradicts the retained value. It excludes even the two successive load updates, independently of the circulation requirement.

**Extra contacts cannot fix this under the same synchronous assumptions.** Allow any fixed symmetric candidate graph on the same six sites. At every low site all incoming differences have the same nonnegative sign, and at every high site all have the same nonpositive sign. Thus $S_i=|C_i^+-C_i|/\kappa$ in common physical units. Let U, V, Z be the disjoint sets of high sites at three consecutive cuts. The sites in U and V have the same first-step stress $d/\kappa$. At least one contact from U to V must have positive affinity since a V site can gain only from U. On the second step every U site is low and stays low, so no contact from the now-high V to U may have positive affinity. But each such contact retained its sign product through the first step and its mismatch was fixed. This contradiction uses no row bound and no assumption of equal opposite edges. Additional external sites, sources or changing incidence would need separate analysis.

**If orientations change.** Keep the same synchronous sign update and candidate contacts. The unchanged endpoint sign product $\epsilon=\pm1$ gives $\cos\theta=\epsilon(2/\kappa-1)$ and $\cos\theta^+=-\epsilon$. The necessary change has magnitude

$$
 |\cos\theta^+-\cos\theta|=2/\kappa,\qquad
 |\arccos(\cos\theta^+)-\arccos(\cos\theta)|=2\arcsin(1/\sqrt{\kappa}).
$$

On a general fixed graph as above, $\sum_{i\in U,j\in V} a_{ij}^{\rm hist}=|V|/\kappa$ because each V site gains d. All these affinities must vanish at the next update. The unchanged sign products therefore require $\sum_{i\in U,j\in V}|\Delta\cos\theta_{ij}|=2|V|/\kappa=4/\kappa$, counting each admitted contact once.

This concerns the historical scalar mismatch. No rotation convention is imposed on the native frames. A changing candidate set, another transport process or ordered substeps can evade the two-step proof. A changed orientation by itself cannot repair the missing one-step circulation under the synchronous scalar law.

## 5. Independent stability test for a direct phase identification

If in addition strengths are a constant positive multiple of the complementary affinities, $x^2=(1-p)/p$. In the prior undriven D2 comparison the necessary stability conditions include $0<b<3/x-1/x^3-1-x$. Here $b=9c_A^2h^2/I$, h is the field unit and I denotes bridge inertia. Multiplying the upper bound by $x^3$ gives $(1-x)(x^3+2x^2-x-1)$. The cubic has one positive zero $x_0=0.8019377358\ldots$ by its signs and endpoint values. Hence

$$
 \tfrac12<p<1/(1+x_0^2)=0.6086041538\ldots .
$$

Taking the table's relative phase literally as the historical mismatch would give $\cos\theta=-1/2$ and possible affinities $1/4,3/4$. The higher value violates the cap and gives $x^2=1/3$. This excludes that **combined** identification from the stable candidates. It says nothing about a different, independently derived orientation conversion.

The D2 equations are in the MK-ULTRA ER–Time Shell integration report, lines 236–265. The stability condition is from the previous weak-bridge package, response/stability.md, §3. [The offline checker](check_activation.py) verifies the data, the six-edge simultaneous balance, the equal stresses, all switch regimes and the scalar identities. The existence of the complete native event map is still open.
