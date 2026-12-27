# Scrutiny 03: a source-anchored stationary family and local confinement certificate

**Baseline:** unchanged manuscript r04 and operative QMO r04a. **Date:** 27 November 2026.  
**Result:** the supplied White-State coordinates admit an exactly evaluated, parameterized constant-field branch of the adopted action. Its scalar, Einstein and composite-metric attachment conditions can be written explicitly. A positive local chromatic critical jet then supplies a quantitative homogeneous confinement theorem without choosing a new potential or replacing the native action. The actual source has not assigned the remaining physical jet and attachment data needed to certify a particular member.

This extends Scrutiny 02. It does not reopen the closed repair task. Bracketed source keys refer to exact file paths, line spans, excerpts and hashes in `source_manifest.json`. Calculations introduced here are deductions from those equations, not newly selected native constitutive laws.

## 1. What is supplied, and which branch is being evaluated

The current source explicitly gives
\[
\tau=\tau_*\text{ constant},\qquad \chi=0,\qquad
W_{ij}=\delta_{ij},\qquad g_{\mu\nu}=\eta_{\mu\nu}.
\tag{1}
\]
Definition 2.3 immediately identifies this \(W\) as native ER adjacency; Definition 2.4 calls the tuple a fixed-point *candidate*. Module 1 repeats the identity-like ER adjacency. Current §89.14 retains the joint scalar/ER condition and states that it supplies neither a time-dependent bounce solution nor a positive fluctuation Hessian. The r04a authority and qualification index do not supersede this tuple. [C-WHITE, C-ER, M-WHITE, A-AUTH, A-QUAL]

The adopted scalar action remains
\[
\mathcal L_s=-\tfrac12K_{IJ}(\phi)\partial\phi^I\cdot\partial\phi^J-P(\phi),
\quad
K=\begin{pmatrix}\beta&\gamma b^T\\\gamma b&G(\chi)\end{pmatrix},
\quad b=G\chi,\quad P=W_\tau+U,
\tag{2}
\]
with seven chromatic fields, constant \(\beta,\gamma\), symmetric \(G\), and an independently varied Lorentzian metric. Its displayed Module 4 normalization is \(W_\tau=V/2\); the separately declared full-potential branch has \(W_\tau=V\). [C-ACTION, M-ACTION]

Axiom 3.5 permits arbitrary global phase shifts. On the isolated action (2), exact continuous-shift symmetry therefore requires \(W_\tau=C_\tau\), a constant. This is an admitted parameterized branch; the symmetry does not set \(C_\tau=0\). A merely periodic nonconstant potential would not retain arbitrary continuous shifts. Use the source's circle-valued phase, or a local real lift with the corresponding global compatibility. [C-PHASE]

The source has supplied the action family and candidate coordinates. It explicitly leaves \(G,U\) as inputs of each numerical instance and does not generate \(G,U,V\), ER stress or initial data from represented-readable equivalence. These declarations support the precise selection boundary; the result is not based only on failed searching. [M-INPUT, M-FLRW] The inspected published repository additions are audits, quantum-factorization or readout/recursion records, and do not select a new scalar potential. That is a bounded statement about the listed retrieved files, not a whole-repository absence claim.

## 2. The White-State graph has a bounded zero-mode endpoint

For the same native weights, the supplied operator is
\[
(L_{ER}f)_i=\sum_jW_{ij}(f_i-f_j).
\]
Substituting \(W=I\), or any diagonal proportional variant, gives \(L_{ER}=0\) exactly. Consequently the source recurrence becomes
\[
q_{n+1}-2q_n+q_{n-1}=0,
\qquad q_n=A+Bn.
\tag{3}
\]
Equal two-slice data select \(B=0\), a bounded constant native solution. This agrees with the operative r04a zero-mode annotation. The strict positive spectral sector used by Scrutiny 02 is empty for this particular adjacency. This excludes (1) as an instance of that strict-band theorem, while preserving its bounded zero-mode endpoint and the source's absence of an additive native mass term. No White-State instability follows from this evaluation. [C-NATIVE]

Equation (3) addresses the isolated native recurrence. Any claim that its particular \(q_0\) also realizes the full metric in (1) must satisfy the readout and remaining field equations below. A graph endpoint is not a substitute for those attachment conditions.

## 3. Exact constant-field equations, including the coupling residual

For **every spacetime-constant** \(\phi_*=(\tau_*,\chi_*)\), substitution in the current Euler–Lagrange equations and Hilbert stress gives
\[
\mathcal E_\tau=-W_\tau'(\tau_*),\qquad
\mathcal E_a=-U_{,a}(\chi_*),\qquad
T^s_{\mu\nu}=-P_*g_{\mu\nu},
\quad P_*=W_\tau(\tau_*)+U(\chi_*).
\tag{4}
\]
Every derivative term, including the field-dependent \(G\) and mixed terms, vanishes. This requires no constant-\(G\) specialization. For the isolated scalar action, the complete constant-field solution set is therefore
\[
\operatorname{Crit}(W_\tau)\times\operatorname{Crit}(U).
\tag{5}
\]
On the exact-shift branch it is \(S^1\times\operatorname{Crit}(U)\). This classifies spacetime-constant fields, not every configuration with time-independent stress. At the source coordinates, the remaining scalar condition is \(\nabla U(0)=0\); the kinetic condition is \(\beta>0\) and \(G(0)\succ0\). Any finite \(\gamma\) is allowed at this point because \(b(0)=0\). [C-ACTION, M-ACTION]

For a present extra ER/matter action \(S_X\), define its independently varied scalar residual by
\[
J_I=\frac1{\sqrt{-g}}\frac{\delta S_X}{\delta\phi^I}.
\]
The exact full constant-field tests are instead
\[
\boxed{\mathcal R_\tau=-W_\tau'(\tau_*)+J_\tau|_*=0,\qquad
\mathcal R_a=-U_{,a}(\chi_*)+J_a|_*=0.}
\tag{6}
\]
At the shift-symmetric scalar White coordinates, these reduce to \(J_\tau|_*=0\) and \(J_a|_*=U_{,a}(0)\). Vanishing extra first variations and a critical \(U\) are a sufficient special case. They are not consequences of holding the graph fixed. The adopted historical action witness explicitly leaves an action \(S_{ER}[W_{IJ},\tau,\chi]\); the coarse-grained indices there must be related to native \(W_{ij}\) by the chosen instance, not silently identified. This witness establishes a possible source of extra variations, not an active substitute for the corrected Module 6 equations. [W-ER, C-ACTION]

For a **consistent frozen-scalar reduction** retaining a family of native \(q\) trajectories, (6) must hold along every admitted retained trajectory and its metric context. Verification at one stationary \(q_0\) proves only that candidate. If graph weights or other omitted variables are dynamical in the selected full action, their equations must also vanish on the reduction; if they are external parameters, the claim remains restricted to that choice. No supplied concrete functional \(J_I(q,\ldots)\) in the inspected declarations evaluates these conditions further.

With the same residual convention, the homogeneous sector balance is exactly \(\dot\rho_s+3H(\rho_s+p_s)=J_I\dot\phi^I\). Thus a coupling need not vanish identically for the later confinement estimate, but its actual work on the scalars must have the stipulated sign or bounded positive budget. [M-FLRW]

## 4. Vacuum geometry and the full White-State attachment

Write \(\kappa=8\pi G_N>0\). Combining (4) with independently varied Einstein gravity yields
\[
G_{\mu\nu}+(\Lambda+\kappa P_*)g_{\mu\nu}=\kappa T^X_{\mu\nu}.
\tag{7}
\]
If a separately specified extra source is a constant vacuum, \(T^X=-\rho_Xg\), and its own equations and (6) hold, define
\[
\Lambda_{\mathrm{eff}}=\Lambda+\kappa(P_*+\rho_X).
\tag{8}
\]
For a declared absent extra sector, use \(\rho_X=0\). A general ER stress is not replaced by a guessed vacuum density. Equation (7) then reduces in four dimensions to \(R_{\mu\nu}=\Lambda_{\mathrm{eff}}g_{\mu\nu}\). Thus any admitted Einstein metric with that Ricci tensor and the constant scalars solves the specified independent-metric subsystem. This is a parameterized solution family of the supplied equations.

For \(\Lambda_{\mathrm{eff}}>0\), put \(h=\sqrt{\Lambda_{\mathrm{eff}}/3}\). A flat expanding representative is
\[
ds^2=-dt^2+a_0^2e^{2h(t-t_0)}d\mathbf x^2.
\tag{9}
\]
A closed-slicing representative has \(k=+1\), \(a=h^{-1}\cosh h(t-t_b)\). Direct substitution gives \(H^2+k/a^2=h^2\) and \(\ddot a/a=h^2\); the vacuum source has \(\rho+p=0\). These are conditional Einstein solutions, not a newly selected native dark-energy value or a microscopic cycle mechanism. In particular, they share the constant scalar coordinates with (1), but the source's **full** tuple also specifies \(g=\eta\). [M-FLRW, C-COSMO]

The cosmic proper time used here is not identified with native update depth \(n\) by this calculation.

For that full White tuple, the exact Einstein residual is
\[
\mathcal R^g_{\mu\nu}=(\Lambda+\kappa P_*)\eta_{\mu\nu}-\kappa T^X_{\mu\nu}=0.
\tag{10}
\]
With a constant extra vacuum this requires \(\Lambda_{\mathrm{eff}}=0\). Module 10 as printed has \(\Lambda=0\); in its declared scalar-only subcase the condition is \(P_*=C_\tau+U(0)=0\), not an automatic consequence of \(\chi=0\). The vacuum offset must be counted once. [C-COSMO, M-FLRW]

The separate composite readout is
\[
g=g^{(0)}+\alpha\,d\tau\otimes d\tau+g^{(\chi)}[\chi]+\lambda\Xi W\Xi^T.
\]
At (1), its attachment test is
\[
\boxed{\mathcal C_W=\eta-g^{(0)}-g^{(\chi)}[0]-\lambda\Xi\Xi^T=0.}
\tag{11}
\]
The zero phase gradient is allowed and removes its rank-one contribution. There is no normalized-gradient denominator. Diagonal ER self-weights cancel from \(L_{ER}\), but survive this metric sum. The current source does not separately assign \(g^{(0)}=\eta\), \(g^{(\chi)}[0]=0\), or a numerical \(\Xi\) at this candidate. The sibling `source_attachment/white_state_attachment.md` evaluates this gate in detail, including normalization and convergence conditions. [C-METRIC]

Equations (6), (10) and (11) are distinct tests. Substituting a metric construction before varying can change the equations; an independent-metric solution transfers to a composite formulation only with its required complete variation and admissibility conditions. No equivalence of the two variational problems is assumed here.

## 5. Critical-jet spectrum at the source scalar coordinates

Take the exact-shift branch, \(\nabla U(0)=0\), \(\beta>0\), \(G_0=G(0)\succ0\), and a constant background. Let \(\chi=\epsilon\xi\), \(\tau=\tau_*+\epsilon\vartheta\). Because
\[
G(\epsilon\xi)=G_0+\epsilon DG(0)[\xi]+O(\epsilon^2),
\qquad b(\epsilon\xi)=\epsilon G_0\xi+O(\epsilon^2),
\]
the quadratic scalar Lagrangian is
\[
\mathcal L_s^{(2)}=-\frac\beta2(\partial\vartheta)^2
-\frac12G_0^{ab}\partial\xi_a\cdot\partial\xi_b
-\frac12\xi^TM_0\xi,
\qquad M_0=\operatorname{Hess}U(0).
\tag{12}
\]
The leading possible variable-\(G\) kinetic term and derivative interaction are cubic, respectively proportional to \(DG(0)[\xi](\partial\xi)^2\) and \(\gamma(G_0\xi)^a\partial\vartheta\cdot\partial\xi_a\). Neither is discarded from nonlinear dynamics. The isolated linear scalar equations thus have one zero phase mass parameter and chromatic squared-mass parameters
\[
\operatorname{spec}\!\left(G_0^{-1/2}M_0G_0^{-1/2}\right).
\tag{13}
\]
This specializes the manuscript's existing full-Hessian criterion to the actual source candidate. [M-LINEAR]

On a background solution with an independently varied metric, a scalar perturbation does not source a first-order non-vacuum stress at this critical constant configuration; metric perturbations do not enter its linear scalar equations through background scalar gradients. Present extra actions can change this conclusion through their second variations, even when their first variations vanish. Formula (13) therefore concerns the isolated adopted scalar sector, or a declared extension whose relevant additional quadratic couplings vanish.

If \(M_0\succ0\), all seven chromatic mass parameters are positive. If \(M_0\) is only semidefinite, a local barrier requires higher-order information; positivity at quadratic order alone does not prove it. A negative eigenvalue gives a growing homogeneous mode on Minkowski or the flat expanding de Sitter branch: for \(m^2=-\mu^2\), the positive de Sitter growth exponent is \((\sqrt{9h^2+4\mu^2}-3h)/2\). This statement is not extended to arbitrary curved backgrounds or extra coupled constraints. No sign of \(M_0\) is assigned by the structural White tuple.

## 6. Quantitative local confinement with variable \(G\)

Here is a directly evaluable certificate using a neighborhood, rather than a complete global potential. In fixed normalized field coordinates, let \(G,U\) be \(C^2\) near the closed ball \(\|\chi\|\le r\), let \(W_\tau=C_\tau\), and require
\[
g_-I\preceq G(\chi)\preceq g_+I,\qquad
\operatorname{Hess}U(\chi)\succeq m_UI>0,\qquad
\nabla U(0)=0,
\tag{14}
\]
where \(g_-,g_+,m_U,r>0\). Choose
\[
\beta-\gamma^2g_+r^2\ge\frac\beta2>0.
\tag{15}
\]
When \(\gamma=0\) the radius restriction is automatic. A continuous positive \(G_0\), strictly positive \(M_0\), positive \(\beta\), and finite \(\gamma\) guarantee that some sufficiently small ball and constants satisfying (14)–(15) exist. No functional form for \(G\) or \(U\) is selected by this existence statement.

For \(S(u,v)=(u,v+\gamma\chi u)\), the exact pointwise identity is
\[
K=S^T\operatorname{diag}(\sigma,G)S,
\quad \sigma=\beta-\gamma^2\chi^TG\chi\ge\beta/2.
\]
Since \(S^{-1}=I+N\), \(N(u,v)=(0,-\gamma\chi u)\), one has \(\|S^{-1}\|\le1+|\gamma|r\). Consequently,
\[
K\succeq\kappa_*I,
\qquad
\kappa_*:=\frac{\min(\beta/2,g_-)}{(1+|\gamma|r)^2}>0.
\tag{16}
\]
Variable \(G\) is fully retained in this estimate. Taylor's integral formula and (14) also give
\[
\Delta U(\chi):=U(\chi)-U(0)
\ge\frac{m_U}{2}\|\chi\|^2.
\tag{17}
\]

For homogeneous dynamics define relative energy and the boundary barrier by
\[
\varepsilon=\frac12\dot\phi^TK\dot\phi+\Delta U,
\qquad \delta=\frac{m_Ur^2}{2}.
\tag{18}
\]
Suppose the solution starts inside the ball, \(0\le\varepsilon_0<\delta\), and the background is expanding, \(H\ge0\). The isolated equation gives \(\dot\varepsilon=-3H\dot\phi^TK\dot\phi\le0\). The same confinement estimate holds if a specified extra exchange obeys \(\dot\varepsilon=-3H\dot\phi^TK\dot\phi+\mathcal Q\) with \(\mathcal Q\le0\). Then, throughout the regular forward solution,
\[
\boxed{\|\chi(t)\|\le\sqrt{\frac{2\varepsilon_0}{m_U}}<r,
\qquad
\|\dot\phi(t)\|\le\sqrt{\frac{2\varepsilon_0}{\kappa_*}}.}
\tag{19}
\]
To prove invariance, work until a proposed first exit. Inside the ball, (16)–(18) imply both bounds; the strict radius margin contradicts reaching the boundary. Thus no first exit exists. A finite positive exchange budget can instead be incorporated by replacing \(\varepsilon_0\) with its certified upper bound, provided that bound remains below \(\delta\).

The circle-valued phase makes the target region compact. For an exact-shift real lift, use compactness modulo phase translations and the same uniform coefficient bounds; bounded \(\dot\tau\) prevents finite-time escape of the lift. On a background regular on every finite future interval, the isolated locally Lipschitz scalar ODE then continues by bounded fields, velocities and invertible \(K\). Additional external forces need their own regularity controls for a continuation conclusion. This theorem proves homogeneous confinement inside the healthy domain, not inhomogeneous PDE stability or convergence to a particular phase value. A strict chromatic minimum is sufficient, not necessary.

## 7. Closing the expanding Einstein branch without requiring \(P_*\ge0\)

For the isolated scalar sector and a declared constant extra vacuum source, use a spatially flat independent Einstein metric, \(a_0>0\), the initial Friedmann constraint, and \(\Lambda_{\mathrm{eff}}\ge0\), with (8) and \(P_*=C_\tau+U(0)\). The homogeneous equations become
\[
3H^2=\kappa\varepsilon+\Lambda_{\mathrm{eff}},\qquad
\dot H=-\frac\kappa2Q,\quad Q=\dot\phi^TK\dot\phi,
\qquad \dot\varepsilon=-3HQ.
\tag{20}
\]
The constraint propagates because \(6H\dot H-\kappa\dot\varepsilon=0\). Moreover,
\[
\dot H+3H^2=\Lambda_{\mathrm{eff}}+\kappa\Delta U\ge0.
\tag{21}
\]
Choosing the expanding initial root \(H_0>0\) gives
\[
H(t)\ge\frac{H_0}{1+3H_0(t-t_0)}>0
\tag{22}
\]
at every finite future time, until any proposed endpoint. Apply the bounds on the common interval before the first target exit or loss of expansion; (19) and (22) exclude either event. The barrier (19), \(0<H\le H_0\), and \(a_0\le a(t)\le a_0e^{H_0(t-t_0)}\) then close the homogeneous ODE continuation. If \(H_0=0\), the constraint and nonnegative terms force \(\varepsilon_0=\Lambda_{\mathrm{eff}}=0\); the stated isolated system is the stationary Minkowski member. Negative \(P_*\) is permitted when the total \(\Lambda_{\mathrm{eff}}\) has the required sign. The arbitrary vacuum offset is thus treated correctly rather than excluded by an artificial absolute-potential condition.

This is a full future **homogeneous ODE** result for the specified independent-metric class. A nonvacuum ER source, positive energy transfer, composite variational dynamics, or spatial curvature requires its actual corresponding equations. Spacetime geodesic completeness and stability against inhomogeneous or transverse ER perturbations are not proved by this estimate.

## 8. Recoverable inputs and disposition

| Gate | Source/evaluation now available | Remaining instance datum |
|---|---|---|
| Native candidate | \(\tau=\mathrm{const},\chi=0,W=I,g=\eta\) | Any intended alternate candidate must be separately identified. |
| Native recurrence | Exact \(L=0\), bounded equal-slice endpoint | Initial \(q_0\), metric readout and omitted-variable constraints. |
| Scalar stationarity | Equations (4)–(6); phase derivative vanishes on exact-shift branch | \(\nabla U(0)\), extra \(J_I\), and their dependence on retained trajectories. |
| Vacuum geometry | Equations (7)–(10); exact parameterized Einstein solutions | \(P_*\), \(\kappa,\Lambda\), actual extra stress and its field equations. |
| Local scalar spectrum | Equations (12)–(13) | \(\beta,G_0,M_0\), any additional quadratic variations. |
| Healthy-domain confinement | Explicit constants and bounds (14)–(22) | Certified local neighborhood bounds, initial relative energy, background/exchange declaration. |
| Full White metric | Exact residual (11) | \(g^{(0)},g^{(\chi)}[0],\lambda,\Xi\) with normalization/convergence. |

The next physical input can therefore be much smaller than a complete global model: a source-identified local critical jet, its verified neighborhood bounds, a vacuum/source assignment, and a consistent attachment context would instantiate this certificate. Supplying arbitrary unique numerical constants is unnecessary when a parameterized physical family provides these facts. The present source selects neither their signs nor their values, so the result is an evaluated conditional family rather than an asserted certified White-State vacuum.

`instance_schema.json` records those inputs without fabricated fixture values. `check_stationary_certificate.py` checks the seven-component Taylor orders and shear factorization, the White adjacency endpoint, and the vacuum/relative-energy identities. Its receipt reports the exact checks; the proofs of the inequalities and first-exit argument are above. No frozen source was modified, no alternative GRC-1 dynamics was imported, and no new current algebraic defect is established.
