# What a native activation would actually have to read

The archived reference repeats. It cannot generate a new strength by waiting longer in the same autonomous D2 state. The questions below concern compatibility of **one source rule** with both this reference and informative trajectories of that same law. No spontaneous switch between solutions is assumed.

## 1. Literal last-crossing hypothesis

Take a fixed directed pair and a constant positive base. Suppose strength in units of the reference strong value is $R^2$ and link activation is $U R^2$ with $0<U\le1$. The low value is $L=Ux^2$, where $0<x<1$. In r19 (32.191) write
$$
 T(a)=\operatorname{clip}_{[0,1]}((1-S)a+B),\qquad
 S=\Gamma^++\Gamma^-,\qquad B=\Gamma^++\mathcal R .
$$
Here $\mathcal R$ is the bounded reconnection or neighbor term. Consider the restricted proposition that the two propensities and this term depend only on the **preceding signed transfer** on this same edge, with the same map on every visit. The present activation remains the explicit a. The preceding transfer is already completed. The question is whether this minimal memory is enough.

Read the reference at a fixed bond in chronological order. The transfer is expressed in the earlier table's units, with $F=-1/12$ at the two high cuts oriented as in that table. It corresponds to $\mathcal J=-3/4$ in fixed modal units. The argument uses the equality of the two nonzero readings, not their size.

| Prior transfer | Present activation | Next activation |
|---|---:|---:|
| 0 | U | U |
| F | U | L |
| F | L | U |

If $U<1$, both outputs under F are interior. Subtraction forces
$$
 S_F=2,\qquad B_F=U+L,\qquad T_F(a)=\operatorname{clip}_{[0,1]}(U+L-a).
$$
No assumption about individual propensity bounds or the sign of the forcing is used. This is a necessary interpolation, not a proposed update. It exchanges two levels and has slope minus one between them. Thus nondecreasing responses to prior activation with this sole context are already excluded. For $U=1$, the two requirements give slope at most minus one before clipping.

## 2. The paired signal breaks the interpolation

Use the [paired D2 signature](../orientation/orientation.md), which is a conditional test rather than data observed in the archive. On edge 1 the bridge at $-1$ is unchanged. The fields at $-2,-1,0$ agree with the reference. Hence the preceding **modal current** at the weak cut has exactly the same value as before, even using its full signed amount. To apply this test to ER, the prior transfer input must actually be the same. No such identification with gross H2 exchange is assumed. The earlier amplitude $1+M$ requires $U(1+M)^2\le1$, in particular $U<1$, or the correspondence has already failed.

Write $a=1-M/x$ with $0<a<1$, $s=x^3y$ and $q=2a-1+s a(1-a^2)$. At the weak cut the activation is $La^2$. The last-crossing rule predicts the unclipped successor $U[1+x^2(1-a^2)]$. The D2 successor is **strictly smaller**:
$$
 \boxed{q^2 < 1+x^2(1-a^2)}.
$$
For $s\le1$ the factorization $q-1=(1-a)[s a(1+a)-2]$ and $q>-1$ suffice. For $s>1$ the reference forces $s<x^2(x+2)/(x+1)<3/2$. Then
$$
 2(s-1)(1-a^2)-(q^2-1)
 =(1-a)^2\big[s a(4a+6-s a(1+a)^2)+2(s-1)\big]>0 .
$$
The bracket is positive since $s a(1+a)^2<6$. Also
$$
 x^2-2(s-1)>\frac{(1-x)(x^2+4x+2)}{1+x}>0 .
$$
For clipping, $x^2(1-a^2)=2xM-M^2<2M+M^2$. The proposed output is below $U(1+M)^2\le1$, hence the clip cannot rescue it. If the true successor is positive, the additional **unclipped** response required from the remaining inputs is exactly
$$
 (1-La^2)\Delta\Gamma^+ -La^2\Delta\Gamma^-+\Delta\mathcal R
 =-U\,[1+x^2(1-a^2)-q^2]<0 .
$$
Here the differences compare the true rate inputs with the F-only reference rule at this current activation. If $q=0$, the right side is instead an upper bound. This deficit tests a candidate input. Setting the forcing equal to this expression would merely insert the answer. The [factorization check](../cycle/check_signal.py) also verifies the inverse identities.

## 3. An obstruction on a single indefinitely circulating trajectory

This argument uses [the invariant tori](../stability/stability.md). It is independent of the paired excursion. Fix one bridge and one phase modulo six. At that phase use laboratory canonical positions $(X,R)$ and momenta, with the mean mode removed. The bridge momenta in the scaled units are $R-R^-$. Each of these compact Lagrangian tori contains a point maximizing the current $R_e$. At that point the differential of $R_e$ is zero **on the tangent space**. Hence its Hamiltonian vector is tangent to the torus. This vector just increases the previous amplitude $R_e^-$ by one per unit curve parameter to first order while holding all other two-slice coordinates fixed to first order. It is a tangent direction for comparing actual nearby states on this torus. It is not an imposed physical perturbation or a free parameter in the equations.

D2 requires in that direction
$$
 \mathrm dR_e^+=-\mathrm dR_e^-,\qquad
 \mathrm d(R_e^+)^2=-2R_e^+\,\mathrm dR_e^- .
$$
The differential of the squared magnitude is nonzero because the future amplitude is positive. Thus no locally Lipschitz rule on the other two-slice coordinates alone, even one given all current positions, all current field velocities and all other previous bridge amplitudes, can predict that bridge's successor throughout this torus. Indeed along a smooth curve in this direction all visible inputs change by $o(t)$ and the output changes at first order. If the rule held along one dense fixed-phase return orbit, continuity would extend it to the torus, giving the same contradiction.

At an interior activation with common fixed base the required differential of (32.191) in this direction is
$$
 (1-a_e)\,\mathrm d\Gamma_e^+-a_e\,\mathrm d\Gamma_e^-+\mathrm d\mathcal R_e
 =-2U R_e^+\,\mathrm dR_e^- .
$$
Equivalently the directional ratio of the future and previous activation changes is $-R_e^+/R_e^-$. Derivatives of the inputs must exist for this differential test. With variable bases the product rule is required. This does not prove that the numerical prior amplitude is explicitly stored. Any independently available variable carrying its first-order variation could supply it. A clipped rule made from locally Lipschitz inputs omitting that variation cannot.

**Can the prior current carry this variation?** In the same tangent direction, hold both field slices fixed to first order. The previous centered velocity is $(X-X^{--})/2$. Backward D2 changes $X^{--}$ from this edge by equal and opposite endpoint terms. Their sum cancels. In the [modal convention](../cycle/forecast.md) the previous gap and the endpoint velocity sum therefore have zero differential, leaving
$$
 \mathrm d\mathcal J_e^-=2\mathcal J_e^-\,\mathrm dR_e^-/R_e^- .
$$
Thus a preceding strong crossing with nonzero current has exactly the missing first-order information. If the only extra input varying at first order is that current, the required ratio of differentials at the extremum is
$$
 \frac{\mathrm d a_e^+}{\mathrm d \mathcal J_e^-}
 =-\frac{U R_e^+ R_e^-}{\mathcal J_e^-}.
$$
This ratio follows by division. It is a diagnostic of an existing activation calculation, never an assigned physical gain. At zero current such a smooth scalar input alone fails the tangent test. The varying-current test includes the other granted instantaneous inputs, whereas §2 concerned a rule with the preceding transfer as its only context.

## 4. How many independent inputs would orientation have to supply?

This separate statement concerns a family of states of **positive phase volume**, not one orbit. Grant a reader all current positions and both field slices for free. Holding these fixed leaves six previous real bridge amplitudes. On the nearby positive branch the Jacobian from those six variables to the six successor squared amplitudes is diagonal with entries $-2R_e^+$, all nonzero. Thus the map is locally invertible. At fixed granted inputs, a locally Lipschitz output map from fewer than six additional real variables has six-dimensional volume zero. To see this on a bounded Lipschitz patch, cover its d-dimensional input set by cubes of side $\epsilon$. The image can be covered at volume cost $O(\epsilon^{6-d})$. A countable cover gives the claim.

Consequently one shared turning angle, or even one rigid three-dimensional rotation, cannot encode the entire required response over a positive-volume family by such a rule. The same holds with countably many discrete branches. Every measurable slice of the success set at fixed granted inputs would have zero six-dimensional volume. Integration over those inputs gives zero total volume. Multiple independent local orientations, lower-dimensional admitted histories, other memories or bases carrying additional data, or a non-Lipschitz decoding law need separate analysis.

## 5. An additional threshold check

Suppose both directions of an edge have fixed equal base and the same inferred activation. If $L<\theta\le U$, both directions are inactive at the weak phase throughout a sufficiently small neighborhood of the reference. Their net eligible transfer must vanish. But at that phase the modal current is a nonzero polynomial function of the two-slice state in the sense of being **not identically zero**. At nonzero gap the incoming field velocity can be varied in the mean-free subspace to vary the sum of the endpoint velocities. Positive bridge magnitude keeps the prefactor nonzero. So its zero set has measure zero. The direct equation of modal current with a fixed nonzero multiple of a gated net transfer is impossible on a positive-volume family under this threshold. This is a restriction on the proposed correspondence. It does not forbid a different threshold, independent bases, a different physical current or a sector with additional constraints.

**Source boundary.** See [the r19 and QMO audit](note.md), the [pinned sources](../sources.csv) and the [current convention and work term](../cycle/forecast.md). Nothing in these tests sets an opening rate, closing rate, topology change, temporal sampling law or physical coefficient.
