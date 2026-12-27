### Inherited complex data and the circle continuation

The unit norm is a closure identity of the inherited construction, not its complete definition. To specify what survives from the earlier stages, begin with the two-state distinction and choose the square-root representatives

$$S^0=\{-1,+1\},\qquad
f(+1)=1,\qquad f(-1)=i,\qquad [f(s)]^2=s\quad(s\in S^0). \tag{10.159a}$$

The last identity proves that the selected admission is injective on its two-point domain and recovers the originating distinction. The alternative algebraic roots remain available when a construction explicitly retains their branch labels. This two-point choice is not a globally continuous square-root branch on the punctured complex plane.

The source-defined next stage closes the Unit String into a circle:

$$S^1=\{c+id:c,d\in\mathbb R,\ c^2+d^2=1\},
\qquad 1\leftrightarrow(1,0),\quad i\leftrightarrow(0,1). \tag{10.159b}$$

The continuous circle is a declared geometric continuation. Taking the square roots of two starting values supplies two distinguished representatives; it does not alone generate the circle's continuum. Subsequent admissibility rules specify which complex addresses and continuations participate in a given realization.

### The recoverable Riemann address

Let $\zeta=u+iv$ and $D=1+u^2+v^2$. For the finite-address chart, the Riemann point $n=(n_x,n_y,n_z)$ is

$$n_x=\frac{2u}{D},\qquad n_y=\frac{2v}{D},\qquad
n_z=\frac{u^2+v^2-1}{D}. \tag{10.159c}$$

Writing $r^2=u^2+v^2$ gives the normalization directly:

$$n_x^2+n_y^2+n_z^2
=\frac{4r^2+(r^2-1)^2}{(1+r^2)^2}=1. \tag{10.159d}$$

Conversely, $1-n_z=2/D$, and hence

$$\zeta=\frac{n_x+in_y}{1-n_z},\qquad n_z\ne1. \tag{10.159e}$$

The missing point is the compactified address $\zeta=\infty$, represented by $(0,0,1)$. Thus $\widehat{\mathbb C}\cong\mathbb{CP}^1\cong S^2$. Restricting $\zeta$ to the unit circle would give only $n_z=0$; the whole Riemann sphere uses the full complex-address domain and its compactification point. Admission of the imaginary unit and compactification are distinct steps.

### An ordered lift that retains the phase

A Riemann point has a nonzero ordered homogeneous pair $[A:B]$, modulo common nonzero complex scaling. On $B\ne0$, its address is $\zeta=A/B$. With a chosen unit phase $\eta=a+ib$, all normalized representatives of a finite address are

$$A=\frac{\eta\zeta}{\sqrt D},\qquad
B=\frac{\eta}{\sqrt D},\qquad
|\eta|^2=a^2+b^2=1. \tag{10.159f}$$

The square root here is the positive real normalization factor. The complex branch and phase are carried by the state; they are not encoded merely by the radical symbol. Normalization follows from

$$|A|^2+|B|^2
=\frac{|\eta|^2(|\zeta|^2+1)}{D}=1. \tag{10.159g}$$

Set $A=X_3+iY_3$ and $B=Z_3+iW_3$. The four real coordinates are

$$\begin{aligned}
X_3&=\frac{au-bv}{\sqrt D},&
Y_3&=\frac{av+bu}{\sqrt D},\\
Z_3&=\frac{a}{\sqrt D},&
W_3&=\frac{b}{\sqrt D}.
\end{aligned} \tag{10.159h}$$

Indeed, the sum of their squares is $(a^2+b^2)(u^2+v^2+1)/D=1$. The ordered normalized pairs therefore form the $S^3$ carrier $q_3=(X_3,Y_3,Z_3,W_3)$. The Hopf readout retains the original Riemann point:

$$\begin{aligned}
h(A,B)&=\big(2\operatorname{Re}(A\overline B),
2\operatorname{Im}(A\overline B),|A|^2-|B|^2\big),\\
n_x&=2(X_3Z_3+Y_3W_3),\\
n_y&=2(Y_3Z_3-X_3W_3),\\
n_z&=X_3^2+Y_3^2-Z_3^2-W_3^2.
\end{aligned} \tag{10.159i}$$

Substitution gives $A\overline B=\zeta/D$ and $|A|^2-|B|^2=(|\zeta|^2-1)/D$, proving agreement with (10.159c), including its signs. Complex conjugation is essential. For the finite-address chart, the representative's address and phase are recovered separately:

$$\zeta=\frac{X_3+iY_3}{Z_3+iW_3},\qquad
\eta=\frac{Z_3+iW_3}{\sqrt{Z_3^2+W_3^2}}. \tag{10.159j}$$

The phase belongs to the ordered pair jointly. The scalar $W_3$ is neither the complete phase nor an independently identified physical time.

For $A\ne0$, introduce the second chart $\xi=B/A$. Its normalized representative and overlap transition are

$$\begin{aligned}
(A,B)&=\frac{\eta_\infty}{\sqrt{1+|\xi|^2}}(1,\xi),
&|\eta_\infty|&=1,\\
\xi&=\zeta^{-1},
&\eta_\infty&=\eta\frac{\zeta}{|\zeta|}\quad(\zeta\ne0).
\end{aligned} \tag{10.159k}$$

To check the transition, use $\sqrt{1+|\zeta|^{-2}}=\sqrt D/|\zeta|$: its first component is $\eta\zeta/\sqrt D$ and its second is $\eta/\sqrt D$. At $\xi=0$ the address is infinity and the pair is $(\eta_\infty,0)$. These are local bundle phases. A single global continuous phase choice over the Riemann sphere would amount to a section of the Hopf bundle, which has no such section; the pair must not be globally identified with an unqualified product $S^2\times S^1$.

The ordering of the pair is meaningful. Under $(A,B)\mapsto(B,A)$, the product $A\overline B$ becomes its complex conjugate and the norm difference reverses sign. Therefore

$$h(B,A)=(n_x,-n_y,-n_z). \tag{10.159l}$$

This is the same ordered-reversal action as (16.41). It preserves the unit-sphere constraint while changing the resolved Riemann organization.

### The inherited five-coordinate state

Apply the outer lift (10.157) to this whole ordered representative. On the recoverable domain $-1<\nu<1$, define $k=\sqrt{(1-\nu^2)/D}$. The adopted composition is

$$\boxed{\begin{aligned}
X&=k(au-bv),&Y&=k(av+bu),\\
Z&=ka,&W&=kb,\\
V&=\nu,&&a^2+b^2=1.
\end{aligned}} \tag{10.159m}$$

Every preceding normalized component is carried by the same positive factor $\sqrt{1-\nu^2}$. Thus the last stage organizes the inherited state rather than supplying an unrelated coordinate. Its closure identity is derived from the full construction:

$$\begin{aligned}
X^2+Y^2+Z^2+W^2+V^2
&=k^2\big[(au-bv)^2+(av+bu)^2+a^2+b^2\big]+\nu^2\\
&=k^2(a^2+b^2)(1+u^2+v^2)+\nu^2\\
&=(1-\nu^2)+\nu^2=1.
\end{aligned} \tag{10.159n}$$

This is the native inherited $3+(\text{Time}+\text{Organization of Time})$ presentation expressed through a specified carrier and its maps. Time here concerns admissible ordering and continuation; its organization concerns what is coherently inherited through that continuation. The role is carried by the structured state, not inferred from one scalar's name. The local parameters are the complex address, a unit-circle phase and the organization parameter. The five coordinates satisfy the displayed constraint. As a unit sphere in $\mathbb R^5$, $S^4$ has four intrinsic real dimensions; $3+(\text{Time}+\text{Organization of Time})$ names the inherited roles rather than a count of independent coordinate directions.

### Recovery of the inherited structure

For $|V|<1$, the preceding ordered representative and the lift parameter are recovered by

$$q_3=\frac{(X,Y,Z,W)}{\sqrt{1-V^2}},\qquad \nu=V. \tag{10.159o}$$

This gives a bijective coordinate representation of $S^3\times(-1,1)$ on the sphere with its two suspension poles removed. In the finite-address chart $Z^2+W^2>0$, cancelling the common positive factor gives

$$\begin{aligned}
\zeta&=\frac{X+iY}{Z+iW},\\
u&=\frac{XZ+YW}{Z^2+W^2},&
v&=\frac{YZ-XW}{Z^2+W^2},\\
\eta&=\frac{Z+iW}{\sqrt{Z^2+W^2}},&
a&=\frac{Z}{\sqrt{Z^2+W^2}},\quad
b=\frac{W}{\sqrt{Z^2+W^2}}.
\end{aligned} \tag{10.159p}$$

For example, $XZ+YW=k^2u(a^2+b^2)=k^2u$ and $YZ-XW=k^2v$; their common denominator is $k^2$. This proves the two real recovery formulas. On $X^2+Y^2>0$, the other chart gives

$$\xi=\frac{Z+iW}{X+iY},\qquad
\eta_\infty=\frac{X+iY}{\sqrt{X^2+Y^2}}. \tag{10.159q}$$

At every nonpolar lifted point, including the Riemann address at infinity, the inherited sphere point is directly readable:

$$\begin{aligned}
n_x&=\frac{2(XZ+YW)}{1-V^2},\\
n_y&=\frac{2(YZ-XW)}{1-V^2},\\
n_z&=\frac{X^2+Y^2-Z^2-W^2}{1-V^2}.
\end{aligned} \tag{10.159r}$$

These are the Hopf readout applied to (10.159o). They recover the same $n$ as (10.159c). The composition therefore retains the normalized ordered pair, its projective address, its chosen unit phase and $\nu$ on the declared domains. A unit phase retains phase modulo a full turn; unwrapped winding, an arbitrary path history and discarded pre-normalization scale require their own inherited data if the theory distinguishes them.

### A two-state recovery example

Take the same phase $\eta=1$ and organization parameter $\nu=1/\sqrt2$ for the two initial states. The selected addresses $\zeta=1$ and $\zeta=i$ give

$$\begin{aligned}
q_{3,+}&=(1/\sqrt2,0,1/\sqrt2,0),&
Q_+&=(1/2,0,1/2,0,1/\sqrt2),\\
q_{3,-}&=(0,1/\sqrt2,1/\sqrt2,0),&
Q_-&=(0,1/2,1/2,0,1/\sqrt2).
\end{aligned} \tag{10.159s}$$

Both norms are $1/4+1/4+1/2=1$, but the states remain distinct. Address recovery gives $1$ and $i$, respectively. Squaring yields the original signs:

$$R_4(Q)=\left(\frac{X+iY}{Z+iW}\right)^2,\qquad
R_4(P_4(s))=s\quad(s\in S^0). \tag{10.159t}$$

Here $P_4$ denotes precisely the two-state encoding just specified. Squaring a general complex address is not a map from every lifted state into $S^0$.

### Upper limits and temporal organization

The closed suspension includes the two limits

$$L_{34}(q_3,+1)=(0,0,0,0,+1),\qquad
L_{34}(q_3,-1)=(0,0,0,0,-1). \tag{10.159u}$$

Each limit is independent of $q_3$. The sphere has no boundary, but these two points lie outside the coordinate-recovery domain used here. If a realization permits exact pole traversal while retaining ancestry, it must carry an additional inheritance witness; the unlabelled pole alone cannot supply the erased representative. Excluding exact pole traversal is the domain choice in the present recoverable representation.

The source's structured-time framework makes the organizational role precise at an abstract level. With inherited-state bundle $E$ over the temporal manifold, continuation $C$, inheritance morphism $I$, and chirality space $\Omega_\chi$, its typed relationships are

$$\begin{gathered}
\pi_E:E\longrightarrow\mathrm{TimeMan},\qquad
I:E\longrightarrow E,\qquad
\pi_E\circ I=C\circ\pi_E,\\
\chi:E\longrightarrow\Omega_\chi.
\end{gathered} \tag{10.159v}$$

The subscript on $\Omega_\chi$ distinguishes the chirality admissibility space from other uses of $\Omega$. Continuation determines the temporal progression; inheritance determines the organization that survives it. Chirality assigns an admissible organization to an inherited state, and chirality transport preserves that organization through compatible continuation. In this sense, structured temporal inheritance supports chirality rather than identifying chirality with the final coordinate $V$.

The completed coordinate construction supplies explicit forward and recovery maps for the admitted inherited state. A concrete temporal/chirality realization additionally specifies how that state is represented in $E$ and how $C$, $I$, $\chi$ and chirality transport act on it. Their compatibility is a separate, stated requirement; no update law is chosen merely to satisfy the sphere equation. The native gravitational and Time-Shell constructions retain their own readout maps and domains.

