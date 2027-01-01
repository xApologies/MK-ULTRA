# One coupling across three tests

## Keep the same action

In all three tests take the r19 (2.27–34), (2.91–93) Einstein and phase–chromatic action, in units $c=\hbar=1$. Take the zero-potential, zero cosmological constant comparison with constant positive chromatic metric, $\chi=0$, positive phase kinetic coefficient $b$ and no additional stress. This is a specialization of the recorded parameterized action. Its occurrence in an actual ER realization is undetermined. The derivative mixing may remain, because it vanishes on the phase-only classical solutions. About a constant flat vacuum the canonically normalized massless phase is $\varphi=\sqrt b\,\delta\tau$. The coupling $\kappa=8\pi G_N$ is kept symbolic.

The calculations now share an action and field normalization. They concern three different boundary-value or scattering problems. No identification of the annulus, null beam and momentum eigenstates as a single History is made.

| Calculation | Independently defined quantities on its stated domain | Consequence |
|---|---|---|
| Static annulus, gravity/gravity.md §4 | Angular tide $A=R_{\hat t\hat\theta\hat t\hat\theta}$, phase energy density $\rho>0$ | $A=1/(2R^2)$ and $\rho=1/(2\kappa R^2)$ |
| Phase beam, gravity/mixed.md | Screen matrix $\mathcal T_{ij}=R_{uiuj}$, null phase stress $T_{uu}=b(\tau')^2>0$ | $\operatorname{tr}\mathcal T=\kappa T_{uu}$. The two traceless components remain free independent profiles. |
| Flat vacuum, reverse/reverse.md §4 | Differential cross section for elastic graviton and phase scattering at tree order. $s_{\rm cm}>0$ is squared center-of-momentum energy, $z=\tan(\theta/2)$ with $0<\theta<\pi$. | $d\sigma_{\rm el}/d\Omega=G_N^2 s_{\rm cm}/z^4$ |

Eliminating the common coupling gives the positive-branch consistency test
$$
\boxed{\frac{A}{\rho}
=\frac{\operatorname{tr}\mathcal T}{T_{uu}}
=8\pi z^2\sqrt{\frac{1}{s_{\rm cm}}\frac{d\sigma_{\rm el}}{d\Omega}}
=\kappa .}
$$
Each side has units of length squared. The null ratio is independent of the constant rescaling of the shared null coordinate. The scattering relation uses unit-residue external states and the leading tree coefficient. No absolute value of $G_N$ is inferred. This identity is a compact check for a proposed native model whose matter and metric states have been identified independently. It is a consequence of adopting the action, so it cannot distinguish that branch from the same Einstein theory.

## Independent amplitude check for this very phase

With zero mass and the diagnostic inputs $b_{\rm in}=2$, $z=1/2$ (here $b_{\rm in}$ denotes momentum, not PhaseKin), $s_{\rm cm}=16$. Removing the signed coupling $\sigma=-\kappa_q$ gives $\mathcal M_{4,++}/\sigma^2=16$. For the emitted graviton normal to the scattering plane with cross polarization, $\sin 2\theta=24/25$, so $t\mathcal M_5/(\sigma\mathcal M_4)\to-1.92/\sqrt2$. The independent recursion in reverse/five_point.py uses the vacuum Ricci equations and the scalar equation, with no soft factor used to compute the five-point amplitude. At emitted energy $10^{-5}$ it gives $-1.3576495453$ versus the predicted $-1.3576450199$. A pure-gauge replacement at that step gives an absolute scaled residual below $4\times10^{-16}$. The separate massive control remains in the same replay.

**Why one action suffices for the extra check.** A tree with two external phase legs and any number of gravitons cannot develop an internal chromatic branch here. Every vertex containing chromatic fields has at least two of them when the metric of that field space is constant and the background is zero. Without external chromatic legs any such finite subgraph would contain a cycle. The same reasoning prevents an internal closed matter loop in a purely gravitational subtree. This justifies the two-external-scalar recursion in this specialization. No such simplification is claimed at loop order.

The beam and static local variations require a resolved weight domain. The weighted graph source, the map to this action and selection of its asymptotic states are still needed. In particular a single-graviton projector conserved by U2 cannot be used as the entire interacting sector if emission leaves its range.
