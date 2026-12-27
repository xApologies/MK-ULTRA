# Six new calculation checks in the expanded review

Each of the six additions on page 3 of the expanded audit agrees with an independent recalculation. The most useful extra check is Figure 7.15, where the auditor had only summed the three numbers. Each term follows from the specified energy function. The shell example has a second important distinction. Its late density threshold occurs **after** its first declared endpoint.

The page references are physical pages of the 3,516-page r19 private reader. The source identifiers locate the figure captions in the passage index. To reproduce the numbers, run `python -B six_checks.py` with Python 3.9 or later. Compare the printed numbers with `six_checks.json`. The program uses the standard library and no original manuscript code. The tests examine mathematical consequences of supplied examples. None compares aera to an independent observation.

| Frozen source | Check | Independent result |
|---|---|---|
| p. 112, Fig. 1.20, §1.40 | Scalar feedback | Fixed point 0.3028816120655, sensitivity 1.47006552137 |
| p. 719, Fig. 7.28, §7.32 | Power for one fixed template | 74.97337475% at the printed threshold |
| p. 730, Fig. 8.6, §8.3 | Admitted roots and late density crossing | 1.079284627313 and 197.984744623037, crossing at 1.979847446230, first endpoint 1.6 |
| p. 736, Fig. 8.10, §8.6 | Expansion, elapsed time and upper bound | 0.844000877483, 0.982526008185, 1.037284155397 |
| p. 612, Fig. 5.5, §5.3 | Squared readable norm | Exactly 2399/144, about 16.65972222 |
| p. 704, Fig. 7.15, §7.15 | Full directional derivative | 0.86414759600995, versus 0.51901429996447 if the kinetic metric is frozen |

## 1. Scalar feedback

Source `Graviton/section-1-40~18` with (1.177) on p. 109 and (1.185) on p. 111.

For \(F(q)=0.2+0.35\tanh q\), the whole image lies in \((-0.15,0.55)\) and \(|F'|\le 0.35\). Thus the map contracts the given closed interval into itself. Bisection on \(F(q)-q\) independently locates its unique zero. Iteration from −0.8 yields 0.30288161206394 after 24 steps. Its error of about \(1.53\times10^{-12}\) lies below both the geometric and residual bounds. Differentiating \(q=m+0.35\tanh q\) gives \(\partial q/\partial m=(1-0.35\,\mathrm{sech}^2 q)^{-1}\). A centered difference in the input \(m\) gives 1.47006552135. Contraction of this scalar example does not establish global stability of a coupled gravitational system.

## 2. Power of the declared test

Source `Chirality/section-7-32~5`.

The fixed 256-sample shape gives norm 5.66434651914 and amplitude 0.13240715367 with the stated noise standard deviation 0.25. The normalized projection has unit variance and a mean shift exactly equal to three under the stated alternative. At threshold \(z=2.326347874\), standard normal probabilities give a false-alarm rate \(1-\Phi(z)\) of 0.0100000000011 and power \(\Phi(3-z)\) of 0.74973374748. The displayed random realization has no role in the analytic answer. Searching multiple shapes or estimating noise from the same data changes the calibration.

## 3. Two admissible roots and one earlier endpoint

Source `DarkEnergy/section-8-3~39` with (8.10)–(8.12) on p. 726.

For \(f(x)=(x-1)^2/x^3\), the derivative \((x-1)(3-x)/x^4\) distinguishes the increasing and decreasing branches on \(x\ge1\). Bracket \(f(x)=0.005\) separately on [1,3] and [3,200]. A third algebraic root near 0.93597075 fails the stipulated domain. Today \(x=100\), with \(f(100)=0.009801\). The smaller admitted root marks entry. The larger yields the density crossing \(0.01x_+\). Since the separate spacing endpoint is \(0.01\times160=1.6\), the first independently sufficient criterion is the spacing one. There is no reason to relabel the later crossing as the first endpoint.

## 4. Expansion over a specified interval

Source `DarkEnergy/section-8-6~19`. For the α = 1 member only, use the dimensionless rate

\[
E(a)=\sqrt{0.00009a^{-4}+0.31a^{-3}+0.68991}.
\]

Its square decreases on [1, 2.4] and remains positive. Hence the elapsed time in units of the inverse present rate satisfies

\[
\int_1^{2.4}\frac{da}{aE(a)}\leq\frac{\ln(2.4)}{E(2.4)}.
\]

Simpson estimates with 2,048 and 4,096 intervals differ by about \(4\times10^{-15}\). This figure chooses its own endpoint and coefficients. The endpoint and values must not be imported from Figure 8.6 or the later calibration in Figure 8.12.

## 5. Exact spectral arithmetic

Source `Higgs/section-5-3~24` with (5.12) on p. 611.

The squared coordinate moduli sum within each eigenspace to \((1,2,1,5)/9\). The translation \(m\mapsto m+m^2/4\) gives \((0,5/4,3,21/4)\). The sum of squared eigenvalues weighted by the sector norms is

\[
\frac{2(5/4)^2+3^2+5(21/4)^2}{9}=\frac{2399}{144}.
\]

The six complex components give the same answer directly. The example is dimensionless. The identification with the Higgs operator is an additional hypothesis.

## 6. Independent reconstruction of all three energy slopes

Source `Chirality/section-7-15~13` with (7.27) on p. 703.

Write \(\phi=(0.7,-0.4)\), \(v=(0.8,0.55)\), \(\delta\phi=(0.6,-0.2)\) and \(\delta v=(-0.15,0.35)\). The caption fixes \(K=\operatorname{diag}(e^{0.8\phi_1},1+0.6\phi_1^2)\) and a symmetric \(H\) with diagonal 1.1, 0.7 and off-diagonal 0.1. Differentiate \(\rho=\tfrac12 v^TK(\phi)v+\tfrac12\phi^T H\phi\) with the same perturbation parameter in both field and velocity.

| Source of change | Differentiated expression | Value |
|---|---|---|
| Velocity | \(v^T K\,\delta v\) | 0.03901429996447 |
| Field dependence of kinetic metric | \(\tfrac12\delta\phi_1[0.8 e^{0.8\phi_1}v_1^2+1.2\phi_1v_2^2]\) | 0.34513329604548 |
| Potential | \(\delta\phi^T H\phi\) | 0.48000000000000 |

For an independent check, the code also varies each input separately in the undifferentiated energy and uses a five-point centered derivative. Along the complete path it obtains 0.86414759601037. Freezing only the kinetic metric drops exactly the second contribution. The spacetime metric, lapse, observer and instant remain fixed throughout. No evolution law for a physical density disturbance follows from this calculation.
