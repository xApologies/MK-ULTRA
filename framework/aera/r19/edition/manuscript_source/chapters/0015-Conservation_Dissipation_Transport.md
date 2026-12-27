# Chapter 15 --- Conservation, dissipative variation and geometric transport {#chapter-15}

## 15.1 Energy balance, variational relaxation and parallel transport {#section-15-1}

"Field-Control and Phase-Engineering Models" and "Energy, Transport, and Propulsion Concepts" explicitly distinguish conventional control and transport models from native engineering claims. For a declared scalar density and flux,

$$\begin{equation}
 \partial_t\rho+\nabla\cdot\mathbf J=s,\qquad
 \mathbf J=\rho\mathbf v-D\nabla\rho
\end{equation} \tag{15.1}$$

is a diffusive-advection model only with its coefficients, constitutive regime, boundary data and carrier identified. For energy density $u$ and energy flux $\mathbf S$, integration over a fixed control volume and the divergence theorem give

$$\begin{equation}
 \frac{d}{dt}\int_Vu\,dV
 =-\oint_{\partial V}\mathbf S\cdot d\mathbf A+\int_Vq\,dV.
\end{equation} \tag{15.2}$$

An input/output comparison must also record stored energy and losses. The efficiency $E_{\rm useful}/E_{\rm input}$ lies in $[0,1]$ only for the declared complete energy accounting, with positive input and no uncounted release of stored energy. Power $\Delta E/\Delta t$ and the momentum balance

$$\begin{equation}
 \frac{d\mathbf p_{\rm system}}{dt}
 =\mathbf F_{\rm external}+\mathbf J_p
\end{equation} \tag{15.3}$$

require a reaction channel and source capacity. The reaction and boundary fluxes must be included in the system definition.

For the conventional phase-field functional

$$\begin{equation}
 \mathcal F[\phi]=\int_\Omega
   \left(f(\phi)+\frac\kappa2|\nabla\phi|^2\right)dV,
\end{equation} \tag{15.4}$$

fixed $\kappa$, suitable regularity and boundary conditions that remove the variation's boundary term give $\delta\mathcal F/\delta\phi=f'(\phi)-\kappa\nabla^2\phi$. The source's two distinct modeling choices are

$$\begin{align}
 \partial_t\phi&=-L\,\frac{\delta\mathcal F}{\delta\phi},
       &&\text{nonconserved relaxation},\\
 \partial_t\phi&=\nabla\cdot\left(M\nabla
                         \frac{\delta\mathcal F}{\delta\phi}\right),
       &&\text{conserved relaxation}.
\end{align} \tag{15.5}$$

For $L\ge0$, the first gives $d\mathcal F/dt=-\int L(\delta\mathcal F/\delta\phi)^2dV\le0$. For $M\ge0$ and no chemical-potential flux at the boundary, integration by parts gives $d\mathcal F/dt=-\int M|\nabla(\delta\mathcal F/\delta\phi)|^2dV\le0$ for the second. These are conditional energy estimates for the explicitly chosen conventional models. Neither estimate identifies a native phase object with this material order parameter.

Parallel transport satisfies

$$\begin{equation}
 \frac{dV^\mu}{d\lambda}
 +\Gamma^\mu_{\nu\rho}\frac{dx^\nu}{d\lambda}V^\rho=0,
 \qquad U_\gamma=\mathcal P\exp\left(-\int_\gamma A\right)
\end{equation} \tag{15.6}$$

in the declared connection representation. Connection-defined parallel transport preserves the declared geometric structure; a physical energy flux is a separate construction. The current decomposition $J_5^\mu=J_R^\mu-J_L^\mu$ likewise requires a specified carrier and dynamics.

## 15.2 Boundary terms and inhomogeneous coefficients {#section-15-2}

For the real phase-field functional on a fixed spatial domain, the first variation includes the boundary term $\int_{\partial\Omega}\kappa\,\partial_n\phi\,\delta\phi\,dA$. Fixed boundary values, periodic boundaries or the natural zero-normal-gradient condition remove it. If $\kappa$ depends on position, the bulk derivative is $f'(\phi)-\nabla\cdot(\kappa\nabla\phi)$ rather than $f'(\phi)-\kappa\nabla^2\phi$. This dissipative free energy is not the Lorentzian Genesis phase action; its potential is not substituted for $W_\tau$.

For relativistic matter, local conservation applies to the complete interacting stress. The phase--chromatic action gives $\nabla^\mu T^{\tau\chi}_{\mu\nu}=\mathscr E_I\partial_\nu\varphi^I$, so all scalar equations imply conservation of that isolated sector. If another sector exchanges energy with it, the consistently assembled total is the object with the corresponding on-shell conservation claim. A global energy charge also requires an appropriate background symmetry and controlled boundary flux; a covariant local identity alone does not supply it.
