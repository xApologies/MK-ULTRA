# A bridge-derived mode and a sign return

R19 (1.57–60), (32.419–453) and QMO 65406–65436 distinguish the symmetric graph Laplacian, normalized admissibility defect and historical Helicon operator. The next calculation recovers the **line** of the sign-reversing D2 solution from its own ER coefficients. One initial sign and the scale of the observed wave are still needed for the field itself. This calculation does not set the historical operator.

## 1. Recover the mode without fitting the field

Opposite sites agree. In the reduced triple let $P(a,b,c)=(c,a,b)$, $e=(2,-1,-1)^T$, $f=(0,1,-1)^T$, $B=I-\mathbf1\mathbf1^T/3$. The physical D2 field is the repeated lift of $H_n=h(-P)^n e$. On this sector the coefficient Laplacian at depth zero has edges $U(1,a,1)$ with $U=1/3$ and $a=x^2\in(0,1)$. At the next depth both the field pattern and coefficients shift one site, with an additional sign reversal on the field. The lift $Qv=(v,v)$ satisfies $L_6 Q=Q L$ and $P_6 Q=QP$. Here $P_6$ shifts the six labels and $L$ means the wave Laplacian, including the squared graph speed.

At depth zero $L_0e=3Ue$, $L_0 f=(1+2a)U f$. Constants lie in the kernel. The following projection onto the upper eigenline is determined by the separate bridge record:
$$
 \Pi_n=\frac{L_n-(1+2a)U B}{2U(1-a)}
      =\frac{(P^n e)(P^n e)^T}{6}.
$$
The gap vanishes at $a=1$. This test stops there. The sign of an eigenvector is unspecified, but the magnitude of its normalized overlap with the next line is exactly $1/2$. Orthogonal projection followed by restoration of the norm gives
$$
 2\Pi_{n+1} H_n=H_{n+1},\qquad
 8\Pi_3\Pi_2\Pi_1\Pi_0=-\Pi_0 .
$$
The factor two is the inverse overlap. The transport is precisely the sign with positive successive overlap. It agrees with the actual D2 trajectory since $(P+P^{-1})e=-e$ and $3U=1$. Thus after three updates the same spectral line returns with **opposite** vector. After six the signed vector returns. This sign is independent of which eigenvector representatives are used to compute the projectors. The product concerns an evolving real eigenline over update depth. It is distinct from the spatial orientation connection and from the double-cover sign on a packet.

## 2. Join that transport to the phase on the individual sites

Identify a triple $v$ of norm $\sqrt6$ in the mean-free plane with
$$
 z(v)=\big((e/\sqrt6)\cdot v+i(f/\sqrt2)\cdot v\big)/\sqrt6 .
$$
Then $z(P^j e)=\exp(2\pi i j/3)$. For every site and all six phases an exact factorization holds:
$$
 \frac{H_j[n]+i(2H_j[n+1]-H_j[n])/\sqrt3}{2h}
   = z(H_n/h)\, z(P^j e)^2 .
$$
The second factor is independent of the sign of the spatial axis representative. The first preserves the actual signed temporal field. This joins the projector transport to the [phase readout](../transport/transport.md) used on the very same directed flows. It fixes the projection convention by the ordered sites. A reversal of that ordering requires corresponding changes of orientation.

## 3. Which operator actually carries the shape?

Let $D_0=U\operatorname{diag}(2,1+a,1+a)$ be the degree matrix and $N_0=D_0^{-1}L_0$. In the normalized convention
$$
 N_0 e=(3,-3/(1+a),-3/(1+a))^T .
$$
This is proportional to e only for $a=1$, outside the moving weak-edge branch. A substitution of this row-normalized operator with a scalar prefactor cannot reproduce the signed field equation.

There is an exact conditional repair for a **quotient observable**. Write $\mu=(1-a)/(2+a)$, the degree-weighted mean of e. Then
$$
 N_0(e-\mu\mathbf1)=\frac{2+a}{1+a}(e-\mu\mathbf1),\qquad
 B N_0 e=\frac{2+a}{1+a}e .
$$
Transport the calculation by $P^n$. The field class modulo constants is a normalized eigenmode, because constants are annihilated. A physical lift to the signed trajectory must still restore the correct constant component. Indeed subtracting the degree-weighted mean at each depth subtracts $(-1)^n h\mu$ from each site. This has nonzero second difference, violating the constant-mode equation of the original unforced graph. It cannot be silently inserted in D2. The equality modulo constants is useful only when that equivalence and the change of operator are admitted.

## 4. A geometric check on the same labeled carrier

Every labeled bond alternates between two different strengths over a period. Hence the tuple with literal fixed ER weights in QMO 66000–66030 and 66040–66074 fails. The shift $j\mapsto j+1$ does satisfy $W_{j+1}[n+1]=W_j[n]$. On a ring with all internal paths allowed it preserves each ordered path length under relabeling, since the length is a sum of reciprocal strengths. All induced distances then agree under the shift. This is a candidate for an admitted isometry only if the actual carrier, paths, attachments and boundary transform as required. A material packet moves backward or waits. It does not move with this relabeling. Retaining both maps prevents a change of reference frame from being counted as transfer.

R19 (32.377–380f) still needs the actual normalized continuation configuration, primitive admission and history. The frame-only action preserves the path and valuation by fixing them, and cannot generate the moving labeled ER coefficients by itself. The projected mode line and its quotient do not supply that path or a historical spectral identification. The antipodal quotient here requires distinct configurations that respect both the chosen descriptor classes and the actual half-turn. See [check_mode.py](check_mode.py).
