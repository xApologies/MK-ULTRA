# Resolving the orientation of the inherited classes

## A frame forced by moves and waits

Write $\eta=\exp(2\pi i/3)$ in this note only. For a real class triple of zero sum the Fourier coordinate $a_0+\eta a_1+\eta^2a_2$ identifies its plane with the complex plane. Its squared magnitude is $3/2$ times the squared Euclidean length, so multiplication by $\sqrt{2/3}$ makes the identification isometric. Advancing each class $r\mapsto r+1$ multiplies this coordinate by $\eta$. The conjugate coordinate reverses the convention.

Test a specific possibility. Suppose the recorded phase increment is read as a passive frame angle. The r19 double-angle law (1.131) would then require multiplication by $\exp(-2i\Delta\theta)$. A wait has $\Delta\theta=-\pi/3$ and needs $\eta$. A move to the preceding site has $\Delta\theta=\pi/3$ and needs $\eta^{-1}$. A fixed global identification cannot give both. The waits select the orientation of the Fourier coordinate above, once the passive convention is fixed.

Let $F_j$ be a time-independent change of basis by a rotation at site j, written as a complex unit. The move forces
$$
 F_{j-1}\eta F_j^{-1}=\eta^{-1},\qquad F_{j-1}=\eta F_j.
$$
Every link is used. Thus $F_j=F_0\eta^{-j}$, unique up to one overall rotation among such frames. Six steps close. Choose coordinates with $F_0=1$. On an occurrence of initial offset k with class $r=k+n\bmod3$ the match holds at every observation,
$$
 F_j\eta^r=\eta^k Z_j(n)^{-2},\qquad
 Z_j(n)=\exp[-i(2j+n)\pi/3].
$$
The same comparison works for all seven routes, so it does not select one physical routing or prove preservation of occurrence identities. The offset factor could label a class if this frame and the occurrence links are supplied. It cannot distinguish the twelve members within one class.

The [exact test](checks/check_orientation.py) checks 432 waits and 216 moves per rule. Over the saved cycle the lifted site displacement is $-6$. Using the actual recorded step angles, the original phase winds $-1$ time and the passive doubled phase winds $+2$ times. The class advance contributes $+6$ turns in the lift taking $+1/3$ turn per step. The site frame has a lift $2j/3$ turns at integer j, since $2j/3=-j/3\bmod1$. Its contribution is $-4$ turns, giving $+2$ in total. The recorded increments fix this comparison. Endpoint phases without lifts would not determine an integer winding.

## Why the phase match does not solve the wave problem

The comparison uses sixth-turn angles. Every integer spin weight $2+6l$ gives the same multipliers there. Half-turn symmetry in (1.22) allows those even harmonics. A continuous physical rotation action is still required. For a differentiable group action the independent generator test of r19 §1.42 is $VJ=2U(\pi/4)V$, where V reads the admitted amplitudes and U acts on the screen.

There is also an exact frequency distinction. At a fixed site
$$
 Z_j(n)^{-2}=(-1)^n Z_j(n),\qquad
 Z_j(n+1)^{-2}+Z_j(n-1)^{-2}=-Z_j(n)^{-2}.
$$
The recorded carrier has a plus sign on the right. A doubled frame phase taken alone as the raw wave therefore fails that temporal law. A static site rotation cannot correct it. On the saved trajectory this phase and parity determine one another given Z. There is no new independent field in that identity.

## A conditional unitary realization with local angular data

Assume independently that each site of a **fixed** admissible graph carries two real angular components, subject to complexification for quantum amplitudes. This is the local second angular harmonic contemplated in the earlier graviton reverse study. Also suppose its spatial transport is synchronized as in r19 (1.60), with orthogonal two-dimensional frames $F_j$. For a link from i to j take $R_{i\to j}=F_jF_i^{-1}$. This is a conditional spatial rule. The observed temporal moves do not by themselves imply this rule for the ER Laplacian. On the test circle it uses the frame just found. Put $\mathcal F=\mathrm{diag}(F_j)$. Then
$$
 (L_Rv)_j=\sum_iW_{ji}(v_j-R_{i\to j}v_i),\qquad
 L_R=\mathcal F(L\otimes I_2)\mathcal F^\dagger.
$$
Consequently, every scalar eigenmode supplies an orthogonal pair with identical dispersion, including the limit along any available sequence of small eigenvalues. On a connected finite graph the zero space is exactly two-dimensional. An isolated finite example cannot prove a long-wavelength limit.

For the [fixed wave construction](fixed.md) use $U\otimes I_2$ on directed records and observe by $\mathcal F(T^\dagger\otimes I_2)$. This gives the exact new recurrence with $L_R$, by conjugation, and preserves the full state norm. Its generated space on the 32-site example would have dimension 126 if the independent angular pair were admitted. This is a conditional representation with the same weights and speed. It does not derive a new physical degree of freedom by copying the scalar law.

On the moving graph the spatial conjugation still holds instantaneously with fixed frames. If both components independently obey the prescribed scalar recursion, each could carry the saved solution e of [transport.md](transport.md), with its own amplitude. These are two internal components of the **same** spatial pattern. Using two different spatial patterns e and f failed. Allowing backreaction would require actual joint field and bridge equations for the angular components. No such extension was assumed in the scalar tangent proof.

For general orthogonal transports the identity
$$
 \langle v,L_Rv\rangle=\tfrac12\sum_{ij}W_{ji}\|v_j-R_{i\to j}v_i\|^2
$$
holds with inverse reverse transports. On a connected graph parallel sections are specified by root values fixed by every loop. Two independent zero directions require every loop to act trivially on this plane. This criterion is a zero-mode statement. It does not prohibit curved backgrounds.

## The remaining physical requirement

The [phase comparison](phase.md) has three lossless global complex directions under its cell projections. After removing the uniform class direction it has only two globally, without independent local inputs. Six unconstrained two-component sites would already require twelve directions before imposing field constraints. This comparison cannot supply that full local space. Possible constrained subspaces, additional internal orientation data and uncompressed History remain to be tested.

The source of the two local disturbances must be identified independently in one actual History and checked against both metric calculations in [screen.md](screen.md). The synchronized factors telescope even if a lifted path has integer winding. They provide no separate evidence of curvature, a physical vacuum, quantum coupling to matter, or a universal massless excitation.
