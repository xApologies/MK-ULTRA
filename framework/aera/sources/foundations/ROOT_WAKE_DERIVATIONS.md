# Source-qualified wake-field completion

This derivation uses the actual equations of the recovered blocks AH (one-form, spectral coupling and wake), AF (geometric propagation), and AG (spectral damping). Their cognitive application clauses are excluded. It preserves the r01 prescribed-history theorem and does not identify the scalar one-form with a nonabelian Atlas connection or a gravitational continuity amplitude.

## W1. The field-to-driver map, with its missing input exposed

In the real local one-form representation, a field packet comprises a common smooth manifold M, a supplied positive metric h, a real one-form H, a pointwise rotation R on T*M, real scalar fields Psi and Psi_n, and real weights omega_n. The one-form assumption is explicit in AH. The metric and rotation must be supplied by the chosen representation; AH does not select a unique metric or rotation. Set u=grad_h Psi, u_n=grad_h Psi_n and Hsharp=h^{-1}H. Use the covector rotation, related to the vector rotation by Rsharp=sharp o R o flat, so all pairings have declared types.

Then the actual AH composites are

g_M(x)=sum_n omega_n h^{-1}(dPsi_n,RH)(x),
q_M(x)=h^{-1}(dPsi,H)(x).

Equivalently, each term is h(u_n,Rsharp Hsharp), and q_M=h(u,Hsharp). These equalities follow from the definition of metric duality; no unknown tensor contraction is hidden. For a finite modal family, take Psi,Psi_n to be C2, h,H,R to have C1 coefficients, and the real weights to be constant. Then these are C1 real functions. For an infinite family, local convergence in C1 of the weighted gradients is a sufficient hypothesis to retain that regularity and differentiate the series. This hypothesis must be checked for the actual modal data.

A source-specified trajectory X(t) gives g(t)=g_M(X(t)), q(t)=q_M(X(t)). At a fixed spatial label, one instead needs explicitly time-dependent fields; a spatial function alone does not determine temporal evolution. In the AH family, g and q are therefore not independent arbitrary histories once the field packet and trajectory are fixed. Conversely, the scalar wake equation cannot choose the packet from g and q.

With dimensionless R, each weighted term omega_n grad(Psi_n) has one common type and unit. The conditions are [alpha][g_M]=[beta][q_M]=[W]/[t]. The geometric propagator in AF has [G][grad Psi]=[x]/[t]. In a homogeneous chart with coordinate unit L and potential unit P, [G]=L²/(P[t]); this is a relative dimensional relation, not a numerical calibration, a definition of the metric, or a physical-clock identification.

## W2. The source-defined propagation branch is triangular, not feedback-closed

AF explicitly supplies F=-G grad_h Psi, with Psi nonnegative and G a positive geometric propagator on the admitted local collapse-well domain. This source restriction is retained for an actual AF member, although the local transport argument itself does not require a sign for Psi. In this chosen real metric realization, G is an endomorphism of TM with h(v,Gv)>0 for every nonzero v; its positivity is relative to the supplied h and does not identify G with h or its inverse. On a real local realization of the AF/AH fields, assume F is locally Lipschitz and the actual g_M,q_M are continuous. For every admitted x0, its uniquely determined maximal AF trajectory X(t) gives the unique wake

W(t)=W0-integral(alpha g_M(X(s))+beta q_M(X(s))) ds.

No convenient values of G,H,Psi,R or the modal weights are chosen. This is a family parameterized by those source inputs. Local existence/uniqueness of X is the Picard result already proved in the manuscript; the wake part follows from the preserved r01 absolutely-continuous theorem. On a compact subset of the admitted chart the composed continuous drivers are bounded, hence locally integrable. Continuation requires that the AF trajectory remains in its admitted domain; no global continuation is inferred from positivity of G alone.

This makes the existing source propagation/wake branch mathematically closed *after the field packet is given*. Its right-hand side has no W-dependence, no time-evolution equation for H or R, and no feedback from W into those fields. It must not be described as the missing fully coupled native Helicon dynamics. An actual feedback law or source-selected invariant field family remains additional information.

## W3. A wake history and a state potential are different claims

AH calls the wake W(x), whereas its rate is written dW/dt. If it means a stationary state function w on M sampled by AF, then the chain rule imposes

dw(F)=-f, where f=alpha g_M+beta q_M.

Equivalently, dw(G grad_h Psi)=f. This is a compatibility equation on the field packet, not an automatic consequence of the independent scalar-history solution. At an equilibrium F(x*)=0 it requires f(x*)=0. Along a periodic F-orbit of period T it requires integral_0^T f(X(s)) ds=0. Otherwise a single-valued stationary w cannot exist on that orbit. If F is the positive AF gradient flow, a nonconstant periodic orbit is excluded by dPsi(F)=-h(grad Psi,G grad Psi)<0 away from critical points; the equilibrium condition still remains.

There is a complete local construction where the supplied C1 vector field F is nonzero and the actual forcing f is C1. Choose a C1 transversal Sigma and a sufficiently small flow box X(t,y)=phi_t(y), where y lies in Sigma. For specified C1 transversal data w0(y), define

w(phi_t(y))=w0(y)-integral_0^t f(phi_s(y)) ds.

The flow-box coordinates give one representation per point. Differentiation in t proves dw(F)=-f; the initial restriction is w0. Any other C1 solution with that restriction has zero derivative difference along each orbit and is identical in the flow box. This construction supplies the missing local stationary-potential derivation for an admitted nonstationary AF trajectory family. It is not a global potential theorem, a rule at equilibria, a native choice of transversal data, or feedback closure. Patching flow boxes requires agreement on overlaps; a closed orbit imposes the period condition above. There is no clipping or invented reset.

## W4. Intrinsic spectral damping needs time-dependent modal fields

AF gives Xdot=-G grad Psi. If the AG symbols Psi_n(x) denote fixed spatial functions, the exact chain rule gives

d/dt Psi_n(X(t))=-h(grad Psi_n,G grad Psi).

The additional -lambda_n Psi_n term printed in AG is then compatible only when lambda_n Psi_n vanishes along the trajectory. It cannot be inferred from a spatial eigenvalue equation. With genuinely time-dependent fields psi_n(t,x), the AG total-derivative formula is equivalent, on the actual trajectory family, to partial_t psi_n=-lambda_n psi_n there. If the formula is imposed through every point of an open space-time region and lambda_n is a fixed scalar rate, the required solution is psi_n(t,x)=exp(-lambda_n(t-t0)) psi_n(t0,x), which follows by differentiating the integrating factor. A chosen spatial operator must separately preserve the stated eigenspaces and boundary domain; a time-dependent operator need not do so.

This is a separate non-autonomous compatibility branch. AG's decomposition must still read Psi(t,x)=sum_n psi_n(t,x), with enough convergence for the derivatives used. Nonzero modal damping generally changes the total potential. It must not silently be combined with W2/W3's stationary field packet. Its corresponding AF trajectory equation would use that time-dependent Psi, and its forcing must be evaluated consistently on the resulting trajectory. Each rate has dimension 1/[t]; a spatial eigenvalue in other units needs a supplied conversion before it can occur in the exponential. Positive real rates yield modal decay, zero rates do not, and negative real rates yield growth. Neither positivity nor the needed clock conversion is inferred merely from the symbol lambda_n.

The mathematical distinction is decisive but does not authorize retroactively choosing a damping law, rate, time parameter, or H feedback. The source speaks of intrinsic damping but leaves time-dependence implicit. The active presentation must state the compatibility requirement and retain the historical formula as qualified until the intended modal evolution and clock are fixed. No biological or cognitive coupling is imported.

## Scope and completion accounting

These are newly supplied derivations of the field-driver typing, the source-defined triangular propagation branch, local stationary-potential reconstruction, and the intrinsic-damping chain-rule condition. They are not four newly selected physical models. W1/W2 complete the response for the specified family, W3 supplies the local construction with actual native field inputs once supplied, and W4 identifies the exact compatibility condition. Universal state-space equivalence, a closed H/R/Psi feedback law, absolute units, source-selected angular relaxation and general Helicon-to-Time-Shell dynamics remain unresolved unless separately recovered.
