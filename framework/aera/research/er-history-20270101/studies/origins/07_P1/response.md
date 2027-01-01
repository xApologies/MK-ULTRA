# When a local transfer loses the gravitational pole

**A necessary test for one family of source laws.** A graph can propagate a long wave and still fail to transmit a static matter source with the required strength. If matter enters the graph only as bounded internal transfers, their incoming and outgoing contributions cancel in the uniform mode. The cancellation can be quantified for the same graph and the same free quantum response. This is a restriction on a proposed identification of matter with redistribution. The theory has not made that identification at P1.

## What the native problem would have to supply

At a common background use the differentiable fixed point of Q 63185–63271. Denote the derivative of the source conversion by $J_m$, the derivative of $R_C$ by $B_0$, the feedback derivative by $A_0=B_0D F_g$, and the readout by $O=D\Pi_T$. The total linear response to the independent stress input is

$$
 O(I-A_0)^{-1} B_0 J_m
$$

when the inverse exists and explicit extra dependencies are held fixed. A measured direct term must also be included. No formula here identifies the installed callbacks with a graph. The following is an exact test of the candidate $I-A_0=\tau L(k)$, at nonzero small momentum with fixed $\tau\ne0$. Equivalently test a static inverse with the same input and output factorization. Assume the unnormalized scalar graph law with fixed time conversion, finite connected quotient, and positive fixed weights.

In the calibrated flat comparison the independent static mode has diagonal amplitude $b$, with $|k|^2 b=A_{\rm src}$ in the normalized chart. At $k=(2,0,0)$ the required crest is $R_{0101}=A_{\rm src}/2$. At fixed direction and variable small $t=|k|$ the derivative with respect to the source has to grow as $t^{-2}$. All limits below take the weak-source derivative first. An isolated check at 2 cannot establish that scaling.

## Two exact bounds

Use the phased weighted incidence $D(k)$, one column $\sqrt{w_e}(e_i-e^{-i k\cdot d_e}e_j)$ per oriented representative, $L=DD^*$. Any normalizations of the edge inputs are included explicitly in a bounded map $J$. On the three-mark test in the handoff use $k=t C_0^{-1/2}n$, $|n|=1$, so $t$ is the calibrated magnitude. The smallest eigenvalue is $\lambda_0=t^2/24+O(t^4)$. For sufficiently small $t\ne0$ the matrix is invertible. The other modes have a fixed gap.

1. If $B_0J_m=DJ$ and $J,O$ are uniformly bounded, then $\|O L^{-1} DJ\|=O(t^{-1})$. Indeed $(L^{-1}D)(L^{-1}D)^*=L^{-1}$. The norm of the first factor is exactly $1/\sqrt{\lambda_0}$. This already excludes the normalized static response in that branch.
2. If also $O=K D^*$ with bounded $K$, then the response is bounded. The middle factor $D^*L^{-1}D$ is a Hermitian projection because $DD^*=L$. Its norm equals one. The bound includes any finite superposition of transfers with a bounded aggregate vertex. A time integral or a growing number of inputs requires its own estimate.

There is a broader test for a proposed local conversion. Let $v(k)$ be the normalized acoustic vector and $e=\mathbf1/\sqrt{24}$. Choose $v(k)\to e$ by fixing its phase. For bounded continuous source $F(k)$ and readout $O(k)$ the isolated projection gives the exact leading coefficient

$$
\lim_{t\to0} t^2 O(k)L(k)^{-1} F(k)
=24\,O(0)e\, e^*F(0).
$$

It vanishes if a local source is neutral in the cell at zero momentum, or if the reader removes the uniform mode. For differentiable maps either zero gives at most $O(1/t)$, both give $O(1)$. This follows by expanding the two projected factors to first order. It also shows what to measure when either map is unknown. For a nonnormal native fixed point the eigenvector formula for this Hermitian control cannot simply be carried across. Evaluate its left and right singular directions, including any cancellations in the composed output.

## The same cancellation in a free quantum control

Use the archived free mode with $0<\omega<\pi$, $4\sin^2(\omega/2)=c_A^2\lambda_0$ and fixed positive $c_A$. The unit-impulse vacuum weight on the mode is $v v^*/(2\sin\omega)$. At two matched difference vertices it becomes

$$
 \frac{D^*v v^*D}{2\sin\omega},\qquad
 \left\|\frac{D^*v v^*D}{2\sin\omega}\right\|
 =\frac{\lambda_0}{2\sin\omega}
 =\frac{\sqrt{\lambda_0}}{2c_A\sqrt{1-c_A^2\lambda_0/4}}.
$$

The norm decays linearly in $t$. The coefficient of the resolvent pole is of order $t^2$. Even two equal copies with the spin-two screen projector have this suppression. A derivative observable can legitimately have small weight. The exclusion concerns a proposed normalized metric channel or a proposed unsuppressed matter vertex. It neither removes the underlying free pole nor proves the absence of an interacting graviton. An unprojected, constrained sector or an independently justified nonlocal response must be tested on its own terms.

## Consequence for P1

The four-slot R16 model and a closed (32.193) transfer are conservative. If that difference is sent **directly** as the full bounded source to this inverse, it cannot alone act as the normalized long-wavelength matter input. The R16 variable has never been established as matter. Global conservation also does not force the cell-by-cell input from a body to be a bounded difference. A distributed mode with nonzero acoustic overlap, a separately derived constraint or a singular conversion would evade a premise. A direct calculation of $B_0J_m$ and $D\Pi_T$ on the same states discriminates these possibilities. No coupling was adjusted.

## Evidence

- Handoff, `01_New_results/A_Winding/travel.md` §1, `static.md` §§2–4 and `01_New_results/C_Quantum/quantum_branch.md` §1. The earlier inverse tested the uniform vector. Here the vertices are kept in the test.
- Repository revision `b64366b63976aba49dfb657ad3d87b3bd4ddfe14`, `api/gr-qmo/api/GR_QMO_API_FULL_CURRENT/GR_QMO_API_CURRENT_CANONICAL.md` (Q) 53650–53706, 63174–63271, 66199–66239 and 66453–66461. See also `framework/aera/r19/edition/chapters/0032-C17.md` 2592–2602 and `0004-DarkMatter.md` 397–404.
- Run `python3 -B response.py`. Sixteen complex linear solves test the uniform inverse, the difference projection and the modal norm identity. The recorded run is in `response.txt`. The bounds above are analytic.
