# What can the Time Shell recover from its own history?

**New analysis of frozen r19 Figures 2.1 and 2.2.** The result below uses the graphs and speeds already printed on pp. 203 and 205. Measurement sites for the ring are explicit diagnostic choices. The path uses the printed endpoints. No coefficient was adjusted.

## Forward elimination and inverse recovery

Equations (2.8)–(2.10) prove that a fixed graph, a partition, a known drive and the retained initial interior pair give an exact shell description with memory. Write $B=2I-c_A^2L$. For hidden and shell blocks $i,s$, the feedback kernel is $B_{si}G_mB_{is}$, where $G_0=0$, $G_1=I$ and $G_{m+1}=B_{ii}G_m-G_{m-1}$. The shell also receives $B_{si}(G_n b_1-G_{n-1}b_0)$ from the hidden initial pair. Deleting that term changes the problem.

Can we recover those initial data **using only the observed history**? Stack consecutive states and read the first slice with projection $P$ onto the selected sites. For known forcing subtract its propagated contribution first. With zero forcing the observation matrix is
$$
 F=\begin{pmatrix}0&I\\-I&B\end{pmatrix},\quad H=(P\ \ 0),\qquad
 \mathcal O_T=\begin{pmatrix} H\\ HF\\ \vdots\\ HF^{T-1}\end{pmatrix}.
$$
The trace determines the full pair exactly iff $\ker\mathcal O_T=0$. For a required linearized output $R$ it is enough and necessary that $\ker\mathcal O_T\subseteq\ker R$. Necessity follows by adding an invisible perturbation. Sufficiency follows by assigning the output on each observation fiber. With nonlinear target $(C,\beta,D)$ require constancy on every fiber in the aligned frame. This is the connection to Genesis L14 and the conditional metric theorem. It is unnecessary to recover every microscopic detail if the desired output ignores its ambiguity.

## Exact outcome for the 32-site ring

The adjacent weight is 1, the next-nearest weight is 0.2 and $c_A=0.52$. Allow arbitrary real initial pairs for the recurrence in (2.3), beyond the single plotted cosine. For two observed sites $0,d$ the observable dimension from a sufficiently long noiseless trace is
$$
 \boxed{64-2\big(\gcd(d,16)-1\big).}
$$
Here $d=0$ represents a single site. The rank is 34 for one site, 64 for adjacent sites, 62 for separation 2, and 34 for opposite sites. Thus two samples at each time are sufficient only at appropriate positions.

**Proof.** For $q_j=2\pi j/32$ and $0\le j\le16$ the Laplacian eigenvalue is $2(1-\cos q_j)+0.4(1-\cos 2q_j)$. It increases strictly because its derivative on the interior is $2\sin q(1+0.8\cos q)>0$. Each interior eigenspace is a cosine–sine pair. On that pair, sampling at 0 and $d$ has determinant $\sin(q_jd)$. The missed sine directions have $16\mid jd$, hence exactly $\gcd(d,16)-1$ for $1\le j\le15$. The constant and alternating directions are always visible at site 0.

Different eigenvalues give pairwise coprime temporal polynomials $z^2-(2-c_A^2\lambda_j)z+1$ because a shared root would be zero, which the constant term excludes. Each visible spatial direction carries two initial values, including the constant direction with temporal solutions $1,n$. A sum of such outputs can vanish identically only if every component vanishes. Apply the product of all other shift polynomials to isolate a given component. This product acts invertibly on that component by coprimality. The total recurrence order is 34, so 34 consecutive times suffice for the stated rank.

For odd $d$, reflection $j\mapsto d-j$ swaps the two sites. The sum and difference of their readings separate symmetric and antisymmetric sectors. Each has one visible line in each of the 15 interior eigenspaces and one of the two endpoint modes. Thus each trace satisfies an order-32 recurrence with 16 coprime quadratic factors. Exactly 32 consecutive frames suffice. Fewer cannot work on all 64 unknowns by dimension.

## Exact outcome for the seven-site path

For Fig. 2.2 set $c_A=1/2$ on the unit path and read both endpoints. The path Laplacian eigenvectors are proportional to $\cos(j\pi(i+1/2)/7)$ for $i,j=0,\ldots,6$. Direct substitution gives distinct eigenvalues $2-2\cos(j\pi/7)$ and nonzero endpoint readings with relative sign $(-1)^j$. The sum sees four modes and the difference sees three. Their respective temporal orders are eight and six. The same argument gives 14 independent initial values after eight samples at each endpoint. Seven frames give rank 13. A single endpoint suffices in 14 frames.

In exact arithmetic, those eight pairs of endpoint readings reconstruct both printed slices with zero residual. The second slice is $(0.20,0.60,-0.28,0.84,0.23,-0.64,0.10)$. See path.txt for every observation and the exact solution. This reverses the direction of the printed example, which retained the initial interior values.

## Bandwidth and stability

Full rank alone is inadequate. For additive observation error $e$ in the stacked data, unconstrained least squares has a sharp worst-case Euclidean gain $1/\sigma_{\min}(\mathcal O_T)$. The norms here weight raw sample values equally. Changing normalization or adopting a noise model changes the operational interpretation.

| Graph and sites | Frames | Maximum absolute error gain |
|---|---:|---:|
| Ring, adjacent | 32 | 7.026 × 10¹⁹ |
| Ring, adjacent | 64 | 6.105 × 10⁸ |
| Ring, adjacent | 128 | 94,708 |
| Ring, adjacent | 256 | 484.76 |
| Path, endpoints | 8 | 4,010.33 |
| Path, endpoints | 16 | 6.727 |
| Path, endpoints | 32 | 1.836 |

The ring is algebraically invertible at 32 frames and extremely sensitive to small errors. Longer histories reduce the gain in these examples. These are mathematical sensitivities in fixed coordinates. They are not detector uncertainties or evidence that an authorized P1 observer can store that many samples.

**Reproduction.** shell.py checks all 32 offsets over a prime field with rational coefficients reduced modulo 1,000,003. A nonzero minor modulo this prime gives a rational rank lower bound. The analytic invisible modes give the matching upper bound. Singular values are numerical, from the Gram matrix at 85 decimal digits. path.py solves the printed seven-site case over the rationals. The inverse proof assumes unchanged known graph and operator, noiseless readings and known forcing. It does not invert an unknown graph, resolve unrecorded choices, establish a physical measurement law or imply two helicities.

**Sources.** Frozen r19 §§2.3–2.4, pp. 201–205, 0002-Gravity.md lines 46–166. Genesis L14 pp. 835–836. ER200 §§4–6 and the metric supplement §§1–4.
