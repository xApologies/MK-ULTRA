# Can a bridge recover its preceding state before re-resolution?

**Conditional answer.** In the exploratory D2 equations, three consecutive effective strengths ending at the present observation usually determine the signed bridge memory. With an independently calibrated reference wave, one informative past triple can also recover the unknown nonlinear ratio without measuring signs separately. The r19 update explicitly carries the current activation. The examined sources do not show that its propensities can read those three numerical strengths or an equivalent memory.

## 1. What is actually available?

The pinned MK-ULTRA sources at b64366b63976aba49dfb657ad3d87b3bd4ddfe14 distinguish the following objects.

| Source | What survives and what is still needed |
|---|---|
| r19 chapter 0032-C17.md, lines 2520–2602, 3216–3225 | Equations (32.183–185) separate the activation, its product with the base and its threshold. The clipped update (32.191–192, 32.242) explicitly uses the current activation. The propensity argument list allows additional data. Neither a preceding link activation nor its signed bridge product is an explicit argument. Active-step counts cannot determine amplitudes. |
| Same chapter, lines 5026–5065. GR QMO canonical lines 65774–65833, 66061–66089 | GraphHist appends the primitive transition and context. The restricted frame action preserves actual ER weights where separately bound. The product of primitive kernel weights along a path has a different meaning from a sequence of effective link strengths. |
| GR QMO mk43_integration/native_configuration_correspondence.py, lines 36–99 | ReplayRecord contains the site, primitive path, frame word and protocol identifier. The listed fields supply no numerical time series of link activations and bases. A validated external binding could supply one. |
| ER–Time Shell integration REPORT.md §7.1, lines 236–265. GR QMO canonical lines 63307–63319 | The real edge amplitude is additional data in this exploratory fixed-graph branch. D2 is reversible on two signed cuts. The source does not equate it to the r19 update. |

Require a single persistent edge or a proved correspondence of edge occurrences across cuts. Never concatenate different edges just because their addresses agree. Use only readings already accessible to the update. If the activation under investigation occurs before the current reading, shift the whole test one step earlier.

## 2. A causal reconstruction without a sign measurement

Measure the two directed products and justify their common effective strength $W=a\bar W$ before comparing with symmetric D2. Let $u>0$ be the reference strong amplitude, $w=W/u^2=R^2$, $R=r/u$, and $g$ be the signed field difference in the common field unit $h$. Put

$$
 k=A-yw-Cg^2,\qquad A=2+\nu r_*^2/I,\quad y=\nu u^2/I,\quad C=c_A^2h^2/I.
$$

These are existing ratios. Write $-$ for the preceding cut and $--$ for two cuts back. D2 gives $R^+=kR-R^-$ and $R^{--}=k^-R^- - R$. Square the second equation to recover the incoming product $z=RR^-$, then square the first to predict the next strength.

$$
 \boxed{z=\frac{w+(k^-)^2w^- - w^{--}}{2k^-}},\qquad
 \boxed{w^+=k^2w+w^- -2kz}.
$$

For known coefficients this uses the three strengths through the present cut and the preceding and current squared gaps. It never uses the next weight. Require $k^-\ne0$ and $z^2=ww^-$. On overlapping triples also require $z^+=kw-z$ and check the field recurrence throughout. When $w=0$ the next strength is $w^-$. At $k^-=0$ require $w=w^{--}$ and carry $z=-z^-$ from an earlier determination. A zero amplitude sets the adjacent product to zero. Without an earlier determination, keep both possible signs until another observation or constraint resolves them. At $k=0$ the next strength is independent of the sign, but later strengths may still depend on it.

**Why the exception matters.** On a six-cycle with $y>0$, let $b=\sqrt{A/y}$. Consider two D2 initial states with every amplitude at $--$ equal to $b$ and every amplitude at $-$ equal to $b$ except one marked edge with choices $\pm b$. The field at $-$ is identically zero. Take a common field at $--$ with nonzero marked gap $d$. Then $k^-=0$ on every edge, $R=-b$ everywhere and the present field is the negative of the earlier one. All three field and squared-weight snapshots are identical. On the marked edge $k=-Cd^2$, so the next two possible strengths differ by $4b^2Cd^2$. This is a counterexample in unrestricted D2 initial data. It need not meet a particular base cap or native admission rule.

**When two readings suffice.** If relative signs are independently known, $z$ follows immediately. Otherwise the possible next strengths from two readings are $(|k|\sqrt w\pm\sqrt{w^-})^2$. A known upper bound $\beta^+=\bar W^+/u^2$ available in advance can exclude the larger one. If both exceed the cap the correspondence fails. Clipping an excluded value into range would change D2.

## 3. Recover the unknown ratio before the next update

Assume independent calibration of the fixed-sign reference with $0<x<1$ its weak-to-strong amplitude ratio, $y>0$, $C>0$, reference gaps of magnitude 3 and 0. Its equations impose $(A-yx^2)x=2$ and $A-y-9C=1+x$. Thus

$$
 k=k_0+yD,\quad k_0=2/x-(2/x-x-1)g^2/9,\quad D=x^2-w+(1-x^2)g^2/9,\qquad
 0<y<Y=\frac{x+2}{x(1+x)}.
$$

At the preceding cut calculate $L^- = \min(k_0^-,k_0^-+YD^-)$. For three positive strengths, a sufficient sign test is

$$
 L^-\sqrt{w^-}>\left|\sqrt{w}-\sqrt{w^{--}}\right|.
$$

Indeed $k^-R^-=R+R^{--}$. Opposite outer signs would give the smaller magnitude on the right, violating the inequality. The positive lower bound then forces the middle sign to agree with both outer signs. If $D^-\ne0$ this gives

$$
 \boxed{y=\frac{(\sqrt{w}+\sqrt{w^{--}})/\sqrt{w^-}-k_0^-}{D^-}}.
$$

Require $0<y<Y$, every independent row to agree, and predict a withheld next observation. If the sign test fails, keep every admissible sign combination. If $D^-=0$, check consistency and do not divide. The reference triples pass the sign test while all have $D^-=0$. The formula does not extract a numerical ratio from the unchanged archive.

**Application to a common weak reduction.** Suppose directly measured amplitudes in magnitude are $1,xt,q$ on three successive cuts, with $1/2<t<1$ and zero middle gap. For the paired reduction in the prior ER Activation History study, symmetry/paired.md §2, $q=2t-1+s t(1-t^2)$ with $s=x^3y<3/2$. Then $0<q<2$, $L^-\sqrt{w^-}=2t>1>|1-q|$ and $D^-=x^2(1-t^2)>0$. The three strengths recover $y$ without a separate sign choice. This interval suffices for the mathematical sign test. It sets no physical threshold. This result requires measured strengths.

## 4. What activation would have to read

Suppose two admissible records have the same present activation, the same effective $w,w^-$ and gaps $g^2,(g^-)^2$, a common known D2 law and $k^-\ne0$. Subtraction gives

$$
 \Delta w^+=\frac{k}{k^-}\Delta w^{--}.
$$

At most two values of $w^{--}$ are possible under these matches. The formula compares exact differences between admissible inputs. If both outputs are interior and the same positive successor base $\bar W^+$ applies, r19 must satisfy

$$
 (1-a)\Delta\Gamma^+-a\Delta\Gamma^-+\Delta\mathcal R
 =\frac{u^2}{\bar W^+}\frac{k}{k^-}\Delta w^{--}.
$$

Here $\mathcal R$ is the neighbor or reconnection contribution. At saturation compare the clipped products directly. Different individual propensities can cancel. A change of base can compensate a change of activation.

In particular, **if all three strength readings and both gap magnitudes match, changing event order or orientation alone cannot change the next effective strength under this same unforced D2 comparison**. A genuine effect must have already entered a measured input, used an unresolved sign in the exceptional case, or changed the hypotheses. With a fully determined incoming D2 state even the sign exception disappears. A difference only in replay order is therefore a test of what the reader uses. A different effective output on matched complete D2 inputs would expose a missing coupling, source, edge change or failed correspondence. It would not by itself establish the proposed D2 mechanism.

[Exact checks](check_state.py) verify the identities, the singular example, the coefficient interval, the sign test on the reference and the paired inverse. No propensity is prescribed.
