# Does the persistence criterion select the tensor response?

**New link between r19 (32.295), (32.302), (32.335–346) and the preceding Atlas calculation.** The same nonflat background that treats the two signs of curl equally is stationary for the curvature term, and its tensor directions have positive second variation. The scalar direction through that background has negative second variation. This is a saddle for the curvature functional. The actual chirality term or a constraint must be tested before using it as a persistent state.

## 1. Keep the original functional

Use the round coframe and conventions of atlas.md. Let $s=2/R$, $A=k\theta$, $k$ constant, $V_3$ the sphere volume. Use $a>0$ and $b\ge0$ for the curvature and chirality-derivative coefficients of the candidate (32.295), held fixed. Take $\eta$ and the chirality section $\chi$ fixed in this variation, with a linear bundle representation $\rho$ for the latter. The candidate treats $\eta,A$ as arguments. If an actual law ties them together this test must be changed. Write $D_k\chi=D_0\chi+kZ$, $Z=\rho(\theta)\chi$. The connection-dependent terms are exactly
$$
E(k)=3as^4 V_3 k^2(k-1)^2+b\|D_0\chi+k Z\|_2^2+\mathrm{constant}.
$$
This follows from $*F=s^2 k(k-1)I$. No coupling has been chosen by fitting a result.

For the curvature term alone, the only stationary homogeneous values are $0,1,1/2$. They are also stationary with respect to arbitrary smooth connection variations. In fact the derivative term in $\delta(*F)$ integrates to zero against the constant background by the zero divergence of the invariant frame fields. The trace of the remaining term is $s^2(2k-1)\operatorname{tr}X$ for $\delta A=sX_{ai}T_a e^i$. The two flat values erase the linear tensor signal. For any nonflat background the two curl eigenvalues $\pm m/R$ have moment gains proportional to $|\pm m/R+d|$ with $d=s(1/2-k)$. These magnitudes agree if and only if $d=0$. Thus the one nonflat curvature-stationary value also passes the equal-gain test in the ordinary tensor norm. This is a derived value for that criterion. It does not identify curl signs with observed helicities or presume that the criterion is compulsory.

## 2. Second variation on the same fields

For $A(t)=s(kI+tX)_{ai}T_a e^i$ and $X$ transverse and trace free, set $B=*F$. Then
$$
B(0)=s^2 k(k-1)I,\quad B'(0)=s(C+d)X,\quad B''(0)=2s^2\operatorname{cof} X,
$$
where $C$ is tensor curl. Since $\operatorname{tr}(\operatorname{cof}X)=-|X|^2/2$ on symmetric trace-free matrices, the second derivative of the curvature part is
$$
E_F''[X,X]=2as^2\left(\|(C+d)X\|_2^2-s^2 k(k-1)\|X\|_2^2\right).
$$
Here the norm is that of components in the common coframe. In particular at $k=1/2$,
$$
E_F''[X,X]=2as^2\left(\|CX\|_2^2+R^{-2}\|X\|_2^2\right)>0
$$
for $X\ne0$. The curvature Hessian preserves this subspace. Indeed the first-variation operator $X\mapsto B'$ on all matrices is formally symmetric by integration by parts (both the frame derivative and the alternating matrix acting on the second index are skew). The remaining cofactor derivative at $kI$ is symmetric as an operator. It preserves the TT subspace in combination with the derivative as proved in atlas.md. The second-variation cross term is the polarization of $\operatorname{tr}(\operatorname{cof}X)$, which pairs a TT field with $-X/2$ under the corresponding quadratic-form convention. Additional chirality terms can mix sectors.

For a mode $CX=\pm(m/R)X$, $m=3,4,\dots$, the measured response relative to the curvature Hessian is
$$
\frac{\|\delta M_2\|_2^2}{E_F''[X,X]}
=\frac{8\pi^2 s^4}{225a}\frac{m^2}{m^2+1}.
$$
The dimensionless last factor lies in $[9/10,1)$, with equality at the lower end for the lowest modes. This gives a two-sided norm bound at fixed radius using a functional already present in the manuscript. A constant rescaling still cannot give exact isometry over all harmonics. A spatial Hessian is not a time kinetic term or a quantum inner product.

## 3. A necessary test of actual persistence

At the same midpoint the curvature term has second derivative $-3as^4 V_3$ for the independent homogeneous change of $k$. Thus it fails even the homogeneous minimum test when there is no stabilizing contribution. With the supplied fixed section, stationarity and a minimum along this line require
$$
 b\,\mathrm{Re}\langle D_{1/2}\chi,Z\rangle=0,\qquad
 2b\|Z\|_2^2\ \ge\ 3as^4 V_3 .
$$
For these two conditions the difference along this line is exactly
$$
 E(1/2+t)-E(1/2)=
 \left(b\|Z\|_2^2-\tfrac32 as^4 V_3\right)t^2+3as^4 V_3 t^4 .
$$
Consequently equality at threshold is sufficient for a strict quartic minimum **on that line**. Full stationarity also requires $b\,\mathrm{Re}\langle D_{1/2}\chi,\rho(\delta A)\chi\rangle=0$ on all admitted variations. The chirality Hessian for fixed $\chi$ adds $2b\|\rho(\delta A)\chi\|_2^2$. No sign test here proves stability against simultaneous variations of the other fields. If the constant direction is forbidden by a genuine preservation law, its negative curvature is outside the allowed variation space. The Chern–Simons expression (32.307) has nonzero derivative $-3N/2$ at this point for $N\ne0$, so a separately proved fixed class would forbid this particular direction locally. The displayed formula alone does not impose its conservation.

**Next source question.** On one admissible Road family, evaluate the section, its representation, the variation space and both sides of the last inequality. Keep the inherited chirality fixed where the source requires it. The forward result can be tested without assigning a clock or inventing a propagation coefficient.
