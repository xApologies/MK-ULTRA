# What is forced by the saved wave even without the coefficients?

## 1. The amplitude sign is an additional question

Use the six-site field in the [saved record](../input/joint_history.csv), its common amplitude unit h, and the [homogeneous unforced D2 equations](kernel.md). The table marks the bonds with zero field difference as weak. For this classification assume their amplitudes are strictly between zero and the strong magnitude in absolute value. No common weak magnitude, no common sign and no period of the real bridge amplitudes are assumed. The conversion from the recorded labels to this strict inequality remains a premise. A zero or equal-strength bond is a different case.

Every center has two zero field differences. Subtract the field equation for the actual graph from that with all $R_j^2=1$. The vector with entries $(R_j^2-1)D_j F$ has zero discrete divergence. On a cycle it must be constant across edges, and a zero gap forces that constant to vanish. Thus $|R|=1$ at each nonzero gap. This result needs no translation symmetry of the bridge inputs.

## 2. Classification from adjacent cuts

On each edge the field gaps enforce a repeating weak, strong, strong sequence. Write $A=2+y\beta$ and $M=A-y-b$. Consider any two consecutive strong real amplitudes $a,d$, both equal to $+1$ or $-1$. The weak values before and after them must be
$$
 w_{\rm before}=Ma-d,\qquad w_{\rm after}=Md-a.
$$
Both have magnitude less than one. Consequently $|M-ad|<1$ and $M\ne0$. All such pairs share the sign factor $\tau=ad=\operatorname{sgn} M$. Set $\xi=M-\tau$. The two weak values are $\xi a,\xi d$ and $0<|\xi|<1$.

The next strong pair starts at $a'$. The same weak cut between the pairs is both $\xi d$ and $\xi a'$. Nonzero $\xi$ forces $a'=d$. The two strong values flanking a weak time therefore **agree** in sign, so the sign product $\lambda$ used in the kernel calculation is one. At the weak time
$$
 (A-y\xi^2)\xi=2 .
$$
If $\xi$ were negative, $A-y\xi^2=2/\xi<-2$. Yet $A-y\xi^2=M+b+y(1-\xi^2)>-2$. This contradiction fixes $\xi=x>0$. The argument uses two consecutive complete strong pairs with their flanking weak cuts. The 18-field record contains such a window on every edge, even without joining the last observation to the first.

The original D2 parameters now satisfy
$$
 A=2/x+yx^2,\qquad b=2/x-x-\tau-y(1-x^2)>0 .
$$
Conversely the following time sequences on each edge, starting on a weak cut and allowing a constant sign change per edge, solve both equations whenever the corresponding parameter relations hold. Shift each edge to the correct phase. The gap signs do not enter the bridge self-force.

| Strong pair | Six successive signed amplitudes in units of u | Condition in addition to the common A |
|---|---|---|
| $\tau=+1$ | $x,1,1,x,1,1$ | $b=2/x-x-1-y(1-x^2)>0$ |
| $\tau=-1$ | $x,1,-1,-x,-1,1$ | $b=2/x-x+1-y(1-x^2)>0$ |

These two signed histories have the same normalized field, momentum, squared bridge pattern and modal storage at a common x. At a common x and y the two b values differ by two, so the comparison does **not** assert two solutions with identical constants and absolute field amplitude for these two rows. Both supply exact mathematical possibilities before those quantities are known. Reversibility extends each solution uniquely from two interior cuts for its own constants. A single constant sign flip per edge is invisible to D2. A change in the **relative** sign of a strong pair is detectable through response.

The instability proof of the previous checkpoint applies to the first row. Its assumption of fixed bridge sign was separate from the alternating **field**. Do not transfer that proof to the second row. The new delayed test distinguishes them before using the stability threshold.

## 3. A distinction even the full record of squared weights misses

At a weak cut both adjacent strong signs are equal. The product of two successive amplitudes is $x$ in units of $u^2$ whenever one is weak. Across the other pair the product is $\tau$. Thus one independently read signed product of two consecutive strong values distinguishes the two rows. In its absence the sign of the one-step memory coefficient in [the kernel calculation](kernel.md) provides an alternative. An archive of only squared amplitudes loses this distinction. A direct signed input or a response measurement must be justified separately.

[Exact checks of both signed histories](check_signed.py)
