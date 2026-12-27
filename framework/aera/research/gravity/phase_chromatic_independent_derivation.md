# Independent coupled-sector derivation and verification

This is the frozen scientific derivation authored for the copied original Tome, §78.13. It was independently checked against the supplied Endpoint Closure action derivation; no source graph or archive was edited. Its equations adopt the actually selected action, not a universal normalization default.

Source: _organize\GR_QMO_API_FULL_v1_0_0\checkpoints\expanded\Genesis_GR_Endpoint_Closure_Assessment\DERIVATION.md

SHA-256: 7d0ab88af9dfdb8456129f7689107ce41e09c79922cc4ba8adb5600fc417ceb4

### 78.13 Derivative interaction

The generic two-field derivative example is
\[
\mathcal L_{\mathrm{der}}=-\frac{\zeta_{\mathrm{der}}}{2}\,g^{\mu\nu}(\partial_\mu\phi)(\partial_\nu\chi). \tag{78.13}
\]
Its coefficient \(\zeta_{\mathrm{der}}\) is not the potential normalization used below. The operative native phase–chromatic sector is the supplied seven-component action, with all its field dependence retained. Write \(u_\mu=\partial_\mu\tau\), \(v_{a\mu}=\partial_\mu\chi_a\), and \(b^a=G^{ab}(\boldsymbol\chi)\chi_b\). This \(b^a\) is a local field-space coefficient, not the native Bandwidth object. On a smooth Lorentzian region of signature \((-+++)\), with \(c=1\), the adopted density is
\[
\begin{aligned}
\mathcal L_s={}&-\frac\beta2u_\mu u^\mu-W_\tau(\tau)
-\frac12G^{ab}(\boldsymbol\chi)v_{a\mu}v_b{}^\mu-U(\boldsymbol\chi)
-\gamma b^a u_\mu v_a{}^\mu,\\
W_\tau&=\zeta V,\qquad \zeta=\tfrac12\quad\text{for the displayed Module 4 action}.
\end{aligned} \tag{78.13a}
\]
The separately supplied action with \(-V\) has \(\zeta=1\). It is an alternative branch with its own declared potential; no universal default changes one branch into the other. The equations below apply to either explicitly selected branch through \(W_\tau\). A local real lift of the phase suffices for variation. A global circle-valued phase requires a compatible periodic potential and chart transitions. The seven real chromatic components, symmetric differentiable \(G^{ab}\), constant \(\beta,\gamma\), and independently varied metric are retained. Boundary terms vanish for compactly supported variations, or must be controlled by an explicit boundary prescription.

The metric variation is obtained before substituting a native metric construction. Differentiating each inverse-metric contraction and using \(\delta\sqrt{-g}=-\tfrac12\sqrt{-g}g_{\mu\nu}\delta g^{\mu\nu}\) gives
\[
\begin{aligned}
T^{s}_{\mu\nu}={}&\beta u_\mu u_\nu+G^{ab}v_{a\mu}v_{b\nu}
+\gamma b^a(u_\mu v_{a\nu}+u_\nu v_{a\mu})+g_{\mu\nu}\mathcal L_s,\\
T^{\mathrm{mix}}_{\mu\nu}={}&\gamma b^a[u_\mu v_{a\nu}+u_\nu v_{a\mu}-g_{\mu\nu}(u\cdot v_a)].
\end{aligned} \tag{78.13b}
\]
In particular, the interaction stress cannot be omitted from the total or counted once in each uncoupled sector. The chromatic contribution retains the authorized plus sign \(+g_{\mu\nu}\mathcal L_\chi\). This tensor follows from the supplied matter action, without defining it from the Einstein tensor.

Define the residuals by \(\delta S_s=\int\sqrt{-g}(\mathrm{EL}_\tau\delta\tau+\mathrm{EL}_{\chi_c}\delta\chi_c)\,d^4x\) at fixed metric. Integration by parts of \(\partial\mathcal L_s/\partial u_\mu=-\beta u^\mu-\gamma b^av_a{}^\mu\) yields
\[
\mathrm{EL}_\tau=\beta\Box\tau-W_\tau'(\tau)+\gamma\nabla_\mu(b^a\partial^\mu\chi_a)=0. \tag{78.13c}
\]
For constant \(G\), the last term is \(\gamma G^{ab}(\chi_b\Box\chi_a+\partial_\mu\chi_b\partial^\mu\chi_a)\). For variable \(G\), its derivative also acts on \(G^{ab}(\chi)\). Neither term may be dropped merely by changing the normalization of \(V\).

For each field coordinate \(\chi_c\), let \(\partial_c\) mean field-space differentiation. Varying both gradients and all explicit coefficient dependence gives
\[
\begin{aligned}
\mathrm{EL}_{\chi_c}={}&\nabla_\mu\big(G^{cb}\partial^\mu\chi_b+\gamma b^c\partial^\mu\tau\big)
-\frac12(\partial_cG^{ab})\partial_\mu\chi_a\partial^\mu\chi_b\\
&-\partial_cU-\gamma(\partial_cb^a)\partial_\mu\tau\partial^\mu\chi_a=0,\\
\partial_cb^a={}&(\partial_cG^{ab})\chi_b+G^{ac}.
\end{aligned} \tag{78.13d}
\]
The first line's divergence comes from the chromatic gradient variation; the remaining terms arise from \(G\), \(U\), and \(b\). Thus this expression retains the full nonlinear field-space metric dependence. For constant symmetric \(G\), expanding the divergence cancels the two mixed first-gradient terms because \(G^{ca}=G^{ac}\), leaving
\[
\mathrm{EL}_{\chi_c}=G^{cb}\Box\chi_b-\partial_cU+\gamma b^c\Box\tau=0. \tag{78.13e}
\]
The phase backreaction remains. The originally printed reduced phase–chromatic equations are superseded as equations of motion of (78.13a). They are preserved in historical provenance, not simultaneously enforced: at \(G=I\), \(V=U=0\), \(\tau=0\), \(\chi_1=x\), with other components zero on a Minkowski patch, both printed residuals vanish whereas (78.13c) equals \(\gamma\). With \(\tau=t^2\) and constant \(\chi_1=c\), (78.13e) is \(-2\gamma c\), again missing from the printed equation. These fixed-background tests establish the action/equation discrepancy; neither configuration is asserted to solve the coupled Einstein equation. No unknown ER term is invented to cancel it.

The full scalar calculation has a compact check. Let \(\phi^I=(\tau,\chi_1,\ldots,\chi_7)\), \(P=W_\tau+U\), and regard \(b\) as its seven-component coefficient column. Then
\[
\begin{aligned}
K&=\begin{pmatrix}\beta&\gamma b^{\mathsf T}\\\gamma b&G\end{pmatrix},\qquad
\mathcal L_s=-\tfrac12K_{IJ}\partial_\mu\phi^I\partial^\mu\phi^J-P,\\
\mathrm{EL}_I&=\nabla_\mu(K_{IJ}\partial^\mu\phi^J)
-\tfrac12(\partial_IK_{JL})\partial_\mu\phi^J\partial^\mu\phi^L-\partial_IP.
\end{aligned} \tag{78.13f}
\]
Here \(K\) is an eight-dimensional field-space kinetic matrix, not another spacetime metric. Direct differentiation of \(T^s_{\mu\nu}=K_{IJ}\partial_\mu\phi^I\partial_\nu\phi^J+g_{\mu\nu}\mathcal L_s\) gives
\[
\nabla^\mu T^s_{\mu\nu}=\mathrm{EL}_I\partial_\nu\phi^I. \tag{78.13g}
\]
To see the cancellation, differentiate the first gradient product and \(\mathcal L_s\): the two second-derivative terms cancel by symmetry of \(K\) and commutation of covariant derivatives on scalars. The remaining coefficient derivatives combine into \(-\tfrac12\partial_IK_{JL}\) and the divergence in (78.13f). This is an off-shell identity. All eight scalar equations imply conservation of this isolated coupled sector; conservation alone cannot imply eight scalar equations because their gradients need not distinguish all residuals. If additional sectors contribute to scalar variations, their residuals and stresses must be added before claiming total on-shell conservation.

Kinetic admissibility is also coupled. At a fixed field point with \(G\succ0\), completion of the square gives, for real \(u\) and \(v\in\mathbb R^7\),
\[
\begin{aligned}
\begin{pmatrix}u&v^{\mathsf T}\end{pmatrix}K\binom{u}{v}
&=(v+\gamma G^{-1}bu)^{\mathsf T}G(v+\gamma G^{-1}bu)+\sigma u^2,\\
\sigma&=\beta-\gamma^2b^{\mathsf T}G^{-1}b,
\qquad K\succ0\ \Longleftrightarrow\ G\succ0\ \text{and}\ \sigma>0.
\end{aligned} \tag{78.13h}
\]
Since \(b=G\chi\), \(\sigma=\beta-\gamma^2\chi^{\mathsf T}G\chi\). For constant positive-definite \(G\), finite positive \(\beta\), and nonzero \(\gamma\), this restricts the field domain to an ellipsoidal region; it cannot hold on all \(\mathbb R^7\). At \(\sigma=0\), the kinetic matrix is degenerate, not an ordinary healthy branch. Uniform control requires an admitted field region with a positive lower eigenvalue bound. Positive \(G\) and \(\beta\) separately do not suffice: \(G=I\), \(\beta=\gamma=1\), and \(\|\chi\|>1\) fail the Schur test.

Positive kinetic energy is not a proof of a potential minimum, nonlinear stability, global existence or empirical validity. Around a constant stationary background with \(\partial_IP=0\), local normal modes use the full potential Hessian and the background kinetic matrix; field-dependent backgrounds also require the derivative and connection terms of (78.13f). A full native ER action and its variation remain separate source inputs. No completion of the square is installed as a replacement native scalar or ER model. These results adopt the supplied endpoint action derivation for its specified action, while preserving the current native graviton closure and the restricted represented-readable equivalence of Chapter65.


## Independent verification scope

The separate symbolic implementation imports no supplied endpoint evaluator. Twenty checks cover all eight field coordinates with nonlinear G=I+χχᵀ, complete derivatives, Noether identities, metric contractions, Schur completion, an explicit unhealthy mixed direction, both potential branches and homogeneous balance. Six further checks directly differentiate a nonlinear coupled-field model with a spacetime-dependent metric perturbation to verify §91.15b–c. These exact fixtures and the displayed analytic proofs do not establish global well-posedness, an unspecified ER action, or empirical validation.
