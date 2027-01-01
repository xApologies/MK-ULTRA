# Forecast before reading the sixth field

[forecast.py](forecast.py) implements an exact, restricted case of [the passive inverse](passive.md). It is a way to test new data without picking the three constants. It handles exact rational signed fields, one zero gap at each of the three interior centers of the first five cuts, three distinct zero-gap edges and positive amplitudes at those centers. The solver does not cover every nonsingular observation pattern. In particular, the original record has two zero gaps at every center.

Label the five input cuts $-1,0,1,2,3$. At each center $n=0,1,2$ the one zero gap pins the cycle force to zero on that edge. Integrate $3(2F_n-F_{n-1}-F_{n+1})$ successively on the other five edges to recover their forces. Divide each force by the corresponding nonzero gap and take its positive square root. The three edges measured at all three centers give the linear system for $A,B,C$ from passive.md. If this system is singular, this procedure stops. The missing amplitudes at centers 0 and 2 now follow linearly.

Only the missing amplitude $z=R_{j,1}$ on the middle zero-gap edge j remains. It must be positive and solve
$$
 (A-Bz^2)z=R_{j,0}+R_{j,2}.
$$
The fourth bridge vector $R_3$ has only one unknown component, $R_{j,3}=J-z$, where
$$
 J=(A-BR_{j,2}^2-Cg_{j,2}^2)R_{j,2}.
$$
Compute all six predicted components of $F_4$ as polynomials in z before comparing the sixth observation. On the two endpoints the dependent term is
$$
 -\tfrac13 g_{j,3}(J-z)^2(e_j-e_{j+1}).
$$
The other four sites are fixed. Any nonzero residual there rejects all candidates. The common polynomial factor of the cubic and the six prediction residuals retains every possible z. A constant excludes this case. Keep only positive real roots that pass all original assumptions. A multiple root or a small derivative needs special care. A zero gap at the last center can leave all candidates indistinguishable.

For the algebraic family in §2 of passive.md let the actual middle value be $q=x+\epsilon$. Agreement at cut 4 with $g_{j,3}\ne0$ requires either $z=q$ or $z=2J-q$. At $\epsilon=0$ this second value is $x+2$ and $g_{j,3}=3$. Subtracting the cubic at the true value from its value at the alternative gives
$$
 2[2/x-B(2x^2+6x+4)] .
$$
This is not identically zero as a rational function of x and B. Consequently the alternative fails generically on this algebraic family. This argument uses the limit to certify a polynomial identity test. The inverse itself is singular at the exact repeating wave. The [checker](check_passive.py) verifies recovery with symbolic $x,B,\epsilon$, the predicted update, the common-factor calculation and rejection of a discrepancy on an unrelated site. The varied family is a mathematical witness, with no claim of native generation or observed evidence.

## Use on a new candidate

From the extracted package root, run

~~~sh
python -I -B observability/forecast.py input/joint_history.csv 0
~~~

Replace the path and first cut for another file. Use one row per site per cut with headers **n**, **j**, **H_over_h**. Extra columns are ignored. Number sites 0 through 5 and supply six consecutive integer-labeled cuts in a common unit. Fractions may be written as numerator/denominator. Decimal values are treated as exact rationals. The prediction function receives only the first five cuts. The separate comparison function uses the sixth. The script reports polynomial constraints, leaving the admissibility and real-root decisions explicit. It does not estimate uncertainty or solve a noisy fitting problem.

For the included record the expected result is **OUTSIDE SPECIAL CASE**. The general rank calculation explains why even a broader inverse cannot obtain a unique calibration from this particular wave.
