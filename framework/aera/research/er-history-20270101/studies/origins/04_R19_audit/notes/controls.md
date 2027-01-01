## Reproduction of all twelve calculations in audit 2, §5

**All twelve agree at the precision reported.** The slope check goes beyond the review by deriving each term independently. The late shell crossing has a different interpretation from the first endpoint when both stopping conditions are imposed.

The fourth column gives one-based lines under `framework/aera/r19/edition/chapters/`. G denotes `0001-Graviton.md`, H `0005-Higgs.md`, C `0007-Chirality.md` and D `0008-DarkEnergy.md`. All four source files match their repository manifest hashes. The page references are to the supplied frozen PDF.

| # | Calculation and domain | Independent result | PDF page and chapter lines |
|---|---|---|---|
| 1 | Finite symmetric graph with nonnegative real weights | Pairing the two directions gives $w_{ij}\lvert f_i-f_j\rvert^2$ per undirected edge. This proves positivity in the semidefinite sense. | 71 · G 519–534 |
| 2 | Single fixed graph eigenmode, $z=s\sqrt{\lambda}$, $x=z^2$, $s\ge0$ | $4\sin^2(\theta/2)=x$. The principal phase is $z+z^3/24+O(z^5)$, its square $x+x^2/12+O(x^3)$. See the endpoint qualification below. | 71–72 · G 536–589 |
| 3 | Ordinary symmetrized gradient at nonzero spatial Fourier vector $k$ | The full TT projection vanishes because $Pk=0$. This rules out this linear construction on the flat spatial domain. | 63 · G 249–263 |
| 4 | Passive transverse basis rotation by $\psi$ | $R^T hR$ gives the multipliers $e^{\mp 2i\psi}$ for $h_+\pm i h_\times$. This assumes a readable TT tensor. | 94–95 · G 1297–1334 |
| 5 | $f(x)=(x-1)^2/x^3$, $x\ge1$ | $4x^3-27(x-1)^2=(x-3)^2(4x-3)$. The maximum is $4/27$ only at 3. | 726 · D 157–184 |
| 6 | Iterate $q\mapsto0.2+0.35\tanh q$ from $-0.8$ | $q_*=0.302881612065465$, drive derivative $1.47006552137$. The derivative bound 0.35 gives a contraction on the stated interval. | 112 · G 1878 |
| 7 | Fixed 256-point template, known Gaussian noise and a single one-sided test | The normalized mean shift is 3. At 2.326347874, power is $0.74973374748$ and false-alarm probability $0.0100000000011$. This is a synthetic calculation. | 719 · C 837 |
| 8 | $q_{\rm sh}=0.005$, $a_N=0.01$ | Admitted roots $1.079284627313$ and $197.984744623037$. Density crossing $1.979847446230$. With the independent spacing criterion also sufficient, support ends first at **1.6**. | 730 · D 246 |
| 9 | Flat $\alpha=1$ comparison with $a_f=2.4$ | $H_f/H_0=0.844000877483$, $H_0\Delta t=0.982526008185$, bound $1.037284155397$. The positive decreasing rate justifies use of its endpoint value for the lower bound. | 736 · D 368–377, 413–426 |
| 10 | Six-component finite spectral example | Direct multiplication gives squared norm $2399/144=16.6597222222\ldots$. This tests the supplied translation and sector multiplicities. | 612 · H 188–204 |
| 11 | Fixed-time density variation | Velocity $0.0390142999645$, kinetic metric $0.3451332960455$, potential $0.48$. Total $0.864147596009949$. | 704 · C 454–465, 496 |
| 12 | Frozen Calibration 2.1 using the published rounded coefficients | $H_0=67.39999999845$ km/s/Mpc, age $13.80000000022$ Gyr. Both are fitted targets. | 738 · D 381–386, 413–417, 439–458 |

**The stability qualification.** The polynomial $r^2+(x-2)r+1$ has discriminant $x(x-4)$ and product of roots 1. The two unit-modulus roots are distinct for $0<x<4$. The repeated roots at 0 and 4 admit solutions $A+Bn$ and $(-1)^n(A+Bn)$ respectively. Arbitrary initial data can therefore grow at either endpoint. Outside the closed interval a generic solution excites a growing real root. This calculation concerns a fixed recurrence.

**The derivative behind item 11.** Along the specified path $\phi+\epsilon\,\delta\phi$, $v+\epsilon\,\delta v$, differentiating $\rho=\tfrac12 v^T K(\phi)v+\tfrac12\phi^TH\phi$ gives

$$
\delta\rho=v^TK\,\delta v+
\tfrac12 v^T(DK[\delta\phi])v+
\delta\phi^TH\phi.
$$

For the supplied diagonal $K$, its directional derivative has entries $0.48e^{0.56}$ and $0.504$. The script also differentiates the full path directly and proves symbolic equality to the three-term sum. The observer, spacetime metric and lapse remain fixed.

**Reproduction.** Run `python controls.py` with SymPy and mpmath. The tested versions are 1.14.0 and 1.3.0 respectively. Inputs are transcribed in the script. Symbolic identities use exact arithmetic. Numerical evaluation uses 60 decimal digits and checks half a unit at the last reported decimal place. For items 9 and 12 the dimensionless time integrand is $a/\sqrt{r+ma+ca^4}$, where $r,m,c$ are the three coefficients for that example. Integrating both directly and under $a=u^2$ checks numerical agreement. These controls test internal calculations. They do not determine graph dynamics, establish a physical tensor sector or validate a cosmology with independent data.
