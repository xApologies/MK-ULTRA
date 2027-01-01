# A finite check on rotation alone

**Result.** In the three-direction test, a fixed monotone response to the directional Helicon load cannot reproduce the paired weakening and return for **any** reduction on the fixed-sign D2 branch with $s>1$. This includes large collective turns, internal plateaus, clipping and cancellation of the first returning field signal. The previous test left finite turns with plateaus unresolved. The proof uses an earlier cut on the same undriven trajectory. It imposes no restart.

## 1. What is being tested

At MK-ULTRA revision b64366b63976aba49dfb657ad3d87b3bd4ddfe14, r19 chapter 0032-C17 lines 4434–4487, equation (32.338), gives a quadratic directional load. At a fixed point and curvature on one transverse circle this is
$$
 L(\phi)=\|X\cos\phi+Y\sin\phi\|^2=\mu-r\cos(2\phi-\alpha)
$$
where $X,Y$ are contractions of the curvature with the two unit axes. Here $\mu=(\|X\|^2+\|Y\|^2)/2$ and $r$ is the norm of the coefficient pair $((\|X\|^2-\|Y\|^2)/2,\langle X,Y\rangle)$. If $r=0$, orientation has no effect.

Take the three opposite edge pairs on the six-cycle to sample this same circle, equally spaced in **doubled** angle. Their collective angle may vary arbitrarily with time. Test a common time-independent nondecreasing function of load giving the strength, with a common base. A fixed common delay just reindexes the angles. Use absolute amplitudes for ordering, since strength is proportional to their squares. No numerical response function is chosen. This test is also valid for a nonincreasing function by reflecting the input about $\mu$ and reversing the monotonicity. The hypotheses are stronger than the general discrete activation (32.191). Equations (32.354–361), lines 4652–4747, concern a separate binary process.

## 2. Two geometric restrictions

Let $t$ be the circular distance of the nearest sample to the minimum in doubled angle. As $0\le t\le\pi/3$ the ordered loads are
$$
 \mu-r\cos t,\qquad \mu+r\cos(\pi/3+t),\qquad
 \mu+r\cos(\pi/3-t).
$$

- The maximum increases while the middle decreases. A strictly larger maximum **output** therefore requires a no-larger middle output. This remains true with arbitrary plateaus or jumps.
- The middle is always at most $\mu+r/2$ and the maximum always at least $\mu+r/2$. Hence the largest output at **every** cut must reach at least the middle output at **any** other cut.

There is also a transport test independent of the amplitude equations. Suppose a rigid, constant doubled-angle advance $\delta$ carries the labeled directions from cut to cut. Index them in the order of their weak visits. To follow the reference, the weak sample must be unique. Its offset from the minimum lies strictly between $-\pi/3$ and $\pi/3$. Adding the signed spacing $\sigma 2\pi/3$ to $\delta$ gives the offset increment modulo $2\pi$, where $\sigma=\pm1$ is the sense of the indexing. Each actual increment is in $(-2\pi/3,2\pi/3)$ and is therefore the same principal representative. Over $N>1$ consecutive correctly labeled cuts,
$$
 |\operatorname{wrap}(\delta+\sigma 2\pi/3)|<2\pi/[3(N-1)] .
$$
An indefinite reference requires exact equality to zero inside the absolute value. The doubled angle then repeats every three cuts, leaving no new scalar load on those returns. A finite sequence alone does not force exact closure. This concerns physical turns relative to fixed curvature, independent of the QMO changes of frame at canonical lines 66070–66087.

## 3. A single trajectory forces inconsistent triples

Use the ER–Time Shell integration report §7.1, lines 236–265, in the homogeneous unforced specialization, with the paired diagnostic of aera_ER_Activation_History.zip, symmetry/paired.md §2. GR QMO canonical lines 63307–63319 give this evolution exploratory status. The normalized field F and bridge R repeat the same triple twice. With $g_j=F_j-F_{j+1}$ and $DF=g$,
$$
 3(2F-F^- -F^+)=D^T\operatorname{diag}(R^2)DF,\qquad
 R^-+R^+=(A-yR^2-Cg^2)R.
$$
The second relation acts componentwise. In the strong amplitude and field units $u,h$, $c_A^2u^2=1/3$, $y=\nu u^2/I$, $C=c_A^2h^2/I$ and $A=2+\nu r_*^2/I$. Write $x$ for the weak to strong amplitude ratio. The reference imposes
$$
 0<x<1,\quad A=2/x+yx^2,\quad
 9C=A-y-1-x>0,\quad s=x^3y>1 .
$$
The last inequality selects the branch left by the earlier stability threshold, without assuming stability. Hence
$$
 1/x^3<y<Y_*=(x+2)/(x(1+x)),\qquad 4/5<x<1,\qquad
 0<9C<1-x,\quad s<3/2.
$$
Indeed $x^3+2x^2-x-1>0$ requires $x>4/5$, and $2-3/x+1/x^3=(x-1)^2(2x+1)/x^3$. The upper bound $x^3Y_*$ increases to $3/2$.

The signature on two consecutive cuts is
$$
 F_{-1}=(1,1,-2),\quad F_0=(2,-1,-1),\quad
 R_{-1}=(x,1,1),\quad R_0=(1,x-M,1),\quad 0<M<x.
$$
These are conditions to check on a trajectory. They do not prescribe a physical intervention. Put $a=1-M/x$, $m=M(2+M)$. Applying the same recurrence in both directions gives
$$
 R_1=(1,q,x),\quad q=2a-1+s a(1-a^2),\qquad
 R_{-2}=(1,1+M,x).
$$
If $q<1$, then $-1<q<1$. Cut $-2$ has strictly larger maximum and strictly larger middle magnitude than cut 1. The first geometric restriction forbids this. Therefore $q\ge1$ would be necessary. Since $q-1=(1-a)[s a(1+a)-2]$ and $s<3/2$, this implies $a>3/4$, or $M<x/4$. Equality $q=1$ is included.

Continue backwards. One obtains
$$
 F_{-2}=(-1,2,-1),\quad F_{-3}=(-2,1-m,1+m),
 \quad R_{-3}=(1,w,1),\quad w=(1+M)(1+x-ym)-1,
$$
$$
 R_{-4}=\big(x+C m(6-m),\ z,\ 1-Cm(6+m)\big),\qquad
 z=(A-yw^2-4Cm^2)w-1-M .
$$
For $M<x/4$ both outer entries are strictly between zero and one using $m<9/16$ and $9C<1-x$. The next section proves $|z|<1$ as well. **Every strength at cut $-4$ is then below the middle strength at cut $-2$.** This violates the second geometric restriction. The contradiction covers every nonzero reduction.

## 4. Bound on the remaining entry

Define
$$
 H=2y-1-x,\quad \rho=2(s-1)/x,\quad
 k=H+yM(3+M),\quad d=x-w=Mk.
$$
Here $0<\rho<x$ and $H>\rho$. The first upper bound follows by inserting $Y_*$ for y, the second by subtraction. Also $\rho H<1$ because both factors increase with y and at $y=Y_*$ the difference from one is
$$
 1-\rho H=\frac{(1-x)^2(x+2)(2x^3+8x^2+11x+4)}{x^2(x+1)^2}.
$$
At $y=Y_*$ and $M=x/4$ the upper comparison for k satisfies
$$
 10/3-k=\frac{(5x-4)(9x^2+50x+48)}{48x(x+1)}>0 .
$$
Consequently $x/6<w<x$. Then $z+1>(2/x-4Cm^2)x/6-M>0$ since $M<1/4$, $m<1$ and $C<1/45$.

Expanding the same entry around x gives
$$
 z-1=M(\rho k-1)-yM^2 k^2(3x-Mk)-4Cm^2w.
$$
This is negative if $\rho k\le1$. Otherwise $k>1/\rho>1$, so $k-1>1-\rho>1-H$ and $k-1>(k-H)/2>3yM/2$. On $1\le t\le k$ the derivative of $t^2(3x-Mt)$ is $3t(2x-Mt)>3x$ since $Mk<x$. Thus
$$
 k^2(3x-Mk)>3x-M+3x(k-1)>3x+M>\rho(3+M),
$$
using $xy>1$. Multiplication by $yM$ gives a quantity greater than $\rho(k-H)>\rho k-1$. Hence $z<1$ in every case.

## 5. A separate test allowing dependence on the previous activation

The preceding exclusion permits arbitrary collective turns but assumes a fixed scalar response. Here we relax that assumption. Consider any deterministic successor rule reading a link's **current** activation and the current directional load. Hold other inputs fixed or repeating at the comparisons below. With a fixed positive base and strength proportional to $R_j^2$, this is equivalent to a rule in the squared amplitude. It covers (32.183–192) with those inputs, including clipping and unrestricted dependence on the current scalar. A record of two previous activations or another changing input is additional information.

**When a rigid turn repeats the input.** Suppose first that the reference continues indefinitely under one fixed doubled-angle increment and that the common rule at the strong value is monotone in load. With residue $(j-n)\bmod 3$ at time n, the two strong residues 0 and 2 have equal incoming activation, but the first stays strong and the second weakens. Their load difference must have a fixed strict sign. It is a nonzero sinusoid of the common doubled angle, since it is a difference of two cosines spaced by a third turn. In coordinates following the residue pattern this constrains the angle to an open semicircle. The argument of §2 with arc length $\pi$ now gives
$$
 |\operatorname{wrap}(\delta+\sigma 2\pi/3)|<\pi/(N-1)
$$
over N consecutive reference transitions. Indefinite repetition forces the same exact locking as before. This uses no assumption about monotonicity in the previous activation. It derives a restriction on a proposed constant turn, without assigning one from the site phases.

**One returning bond.** Now require just that the same directed input at edge 2 repeats after three cuts in the paired comparison, apart from its current activation. This follows if the locked angular increment and fixed curvature, base and remaining context also apply on that comparison. The common rule may even be specific to that edge. The three-cut interval measures recurrence of the local inputs. It does not assert completion of a labeled winding.

Write $R_j(n)$ for the edge-j component, $p=q^2-1$ and $e=(0,1,-1)$. From the recurrence,
$$
 F_1=(1,-2,1),\quad F_2=(-1,-1,2)+p e,
 \quad R_2(-1)=R_2(2)=1 .
$$
Equal inputs at $-1$ and 2 must yield equal squared amplitudes at 0 and 3. But
$$
 R_2(0)=1,\qquad R_2(3)=1+Cp(6-p).
$$
Since $-1<q<1+1/\sqrt 3$ by maximizing $a(1-a^2)$ and using $s<3/2$, one has $-1\le p<3/2$. Thus $1+Cp(6-p)\ge1-7C>0$. For $p\ne0$ the required equality fails.

If $p=0$, then $q=1$, $R(2)=(x,1+M,1)$ and $F_3=(-2,1,1)+m e$. The equal edge-2 values at 0 and 3 would force equality again at 1 and 4, but
$$
 R_2(1)=x,\qquad R_2(4)=x+Cm(6-m)>x
$$
since $0<m<3$. Even cancellation delays the contradiction by only one cut. This second test needs neither proportionality of the response to load nor any calibration of the native rates. The missing input could be a changing load, an earlier bridge state, a neighbor or a varying base. The inequality alone cannot determine which.

**The D2 input that changes.** On edge 2 the actual comparison is stronger. The three most recent amplitudes in chronological order coincide at cuts $-1$ and 2, both $(1,x,1)$. For the cancellation comparison at 0 and 3 four coincide, both $(1,x,1,1)$. The fixed-base squared readings for all these cuts coincide as well. Let $b=p$ for the first comparison or $b=m$ for the delayed one. In each comparison the present gap is $-3$ on the earlier cut and $3-b$ on the later one. Thus
$$
 \Delta R^+=-C\Delta(g^2)=Cb(6-b).
$$
The changed local squared gap provides exactly the needed difference inside the unforced D2 equation. If the reference successor amplitude is $r_0$ (one in the first comparison, x in the second), the required contrast of normalized strengths is
$$
 \Delta (R^+)^2 = Cb(6-b)\,[2r_0+Cb(6-b)] .
$$
This is a prediction conditional on the D2 coefficients and specified trajectory. It rules out a deterministic predictor using only those three recent link readings and repeated non-link inputs in the first comparison, or four and repeated inputs in the second. It does not identify the local squared gap with the curvature load, show that the discrete activation reads that gap or demonstrate winding of an individual current.

## 6. Scope

This is an exclusion of a **specific** orientation-only route to a particular signal. The geometry or the load-to-strength relation must differ from at least one hypothesis if that signal occurs. A state-dependent activation may read the previous bridge, different bases, local histories or different curvatures. Its direction samples need not coincide with this circle. The argument does not show that native activation exercises any of those freedoms or that a paired reduction occurs. The recorded reference has $M=0$. No inference of indefinite stability is made.

[The exact checker](check_orientation.py) verifies the load identities, time indices, forward and backward recurrence and sign factorizations. The monotonicity arguments are provided above.
