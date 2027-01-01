# When three marked returns can produce every small metric shape

**New result for this handoff.** On the 24-site unit control in ER97–99, an independent third return makes the cone positive in three dimensions. That alone does not settle polarization. If memory varies the incident weights by the symmetric endpoint rule, the shape derivative has all five independent trace-free components for every third period except one line in eight-dimensional period space. On that line one propagation axis loses one of the two screen polarizations. Independent bond changes have full rank even there. This is a theorem about possible variations on the archived graph under stated identifications, before selecting an actual physical History.

## 1. Start from ER200

Use the original derivation in `02_Conditional_metric/README.md` and the two-mark energy identity in `03_Graviton/proofs/return_metric.md`. Orient one representative of each bond as in ER99 winding_check.py, with vertex incidence B positive at the tail. Write K for positive diagonal conductances, d for edge marks, and m for the number of vertices. The minimized cone per common propagation scale and its derivative at fixed marks are

$$
 R=d-B^T(BKB^T)^+BKd,\qquad C_0=R^TKR,\qquad
 \delta C_0=R^T(\delta K)R.
$$

Indeed $BKR=0$ and both terms containing $\delta R$ vanish by this equation. The minimum is smooth while the support remains connected and positive. The propagation hypothesis is the QMO unnormalized, fixed-graph, second-order scalar update, with positive clock conversion. A scalar coefficient multiplying $C_0$ cancels from the reconstructed spatial metric for fixed density data. Changes in the clock, shift or physical orientation must be handled independently.

Take the base point to have all 33 strengths one. For a real site memory perturbation p, set $\delta w_{ij}=(p_i+p_j)/2$. This is the differential of the arithmetic and geometric endpoint lifts in r19 §34.1832 at equal memory. It is also forced for every differentiable symmetric idempotent lift at equal inputs. Using these as *wave* strengths and admitting all such tangents are comparison hypotheses. If an upper bound is saturated, two-sided accessibility needs its own test. No rule here assigns a transition probability from unit conductance.

The unperturbed ER99 marks are 1 on bridge $14\to2$ in column one and 1 on $16\to4$ in column two, zero elsewhere. Denote their corrected columns by $r$. A third column can be changed by a vertex gradient and by linear combinations of those two marks without changing rank. Remove the latter to make its corrected column z orthogonal to r. Because $Bz=0$ and $r$ is an orthogonal projection of these mark columns, this kills z on both marked bridges. Conservation across the cut then kills it on the third. Thus $z=(z_A,z_B,0,0,0)$ consists of two internal circulations. There are four independent ones on each bead. A nonzero z is precisely a third independent return in this comparison. All statements about shape are invariant under a nonsingular change of mark basis with the frame changed accordingly.

## 2. Exact classification

Use the four oriented ER99 loops in this order on each bead, adding 12 to each site for the second bead.

1. $(9,10,11)$
2. $(0,1,2,10,9)$
3. $(2,3,4,11,10)$
4. $(4,5,6,7,8,0,9,11)$

Return from the last site to the first. Let $\ell$ be the eight signed periods of the proposed third mark. A gradient and the two original bridge marks have no such periods.

| Period test | Rank of cone differential from 24 site memories | Rank after removing scale |
|---|---:|---:|
| $\ell=0$ | Only two independent spatial returns | Three-dimensional reconstruction inapplicable |
| $\ell=t(-3,0,0,8,3,0,0,-8)$ for $t\ne0$ | 5 | 4 |
| All other nonzero $\ell$ | 6 | 5 |

This classifies the entire continuous family and hence the integer case. A single unit test on each basis loop alone would miss the exceptional direction. A direction of periods in this table does not select the physical propagation axis.

**Proof for freely variable bonds.** Write $R=[r,z]$. The three bridge dyads span the symmetric two-by-two block, verified by one nonzero minor. Any symmetric matrix perpendicular to all dyads must therefore have zero horizontal block. On the support of z the remaining equation is $2r_e b+c z_e=0$ with two-vector b and scalar c. Multiply by $z_e$ and sum. Orthogonality gives $c=0$. If $b\ne0$ the circulation is supported on edges with parallel $r_e$. The six direction classes within each bead all form forests, as checked by their incidence ranks. No nonzero circulation is supported there. Thus the edge differential is onto.

**Proof for endpoint memory.** For one row $u=(x,y,z)$ of R let $b(u)=(x^2,y^2,xy,xz,yz,z^2)$. Stack these rows into M. With $T=|B|/2$, the map from p to the six entries $(11,22,12,13,23,33)$ of $\delta C_0$ is $(TM)^T$. A constant p gives $C_0$ itself. Removing scale lowers the rank by one, even when memory changes must sum to zero, since subtracting the mean changes only scale.

Here is the exact polynomial reduction, independently replayable in winding.py. In the bond order of that script write a general bead circulation as $F(p,q,u,v)^T$, where the four columns of F form the null basis of the oriented bead incidence reduced by ordinary row elimination. To fix the convention, its 15 entries are

$$
(p-q+v,p-q+v,p-u+v,p-u+v,p,p,p,p,p,q-v,-q+u,-u+v,q,u,v).
$$

The first bead has nine distinct site rows. Its first three columns have rank three. Eliminate them with a left null basis, leaving six rows and three columns. A drop of the rank below six is equivalent to vanishing of all 20 three-row determinants. These are homogeneous quartics. Normalize the first nonzero circulation coordinate to 1 and set all preceding coordinates to zero. Exact elimination over the rationals gives the following reduced Gröbner bases.

| Chart | Reduced basis |
|---|---|
| $p=1$ | $q+47/62,\ u+47/62,\ v+52/31$ |
| $p=0,\ q=1$ | $1$ |
| $p=q=0,\ u=1$ | $1$ |
| $p=q=u=0,\ v=1$ | $1$ |

Thus a nonzero exceptional bead circulation is a multiple of $w=F(62,-47,-47,-104)^T$. Its periods are $66(-3,0,0,8)$. The same test applies on the second bead because the first two columns change sign. Rescale a nonzero exceptional first bead to w and write the other as $mw$. The first bead annihilator in the six coordinates is spanned by $(73,0,146,2,0,0)$ and for $m\ne0$ the second by $(73m,0,146m,-2,0,0)$. These intersect nontrivially exactly for $m=-1$. If just one bead is zero its first three columns force the first three coefficients of the annihilator to vanish, excluding an intersection. The script verifies the ranks and the displayed formula follows by scaling the mixed and quadratic columns. This proves the table.

**Which screen fails?** In this normalized exceptional basis the annihilator as a symmetric matrix is

$$
 X=\begin{pmatrix}73&73&1\\73&0&0\\1&0&0\end{pmatrix},\qquad
 X(0,1,-73)^T=0,\qquad \operatorname{tr}(C_0 X)=0.
$$

In an orthonormal frame the missing shape is $C_0^{1/2}XC_0^{1/2}$, which has rank two and zero trace. It is transverse to the axis proportional to $C_0^{-1/2}(0,1,-73)^T$. Exactly one component is absent on that screen. Every other screen sees both under projection since a nonzero missing tensor would have to be transverse to its own axis. This sharpens the dimension bound in the original reverse audit §5.

## 3. What the inverse buys us

At fixed density the normalized spatial response of the conditional metric is

$$
 H=\gamma^{-1/2}\delta\gamma\,\gamma^{-1/2}
 =-\mathrm{TF}\left(C_0^{-1/2}\delta C_0 C_0^{-1/2}\right).
$$

Let $A=(TM)^T$. For any desired real symmetric trace-free tensor H in a full-rank case set $S=C_0^{1/2}H C_0^{1/2}$ and

$$
 p=-\left(I-\mathbf1\mathbf1^T/24\right) A^T(AA^T)^{-1}\operatorname{vec} S.
$$

This is a specific witness for reachability, not a propagation rule or an empirical fit. The right inverse gives $-S$ before removing the mean. Subtracting the mean adds a multiple of the cone, which disappears from H. Under the smooth arithmetic family with positive slack the submersion theorem gives local coverage of the five-dimensional fixed-determinant metric manifold. It does not give global uniqueness. The six coordinate tests in winding.py verify the scale removal in rational coordinates.

**Continuity control.** The actual historical law Q 66199–66239 has $\Delta C=-\kappa L_a C$ at given symmetric affinities. On the aligned unit control take a uniform positive background, common chirality and a strictly positive flip threshold. If $\kappa\ne0$, every sufficiently small mean-zero p can be produced as a single increment by taking the initial perturbation $-L^+p/\kappa$ and scaling its amplitude down so all stresses stay below threshold. This calculation uses no fitted value of $\kappa$. The unperturbed graph must be connected, its edges active, and any required lower bounds must have slack. The historical law does not equate these increments to memory, to wave strengths or to the Resolution output. The result gives the exact trial inputs to seek.

## 4. Why a single increment is insufficient

On a uniform background $L_a\mathbf1=0$, so even first-order affinity changes multiply zero in the continuity equation. With no flip and differentiable data the first-order dynamics is exactly $\delta C^+=(I-\kappa L_a)\delta C$ for this step. For a time-independent symmetric background every multiplier is real. A nonzero stable oscillatory frequency strictly between 0 and $\pi$ requires a nonreal phase. Hence this update alone cannot sustain the reconstructed gravitational wave at linear order. Uniform scalar amplitudes give no shape at all. Allowing a different initialization at every step would silently insert a driving source.

There is a further distinction between independent variations inside a cell and an acoustic scalar eigenmode of a repeated cell. The latter approaches a constant at zero momentum. For any regular endpoint rule normalized as above, that constant changes only scale. Two unmodified copies of this scalar signal with identical isotropic memory responses still supply zero shear in the long-wave limit. A surviving tensor signal needs a mode-dependent internal pattern, another metric term, a nonlocal reconstruction or different dynamics. A conditional construction of the required internal pattern is given in the companion note on traveling tensor response.
