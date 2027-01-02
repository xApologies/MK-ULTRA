# Can the same finite quantum field have a circulating mean and a vacuum covariance?

**Scope.** This tests the direct identification of a moving classical signal with the mean of the same quantum observable whose connected fluctuations are claimed to obey the single-mode vacuum law. It does not identify a site, a bridge or a transported detector with the full physical tensor. The generator and measurement must be specified independently.

## 1. Continuous physical time

Work in a finite physical space as in the GR QMO lines 66318–66355. Use a single fixed generator $H$, one time-independent Hermitian observable $h$ in the Schrödinger picture, and a normalized state $\psi$ that need not be a ground state. Write $h(t)=e^{iHt/\hbar}h e^{-iHt/\hbar}$, $m(t)=\langle h(t)\rangle$ and $v(t)=[h(t)-m(t)]\psi$.

**Claim.** If $\langle v(t),v(s)\rangle=a e^{-i\omega(t-s)}$ on an open time interval, $a>0,\omega>0$, then $m(t)$ is constant for all time.

The rank-one Gram law forces $v(t)=e^{i\omega t}f$ for one fixed vector $f$. Indeed the squared norm of $e^{-i\omega t}v(t)-e^{-i\omega s}v(s)$ vanishes. Split $h(t)=\sum_\nu e^{i\nu t}A_\nu$ by energy gaps, with $A_\nu=\sum_{E'-E=\hbar\nu}P_{E'}hP_E$. Distinct exponentials are independent on every open time interval, by differentiation and the Vandermonde determinant. For each negative $\nu$,

$$
A_\nu\psi=m_\nu\psi,\qquad m_\nu=\langle A_\nu\rangle.
$$

Every $A_\nu$ with $\nu<0$ strictly lowers energy. In a finite space it is nilpotent. Hence $m_\nu=0$. Hermiticity gives $m_{-\nu}=\overline{m_\nu}$, proving the claim. Mixed initial states obey the same argument after finite purification. Additional positive spectral lines on the covariance side are allowed if there are finitely many and the covariance is a positive sum of the displayed waves. The same Gram argument then puts $v(t)$ in the span of positive frequencies.

There is a quantitative remnant even when matching is approximate. For $\nu<0$ with $m_\nu\ne0$, let $L$ be any nilpotence index and let $v_\nu=(A_\nu-m_\nu I)\psi$ be the negative-frequency coefficient of the centered vector. The difference-of-powers identity gives

$$
\|v_\nu\|\ \ge\
\frac{|m_\nu|^L}{\sum_{j=0}^{L-1}|m_\nu|^{L-1-j}\|A_\nu^j\|}>0.
$$

Thus a visible oscillating mean forces nonzero unwanted frequency weight in that direct finite realization. The estimate depends on the actual operators. It is not a uniform prohibition of a controlled large-system limit.

## 2. A bound using exactly 18 sampled cuts

The table in Study 18 gives $X_j(n)=H_{j,n}/h_{\rm ref}=2\cos(2\pi j/3+n\pi/3)$ for all 108 entries. Test one fixed site as a possible normalized mean $m(n)=X_j(n)$, with the same fixed step $U$ on a finite space. Write $r=e^{i\pi/3}$ and $m(n)=c r^{-n}+\bar c r^n$ with $c=e^{-2\pi i j/3}\ne0$. Suppose the centered Gram law holds for **all pairs** of those 18 cuts with a sampled phase $z=e^{i\omega\tau}$, $0<\omega\tau<\pi$, so $v(n)=z^n f$. Here $\tau$ would have to be the independently supplied duration of one update. The table does not measure this Gram law.

Let $P_\lambda$ project onto unitary eigenphase $\lambda$. Projecting $h(n)\psi=m(n)\psi+z^nf$ onto each such eigenspace gives

$$
\sum_\mu(\mu/\lambda)^n P_\lambda hP_\mu\psi
=(c r^{-n}+\bar c r^n)P_\lambda\psi+z^nP_\lambda f .
$$

If $U$ has at most 15 distinct phases, each row has at most 18 distinct exponential terms including the right side. The 18 sampled equations determine each grouped coefficient by Vandermonde independence. Since $z\ne r^{-1}$, the negative-harmonic coefficient gives

$$
P_\lambda hP_{\lambda/r}\psi=cP_\lambda\psi .
$$

A nonzero state component requires a nonzero predecessor, and $r$ has exact order six. Hence the occupied spectrum includes a full six-phase cycle. This excludes a single three-state mote in the direct interpretation even if its frequencies fold. If a physical generator additionally forbids folding of the relevant energy gaps into the same phase, this cyclic transition cannot lower a true energy at every link.

**Two components require at least seven dimensions in this diagnostic.** For a pure state and dimension six, the cycle exhausts the space and every component of $\psi$ is nonzero in that basis. Then $h(n)$ is six-periodic, so $z^6=1$ for a nonzero fluctuation. Every other fixed Hermitian probe $b$ with $v_b(n)=z^n f_b$ has a Fourier expansion on that same cycle. Its coefficient $B$ at phase $z^{-1}$ satisfies $B\psi=\langle B\rangle\psi$ since $z\ne z^{-1}$. For each row there is exactly one allowed column in $B$. Thus $B$ is fully determined up to the scalar $\langle B\rangle$, even for different probes. The coefficient at $z$ is $B^\dagger$. Consequently $f_b=(B^\dagger-\langle B^\dagger\rangle)\psi$ lies along a single common complex line. A two-component positive identity Gram matrix is impossible there. This proof needs only one of the two means to be $X_j$.

## 3. Exact aliasing control

To see why continuous and sampled statements differ, choose a purely mathematical six-cycle diagnostic. Let $U|k\rangle=r^k|k\rangle$, $p_k=|X_k(0)|/\sqrt{12}$, $\psi=\sum_k p_k|k\rangle$ and $A|k\rangle=(p_{k+1}/p_k)|k+1\rangle$, cyclically. Then $A\psi=\psi$ and $U^{-n}AU^n=r^{-n}A$. The Hermitian observable $h=A+A^\dagger$ has mean $X_0(n)$ and centered vector $r^n(A^\dagger-I)\psi$. The resulting dimensionless covariance coefficient is

$$
\|(A^\dagger-I)\psi\|^2
=\sum_k (p_{k+1}^2-p_k^2)^2/p_k^2=15/8 .
$$

This verifies a possible alias. The square root of the observed normalized squared wave is used solely to give an explicit mathematical witness. It is not a postulate for a physical state, an adjustment of a gravitational coupling, or a determination of the vacuum. The control is nonstationary and folds frequencies. Its sample covariance cannot hold at all continuous times under any fixed finite generator reproducing the varying mean.

## Consequence

To search for a genuine moving gravitational background, distinguish the collective background from the measured fluctuation, and specify how the physical frame, generator and detector are transported. Subtracting the mean alone has already been included in this test. The argument leaves time-dependent generators or probes, distinct background observables, and physical limits beyond a fixed finite space open.
