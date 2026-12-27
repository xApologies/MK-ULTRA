# Chapter 3 --- Quantum Gravity {#chapter-3}

## 3.1 Temporal geometry and the field interface {#section-3-1}

The preceding chapters construct the native graviton and the admitted readable gravitational geometry. This chapter develops the supplied field-level interface and the quantum-gravitational mathematics that can be placed upon specified instances of that interface. Three claims must remain distinct: the existence of a declared geometric input, a consequence of its axioms, and the construction of a physical quantum theory. A finite-rank Hermitian bundle with sections and an action does not by itself specify a quantum state space for the field, its locality relations, a renormalization prescription or an ultraviolet completion of gravity.

The construction is specified by primitives P0--P18, definitions D1--D7, axioms A0--A14, lemmas L1--L13 and theorems T1--T4. Each statement has its own mathematical role; the field-transport lemma is proved once. The source proofs of T1 and T2 refer to a Lemma L14 whose body is not present in the supplied layer. A14 explicitly states the stationary-action principle. We use that principle as an assumption, not as an invented missing lemma.

The fiber metric $h_{\mathrm{FieldBundle}}$ and a section play different roles. The metric pairs fiber values. The space $\Gamma(\mathrm{FieldBundle})$ collects sections of the bundle.

Let $\mathrm{TimeCarrier}$ denote the temporal carrier and $\sigma_{\mathrm{FieldBundle}}$ an individual field section. The map $\mathrm{TimeField}_{\mathrm{QFT}}$ describes the structured-time handoff. Its target $\mathrm{FieldClass}_{\mathrm{field}}$ is the class of compatible field structures. We write $\mathrm{FieldOut}_{\mathrm{out}}$ for a particular output. We write $h_{\mathrm{FieldBundle}}$ for the source's fiber Hermitian metric $h$ and $\nabla^{\mathrm{FieldBundle}}$ for its bundle connection. These local suffixes prevent confusion with the metric perturbation and spacetime connection in the extended graviton treatment and the Unified Theory of Gravity chapter; they change neither objects nor graph relations. The section space $\Gamma(\mathrm{FieldBundle})$ remains a space; it is not identified with the individual section $\sigma_{\mathrm{FieldBundle}}\in\Gamma(\mathrm{FieldBundle})$.

## 3.2 The complete primitive data {#section-3-2}

### 3.3 Temporal organization and inherited states: P0--P7 {#section-3-3}

The structured temporal manifold is a smooth connected differentiable manifold $\mathrm{TimeCarrier}$ with a smooth symmetric nondegenerate metric $g_t$. Its signature, dimension and units must be supplied by an instance; none is inferred from the word temporal. The continuation is a smooth diffeomorphism

$$\begin{equation}
 C:\mathrm{TimeCarrier}\longrightarrow\mathrm{TimeCarrier},\qquad
 C\in\operatorname{Diff}(\mathrm{TimeCarrier}).
\end{equation} \tag{3.1}$$

The inherited state bundle and its morphism are

$$\begin{equation}
 \mathrm{TimeProj}:E\longrightarrow\mathrm{TimeCarrier},\qquad
 I:E\longrightarrow E,\qquad \mathrm{TimeProj}\circ I=C\circ\mathrm{TimeProj}.
\end{equation} \tag{3.2}$$

Here $E$ is a smooth fiber bundle, and $I$ is the inheritance map InheritMap, a smooth bundle morphism covering $C$. In particular $I$ is not presumed invertible merely because $C$ is a diffeomorphism.

The map $\mathrm{ChirTrans}$ acts on chirality values in $\mathrm{ChirSpace}$. It transports the value associated with an inherited state along the indicated step.

The chirality space $\mathrm{ChirSpace}$ is a smooth admissibility space. Its map and transport have the declared types

$$\begin{equation}
 \chi:E\longrightarrow\mathrm{ChirSpace},\qquad
 \mathrm{ChirTrans}:\mathrm{ChirSpace}\longrightarrow\mathrm{ChirSpace},\qquad
 \chi\circ I=\mathrm{ChirTrans}\circ\chi.
\end{equation} \tag{3.3}$$

These roles describe organizational chirality. They do not identify it with an orientation of a spacetime chart, an ordinary gauge group, or a spinor representation. The source assumes smoothness and compatibility; an actual representation and transport are additional instance data.



<!-- ATLAS-BEGIN AERA-V03-0002 -->
<figure class="atlas-figure" id="figure-3-1" data-atlas-id="AERA-V03-0002">
<img src="../assets/derived/cbb81e6cdfe5c8f903e3dd02c99c9ee519daf3a127bb6ef4b8a0802ee983efa4.svg" style="width:100%" alt="Inheritance covers the base continuation" />
<figcaption><strong>Figure 3.1. Inheritance covers the base continuation.</strong> The supplied identities state that inheritance covers continuation and that chirality intertwines their forward iterates. This explicit display chooses $E=S^1\times\mathbb{R}$, base continuation C(θ)=θ+π/3, I(θ,z)=(θ+π/3,0.75z), χ(θ,z)=exp(i θ), and τ(w)=exp(i π/3)w. Seven displayed points start at (0,1.25). Their projected base points follow the same continuation, while the fiber coordinate changes independently. The choice is a smooth illustrative instance, not the native temporal geometry: no native dimension, signature, scale or clock is assigned. The general source only assumes a bundle morphism I, so invertibility of the base map alone does not establish an inverse inheritance map. <span class="figure-conditions">Conditions: Display base $S^1$; real fiber coordinate; dimensionless illustrative contraction factor 0.75; Only forward compatibility is used; source bundle morphisms need not be invertible.</span> <span class="figure-status">Calculated declared bundle example.</span> <a class="figure-section" href="#section-3-3">§3.3</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V03-0002 -->

### 3.4 Persistence, boundary and projection: P8--P12 {#section-3-4}

The persistent locus $\mathrm{PersLocus}\subset E$ collects states persistent under the declared inheritance and chirality organization. Its boundary is $\partial\mathrm{PersLocus}$. Smoothness of this boundary is a substantive axiom, not a consequence of being the boundary of an arbitrary subset. The boundary projection and target are

$$\begin{equation}
 \Pi:\partial\mathrm{PersLocus}\longrightarrow M,\qquad
 \pi_{\mathrm{FieldBundle}}:\mathrm{FieldBundle}\longrightarrow M.
\end{equation} \tag{3.4}$$

$M$ is the smooth connected projective target manifold, and $\mathrm{FieldBundle}$ is the residue bundle. Here $F$ abbreviates FieldBundle and $F_p$ is its fiber over $p$. At the primitive stage these are declared smooth geometric objects; their quotient and invariant-residue interpretations are specified below. A boundary state, a point of $M$ and a vector in a fiber of $\mathrm{FieldBundle}$ have different types.



<!-- ATLAS-BEGIN AERA-V03-0003 -->
<figure class="atlas-figure" id="figure-3-2" data-atlas-id="AERA-V03-0003">
<img src="../assets/derived/1c1ebfbb9e79c9ca719052ce9c3d922d2c75836b968d7e7a4e9f147796d559f2.svg" style="width:95%" alt="An orbit projects to one point" />
<figcaption><strong>Figure 3.2. An orbit projects to one point.</strong> This declared free circle action on a torus makes the source quotient and invariant-residue distinction visible: shifting the fiber angle φ leaves θ fixed, so each colored orbit projects to one base point. The invariant r=exp(i θ) survives that action, while φ cannot be recovered from the readout. Smooth quotient regularity is part of this example. It is not a claim that the native persistent boundary is a torus, that its invariant collection automatically has complex vector operations, or that its target equals projective Hilbert space. In (3.214), $N_1$ and $N_2$ denote complete states. Equality under the chosen readout defines the general equivalence, whereas $r$ is the example invariant. This equivalence in §3.78 allows distinct complete states to remain distinguishable globally while a selected local readout identifies them; it supplies no entropy-area coefficient or universal capacity by itself. <span class="figure-conditions">Conditions: Display realization $T^2$ with a free $\mathrm{U}(1)$ action; no native topology assigned; Residue vector-bundle structure remains an additional supplied compatibility requirement.</span> <span class="figure-status">Declared quotient and invariant illustration.</span> <a class="figure-section" href="#section-3-4">§3.4</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V03-0003 -->

### 3.5 Field geometry and action: P13--P18 {#section-3-5}

The residue fibers carry a smoothly varying positive-definite Hermitian form

$$\begin{equation}
 h_{\mathrm{FieldBundle},p}:F_p\times F_p\longrightarrow\mathbb C.
\end{equation} \tag{3.5}$$

For $x$ on the base $M$, the value $\sigma_{\mathrm{FieldBundle}}(x)$ lies in the fiber $F_x$ of the bundle $\mathrm{FieldBundle}$. Projecting this value by $\pi_{\mathrm{FieldBundle}}$ returns $x$. This is the pointwise meaning of the identity map on $M$.

The Hermitian connection $\nabla^{\mathrm{FieldBundle}}$ preserves this form, and its curvature $R^{\mathrm{FieldBundle}}=(\nabla^{\mathrm{FieldBundle}})^2$ is an endomorphism-valued two-form. A field section has the exact section identity

$$\begin{equation}
 \sigma_{\mathrm{FieldBundle}}:M\longrightarrow \mathrm{FieldBundle},\qquad
 \pi_{\mathrm{FieldBundle}}\circ\sigma_{\mathrm{FieldBundle}}=\operatorname{id}_M.
\end{equation} \tag{3.6}$$

The observable algebra $\mathcal A$ and quantum action functional $\mathcal S$ are compatible with that Hermitian bundle geometry. The action assigns a real variational quantity to admissible field configurations. Neither its name nor the section identity supplies a particular Lagrangian, a solution of its equations, or a quantization of the gravitational metric.



<!-- ATLAS-BEGIN AERA-V03-0004 -->
<figure class="atlas-figure" id="figure-3-3" data-atlas-id="AERA-V03-0004">
<img src="../assets/derived/d7b5a1e3d3bb147dee51ede8ad50b26b75596de450ec0187c03c95df78808776.svg" style="width:95%" alt="A section selects one vector in every fiber" />
<figcaption><strong>Figure 3.3. A section selects one vector in every fiber.</strong> The base $M=[-2.3,2.3]$ carries the bundle $\mathrm{FieldBundle}=M\times\mathbb C$. For $z(x)=\cos(1.3x)+0.7i\sin(1.3x)$, the section $\sigma_{\mathrm{FieldBundle}}$ has value $\sigma_{\mathrm{FieldBundle}}(x)=(x,z(x))$. Projection returns $x$, so $\pi_{\mathrm{FieldBundle}}\circ\sigma_{\mathrm{FieldBundle}}=\operatorname{id}_M$. The section space is $\Gamma(\mathrm{FieldBundle})$. Translucent planes are real-coordinate views of complex fibers; the purple curve chooses one vector at each x. The example uses the standard positive Hermitian form and flat connection d. It illustrates the bundle, section and metric slots of the supplied interface tuple without identifying a section with the entire section space or a finite fiber with a field-theory Hilbert space. A structure-level organization map into the admitted input class is likewise distinct from physical time evolution. Other connections, sections and actions require their own chosen instance data. <span class="figure-conditions">Conditions: Trivial complex line bundle over a compact interval; standard Hermitian form and flat connection; The three drawn real coordinates belong to a local model, not a native dimensional claim.</span> <span class="figure-status">Calculated local bundle example.</span> <a class="figure-section" href="#section-3-5">§3.5</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V03-0004 -->

## 3.6 The seven definitions and their domain boundaries {#section-3-6}

### 3.7 D1--D3: invariant residue, equivalence and quotient {#section-3-7}

Let $G_\Pi$ be the declared admissible projection-symmetry group. For each $p\in M$, the source defines

$$\begin{equation}
 F_p=\operatorname{FibreInv}(\Pi^{-1}(p)),\qquad
 \mathrm{FieldBundle}=\coprod_{p\in M}F_p.
\end{equation} \tag{3.7}$$

The operation $\operatorname{FibreInv}$ extracts the invariant residue $F_p$ of the projection fiber under the specified action. The $\operatorname{Inv}$ in (3.8) acts on individual states. FibreInv does not mean an arbitrary quotient or an ordinary energy remainder. A concrete instance must say what is acted upon and what the invariants are. The complex vector operations and smooth local trivializations are additional requirements in A6 and A8 below, rather than automatic properties of an unspecified invariant set.

D2 defines admissible equivalence of $\xi_1,\xi_2\in E$ by simultaneous conditions for an integer $n$:

$$\begin{equation}
 \begin{gathered}
 \mathrm{TimeProj}(\xi_2)=C^n(\mathrm{TimeProj}(\xi_1)),\qquad
 \chi(\xi_2)=\mathrm{ChirTrans}^n(\chi(\xi_1)),\\
 \operatorname{Inv}(\xi_1)=\operatorname{Inv}(\xi_2),\qquad n\in\mathbb Z.
 \end{gathered}
\end{equation} \tag{3.8}$$

$C^n$ exists for negative $n$ by its diffeomorphism assumption. The same negative powers of $\mathrm{ChirTrans}$ require an admitted reversible action or a declared restriction on its domain; A2 alone specifies a smooth endomorphism. The use of $\operatorname{Inv}$ on an inherited state also needs its stated relation to the invariant-residue operation on a projection fiber. We retain the source's equivalence as admitted data where these operations are defined; we do not manufacture inverse transport or an equivalence proof from an untyped negative iterate.

D3 defines

$$\begin{equation}
 M=\partial\mathrm{PersLocus}/G_\Pi,\qquad \Pi(x)=[x].
\end{equation} \tag{3.9}$$

The quotient is a smooth manifold only on an admitted action/quotient realization satisfying the source's manifold requirement. Surjectivity alone does not prove quotient regularity. The additional source phrases $M\simeq\mathbb CP^k$ for complex-line residue and $M\simeq\mathbb RP^k$ for real-line residue must remain projective realization conditions. The mere existence of a line bundle over a base does not determine that base's projective geometry. The adopted interface selects the complex case when the required projective structure is supplied.

### 3.8 D4--D7: admissible input, pipeline and handoff {#section-3-8}

The entry $\sigma_{\mathrm{FieldBundle}}$ is one section in $\Gamma(\mathrm{FieldBundle})$. The ordered output $\mathrm{FieldOut}_{\mathrm{out}}$ is a member of the field class. Its construction requires all the displayed data on the admitted input.

The input class $\mathrm{FieldClass}_{\mathrm{field}}$ consists of compatible tuples

$$\begin{equation}
 \mathrm{FieldOut}_{\mathrm{out}}
  =(M,\mathrm{FieldBundle},\pi_{\mathrm{FieldBundle}},h_{\mathrm{FieldBundle}},\nabla^{\mathrm{FieldBundle}},R^{\mathrm{FieldBundle}},
           \sigma_{\mathrm{FieldBundle}},\mathcal A,\mathcal P,\mathcal S).
\end{equation} \tag{3.10}$$

Here $\mathrm{FieldBundle}\to M$ is a smooth finite-rank complex vector bundle, $h_{\mathrm{FieldBundle}}$ is Hermitian, $\nabla^{\mathrm{FieldBundle}}$ is compatible, $R^{\mathrm{FieldBundle}}$ is its curvature, $\sigma_{\mathrm{FieldBundle}}$ is smooth, and the last three entries are the observable algebra, spectral-projection family and action. D4 defines the class by precisely these compatibility requirements; D7 names the ordered handoff object. Membership is not a claim of physical uniqueness.

D5 writes the pipeline as

$$\begin{equation}
 \mathrm{TimeField}_{\mathrm{QFT}}:\mathrm{TimeCarrier}\longrightarrow\mathrm{FieldClass}_{\mathrm{field}}.
\end{equation} \tag{3.11}$$

It assigns an admitted temporal organization to a compatible input object. T3 and T4 additionally write $\mathrm{TimeField}_{\mathrm{QFT}}(\mathrm{TimeCarrier})$. That whole-manifold argument is not a point in the displayed domain merely because it has the same printed name. A structure-level functor or a chosen representative temporal input has not been specified by that notation. The conditional membership proof below therefore applies to an actually supplied output tuple and does not silently reinterpret the pipeline domain.

At $p$, the admissible operators on the fiber $F_p$ form the unital star algebra $\mathcal A_p$. Each distinct eigenvalue $\lambda$ of $O$ contributes the orthogonal projection $\mathcal P_\lambda$ onto its eigenspace.

For every self-adjoint $O\in\mathcal A_p$, D6 introduces

$$\begin{equation}
 O=\sum_\lambda\lambda\mathcal P_\lambda,\qquad
 \mathcal P=\{\mathcal P_\lambda\}.
\end{equation} \tag{3.12}$$

The sum is finite for the finite-dimensional fiber here. Extending this to unbounded operators on a quantum-field Hilbert space requires the appropriate domains and spectral measure; it is not achieved by replacing a finite sum with a formal integral.

## 3.9 All fifteen axioms stated explicitly {#section-3-9}

### 3.10 A0--A5: continuation to a projected boundary {#section-3-10}

A0 assumes the diffeomorphism $C$ of Equation (3.1). A1 assumes the bundle-covering identity Equation (3.2); A2 assumes the chirality intertwining identity Equation (3.3). They are structural inputs, not empirical conclusions.

A3 defines persistence by finite return up to the admitted equivalence:

$$\begin{equation}
 \mathrm{PersLocus}=\{\xi\in E:\ \exists n\geq1,\ \mathrm{InheritMap}^n(\xi)\sim\xi\}.
\end{equation} \tag{3.13}$$

A4 assumes that $\partial\mathrm{PersLocus}$ is a smooth embedded hypersurface of $E$. A5 assumes a smooth surjection $\Pi:\partial\mathrm{PersLocus}\to M$. For a nonempty target, the return locus must have a nonempty boundary. Symmetry invariance alone does not imply preservation by inheritance. Under the reversible reading of (3.8), if inheritance also preserves the state invariant, A1 and A2 give the other two return conditions after one step. Every state then returns and the boundary in the ambient state space is empty. Such an instance cannot supply A5 for a nonempty target. A4 remains an independent regularity assumption. Surjectivity makes every preimage $\Pi^{-1}(p)$ nonempty, but does not fix the structure of its invariants.

### 3.11 A6--A10: bundle, section and Hermitian linear geometry {#section-3-11}

A6 requires the collection in Equation (3.7) to be a smooth fiber bundle. A7 assumes a smooth section satisfying Equation (3.6). The chosen section assigns one vector per point; this does not mean the bundle has only one possible section. A8 further requires

$$\begin{equation}
 F_p\simeq\mathbb C^r,\qquad r\geq1,
\end{equation} \tag{3.14}$$

with smooth vector-bundle operations and finite rank. On the connected admitted base the rank is constant as part of that vector-bundle structure. A9 supplies a smooth Hermitian metric with

$$\begin{equation}
 h_{F,p}(u,v)=\overline{h_{F,p}(v,u)},\qquad
 h_{F,p}(u,u)\geq0,\qquad h_{F,p}(u,u)=0\Longleftrightarrow u=0.
\end{equation} \tag{3.15}$$

Sesquilinearity is part of the Hermitian-inner-product type. We use the convention linear in the second slot and conjugate-linear in the first. A10 makes the admissible fiber states closed under

$$\begin{equation}
 u,v\in F_p,\quad a,b\in\mathbb C
       \quad\Longrightarrow\quad au+bv\in F_p.
\end{equation} \tag{3.16}$$

The source is describing an unnormalized linear space. A unit-norm state surface is not closed under arbitrary linear combinations; normalization is imposed separately when probabilities are evaluated.

### 3.12 A11--A14: operators, measurement, transport and dynamics {#section-3-12}

A11 assumes a unital star algebra

$$\begin{equation}
 \mathcal A_p\subset\operatorname{End}(F_p),\qquad
 O\ \hbox{observable}\Longleftrightarrow O=O^\dagger.
\end{equation} \tag{3.17}$$

The self-adjoint elements form the observable part; they are not asserted to be closed under products of noncommuting elements. A12 assumes the orthogonal spectral projection rule. For $\|u\|_{h_F}=1$,

$$\begin{equation}
 u\longmapsto\mathcal P_\lambda u,\qquad
 \Pr(\lambda\mid u)=\|\mathcal P_\lambda u\|_{h_F}^{2}.
\end{equation} \tag{3.18}$$

The probability rule is an axiom here, not a theorem derived from a smooth manifold alone.

A13 assumes the connection and compatibility identity

$$\begin{equation}
 \begin{gathered}
 \nabla^F:\Gamma(F)\longrightarrow\Gamma(T^*M\otimes F),\qquad
 R^F=(\nabla^F)^2,\\
 d h_F(u,v)=h_F(\nabla^Fu,v)+h_F(u,\nabla^Fv).
 \end{gathered}
\end{equation} \tag{3.19}$$

In this identity $u,v$ are sections, and the right side is a one-form. A14 assumes a real-valued action and a stationary-action condition:

$$\begin{equation}
 \mathcal S[\sigma_F,\nabla^F]
   =\int_M\mathcal L(\sigma_F,
                       \nabla^F\sigma_F,R^F)\,d\mathrm{vol}_M,
 \qquad \delta\mathcal S=0.
\end{equation} \tag{3.20}$$

The volume measure, integration domain, admissible variations, boundary conditions and actual $\mathcal L$ belong to the chosen realization. Stating stationarity as the criterion for admissibility does not prove that a stationary solution exists for every prescribed boundary value.

## 3.13 The thirteen source lemmas, with their proofs {#section-3-13}

**Lemma.**

For every $\xi\in E$, $\mathrm{TimeProj}(I(\xi))=C(\mathrm{TimeProj}(\xi))$.

**Proof.**

A1 says precisely that $I$ covers $C$: $\mathrm{TimeProj}\circ I=C\circ\mathrm{TimeProj}$. Evaluating the identity at $\xi$ proves the claim. Induction also gives $\mathrm{TimeProj}\circ I^n=C^n\circ\mathrm{TimeProj}$ for all nonnegative integers; this extension uses no inverse of $I$. ◻

**Lemma.**

For every $\xi\in E$ and integer $n\geq1$,

$$\begin{equation}
 \chi(I^n\xi)=\mathrm{ChirTrans}^n(\chi(\xi)).
\end{equation} \tag{3.21}$$

**Proof.**

The case $n=1$ is A2. If the statement holds at $n$, then

$$\chi(I^{n+1}\xi)=\mathrm{ChirTrans}(\chi(I^n\xi))
                =\mathrm{ChirTrans}(\mathrm{ChirTrans}^n\chi(\xi))=\mathrm{ChirTrans}^{n+1}\chi(\xi). \tag{3.22}$$

Induction proves the result. The proof is for forward iterates and does not supply the negative powers appearing in D2. ◻

**Lemma.**

A state lies in $\mathrm{PersLocus}$ if and only if it returns to its admitted equivalence class after some positive finite number of inheritance steps.

**Proof.**

A3 defines $\mathrm{PersLocus}$ by Equation (3.13). Membership gives the witness $n\geq1$ and the relation $I^n\xi\sim\xi$. Conversely such a witness satisfies that defining predicate. This is a characterization of the stated locus; it does not establish its nonemptiness, measure or smooth boundary. ◻

**Lemma.**

The admitted target satisfies $M=\Pi(\partial\mathrm{PersLocus})$.

**Proof.**

A4 supplies the smooth boundary, and A5 supplies the surjection. Hence for each $p\in M$ there is $x\in\partial\mathrm{PersLocus}$ with $\Pi(x)=p$. Every projected boundary point is in $M$ by the codomain of $\Pi$, proving both inclusions. ◻

**Lemma.**

The fibers $F_p=\operatorname{FibreInv}(\Pi^{-1}(p))$ form the admitted smooth bundle $\pi_F:F\to M$.

**Proof.**

A5 supplies each projection preimage. A6 specifies its invariant residue and requires their disjoint union to possess the smooth bundle structure with projection to $p$. The conclusion therefore follows from A6. No claim is made that an arbitrary family of invariant sets has smooth trivializations. ◻

**Lemma.**

In an admitted D3 realization, $\Pi(x)=[x]$ is the canonical map to $\partial\mathrm{PersLocus}/G_\Pi$.

**Proof.**

D3 defines the target as that quotient and the projection as the class map. Two boundary states have the same image exactly when their $G_\Pi$ orbits belong to the same quotient class. This proves the set-level statement; the smooth-quotient hypotheses remain part of the admitted realization. ◻

**Lemma.**

An element belongs to $F_p$ exactly when it is invariant residue associated with the specified projection preimage and action.

**Proof.**

This is D1 applied at $p$: membership in $\operatorname{FibreInv}(\Pi^{-1}(p))$ is precisely the declared invariance predicate. The statement neither changes the carrier of that action nor replaces it with a guessed invariant subspace. ◻

**Lemma.**

The admitted residue bundle is a smooth finite-rank complex vector bundle.

**Proof.**

L5 supplies the smooth bundle. A8 requires each fiber to be a finite-dimensional complex vector space and requires the compatible smooth vector-bundle operations. Those requirements, rather than smoothness of a general fiber bundle alone, establish the conclusion. ◻

**Lemma.**

Each fiber has the norm and orthogonality structure

$$\begin{equation}
 \|u\|_{h_F}^2=h_F(u,u),\qquad
 u\perp v\Longleftrightarrow h_F(u,v)=0.
\end{equation} \tag{3.23}$$

**Proof.**

L8 supplies the complex vector fibers. A9 supplies the positive Hermitian form. Its diagonal is real and nonnegative by Hermitian symmetry and positivity, with zero only at the zero vector. Taking the nonnegative square root defines the norm; the zero-pairing condition defines orthogonality. These are fiber amplitudes, not a Lorentzian spacetime metric. ◻

**Lemma.**

For admissible $u,v\in F_p$ and $a,b\in\mathbb C$, the vector $au+bv$ is an admissible residue state in the same fiber.

**Proof.**

L8 makes the linear combination a well-defined vector in $F_p$. A10 further requires admissibility to be closed under this operation. The conclusion follows. A zero result is allowed; no normalized post-measurement state is claimed for that zero vector. ◻

**Lemma.**

The admissible operators form the unital star algebra $\mathcal A_p$, and its observables are the elements $O=O^\dagger$ relative to $h_F$.

**Proof.**

A11 supplies the algebra and its adjoint operation. The observable condition is exactly its stated self-adjointness requirement. Hermitian geometry from L9 defines that adjoint. No additional dynamical or locality relation follows from the algebra's name. ◻

**Lemma.**

For an admitted observable,

$$\begin{equation}
 O=\sum_\lambda\lambda\mathcal P_\lambda,\qquad
 \mathcal P_\lambda^\dagger=\mathcal P_\lambda,\quad
 \mathcal P_\lambda\mathcal P_\mu
     =\delta_{\lambda\mu}\mathcal P_\lambda,\quad
 \sum_\lambda\mathcal P_\lambda=1.
\end{equation} \tag{3.24}$$

For a normalized vector, the outcome probability is $\|\mathcal P_\lambda u\|^2$.

**Proof.**

L11 supplies self-adjointness, and the fibers are finite-dimensional by L8. The finite-dimensional spectral theorem gives an orthogonal decomposition into eigenspaces with real eigenvalues; the projections have the displayed identities. A12 adopts the measurement rule and L9 supplies its norm. Orthogonality yields

$$1=\|u\|^2=\left\|\sum_\lambda\mathcal P_\lambda u\right\|^2
           =\sum_\lambda\|\mathcal P_\lambda u\|^2, \tag{3.25}$$

so the stipulated probabilities are nonnegative and sum to one. For a positive-probability outcome the normalized representative is $\mathcal P_\lambda u/\|\mathcal P_\lambda u\|$; division is undefined for a zero-probability outcome, which therefore supplies no conditional vector. ◻

**Lemma.**

Every smooth section has the covariant derivative in Equation (3.19), with curvature $R^F=(\nabla^F)^2$.

**Proof.**

A13 supplies a smooth compatible connection. Its action on a smooth section has the declared type $T^*M\otimes F$. In a local frame write $\nabla^F=d+\mathcal A_F$. Applying it twice to a section and using the graded Leibniz rule cancels the first-derivative terms, leaving

$$\begin{equation}
 R^F=d\mathcal A_F+\mathcal A_F\wedge\mathcal A_F.
\end{equation} \tag{3.26}$$

Thus $([\nabla^F_X,\nabla^F_Y]-\nabla^F_{[X,Y]})u=R^F(X,Y)u$. For parallel sections along a path, Hermitian compatibility gives $d h_F(u,v)/ds=0$, so transport preserves the fiber form. Curvature is a local obstruction to flat transport; global path independence additionally requires the appropriate topology and trivial holonomy. The duplicate L13 source occurrence supplies the same transport statement and no additional action lemma. ◻

## 3.14 Conditional assembly and the four handoff theorems {#section-3-14}

**Theorem.**

Assume the primitive, definition and axiom data above, with their compatibility and domain requirements satisfied. Then they assemble into the tuple Equation (3.10) with the stated Hermitian, operator, spectral, transport and stationary-action structure.

**Proof.**

L1 and L2 give compatible forward inheritance and chirality transport. L3 characterizes the admitted persistent locus. A4 and L4 supply its smooth boundary and surjective projection. L5 organizes invariant residue into the assumed smooth bundle, and L6--L7 supply the admitted quotient/invariance interpretation. L8 supplies its finite-rank complex vector structure; A7 supplies the section. L9 gives Hermitian amplitude geometry, L10 its admissible linear combinations, L11 the operator algebra, L12 the spectral projections and probabilities, and L13 the connection and curvature. Finally A14 supplies the action and states the stationary-action requirement for admissible configurations. These are exactly the entries of the tuple. ◻

The original T1 proof calls its final step "Lemma L14". That reference is unresolved in the supplied layer. The preceding proof names the actual A14 assumption instead and proves structural assembly conditional on it. It does not prove existence of stationary configurations, a nonperturbative quantum measure, or gravitational ultraviolet finiteness.

**Theorem.**

An admitted tuple from T1 has the geometric and operator ingredients specified by the source's quantum-field input interface.

**Proof.**

The tuple contains the base, finite-rank complex bundle, section, Hermitian form, compatible connection and curvature, observable algebra, spectral projections and action. T1 constructs these entries under their axioms. Their roles agree entry by entry with D4. Thus the output has the stipulated input architecture. This is the structural correspondence stated by T2, not equality with every physical quantum field theory. ◻

The source's own T2 remarks require particular choices of bundle, connection, symmetry group and action for a physical model. A finite fiber is not the Hilbert space of all quantum field configurations. The chapter therefore does not infer field commutation relations, a vacuum, a spectrum condition, causal locality, renormalizability or empirical agreement from the tuple alone.

**Theorem.**

If an actual output has all entries and compatibility requirements in D4, then $\mathrm{FieldOut}_{\mathrm{out}}\in\mathrm{FieldClass}_{\mathrm{field}}$.

**Proof.**

D4 defines membership by precisely those entries and compatibility conditions. An output satisfying them satisfies the defining predicate. This verifies membership and does not construct an output from an argument outside the pipeline's declared domain. ◻

**Theorem.**

An admitted output satisfying T1--T3 is a complete input tuple for the source's declared field-level interface.

**Proof.**

T1 provides the compatible structural tuple under its assumptions. T2 identifies its specified field-theoretic roles. T3 places it in the declared input class. Passing those same entries to a model using that interface is therefore well typed. The handoff is conditional on an actual admitted output; the unresolved whole-manifold argument in $\mathrm{TimeField}_{\mathrm{QFT}}(\mathrm{TimeCarrier})$ is not repaired by class membership. ◻

## 3.15 Constructive Hermitian geometry and spectral measurement {#section-3-15}

The current primitives explicitly adopt standard Hermitian geometry rather than a new connection theory. We now carry out the associated linear and local geometric calculations, so that the interface is not left at a list of named components. These are consequences of P13--P15, A8--A13 and the admitted finite rank. They do not establish a missing native realization, select a physical action, or derive the Born rule from geometry alone.

### 3.16 Norm, adjoint and finite-fiber diagonalization {#section-3-16}

Fix one fiber and write $\langle u,v\rangle=h_F(u,v)$, conjugate-linear in the first argument. For $v\ne0$, positivity of $u-v\langle v,u\rangle/\langle v,v\rangle$ gives

$$\begin{equation}
 0\leq\|u\|^2-
       \frac{|\langle v,u\rangle|^2}{\|v\|^2},
 \qquad |\langle u,v\rangle|\leq\|u\|\|v\|.
\end{equation} \tag{3.27}$$

For $v=0$ the inequality is immediate. Expanding the squared norm and applying this inequality yields $\|u+v\|^2\leq(\|u\|+\|v\|)^2$; taking nonnegative square roots proves the triangle inequality. Homogeneity and separation follow directly from sesquilinearity and positive definiteness. This completes the norm claim used in L9.

In a local basis, let the positive Hermitian matrix of the form be $H$. For a linear operator with matrix $O$, its metric adjoint is

$$\begin{equation}
 O^{\dagger_H}=H^{-1}O^*H,
 \qquad O=O^{\dagger_H}\Longleftrightarrow O^*H=HO,
\end{equation} \tag{3.28}$$

where $O^*$ is the conjugate transpose. Indeed $\langle u,Ov\rangle=u^*HOv$ and $\langle O^{\dagger_H}u,v\rangle
=u^*(O^{\dagger_H})^*Hv$ agree precisely under the displayed formula. This distinction is necessary when a frame is not orthonormal.

**Theorem.**

An $h_F$-self-adjoint endomorphism of a finite-dimensional fiber admits an $h_F$-orthonormal eigenbasis with real eigenvalues. Its eigenspace projections satisfy Equation (3.24).

**Proof.**

The real-valued Rayleigh function $u\mapsto\langle u,Ou\rangle$ is continuous on the unit sphere, which is compact in finite dimension. Let a unit vector $u_0$ maximize it and put $\lambda=\langle u_0,Ou_0\rangle\in\mathbb R$. For $v\perp u_0$, differentiate the Rayleigh quotient at $u_0+t v$ with real $t$. Stationarity gives $\operatorname{Re}\langle v,Ou_0\rangle=0$. Repeating with $iv$ makes the imaginary part vanish. Thus $Ou_0-\lambda u_0$ is orthogonal to both $u_0$ and every vector in its orthogonal complement, so it is zero.

If $v\perp u_0$, self-adjointness gives $\langle u_0,Ov\rangle=\langle Ou_0,v\rangle
=\lambda\langle u_0,v\rangle=0$. The orthogonal complement is therefore invariant, and the restriction remains self-adjoint. Induction on the fiber dimension constructs the asserted orthonormal eigenbasis. Group basis vectors with equal eigenvalue and set

$$\begin{equation}
 \mathcal P_\lambda u
    =\sum_{a:\lambda_a=\lambda}e_a\langle e_a,u\rangle.
\end{equation} \tag{3.29}$$

The basis inner products prove $\mathcal P_\lambda\mathcal P_\mu=\delta_{\lambda\mu}\mathcal P_\lambda$, $\mathcal P_\lambda^\dagger=\mathcal P_\lambda$ and $\sum_\lambda\mathcal P_\lambda=I$. Applying $\sum_\lambda\lambda\mathcal P_\lambda$ to every basis vector gives $O$, proving the resolution. ◻

For a normalized state $u$, the orthogonal sum gives

$$\begin{equation}
 \sum_\lambda\|\mathcal P_\lambda u\|^2=1,
 \qquad
 \langle u,Ou\rangle
       =\sum_\lambda\lambda\|\mathcal P_\lambda u\|^2.
\end{equation} \tag{3.30}$$

The numbers on the right become outcome probabilities by the stipulated A12 measurement rule. The proof establishes their normalization and compatibility with the expectation; it does not remove that physical postulate. Degenerate eigenspaces are treated by the full projection, not by choosing one arbitrary eigenvector. Smooth dependence of individual eigenvectors on the base is a separate issue at crossings; fiberwise diagonalization alone does not give a globally smooth eigenframe.



<!-- ATLAS-BEGIN AERA-V03-0012 -->
<figure class="atlas-figure" id="figure-3-4" data-atlas-id="AERA-V03-0012">
<img src="../assets/derived/ce3a3c1d9ea106a3eb93eb1682ac74d56b05f56196b0c47bf53dd520dff31861.svg" style="width:100%" alt="Spectral projections resolve the same state" />
<figcaption><strong>Figure 3.4. Spectral projections resolve the same state.</strong> In an orthonormal real slice of the complex fiber $\mathbb{C}^3$, take O=diag(-1,2,2) and u=(1,1,1)/√(3). The orange component lies in the one-dimensional eigenvalue -1 space, while the teal component lies in the entire two-dimensional eigenvalue 2 space. Their squared norms are 1/3 and 2/3, and the expectation is 1. The degenerate outcome is a subspace projection, not an arbitrary choice of one eigenvector. Orthogonal resolution proves nonnegative normalized weights; their use as measured probabilities is the separately stipulated A12/Born rule. This finite construction does not assert globally smooth eigenvectors through crossings or remove domain requirements for unbounded observables. <span class="figure-conditions">Conditions: Standard Hermitian $\mathbb{C}^3$ fiber; displayed real slice; explicitly chosen diagonal observable; Normalized state; probabilities use the supplied measurement postulate.</span> <span class="figure-status">Calculated finite-dimensional spectral example.</span> <a class="figure-section" href="#section-3-16">§3.16</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V03-0012 -->



<!-- ATLAS-BEGIN AERA-V03-0013 -->
<figure class="atlas-figure" id="figure-3-5" data-atlas-id="AERA-V03-0013">
<img src="../assets/derived/266bdf8df6e6f6c6bb66c86ad876408a61c56d2685b7f4e13fe0e67aa640afeb.svg" style="width:95%" alt="The Hermitian metric fixes the adjoint" />
<figcaption><strong>Figure 3.5. The Hermitian metric fixes the adjoint.</strong> This real slice of a complex $\mathbb{C}^3$ fiber uses H=diag(4,1,1/4). The map w=H<sup>1/2</sup>u takes its unit ellipsoid to the Euclidean unit sphere. Let Q rotate the first two axes by 0.6 radians, B=Q diag(-1,0.5,2)Q<sup>T</sup> and O=H<sup>−1/2</sup> B H<sup>1/2</sup>. The displayed eigendirections are H-orthonormal before whitening and Euclidean-orthonormal afterward. O is H-self-adjoint, although it is not generally equal to its ordinary conjugate transpose in the original frame. The metric adjoint H<sup>−1</sup>O*H preserves the source convention of conjugate-linearity in the first slot. This is positive fiber-amplitude geometry, not a Lorentzian metric or a spacetime curvature model. <span class="figure-conditions">Conditions: Positive-definite H and finite $\mathbb{C}^3$ fiber; real display slice; Declared rotation 0.6 and eigenvalues $-1,0.5,2$; coordinate transformation is not physical evolution.</span> <span class="figure-status">Calculated Hermitian-coordinate example.</span> <a class="figure-section" href="#section-3-16">§3.16</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V03-0013 -->

### 3.17 Local connection matrices and changes of frame {#section-3-17}

Let $e=(e_1,\ldots,e_r)$ be a smooth local frame and write a section as $u=e\,z$, with column coordinates $z$. Define the matrix-valued one-form $\mathcal A_F$ by $\nabla^F e=e\mathcal A_F$. The Leibniz rule gives

$$\begin{equation}
 \nabla^F u=e\,(dz+\mathcal A_F z).
\end{equation} \tag{3.31}$$

Since $h_F(ez,ew)=z^*Hw$, differentiating this identity and comparing the coefficients of arbitrary $z,w$ proves that Hermitian compatibility is equivalent to

$$\begin{equation}
 dH=\mathcal A_F^*H+H\mathcal A_F.
\end{equation} \tag{3.32}$$

The star conjugates and transposes the matrix coefficients of the one-form. In a unitary frame $H=I$, this reduces to $\mathcal A_F^*=-\mathcal A_F$.

For an invertible smooth frame change $e'=eV$, the same section has $z'=V^{-1}z$ and

$$\begin{equation}
 H'=V^*HV,
 \qquad \mathcal A_F'=V^{-1}\mathcal A_F V+V^{-1}dV.
\end{equation} \tag{3.33}$$

To prove the second identity, differentiate $eV$: $\nabla^F(eV)=e\mathcal A_FV+e\,dV
=eV(V^{-1}\mathcal A_FV+V^{-1}dV)$. Substitution of Equation (3.33) into Equation (3.32), with the product rule for $d(V^*HV)$, verifies compatibility in the new frame. The frame matrix $V$ changes coordinates, not the stable QMO object or the physical fiber.

Applying $d+\mathcal A_F$ twice and keeping the graded sign in $d(\mathcal A_F z)=d\mathcal A_F\,z-\mathcal A_F\wedge dz$ gives

$$\begin{equation}
 R^F=d\mathcal A_F+\mathcal A_F\wedge\mathcal A_F,
 \qquad (R^F)'=V^{-1}R^F V.
\end{equation} \tag{3.34}$$

The covariance also follows by applying the transformed covariant derivative twice to $z'=V^{-1}z$. In coordinates,

$$R^F_{\mu\nu}=\partial_\mu\mathcal A_{F,\nu}
              -\partial_\nu\mathcal A_{F,\mu}
              +[\mathcal A_{F,\mu},\mathcal A_{F,\nu}]. \tag{3.35}$$

The exterior covariant derivative satisfies the Bianchi identity

$$\begin{equation}
 dR^F+\mathcal A_F\wedge R^F-R^F\wedge\mathcal A_F=0.
\end{equation} \tag{3.36}$$

Indeed $dR^F=d\mathcal A_F\wedge\mathcal A_F
-\mathcal A_F\wedge d\mathcal A_F$. Inserting $R^F=d\mathcal A_F+\mathcal A_F\wedge\mathcal A_F$ in the remaining terms cancels these two terms and the two cubic terms pairwise. This is a bundle-curvature identity. It is not the Einstein equation or an identification with the spacetime curvature of the unified-gravity treatment.

### 3.18 Transport, holonomy and the retained global boundary {#section-3-18}

Along a piecewise smooth path $\gamma:[0,1]\to M$, parallel transport has local matrix $U_\gamma(t)$ satisfying

$$\begin{equation}
 \frac{dU_\gamma}{dt}
   =-\mathcal A_F(\dot\gamma(t))U_\gamma(t),
 \qquad U_\gamma(0)=I.
\end{equation} \tag{3.37}$$

For continuous coefficients on each path segment this linear ODE supplies a unique invertible transport, with segment maps composed in path order. Differentiating $U_\gamma^*H(\gamma(t))U_\gamma$ and using Equation (3.32) gives zero. Hence

$$\begin{equation}
 U_\gamma(1)^*H(\gamma(1))U_\gamma(1)=H(\gamma(0)).
\end{equation} \tag{3.38}$$

The inverse is transport along the reversed path. A changed frame gives $U'_\gamma(1)=V(\gamma(1))^{-1}U_\gamma(1)V(\gamma(0))$, as substitution in the ODE and its initial condition verifies.

Path independence does not follow from local zero curvature without a global condition. A direct conventional witness is a Hermitian line bundle with global unit frame over a circle and connection $\mathcal A_F=i\alpha\,d\theta$, with real constant $\alpha$. Its curvature is zero, but once-around transport is $\exp(-2\pi i\alpha)$, which is not the identity for general $\alpha$. Here $d\theta$ denotes the globally defined closed angular one-form, although the angle itself need not be globally single-valued. This example verifies the need for the topology/holonomy qualification in L13; it does not assign the circle, this connection or the parameter $\alpha$ to the native system.



<!-- ATLAS-BEGIN AERA-V03-0014 -->
<figure class="atlas-figure" id="figure-3-6" data-atlas-id="AERA-V03-0014">
<img src="../assets/derived/af1cb95ca8a81b764653817b2454c501787bf3808f5219640b355dc804211130.svg" style="width:100%" alt="Flat transport can retain a global phase" />
<figcaption><strong>Figure 3.6. Flat transport can retain a global phase.</strong> The source supplies a Hermitian line bundle over $S^1$ with A<sub>F</sub>=i α dθ and real α. Choosing α=1/3 gives U(θ)=exp(-i θ/3), norm one, zero curvature and once-around phase exp(-2 π i/3). The radial/vertical arrows are a display convention for each complex fiber; the base circle is not assigned to the native system. The start and return arrows lie over the same base point but carry different phases. This directly separates the local curvature identity from the global topology and holonomy condition needed for path independence. The general transport law remains U*H(end)U=H(start), with frame changes affecting its coordinates rather than the preserved fiber form. <span class="figure-conditions">Conditions: Source circle family with declared α=1/3; standard unit frame; Arrow planes visualize complex phases; no native circle, connection or parameter is inferred.</span> <span class="figure-status">Evaluated source holonomy family.</span> <a class="figure-section" href="#section-3-18">§3.18</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V03-0014 -->

## 3.19 Helicon representations and the quantum interface {#section-3-19}

The current native mode construction in the extended graviton treatment does not turn every historical use of the letter $H$ into the same object. The tuple, one-form, spectral and angular representations below retain their individual hypotheses. They do not redefine the admitted gravitational spin-two sector. Conversely, closing that construction does not prove an unspecified spectral or angular model.

### 3.20 Tuple, one-form and angular configuration {#section-3-20}

The structural tuple and its formal product projections are

$$\begin{align}
 \mathrm{HelStruct}_{\mathrm{tuple}}&=(\mathrm{HelLoop},\mathrm{HelOrient},\mathrm{HelCircul},\mathrm{WindClass}_H),\\
 \mathrm{LoopProj}_L(\mathrm{HelStruct}_{\mathrm{tuple}})&=\mathrm{HelLoop},\qquad
 \mathrm{OrientProj}_\Omega(\mathrm{HelStruct}_{\mathrm{tuple}})=\mathrm{HelOrient},\\
 \mathrm{CircProj}_C(\mathrm{HelStruct}_{\mathrm{tuple}})&=\mathrm{HelCircul},\qquad
 \mathrm{WindProj}_W(\mathrm{HelStruct}_{\mathrm{tuple}})=\mathrm{WindClass}_H .
\end{align} \tag{3.39}$$

The component projections are ordinary product mathematics once the four carriers are given; the tuple formula does not supply those carriers. A separate source defines a one-form, displayed here as

$$\begin{equation}
 \mathrm{HelForm}_{\mathrm{form}}=\mathrm{HelForm}_i\,dx^i,\qquad
 \mathrm{HelForm}_{i'}=\frac{\partial x^i}{\partial x^{i'}}\mathrm{HelForm}_i,\qquad
 \mathrm{HelStrength}=d\,\mathrm{HelForm}_{\mathrm{form}}
 =\frac12(\partial_i\mathrm{HelForm}_j-\partial_j\mathrm{HelForm}_i)dx^i\wedge dx^j .
\end{equation} \tag{3.40}$$

The label $\mathrm{HelForm}_{\mathrm{form}}$ denotes the source's calligraphic one-form, without changing its components. For a smooth one-form, the mixed partial derivatives cancel in the antisymmetric sum. For the second identity assume a piecewise $C^1$ curve on the compact parameter interval, or more generally a path with integrable pullback as in (1.16). Then

$$\begin{equation}
 d\,\mathrm{HelStrength}=0,\qquad
 \int_\gamma\mathrm{HelForm}_{\mathrm{form}}
 =\int_a^b \mathrm{HelForm}_i(\gamma(t))\dot\gamma^i(t)\,dt .
\end{equation} \tag{3.41}$$

These are an exterior identity and a curve pairing, not a Helicon field equation. With a positive-definite metric, the squared norm of the two-form in (3.40) is $\frac12 \mathrm{HelStrength}_{ij}\mathrm{HelStrength}^{ij}$. In Lorentzian signature the same contraction is an invariant quadratic form and need not be nonnegative.

The reduced response WakeReduce is the negative angular derivative of the profile WakeProfile. In the indexed construction, WakeDiverg takes the divergence of the angular configuration HelAngle multiplied by the tensor WakeTensor.

The angular source instead supplies

$$\begin{align}
 \mathrm{HelAngle}(\theta+\pi)&=\mathrm{HelAngle}(\theta),&
 \mathrm{WakeReduce}_{\mathrm{red}}&=-\partial_\theta \mathrm{WakeProfile}_{\mathrm{wake}},\\
 \mathrm{WakeDiverg}_k&=\nabla\!\cdot(\mathrm{HelAngle}\,\mathrm{WakeTensor}_k),&
 \lim_{\theta\to\theta_0}\mathrm{WakeProfile}_{\mathrm{wake}}'(\theta)&=0
 \quad\hbox{under its stated activation conditions}.
\end{align} \tag{3.42}$$

Here $\mathrm{HelAngle}$ and $\mathrm{WakeProfile}_{\mathrm{wake}}$ are reversible display aliases for the source's script configuration and wake density; $\mathrm{WakeTensor}_k$ is described there as a torsion-direction quantity. The product, divergence, carrier and activation predicate are not fully typed. The last limit is a recovered named claim, not a proof that $\pi$-periodicity implies angular calm: for example a periodic smooth function can have nonzero derivative at a chosen point. No missing hypothesis or right-hand side is supplied by this chapter.

A provisional representation map would have to be declared as

$$\begin{equation}
 \rho_1:D_1\subseteq X_{\mathrm{tuple}}\longrightarrow\Omega^1(M),
 \qquad \rho_1^{-1}\rho_1=I\quad\hbox{on }D_1
\end{equation} \tag{3.43}$$

if an inverse is claimed. Until then the tagged union $X_{\mathrm{tuple}}\sqcup\Omega^1(M)\sqcup X_{\mathrm{ang}}
\sqcup X_{\mathrm{triadic}}$ records separate representations rather than a common physical state space. Carrier, coordinates, operators, units, source and version remain part of every representation contract.



<!-- ATLAS-BEGIN AERA-V03-0015 -->
<figure class="atlas-figure" id="figure-3-7" data-atlas-id="AERA-V03-0015">
<img src="../assets/derived/8499d52fc6d03b43778af13917cdca2de006c1a9c3598e45494836d49bf1cb0d.svg" style="width:100%" alt="A one-form pairs with curves" />
<figcaption><strong>Figure 3.7. A one-form pairs with curves.</strong> The declared Euclidean-coordinate example H<sub>form</sub>=(-y dx+x dy)/2 has exterior derivative $\mathrm{d}x\wedge\mathrm{d}y$, vanishing exterior derivative of that two-form, and circulation π r² around a positively oriented radius-r circle. The shown loop has r=1.25. Tangent arrows visualize the one-form through the chosen Euclidean metric; vertical arrows mark the oriented area pairing. These are the source exterior and curve-pairing identities evaluated in a specified chart. They are not a native Helicon field equation or an identification of the structural tuple, one-form and angular configuration. Comparing those carriers requires the representation maps stated in the source. <span class="figure-conditions">Conditions: Euclidean $\mathbb{R}^2$ chart embedded for display; counterclockwise circle; Declared one-form coefficients; no native field law or dimensional calibration.</span> <span class="figure-status">Calculated declared differential-form example.</span> <a class="figure-section" href="#section-3-20">§3.20</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V03-0015 -->

### 3.21 Spectral and wake formulas with their actual conditions {#section-3-21}

The common exact spectral source gives

$$\begin{align}
 \mathrm{ShellCouple}_n&=\langle\nabla\mathrm{ShellDrive}_n,\mathcal R \mathrm{PairInput}\rangle,&
 \mathrm{HelCouple}&=\sum_n\mathrm{ShellWeight}_n\mathrm{ShellCouple}_n,\\
 \mathrm{IterSeed}^{(k)}&=\mathcal R^k\mathrm{IterSeed},&
 \mathrm{HelHiCouple}_{\mathrm{HO}}&=\sum_{n,k}\mathrm{ShellWeight}_n\eta_k
                  \langle\nabla\mathrm{ShellDrive}_n,\mathrm{IterSeed}^{(k)}\rangle .
\end{align} \tag{3.44}$$

The operands $\mathrm{PairInput},\ \mathrm{IterSeed}$, the pairing and $\mathcal R$ in this source are retained as source-local operands. They are not automatically the tuple, the one-form or the current native graviton. In particular the total aggregation is supplied; what remains unspecified is its universal pairing, weights, domain and convergence. For a computational truncation one may define

$$\begin{equation}
 \mathrm{HelHiCouple}_{\mathrm{HO}}^{(N,K)}
 =\sum_{n=0}^{N}\sum_{k=0}^{K}\mathrm{ShellWeight}_n\eta_k
                  \langle\nabla\mathrm{ShellDrive}_n,\mathcal R^k\mathrm{IterSeed}\rangle .
\end{equation} \tag{3.45}$$

This finite sum needs each iterate in the next operator domain. Passing to an infinite sum requires a convergence theorem or a stated summability condition; the truncated expression supplies neither an error bound nor a physical mode-selection rule.

In (3.46–48) and Figure 3.8, $W$ denotes HelWake and $\Psi$ denotes WakeDrive. The latter is the unindexed driver in (1.198), with no assumed equality to the modal sum in (1.202ec). In the representation of (1.217), HelPairField fills the WakeVec slot of the real pairing. With the coefficients of (1.198a), the wake law reads

$$\begin{equation}
 \dot W=-\alpha\mathrm{HelCouple}-\beta\nabla\Psi\cdot \mathrm{WakeVec}
       =-\alpha\left(\mathrm{HelCouple}
                    +\frac\beta\alpha\nabla\Psi\cdot \mathrm{WakeVec}\right).
\end{equation} \tag{3.46}$$

Take $W$ from (1.198b) with real, locally integrable drivers and fixed $\alpha>0$. This solution is absolutely continuous on compact subintervals. Where (3.46) holds, $\dot W<0$ exactly when the parenthesis is positive. This test holds almost everywhere for integrable drivers and pointwise for continuous ones. If the parenthesis is positive almost everywhere on the interval, integration gives

$$\begin{equation}
 W(t)-W(s)=-\int_s^t
       (\alpha\mathrm{HelCouple}+\beta\nabla\Psi\cdot \mathrm{WakeVec})\,du<0
       \quad(t>s).
\end{equation} \tag{3.47}$$

This is the exact conditional monotonicity consequence. It is not asymptotic stability of a complete state, nor positivity or boundedness of $W$. The source also records

$$\begin{equation}
 \nabla\Psi\parallel \mathrm{WakeVec},\qquad
 \dot W\simeq-(\alpha+\beta)\|\nabla\Psi\|\|\mathrm{WakeVec}\|,
 \qquad \delta\mathrm{ShellCouple}_n\propto\mathcal A_{ij}\partial_i\mathrm{ShellDrive}_nH_j .
\end{equation} \tag{3.48}$$

For the resonance approximation in (3.48), use the compatible units, orientation and normalization residual in (1.200g–h). At a zero vector evaluate the pairing directly. The middle formula additionally uses the source's resonance approximation; it does not follow from parallelism alone without a relation for $\mathrm{HelCouple}$. The final adjacency expression lacks a proportionality constant, typed adjacency and established physical interpretation. The dimensional tests remain $[W/t]=[\alpha\mathrm{HelCouple}]
=[\beta\nabla\Psi\cdot \mathrm{WakeVec}]$, not a choice of calibrated units.

For the independently recovered eigenproblem

$$\begin{equation}
 \mathrm{HelOp}\,\mathrm{HelEigenmode}_a=\lambda_a\mathrm{HelEigenmode}_a
\end{equation} \tag{3.49}$$

an orthonormal expansion $\mathrm{ModeState}=\sum_a c_a\mathrm{HelEigenmode}_a$ with $c_a=\langle \mathrm{HelEigenmode}_a,\mathrm{ModeState}\rangle$ requires completeness in a specified Hilbert space. For a closed operator and an isolated spectral subset enclosed by a resolvent contour, the Riesz projection is

$$\begin{equation}
 P_a=\frac1{2\pi i}\oint_{\gamma_a}(zI-\mathrm{HelOp})^{-1}\,dz .
\end{equation} \tag{3.50}$$

The resolvent identity yields $P_a^2=P_a$ by nested contour integration. On a Hilbert space this projection is orthogonal exactly when $P_a=P_a^\dagger$. Normality of the underlying operator suffices for orthogonality, but an individual Riesz projection can also be orthogonal for a nonnormal operator. This projection is not the descriptive "pre-quantum projector" by identity. Likewise $[L_1,L_2]\mathrm{CommInput}=L_1L_2\mathrm{CommInput}-L_2L_1\mathrm{CommInput}$ is meaningful on the common composition domain and records an interference diagnostic, not a recovered native law.



<!-- ATLAS-BEGIN AERA-V03-0016 -->
<figure class="atlas-figure" id="figure-3-8" data-atlas-id="AERA-V03-0016">
<img src="../assets/derived/c8a684e5ffd54feb5f48c38889059c620c4d9c102e1c0d910244dfe33798c4fe.svg" style="width:100%" alt="Wake decrease follows a signed source" />
<figcaption><strong>Figure 3.8. Wake decrease follows a signed source.</strong> Here W denotes HelWake, Ψ denotes WakeDrive, and HelPairField fills WakeVec as in (1.217). The teal example uses α=1, β=0.5, HelCouple=1+0.35 cos(t), grad(Ψ) dot HelPairField=0.25 sin(t), and W(0)=12. Its bracket is strictly positive and the exact integrated W decreases. The purple comparison uses the sign-changing bracket 0.65 cos(t) with W(0)=5; its integrated quantity oscillates. Both evaluate the same displayed balance-law form. The source monotonicity conclusion requires the sign hypothesis on the full bracket. It supplies neither positivity nor a lower bound for W, and it is not asymptotic stability of a complete native state. Alignment and the separate resonance approximation remain additional source conditions. Figure 3.12 illustrates spectral aggregation and truncation. Figure 3.13 illustrates a Riesz projection. <span class="figure-conditions">Conditions: Real differentiable operands and dimensionless illustrative parameter; All coefficients and initial values are display choices; no native wake dynamics are inferred.</span> <span class="figure-status">Calculated declared balance-law examples.</span> <a class="figure-section" href="#section-3-21">§3.21</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V03-0016 -->

### 3.22 Binding, stability and the protected spin--2 distinction {#section-3-22}

The first comparison tests the resonance at $x$ against the binding threshold $\eta_{\mathrm{bind}}$. The next tests the size of the shear tensor against the tolerance $\epsilon_{\mathrm{shear}}$. Square brackets on the derivative indices denote antisymmetrization.

The historical binding and shear conditions are retained exactly as

$$\begin{equation}
 \mathrm{HelReson}_{\mathrm{res}}(x)>\eta_{\mathrm{bind}},\qquad
 \|\Sigma_{ab}(x)\|<\epsilon_{\mathrm{shear}},\qquad
 \Sigma_{ab}-\nabla_{[a}\mathrm{HelForm}_{b]}\longrightarrow0 .
\end{equation} \tag{3.51}$$

The historical witness has blank right-hand sides. The current source supplies both constructions below. As in (1.39), $H$ is the Helicon argument whose gradient pairs with the rotational field, and $\operatorname{HelReson}(x)$ is the scalar output. The pairing uses compatible tensor types. It does not identify its Helicon argument $H$ with the compensation one-form of (3.51).



$$
\operatorname{HelReson}(x)=\langle\nabla H(x),\mathrm{RotFrame}_{\mathrm{rot}}(x)\rangle,
\qquad \Sigma_{ab}=\nabla_aV_b-\nabla_bV_a. \tag{3.53a}
$$



Here the older scalar label $\mathrm{HelReson}_{\mathrm{res}}$ denotes the resonance role; it is not an identification of every source-local Helicon carrier. Compatible tensor types are required for the displayed contraction. The current $\Sigma$ is antisymmetric, so it is not the symmetric trace-free shear of a different conventional construction. Under the normalized antisymmetrization and torsion-free convention of Section 1.12, $\nabla_{[a}\mathrm{HelForm}_{b]}=(\partial_a\mathrm{HelForm}_b-\partial_b\mathrm{HelForm}_a)/2$ on the same one-form carrier. This resolves the formal tensor-type objection to the retained compensation target. It does not choose the limiting parameter or the dynamics attaining that target. The norm, threshold units and calibration remain necessary; the inequalities do not prove that their candidate region is reachable or invariant.

For comparison, an actually specified finite-dimensional smooth flow $\dot z=f(z)$ at an equilibrium has $\delta\dot z=Df(z_*)\delta z$. Strictly negative real parts of all linear eigenvalues imply exponential decay for the linear system; with the usual smoothness hypotheses the hyperbolic nonlinear equilibrium is locally asymptotically stable. A positive-definite local Lyapunov function with $\dot V\le0$ yields stability on an appropriate invariant neighborhood, but asymptotic convergence requires stronger negativity or an invariance principle. These are conditional tests, not a constructed Helicon kernel. An evolution family would have to obey

$$\begin{equation}
 U_{t,r}U_{r,s}=U_{t,s},\qquad
 U_{t,s}(S_{\mathrm{cand}})\subseteq S_{\mathrm{cand}}.
\end{equation} \tag{3.52}$$

Neither the family nor the invariant-region proof is supplied by the thresholds.

The ordinary one-form shortcut also remains excluded. For a nonzero flat spatial Fourier wavevector, put $p_i{}^j=\delta_i{}^j-\hat k_i\hat k^j$ and $h_{ij}=ik_i\mathrm{HelForm}_j+ik_j\mathrm{HelForm}_i$. Each transverse projection annihilates its $k$ factor, so the transverse-traceless projection is zero:

$$\begin{equation}
 P_{\mathrm{TT}}\bigl(ik_i\mathrm{HelForm}_j+ik_j\mathrm{HelForm}_i\bigr)=0 .
\end{equation} \tag{3.53}$$

The obstruction applies to this symmetrized gradient. The graviton and gravity chapters supply independent continuity-tensor data on the adopted native sector. For an admitted radiative readout, (1.131) derives the readable helicity laws. Section 1.42 states the further conditions for identifying that rotation with a specified native action. General representation equivalence, Angular Reduction, universal kernel, inverse classification, dimensional calibration and experimental discrimination retain their separate source-defined limitations. Historical inventory tuples and status counts are provenance records, not additional physical axioms.



<!-- ATLAS-BEGIN AERA-V03-0017 -->
<figure class="atlas-figure" id="figure-3-9" data-atlas-id="AERA-V03-0017">
<img src="../assets/derived/d4318918743022a203e6db78955a0c99b73e50e31afa38384e9d7b05f2897209.svg" style="width:100%" alt="A symmetrized gradient has no TT part" />
<figcaption><strong>Figure 3.9. A symmetrized gradient has no TT part.</strong> For the nonzero flat spatial wavevector direction k-hat=(0,0,1) and illustrative one-form amplitude H=(0.7,-0.4,0.3), the symmetric gradient amplitude has only components carrying k. Both transverse projections annihilate those components, and its transverse-traceless part is exactly zero. The matrices suppress the common Fourier factor i|k|. This is the source domain-specific no-go for deriving a TT response from that ordinary one-form gradient alone. It does not remove the independent native continuity-tensor construction already supplied in the preceding chapters. Binding thresholds and invariant-region hypotheses are separate questions; Figure 3.14 illustrates their conditional stability logic without choosing unprovided native threshold calibration or evolution. <span class="figure-conditions">Conditions: Nonzero flat spatial Fourier wavevector; three spatial dimensions; Declared amplitude H; the scope excludes a replacement of the native tensor construction.</span> <span class="figure-status">Calculated exact Fourier-projection identity.</span> <a class="figure-section" href="#section-3-22">§3.22</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V03-0017 -->

## 3.23 Time-Shell intertwining and finite occupancy models {#section-3-23}

### 3.24 Evolution on a common domain {#section-3-24}

OrgEvol names a proposed upstream evolution in (3.54). Its historical expression combines UpChir with a closure operation. The order printed here differs from the Bridge Core order in (34.186). Relating the two requires a common composition convention, compatible inputs and outputs, and a proof that the actions agree.

For exact agreement, require the first identity on the whole admitted domain. The expression on the right records the historical order of operations, without prescribing a general upstream update.

$$\begin{equation}
 \mathrm{BridgeProj}\,\mathrm{OrgEvol}
       =\mathrm{QuantumEvol}\,\mathrm{BridgeProj},\qquad
 \mathrm{OrgEvol}(\Psi)=\mathrm{UpChir}(\Psi\otimes T)\circ R_c .
\end{equation} \tag{3.54}$$

The second formula retains its source-local $T$, $\mathrm{UpChir}$ and $R_c$; it does not identify $T$ with the normalized temporal manifold. To even compare the two paths one needs invariant domains

$$\begin{equation}
 \mathrm{OrgEvol}:D_{\mathrm{PO}}\to D_{\mathrm{PO}},\quad
 \mathrm{BridgeProj}:D_{\mathrm{PO}}\to D_{\mathrm{QM}},\quad
 \mathrm{QuantumEvol}:D_{\mathrm{QM}}\to D_{\mathrm{QM}} .
\end{equation} \tag{3.55}$$

For pointwise equality the two output states must coincide. On a quotient, both actions must respect the equivalence and the output classes must coincide. A weak or distributional test compares the declared pairings. An approximate test requires an error bound in a specified norm on the tested class. The broader physical state class and a general quantum intertwiner are not supplied by the classical metric realization or a single spectral example. An inheritance condition would separately require $\mathrm{BridgeProj}I_{\mathrm{PO}}=I_{\mathrm{QM}}\mathrm{BridgeProj}$; it is a proposed compatibility test until both inheritance actions and the equality relation are fixed. A recursive occupancy projection $\Pi_{\mathrm{occ}}:\mathcal R\to\mathcal O$ remains a proposed signature in that witness, not a definition obtained from its title.

The current ten-component handoff tuple and its proofs were developed above from the current GR source. Its structural ingredients include $\partial\mathrm{PersLocus}/G_\Pi$, invariant residues and bundle assembly. They do not prove that an arbitrary Time-Shell state lies in the input class. The later formula

$$\begin{equation}
 \Gamma=\Pi_\chi(H[\chi])
\end{equation} \tag{3.56}$$

is retained as its own source-scoped correspondence, with no automatic identification of $\Gamma$ with the current field section. A universal $\mathrm{ShellToQ}:\mathrm{ShellOut}_{\mathrm{TS}}\to\mathcal Q_{\mathrm{in}}$, observer restriction $\rho_o:Q\to Q_o$, inheritance equivalence and closure under repeated drift each needs its own construction. No density of graph dependencies supplies these maps or an existence theorem.

### 3.25 Binary configurations, conservation and quantization {#section-3-25}

SiteOcc assigns zero or one to each site and weights the two chirality counts. OccConfigs collects all such assignments.

For comparison, consider a conventional finite-state model. For finite sites $S$ and identity set $M_{
\mathrm{ids}}$, define

$$\begin{align}
 \mathrm{SiteOcc}&:S\to\{0,1\},&\mu&:S\rightharpoonup M_{\mathrm{ids}},&
 \mathrm{SiteOcc}(s)=1&\ \Longleftrightarrow\ s\in\operatorname{dom}\mu,\\
 \mathrm{OccConfigs}_S&=\{0,1\}^{S},&N[\mathrm{SiteOcc}]&=\sum_s\mathrm{SiteOcc}(s),&
 \overline{\mathrm{SiteOcc}}(s)&=1-\mathrm{SiteOcc}(s),\quad\bar{\overline{\mathrm{SiteOcc}}}=\mathrm{SiteOcc} .
\end{align} \tag{3.57}$$

There are $2^{|S|}$ configurations, as each of the $|S|$ bits can be chosen independently. Thus eight sites and 256 occupancy configurations are different sets. $o_\varnothing=0$ is the vacant configuration, not by itself the native vacuum vector or a relativistic field vacuum. For disjoint layers $S=\bigsqcup_\ell S_\ell$, let $N_\ell=\sum_{s\in S_\ell}\mathrm{SiteOcc}(s)$. With an assigned chirality field $\chi_s\in\{-1,+1\}$,

$$\begin{equation}
 N_\pm=\sum_s\mathrm{SiteOcc}(s)\mathbf1_{\{\chi_s=\pm1\}},\qquad
 \Delta_\chi=N_+-N_-,\qquad \mathrm{SiteOcc}(s)^2=\mathrm{SiteOcc}(s).
\end{equation} \tag{3.58}$$

The product $S\times\{-1,+1\}\times\{0,1\}$ describes a labelled site state; it does not define every native chirality-occupancy object. Idempotence of a bit supplies no fermionic anticommutator.

A model may separately choose

$$\begin{equation}
 E[\mathrm{SiteOcc}]=\sum_s\epsilon_s\mathrm{SiteOcc}(s)+\frac12\sum_{s,t}J_{st}\mathrm{SiteOcc}(s)\mathrm{SiteOcc}(t),\quad
 K(\mathrm{SiteOcc},\mathrm{SiteOcc}')\ge0,\quad\sum_{\mathrm{SiteOcc}'}K(\mathrm{SiteOcc},\mathrm{SiteOcc}')=1 .
\end{equation} \tag{3.59}$$

The prime marks a possible successor occupancy. For each initial SiteOcc the row sums over those successor configurations.

These coefficients and transitions are model inputs, not recovered native energies. A deterministic update is a row with one unit entry. If $K(\mathrm{SiteOcc},\mathrm{SiteOcc}')>0$ implies $N[\mathrm{SiteOcc}']=N[\mathrm{SiteOcc}]$, then $\sum_{\mathrm{SiteOcc}'}K(\mathrm{SiteOcc},\mathrm{SiteOcc}')N[\mathrm{SiteOcc}']=N[\mathrm{SiteOcc}]$; iteration preserves its expectation. Creation, annihilation and environmental exchange require different declared transitions. For nonempty $R\subseteq S$, $\rho_R=|R|^{-1}\sum_{s\in R}\mathrm{SiteOcc}(s)$ lies in $[0,1]$. Coarse-graining can identify different configurations with the same $\rho_R$; it is not a matter-realization theorem.

The mathematically typed route is a selected configuration $\mathrm{SiteOcc}\in\mathrm{OccConfigs}_S$, then an admissibility predicate, then a declared map $\mathfrak M:\mathrm{AdmBinary}_S^{\mathrm{adm}}\to\mathcal F_{\mathrm{matter}}$. The historical arrow labelled $\mathrm{SiteOcc}:S\to\mathrm{OccConfigs}_S$ is therefore read only as an organizational diagram: the actual function $\mathrm{SiteOcc}$ has codomain $\{0,1\}$ and is itself an element of $\mathrm{OccConfigs}_S$. This avoids converting a site, its bit, a pattern and a field into the same object.

In the optional Hilbert space construction, BinarySet is the subspace of states on binary configurations that every specified linear constraint operator sends to zero.

An optional Hilbert construction is

$$\begin{equation}
 \mathcal H_{\mathrm{OccConfigs}_S}=\ell^2(\mathrm{OccConfigs}_S),\qquad
 \langle\psi,\varphi\rangle=\sum_{o\in\mathrm{OccConfigs}_S}
       \overline{\psi(o)}\varphi(o),\qquad
 \mathrm{BinarySet}_{\mathrm{phys}}=\bigcap_a\ker\widehat C_a .
\end{equation} \tag{3.60}$$

The final subspace requires specified linear constraint operators. This $2^{|S|}$-dimensional optional construction is not the current two-state native mote space, nor an invented replacement for it. The native $\mathrm{MoteAnnih},\mathrm{MoteAnnih}^\dagger$, their rank-one projector and normalized collapse remain exactly the current construction of Section 2.60. The unresolved White-Core Hamiltonian interface is not supplied by this occupancy scaffold.



<!-- ATLAS-BEGIN AERA-V03-0019 -->
<figure class="atlas-figure" id="figure-3-10" data-atlas-id="AERA-V03-0019">
<img src="../assets/derived/627a0cfb08b917f044425b333a6c80bdb12f2cd2c5a34131ccd9f448e5e506ff.svg" style="width:100%" alt="Eight sites span 256 occupancy patterns" />
<figcaption><strong>Figure 3.10. Eight sites span 256 occupancy patterns.</strong> Eight specified binary sites generate 256 distinct complete occupancy configurations. Columns list every configuration once, ordered by N and then lexicographically. The right-hand binomial counts sum to 256. A site label, its bit, a pattern and an occupant identity remain different objects. If an optional Hilbert basis is chosen, each basis vector labels a whole configuration, giving dimension 256. This conventional scaffold does not replace the supplied two-dimensional native mote space, identify a vacant pattern with every vacuum notion, or impose fermionic anticommutators from the idempotence of bits. Energies, admissibility constraints and matter readout need their separately declared maps. Number-preserving transitions are evaluated in Figure 3.16. <span class="figure-conditions">Conditions: Eight labelled binary sites; all patterns admitted for this combinatorial count; Optional configuration basis only; native mote and matter readout are distinct.</span> <span class="figure-status">Exact finite-configuration example.</span> <a class="figure-section" href="#section-3-25">§3.25</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V03-0019 -->

### 3.26 Normalization and operator carriers {#section-3-26}

Two different forms of normalization must be distinguished. For a nonzero Hilbert vector,

$$\begin{equation}
 N_{\mathrm{vec}}(\psi)=\frac\psi{\|\psi\|},\qquad
 N_{\mathrm{vec}}(a\psi)=\frac a{|a|}N_{\mathrm{vec}}(\psi)
 \quad(a\ne0).
\end{equation} \tag{3.61}$$

This map is nonlinear and undefined at zero; it is not a unitary operator or an unqualified alias for native normalization. Probability weights $w_i\ge0$ with $0<\sum_iw_i<\infty$ can instead be normalized as $p_i=w_i/\sum_jw_j$. Neither procedure determines a missing measurement instrument. A radius-$k$ neighborhood of a set $S$ in a declared directed graph is

$$\begin{equation}
 \operatorname{Expand}_k(S)=\{v:\operatorname{dist}_G(S,v)\le k\}.
\end{equation} \tag{3.62}$$

Edge direction and the allowed edge types determine the distance in this definition. It is distinct from the physical representation expansion $\psi=\sum_nc_n|n\rangle$. An observable algebra must specify its carrier and involution before assigning operators to those records. On compatible domains composition obeys $(O_3\circ O_2)\circ O_1=O_3\circ(O_2\circ O_1)$; an abstract product must separately impose $(a\star b)\star c=a\star(b\star c)$ if associativity is claimed. Neither identity implies commutativity, invertibility, a physical conservation law or the unprovided properties of a particular native product. The actual current proto-product and its associator are given in Section 3.50; the older absence claim is not the current authority. The typed physical pipeline is a state, a declared instrument, its probabilities and conditional states, and then an independently recorded observation; an adjacency between records does not manufacture the instrument. All current proofs use the supplied definitions and their stated assumptions.



<!-- ATLAS-BEGIN AERA-V03-0020 -->
<figure class="atlas-figure" id="figure-3-11" data-atlas-id="AERA-V03-0020">
<img src="../assets/derived/5fb173c5e6b473a98c4e0fd224b4320e78c47a696942688cd2a5f7b7927d60db.svg" style="width:100%" alt="Normalization is a radial map" />
<figcaption><strong>Figure 3.11. Normalization is a radial map.</strong> The real-coordinate slice of a complex Hilbert space shows nonzero vectors mapped radially to unit norm; the origin has no normalized image. Example vectors are (1.5,0.5,0.8),(-0.6,1.2,0.5),(0.2,-0.5,1.6). Multiplication by a nonzero complex scalar retains its phase through N(a ψ)=(a/|a|)N(ψ), so the map is nonlinear. Separately, positive weights (2,3,5) normalize to probabilities (0.2,0.3,0.5). The weight example also realizes equation (3.324). These are different normalization operations, and neither supplies a measurement instrument or the separately typed semantic-invariant contract. The source explicitly distinguishes them from unitary evolution, renormalization and the native Genesis-language Normalize role. <span class="figure-conditions">Conditions: Nonzero Hilbert vectors; nonnegative weights with positive total; Real three-coordinate display slice; source complex-scalar law retained.</span> <span class="figure-status">Calculated vector and measure examples.</span> <a class="figure-section" href="#section-3-26">§3.26</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V03-0020 -->

## 3.27 Helicon contracts: full scoped records and conditional proofs {#section-3-27}

The full exact expressions in Section 3.19 do not identify their source-local carriers by a repeated glyph. The following records retain the other mathematical content of "Helicon Identity and State Space"--"Helicon Interfaces and Open Mathematics" and make several conditional consequences explicit. A formally complete record may still contain an unresolved field. No record or conditional analytic theorem below supplies the missing common physical Helicon realization.

### 3.28 Helicon representations and the scope of proved constructions {#section-3-28}

The Helicon tuple, its one-form representation and its angular configuration live on declared carriers. Their equations may be compared only after the maps between those carriers have been specified. A coherent mode is not thereby a particle, and sharing a symbol does not make two representations identical.

An equation of the form $\mathrm{HelFieldOp}(\mathrm{HelForm}_{\rm form},\mathrm{HelStrength})=\mathrm{HelFieldSrc}$ would require a defined differential operator, source, field domain and boundary conditions. Without them it is a proposed dynamical form, not an additional recovered law. In contrast, the chain from coefficients $\mathrm{HelForm}_i$ to the one-form and then to $d\,\mathrm{HelForm}_{\rm form}$ is defined. Grouping it with resonance or shear inequalities does not derive those dynamical implications.

Two more specific constructions do have proofs: an equitable partition intertwines its graph operator with the quotient operator under the stated partition hypothesis, and the normalized admissibility construction controls its declared sector. They are developed in the Atlas of mathematical structures. Neither theorem identifies every historical Helicon operator with the finite quotient operator; the required operator correspondence and any independent Angular Reduction hypothesis remain local conditions.

### 3.29 A sufficient convergence theorem for the supplied double sum {#section-3-29}

The actual source sum is $\sum_{n,k}\mathrm{ShellWeight}_n\eta_k\langle\nabla\mathrm{ShellDrive}_n,\mathcal R^k\mathrm{IterSeed}\rangle$. For this subsection only, index the admitted modes by $n\in\mathbb N_0$ and use nonnegative powers $k\in\mathbb N_0$. Assume a Hilbert carrier, all indicated vectors in it, a bounded linear $\mathcal R$ with $\|\mathcal R\|\leq r$, and

$$\begin{equation}
 a_n=|\mathrm{ShellWeight}_n|\,\|\nabla\mathrm{ShellDrive}_n\|,\quad
 b_k=|\eta_k|r^k,\quad
 A=\sum_na_n<\infty,\quad B=\sum_kb_k<\infty,
\end{equation} \tag{3.63}$$

where $r^0=1$, including $r=0$. These are sufficient analytic hypotheses, not recovered parameter values or an assigned native pairing. By Cauchy--Schwarz and the operator norm,

$$|\mathrm{ShellWeight}_n\eta_k\langle\nabla\mathrm{ShellDrive}_n,\mathcal R^k\mathrm{IterSeed}\rangle|
       \leq a_nb_k\|\mathrm{IterSeed}\|. \tag{3.64}$$

The nonnegative double majorant sums to $AB\|\mathrm{IterSeed}\|$ by monotone convergence of its rectangular partial sums. Hence the original double series is absolutely convergent. Its Cauchy tails are bounded by the majorant tails, which proves that reordering or iterating the sums gives the same value. For $A_N=\sum_{n\leq N}a_n$, $B_K=\sum_{k\leq K}b_k$, the actual rectangular truncation obeys

$$\begin{equation}
 |\mathrm{HelHiCouple}_{\mathrm{HO}}-\mathrm{HelHiCouple}_{\mathrm{HO}}^{(N,K)}|
 \leq\|\mathrm{IterSeed}\|\bigl[(A-A_N)B+A_N(B-B_K)\bigr].
\end{equation} \tag{3.65}$$

The two terms cover respectively $n>N$ with all $k$, and $n\leq N$ with $k>K$, so no omitted term is lost or counted as a source contribution twice. If the realization does not establish these or other sufficient conditions, the finite source truncation remains finite: the manuscript does not silently declare the infinite physical sum convergent.



<!-- ATLAS-BEGIN AERA-V03-0021 -->
<figure class="atlas-figure" id="figure-3-12" data-atlas-id="AERA-V03-0021">
<img src="../assets/derived/aa5c1d8a1d606b0f18da9fcc6650c7537f121d06a15fb217c0a8c4956691629f.svg" style="width:100%" alt="The double sum has a controlled tail" />
<figcaption><strong>Figure 3.12. The double sum has a controlled tail.</strong> The explicit two-dimensional example uses R=diag(0.6,0.2), IterSeed=(1,1)/√(2), the mode gradient of ShellDrive equal to (1,−1)/√2, ShellWeight<sub>n</sub>=0.6<sup>n</sup> and η<sub>k</sub>=0.5<sup>k</sup>. Its exact sum is [1/(1-0.3)-1/(1-0.1)]/[2(1-0.6)]. The source majorants are a<sub>n</sub>=0.6<sup>n</sup> and b<sub>k</sub>=0.3<sup>k</sup>, with ||IterSeed||=1. The heatmap shows the actual rectangular error, and the right curves compare square truncations against the supplied two-part tail bound. Every plotted error lies below the bound. These chosen weights and the bounded R instantiate sufficient absolute-convergence conditions; they are not recovered native parameters or a universal physical mode-selection rule. <span class="figure-conditions">Conditions: Finite Euclidean Hilbert carrier; bounded R; nonnegative integer iterates; Declared geometrically summable weights and analytic infinite sum.</span> <span class="figure-status">Calculated declared convergence example.</span> <a class="figure-section" href="#section-3-29">§3.29</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V03-0021 -->

### 3.30 Why the contour expression is a projection {#section-3-30}

For a closed operator $L$ with nonempty resolvent, suppose nested positively oriented contours $\gamma_{\mathrm{in}}$ and $\gamma_{\mathrm{out}}$ lie in the resolvent and enclose the same isolated spectral part, with no spectrum between them. The integrals are operator-norm contour integrals of the bounded resolvent $R(z)=(zI-L)^{-1}$. Holomorphic deformation makes their integrals equal to $P$; the resolvent identity gives

$$\begin{equation}
 R(z)R(w)=\frac{R(z)-R(w)}{w-z}.
\end{equation} \tag{3.66}$$

In the double integral for $P^2$, take $z$ on the outer contour and $w$ on the inner. The $R(z)/(w-z)$ term has zero inner integral, because its pole is outside that contour. In the remaining term change the order of integration: $-R(w)/(w-z)=R(w)/(z-w)$, and the outer $z$ integral is $2\pi i R(w)$. Consequently

$$\begin{equation}
 P^2=\frac1{2\pi i}\oint_{\gamma_{\mathrm{in}}}R(w)\,dw=P.
\end{equation} \tag{3.67}$$

Separated compact contours justify the bounded-integrand interchange. This proves idempotence of the source's conditional Riesz construction. It does not prove that $P$ is orthogonal for a nonnormal $L$, that the contour exists for every recovered $\mathrm{HelOp}$, or that it is the descriptive native "pre-quantum projector."



<!-- ATLAS-BEGIN AERA-V03-0022 -->
<figure class="atlas-figure" id="figure-3-13" data-atlas-id="AERA-V03-0022">
<img src="../assets/derived/e871553d32aa144cb187ff7131357a72ca2086adc1d3930ab5a0cd3b493120c3.svg" style="width:100%" alt="A contour can select an oblique projector" />
<figcaption><strong>Figure 3.13. A contour can select an oblique projector.</strong> The declared nonnormal matrix L has rows (0,2,0),(0,1,0),(0,0,3). A positively oriented radius 0.4 contour isolates its eigenvalue 0. Numerical contour integration gives P with first row (1,-2,0) and all other entries zero. P is idempotent but not self-adjoint. In the displayed first-two-coordinate slice, it projects onto the horizontal axis along span(2,1), sending (1,1) to (-1,0). This idempotent fails the self-adjointness test for orthogonality. Normality of the underlying operator would suffice for orthogonality, but an individual projection can be orthogonal even for a nonnormal operator. The isolated contour and operator are explicitly chosen; the example does not identify the construction with every descriptive native projector. <span class="figure-conditions">Conditions: Finite closed operator; contour in resolvent enclosing only eigenvalue 0; Numerical quadrature evaluated on 4096 periodic nodes; declared nonnormal matrix.</span> <span class="figure-status">Calculated nonnormal Riesz-projection example.</span> <a class="figure-section" href="#section-3-30">§3.30</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V03-0022 -->

### 3.31 Angular data, threshold tests and stability {#section-3-31}

AngleHyp groups the angular data and conditions needed to establish the proposed calm limit.

The source proposes a calm limit for a pi-symmetric configuration and active reduction field. The angular data have the following roles in a proposed instance.

$$\begin{equation}
 \begin{aligned}
 \mathrm{AngleHyp}_{\mathrm{AR}}={}&
 (M,\theta,\mathrm{HelAngle},\mathrm{WakeProfile}_{\mathrm{wake}},\mathrm{WakeReduce}_{\mathrm{red}},\\
 &\mathrm{WakeTensor}_k,\mathrm{WakeDiverg}_k,\mathcal B,\mathcal R_{\mathrm{reg}}).
 \end{aligned}
\end{equation} \tag{3.68}$$

Here $\mathcal B$ is boundary/initial data and $\mathcal R_{\mathrm{reg}}$ is a regularity class, not the spectral operator. Neither the tuple nor half-turn symmetry proves the proposed source relation

$$\{\pi\text{-symmetry},\ \mathrm{WakeReduce}_{\mathrm{red}}\text{ active}\}
 \Longleftrightarrow
 \lim_{\theta\to\theta_0}\mathrm{WakeProfile}_{\mathrm{wake}}'(\theta)=0. \tag{3.69}$$

In particular $\pi$-periodicity does not constrain a derivative of a different, unlinked function $\mathrm{WakeProfile}_{\mathrm{wake}}$. Even for a smooth half-turn invariant wake, (1.26c) gives derivative 2 at zero. This defeats a prescribed-angle inference from symmetry alone. To test (3.69) as written requires a definition of activation. A dynamical limit would further require equations linking the fields, initial data and an argument that selects the angle.

Fix the normalization of the resonance pairing and the geometry of the drift norm. With matching dimensions on each side of each inequality, the simultaneous membership test defines the candidate set

$$\begin{equation}
 \mathcal S_{\mathrm{cand}}=
 \{x:\mathrm{HelReson}_{\mathrm{res}}(x)>\eta_{\mathrm{bind}},
                 \ \|\Sigma(x)\|<\epsilon_{\mathrm{shear}}\}.
\end{equation} \tag{3.70}$$

The resonance and antisymmetric drift formulas are defined explicitly in Section 3.22, with their source construction in Section 1.12. No inversion of the inequalities is needed to recover those definitions. The requirements $[\mathrm{HelReson}_{\mathrm{res}}]=[\eta_{\mathrm{bind}}]$ and $[\|\Sigma\|]=[\epsilon_{\mathrm{shear}}]$ do not fix units. An admitted family must additionally satisfy $U_{t,s}:\mathrm{HelStateDom}\to\mathrm{HelStateDom}$, $U_{t,r}U_{r,s}=U_{t,s}$ and $U_{t,s}(\mathcal S_{\mathrm{cand}})\subseteq\mathcal S_{\mathrm{cand}}$. Threshold membership alone proves none of existence, reachability or invariance of that family.

For comparison, the Lyapunov criterion used in "Stability and Propagation" has a precise sufficient local proof. Let a locally Lipschitz finite-dimensional flow have equilibrium $z_*$ and a continuously differentiable positive-definite $V$ on a neighborhood, with $V(z_*)=0$ and $\dot V\leq0$. Choose a closed small ball inside that neighborhood. On its boundary $V$ has a strictly positive minimum $m_\varepsilon$ by compactness and positive definiteness. Continuity at $z_*$ gives a smaller initial ball with $V<m_\varepsilon$. A trajectory cannot first reach the outer boundary: nonincrease would require $V<m_\varepsilon$ there. Remaining in a compact interior region permits continuation of the local flow. This proves local stability, not convergence to $z_*$; a zero vector field with $V=\|z-z_*\|^2$ satisfies the hypotheses and keeps every point fixed. Application to the candidate set requires an actual flow and a Lyapunov function on the domain in question. Trapping a smaller neighborhood alone need not preserve the whole set.



<!-- ATLAS-BEGIN AERA-V03-0023 -->
<figure class="atlas-figure" id="figure-3-14" data-atlas-id="AERA-V03-0023">
<img src="../assets/derived/7e0506a15f5d905e7ed4539f31dc754b1c7d6368fc38f9b78d5dbe92129d30c9.svg" style="width:100%" alt="Symmetry and invariant evolution are separate tests" />
<figcaption><strong>Figure 3.14. Symmetry and invariant evolution are separate tests.</strong> Left: the declared π-periodic HelAngle=cos(2 θ) is paired with the independent G<sub>wake</sub>=sin(2 θ), whose derivative at zero is 2. Periodicity of one function therefore does not impose an unprovided relation on the other; the source activation and coupling hypotheses remain essential. Right: the explicitly chosen linear flow ẋ=-x-y, ẏ=x-y/2 has V=x²+y² and V̇=-2x²-y². Its unit disk is forward invariant, and the four trajectories start at radius 0.88. This is a concrete Lyapunov example of the sufficient local logic, not a selection of the native resonance parameters or invariant evolution. The source weaker condition V̇≤0 alone gives stability, not necessarily attraction. <span class="figure-conditions">Conditions: Independent smooth scalar functions; no assumed native activation relation; Declared stable 2D flow and Euclidean Lyapunov function; time is a display parameter.</span> <span class="figure-status">Calculated conditional angular and flow examples.</span> <a class="figure-section" href="#section-3-31">§3.31</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V03-0023 -->

### 3.32 Compatibility of representations {#section-3-32}

The native continuity-to-Time-Shell and spin-two construction is supplied on the gravitational sector developed earlier. It does not establish a universal map between every historical Helicon representation. A proposed common carrier and evolution must specify its kernel, operator domains and composition law; for a one-parameter evolution, $\mathrm{HelEvol}(t+s)=\mathrm{HelEvol}(t)\mathrm{HelEvol}(s)$ is an actual condition to be proved.

An inverse field classifier also requires a declared invariant carrier and a well-defined label map. Degenerate invariants may correspond to different states, so spectral labels alone need not determine identity. The half-turn projection preserves every even Fourier mode. Its image therefore does not specify a unique mode or a dynamically selected angle. The equitable quotient and normalized admissibility proofs settle their own statements without settling this unrelated identification automatically.

For example, on the full line of real scalar states, multiplication by one plus elapsed time defines a map for every nonnegative duration and is the identity initially. Two steps of duration one multiply the state by four. A single step of duration two multiplies it by three. Compatibility of domains and identity at zero thus do not imply the composition law.

## 3.33 The complete Time-Shell quantum compatibility contract {#section-3-33}

The classical Time-Shell realization uses its supplied domain. Section 1.42 distinguishes the adopted native spin-two sector from the derived readable helicities. Historical "Projection and Intertwining Requirements"--"Quantum-Field Handoff" ask a different question: whether an entire admitted upstream evolution is represented by a specified quantum evolution. Their target equation remains $\mathrm{BridgeProj}\,\mathrm{OrgEvol}=\mathrm{QuantumEvol}\,\mathrm{BridgeProj}$. The following fills the exposition of that question without presenting a conditional operator theorem as an already supplied native instance.

### 3.34 All operands of the proposed morphism {#section-3-34}

The first two entries identify the domains of the two evolutions. The next two specify the inputs and target of the Time Shell projection. The types of both evolutions, the intended sense of equality and a proof that the two routes agree are separate requirements.

IntertwineData specifies the domains, projection and evolutions needed to compare the two orders of action. EvolType constrains the types of the evolution operators.

The exact required record from "Projection and Intertwining Requirements" (source §46.14) is

$$\begin{equation}
 \begin{aligned}
 \mathrm{IntertwineData}_{46}=\{&\mathcal D_{\mathrm{PO}},\mathcal D_{\mathrm{QM}},
       \operatorname{Dom}\,\mathrm{BridgeProj},
       \operatorname{Cod}\,\mathrm{BridgeProj},\\
     &\operatorname{EvolType}\,\mathrm{OrgEvol},
       \operatorname{EvolType}\,\mathrm{QuantumEvol},
       \mathrm{Equality\,Sense},\mathrm{Intertwining\,Proof}\}.
 \end{aligned}
\end{equation} \tag{3.71}$$

An admissibility predicate must identify the actual domain, so that $\Psi\in\mathrm{BridgeDom}$ implies $\mathrm{BridgeProj}(\Psi)$ is defined. Persistence, chirality, inheritance and boundary readability are relevant candidate conditions, not a proved sufficient conjunction merely because they appear in an address graph. The record must also state regularity, gauge behavior, normalization, stability and the physical state class. A pointwise equality of vectors, a weak identity and equality modulo gauge are different claims.

HandoffReqs lists the requirements on a handoff into quantum field theory. PassAdm asks when the input is admitted and PassUnique whether the handoff is unique. PassProof calls for a proof that the map meets its stated requirements.

For the separate map into the QFT input class, the historical requirement is

$$\begin{equation}
 \begin{aligned}
 \mathrm{HandoffReqs}_{47}=\{&
 \operatorname{Dom}\,\mathrm{ShellToQ},
 \operatorname{Cod}\,\mathrm{ShellToQ},\\
 &\mathrm{PassAdm},\mathrm{Bundle\,Assembly},\\
 &\mathrm{Inheritance\,Compatibility},\mathrm{PassUnique},\mathrm{PassProof}\}.
 \end{aligned}
\end{equation} \tag{3.72}$$

The exact supplied ten-component object does not by itself fill these map fields. In particular, the proposed inheritance test is

$$\begin{equation}
 \mathrm{ShellToQ}(I\xi)
       \sim I_Q\bigl(\mathrm{ShellToQ}(\xi)\bigr).
\end{equation} \tag{3.73}$$

Both inheritance operations and the relation $\sim$ must be defined before the two sides can be compared. This is not automatically the equality $\mathrm{TimeProj} I=C\mathrm{TimeProj}$ that is already supplied inside the structured-time bundle. Likewise an observer restriction $\rho_o:Q\to Q_o$ needs a carrier and a statement of what information or observables it preserves.

Here $\mathrm{TimeField}_{\mathrm{QFT}}$ denotes the handoff of (3.11). The restriction to admitted inputs matters for the image statement.

For an admitted subset of the pipeline's declared input domain, the closure requirement is

$$\begin{equation}
 \mathrm{TimeField}_{\mathrm{QFT}}(D_{\mathrm{adm}})
                    \subseteq\mathrm{FieldClass}_{\mathrm{field}}.
\end{equation} \tag{3.74}$$

Here $D_{\mathrm{adm}}$ denotes that input subset; this notation does not repair the separate source ambiguity of calling the map on the entire manifold object rather than an element of its stated domain. Closure under repeated drift requires an actual admitted drift map and invariance proof. ER connectivity and a record called echo do not supply those missing data.

### 3.35 A sufficient intertwining theorem with an explicit error bound {#section-3-35}

Consider a specified Hilbert realization with bounded self-adjoint generators $H_{\mathrm{PO}}$ and $H_{\mathrm{QM}}$, a bounded linear comparison $T:\mathcal H_{\mathrm{PO}}\to\mathcal H_{\mathrm{QM}}$, and the same physical time and energy normalization. Put

$$\begin{equation}
 U_j(t)=\exp(-itH_j/\hbar),\qquad
 H_{\mathrm{QM}}T=TH_{\mathrm{PO}}.
\end{equation} \tag{3.75}$$

Then $H_{\mathrm{QM}}^nT=TH_{\mathrm{PO}}^n$ for every nonnegative integer $n$: the base case is $T=T$, and multiplying the induction hypothesis by the compatible generators proves the next case. The exponential series converge in operator norm. Multiplying their partial sums by $T$ and passing to the limit therefore proves

$$\begin{equation}
 U_{\mathrm{QM}}(t)T=TU_{\mathrm{PO}}(t)
 \quad\text{for all real }t.
\end{equation} \tag{3.76}$$

Conversely, differentiating this identity at $t=0$ in operator norm gives the generator relation. Thus in this bounded setting the two statements are equivalent, with all operators and their carriers supplied.

There is also a controlled approximate test. Let $D=H_{\mathrm{QM}}T-TH_{\mathrm{PO}}$ and for $t\geq0$ define $F(s)=U_{\mathrm{QM}}(t-s)TU_{\mathrm{PO}}(s)$ on $0\leq s\leq t$. Differentiating gives $F'(s)=(i/\hbar)U_{\mathrm{QM}}(t-s)D U_{\mathrm{PO}}(s)$. The fundamental theorem of calculus yields

$$\begin{equation}
 \begin{aligned}
 TU_{\mathrm{PO}}(t)-U_{\mathrm{QM}}(t)T
    &=\frac{i}{\hbar}\int_0^t
        U_{\mathrm{QM}}(t-s)D U_{\mathrm{PO}}(s)\,ds,\\
 \|TU_{\mathrm{PO}}(t)-U_{\mathrm{QM}}(t)T\|
    &\leq\frac{|t|}{\hbar}\|D\|.
 \end{aligned}
\end{equation} \tag{3.77}$$

Unitarity bounds both propagator norms by one; reversing the integration interval proves the same estimate for negative $t$. The bound has the comparison operator's units because $D$ has energy times those units.

If additionally $T^*T=I$, the represented image is closed and the norm-preserving transduction result applies. Neither generator intertwining nor a graph edge alone implies $T^*T=I$. For unbounded generators, domains and an appropriate invariant core or spectral intertwining theorem must be established; the norm-series proof above does not apply unchanged. The current source has not uniquely supplied this entire general quantum instance. This theorem gives a sufficient test and an error estimate, not a false closure of that source question.



<!-- ATLAS-BEGIN AERA-V03-0026 -->
<figure class="atlas-figure" id="figure-3-15" data-atlas-id="AERA-V03-0026">
<img src="../assets/derived/5866641e5fb50fe0be2d72775de9f809391032321b1f588fa8f5e26aad71cb95.svg" style="width:100%" alt="Generator mismatch bounds evolution error" />
<figcaption><strong>Figure 3.15. Generator mismatch bounds evolution error.</strong> The declared $\mathbb{C}^2$ example sets ℏ=1, T=I, $H_0=\sigma_z$ and $H_1=\sigma_z+0.16\,\sigma_x$. Starting at |+x⟩, the Bloch trajectories show the two unitary evolutions; the right panel evaluates their operator-norm discrepancy and the source bound |t| ||D||, with $D=H_1T-TH_0$. All plotted values obey that bound. Exact generator intertwining would make the discrepancy zero. The theorem requires bounded self-adjoint generators and matched time and energy conventions; an isometry condition on T is an additional property, here satisfied because T=I. The chosen qubit model does not construct the manuscript’s general native Time-Shell morphism or establish its broader admissibility and inheritance conditions. <span class="figure-conditions">Conditions: Finite $\mathbb{C}^2$ carrier; bounded self-adjoint generators; T=I and ℏ=1; Declared mismatch 0.16; matched dimensionless time parameter.</span> <span class="figure-status">Calculated bounded intertwining example.</span> <a class="figure-section" href="#section-3-35">§3.35</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V03-0026 -->

## 3.36 Occupancy transition identities and the native-mote boundary {#section-3-36}

The finite occupancy scaffold already distinguishes sites, occupant identities, bits, configurations and matter realization. Its transition kernel can be used as a genuine operator on functions on the finite configuration set:

$$\begin{equation}
 (Kf)(o)=\sum_{o'}K(o,o')f(o'),
 \qquad K1=1.
\end{equation} \tag{3.78}$$

Nonnegative entries imply $f\geq0\Rightarrow Kf\geq0$, and the row sum implies $\|Kf\|_\infty\leq\|f\|_\infty$. If a positive transition preserves $N[o]$, then

$$\begin{equation}
 (KN)(o)=\sum_{o'}K(o,o')N[o']=N[o],
 \qquad K^rN=N\quad(r\in\mathbb N_0).
\end{equation} \tag{3.79}$$

The final identity follows by induction. A probability row vector evolves by $p_{r+1}=p_rK$, remains nonnegative and normalized, and has $p_rN=p_0N$. This is both a pathwise permitted-transition condition and its expectation consequence. An arbitrary row-stochastic kernel conserves total probability but need not conserve $N$.

For a nonempty finite region, the coarse statistic $\rho_R=|R|^{-1}\sum_{s\in R}o(s)$ lies between zero and one, because each summand does. It is generally not injective: on two sites the configurations $(1,0)$ and $(0,1)$ both give $\rho_R=1/2$. Consequently an inverse matter or identity reconstruction cannot be inferred from that statistic. A realization map and retained observables are still required by the source's contract.

The historical open list "Motes, Occupancy, and Organized Matter" (source §68.20) is not treated as a current statement that the native mote is undefined. Current COMPLETE explicitly gives $\mathcal H_{\mathrm{mote}}=\operatorname{span}\{|+\rangle,|-\rangle\}$ with an orthonormal basis, the vacuum condition $\hat N|\mathrm{VacState}\rangle=0$, and the native creation/annihilation maps (§14, lines 1349–1406 in the embedded r01 provenance file <code>current_authorized_mathematics.md</code>, corresponding to §14, lines 1372–1437 in <code>GR_QMO_CURRENT_r04a.md</code>). Their verified composition and normalized collapse are reconstructed in Section 2.60. The conventional all-zero occupancy pattern is not thereby identical with every vacuum notion, and the optional $2^{|S|}$-dimensional occupancy Hilbert space is not substituted for that two-dimensional native realization. Unprovided many-site transitions, complement/layer maps, matter readout, stability and empirical instance data remain individually qualified.



<!-- ATLAS-BEGIN AERA-V03-0027 -->
<figure class="atlas-figure" id="figure-3-16" data-atlas-id="AERA-V03-0027">
<img src="../assets/derived/abf7b1d06f6915c0b8c455872d29969c917f8cecc4fce516f67621c8405d16d6.svg" style="width:100%" alt="Conserving transitions stay within number sectors" />
<figcaption><strong>Figure 3.16. Conserving transitions stay within number sectors.</strong> For three binary sites, the eight configuration vectors are drawn as cube vertices, colored by total occupancy N. The kernel is 0.6 times identity plus 0.4 times the permutation that cyclically rotates the three site bits. It is row-stochastic and has transitions only within equal-N sectors. The heatmap uses configurations ordered by N. Thus K1=1 and KN=N; a row probability evolves as pK with both its normalization and expected occupied-site number preserved. The cube coordinates encode bits, not physical positions. Coarse density still loses information: 100 and 010 both have density 1/3. This explicit conventional transition model does not define unprovided native many-site dynamics or replace the native mote operators. <span class="figure-conditions">Conditions: Three labelled binary sites; declared cyclic permutation and self-loop probabilities; Configuration geometry is a combinatorial display, not physical space.</span> <span class="figure-status">Calculated finite stochastic example.</span> <a class="figure-section" href="#section-3-36">§3.36</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V03-0027 -->

## 3.37 Hilbert states, operators and probability {#section-3-37}

The following conventional constructions are specified realizations, not identifications of every native bundle or continuation operator. Let $\mathcal H_q$ be a complete complex inner-product space, with inner product conjugate-linear in its first slot. A nonzero vector represents the same pure state as any nonzero complex multiple; on the unit sphere the remaining equivalence is multiplication by $e^{i\alpha}$. Thus pure-state rays belong to the projective Hilbert space, which is not automatically the quotient target $M=\partial\Xi/G_\Pi$.

For an operator $A:D(A)\subset\mathcal H_q\to\mathcal H_q$, assume linearity and a dense domain. The domain is part of the object. The adjoint satisfies

$$\begin{equation}
 \langle u,Av\rangle=\langle A^\dagger u,v\rangle
 \quad(v\in D(A),\ u\in D(A^\dagger)).
\end{equation} \tag{3.80}$$

Symmetry on a dense domain need not imply equality with the adjoint domain. A self-adjoint observable has a projection-valued spectral measure,

$$\begin{equation}
 A=\int_{\sigma(A)}\lambda\,dE_A(\lambda),\qquad
 \Pr(A\in\Delta\mid\rho)=\operatorname{Tr}(\rho E_A(\Delta)).
\end{equation} \tag{3.81}$$

For an unbounded $A$, a finite expectation requires absolute integrability of the spectral variable against the state probability measure in (3.81). For the operator product trace in (3.82), assume in addition that the product has a trace-class extension. The finite-fiber sums proved above are a special case, not a proof of these operator-domain properties for arbitrary field observables.

With that convention the density operator and the trace formula satisfy

$$\begin{equation}
 \rho\geq0,\qquad \rho\text{ trace class},\qquad
 \operatorname{Tr}\rho=1,\qquad
 \langle A\rangle_\rho=\operatorname{Tr}(\rho A).
\end{equation} \tag{3.82}$$

An ensemble gives $\rho=\sum_i p_i|u_i\rangle\langle u_i|$ with $p_i\geq0$, $\sum_i p_i=1$ and $\|u_i\|=1$. Positivity follows from $\langle v,\rho v\rangle=\sum_i p_i|\langle u_i,v\rangle|^2$; normalization follows by tracing each rank-one projection. The ensemble is not unique. In a two-dimensional space,

$$\begin{equation}
 \tfrac12I=\tfrac12|0\rangle\langle0|+\tfrac12|1\rangle\langle1|
          =\tfrac12|+\rangle\langle+|+\tfrac12|-\rangle\langle-|,
 \quad |\pm\rangle=(|0\rangle\pm|1\rangle)/\sqrt2.
\end{equation} \tag{3.83}$$

All expectations depend on $\rho$, not on choosing one decomposition. Consequently a readable density operator does not identify a unique native history unless additional observable or provenance data are supplied.



<!-- ATLAS-BEGIN AERA-V03-0067 -->
<figure class="atlas-figure" id="figure-3-17" data-atlas-id="AERA-V03-0067">
<img src="../assets/derived/bd3820f2e3bb96893f6d2ee00316f39515ac02734d0891022648e2841f98f635.svg" style="width:95%" alt="Different ensembles can give the same state" />
<figcaption><strong>Figure 3.17. Different ensembles can give the same state.</strong> This evaluates the manuscript&#x27;s exact qubit identity $I/2=(|0\rangle\langle0|+|1\rangle\langle1|)/2$ $=(|+\rangle\langle+|+|-\rangle\langle-|)/2$. The two diameters join different pairs of pure states, yet both equal-weight mixtures reach the same Bloch-ball center and the same density matrix. Since every expectation is Tr(ρ A), no observable of this density operator distinguishes the selected decomposition. The figure does not assign one ensemble to a unique native history or describe every mixed state as classical ignorance; reduced states also arise after access to part of a specified composite system is discarded. <span class="figure-conditions">Conditions: Orthonormal qubit basis; $|\pm\rangle=(|0\rangle\pm|1\rangle)/\sqrt 2$; Equal weights; conventional Bloch-ball representation only.</span> <span class="figure-status">Evaluated source mixed-state identity.</span> <a class="figure-section" href="#section-3-37">§3.37</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V03-0067 -->

### 3.38 Partial trace and completely positive channels {#section-3-38}

Given a specified tensor factorization $\mathcal H_A\otimes\mathcal H_B$ and an orthonormal basis $\{|b\rangle\}$,

$$\begin{equation}
 \rho_A=\operatorname{Tr}_B\rho_{AB}
       =\sum_b (I_A\otimes\langle b|)\rho_{AB}(I_A\otimes|b\rangle).
\end{equation} \tag{3.84}$$

For a bounded operator $X$ on $A$, inserting the basis into the trace gives $\operatorname{Tr}(\rho_A X)=
\operatorname{Tr}(\rho_{AB}(X\otimes I_B))$. This identity makes the definition independent of the chosen basis. Each summand is positive, and the full trace is preserved. These facts require the factorization; an abstract boundary projection is not a partial trace by its name.

For a finite-dimensional realization, a channel has Kraus form

$$\begin{equation}
 \mathcal E(\rho)=\sum_a K_a\rho K_a^\dagger,\qquad
 \sum_a K_a^\dagger K_a=I.
\end{equation} \tag{3.85}$$

To verify complete positivity, extend by an arbitrary ancillary identity: $(\mathcal E\otimes\operatorname{id})(X)=
\sum_a(K_a\otimes I)X(K_a^\dagger\otimes I)\geq0$ for positive $X$. Cyclicity of trace and the normalization prove trace preservation. Infinite-dimensional versions require convergence and continuity hypotheses. A unitary channel has one unitary Kraus operator. Irreversible reduction, unitary evolution and a map whose output is not yet a quantum state are different constructions.

Exact recovery on a specified code means that a channel $\mathcal R$ exists with $(\mathcal R\circ\mathcal E)(\rho)=\rho$ for all admitted code states. This is physical channel recovery. Retrieval of a lost provenance record, dependency expansion and a software alias operation do not satisfy it merely because they are called recovery operations.

### 3.39 Measurements, records and distinguishability {#section-3-39}

A positive-operator-valued measure on an outcome sigma-algebra has $E(X)\geq0$, countable additivity in the appropriate operator topology, and $E(\Omega_{\mathrm{out}})=I$. Its probability is

$$\begin{equation}
 p(X\mid\rho)=\operatorname{Tr}(\rho E(X)).
\end{equation} \tag{3.86}$$

The suffix on the outcome space separates it from native chirality space. Positivity gives nonnegative probabilities and normalization gives total probability one. A projection-valued measurement additionally has orthogonal idempotent effects. A general POVM does not determine a unique state update. For an instrument with completely positive maps $\mathcal I_i$ whose sum is trace preserving,

$$\begin{equation}
 p_i=\operatorname{Tr}\mathcal I_i(\rho),\qquad
 \rho_i=\frac{\mathcal I_i(\rho)}{p_i}\quad(p_i>0).
\end{equation} \tag{3.87}$$

The denominator is indispensable. The zero-probability branch does not define a normalized conditional state.

A unitary premeasurement can give

$$\begin{equation}
 |\psi\rangle|A_0\rangle\longmapsto
             \sum_i c_i|s_i\rangle|A_i\rangle.
\end{equation} \tag{3.88}$$

If an environment is correlated with these branches, the corresponding off-diagonal reduced terms acquire overlaps $\langle E_j|E_i\rangle$. Small overlaps suppress interference in the specified record basis. This calculation does not choose a unique realized outcome or a pointer basis without an interaction model. A quantum-to-classical record channel is

$$\begin{equation}
 \mathcal M(\rho)=\sum_i\operatorname{Tr}(\rho E_i)|i\rangle\langle i|.
\end{equation} \tag{3.89}$$

The labels $i$ denote distinguishable records; a later mathematical addressing operation on those records is not another physical collapse process.

For finite-dimensional states, define $D(\rho,\sigma)=\tfrac12\|\rho-\sigma\|_1$. With equal priors and an effect $0\leq E\leq I$ deciding the first state, the success probability is

$$p_{\mathrm{succ}}(E)=\tfrac12\operatorname{Tr}(\rho E)
       +\tfrac12\operatorname{Tr}(\sigma(I-E))
       =\tfrac12+\tfrac12\operatorname{Tr}(E(\rho-\sigma)). \tag{3.90}$$

The Hermitian trace-zero difference has positive and negative parts of equal trace $\|\rho-\sigma\|_1/2$. Projecting onto its positive spectral space maximizes the last trace, and hence

$$\begin{equation}
 p_{\mathrm{succ}}^{\max}=\tfrac12(1+D(\rho,\sigma)).
\end{equation} \tag{3.91}$$

Identical output states carry no distinguishable label under that channel. For a specified tensor product and a density operator with finite joint and marginal entropies, use the same logarithm base throughout and set $0\log 0=0$. Then

$$\begin{equation}
 S(\rho)=-\operatorname{Tr}(\rho\log\rho),\qquad
 I(A:B)=S(\rho_A)+S(\rho_B)-S(\rho_{AB}).
\end{equation} \tag{3.92}$$

For trace-class states on this tensor product, define mutual information by quantum relative entropy $I(A:B)=D(\rho_{AB}\Vert\rho_A\otimes\rho_B)$, allowing infinity. Here $D$ with a double bar denotes relative entropy as in §3.71, distinct from the trace distance in (3.91). On the finite-entropy domain the logarithm of the product on its support splits into the two marginal logarithms acting on their respective factors. Taking expectations by (3.84) gives (3.92). Outside that domain use the extended relative entropy directly, without subtracting infinite quantities. These information quantities do not assign semantic meaning to a record. Their physical units are dimensionless here; thermodynamic entropy includes $k_B$.



<!-- ATLAS-BEGIN AERA-V03-0029 -->
<figure class="atlas-figure" id="figure-3-18" data-atlas-id="AERA-V03-0029">
<img src="../assets/derived/3aa1f585bec0a46bf2b6a754aecc097a1b91cb5cc804a09b1e8283d556cb72da.svg" style="width:100%" alt="Distinguishability fixes the best binary decision" />
<figcaption><strong>Figure 3.18. Distinguishability fixes the best binary decision.</strong> The explicit equal-prior pair is ρ=|0⟩⟨0| and σ=|v⟩⟨v| with v=(cos(1.1/2),sin(1.1/2)). The teal Bloch direction is the positive spectral effect of ρ-σ. For two pure qubit states separated by angle θ, the trace distance is sin(θ/2), so the best success probability is (1+sin(θ/2))/2. The selected point and the continuous comparison curve evaluate the source variational decision rule. Identical outputs give chance-level success, while orthogonal states give unit success. POVM probabilities alone do not determine a unique state-update instrument. The figure concerns operational distinguishability of the specified output states, not a semantic label or a unique reconstructed native history. <span class="figure-conditions">Conditions: Two normalized pure qubits with equal prior probabilities; Declared separation 1.1 radians; optimal binary effect supplied by spectral projection.</span> <span class="figure-status">Calculated finite-state discrimination example.</span> <a class="figure-section" href="#section-3-39">§3.39</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V03-0029 -->

## 3.40 Quantized modes and operator dynamics {#section-3-40}

For a one-particle Hilbert space $\mathfrak h$, the chosen bosonic or fermionic Fock representation is

$$\begin{equation}
 \mathcal F_+(\mathfrak h)=\bigoplus_{n\geq0}
                  \operatorname{Sym}^n\mathfrak h,\qquad
 \mathcal F_-(\mathfrak h)=\bigoplus_{n\geq0}\wedge^n\mathfrak h.
\end{equation} \tag{3.93}$$

The zero-particle sector is $\mathbb C|0\rangle$. The space $\mathcal F_+$ is not the residue-bundle total space $F$. A Fock realization need not be preferred or sufficient on a general interacting or curved background.

On the finite-particle domain, the bosonic relations are

$$\begin{equation}
 [a_r,a_s^\dagger]=\delta_{rs},\qquad
 [a_r,a_s]=[a_r^\dagger,a_s^\dagger]=0,
\end{equation} \tag{3.94}$$

and $N_r=a_r^\dagger a_r$ obeys

$$\begin{equation}
 [N_r,a_r^\dagger]=a_r^\dagger,\qquad [N_r,a_r]=-a_r.
\end{equation} \tag{3.95}$$

The first follows from $[AB,C]=A[B,C]+[A,C]B$, and the second is its adjoint relation on the common domain. With a normalized vacuum annihilated by $a$, the states $(a^\dagger)^n|0\rangle/\sqrt{n!}$ have $N|n\rangle=n|n\rangle$. Moving $a$ through $n$ factors of $a^\dagger$ gives $a|0\rangle=0,\quad a|n\rangle=\sqrt n|n-1\rangle\ (n\ge1)$ and $a^\dagger|n\rangle=\sqrt{n+1}|n+1\rangle$.

Fermionic modes instead satisfy

$$\begin{equation}
 \{b_r,b_s^\dagger\}=\delta_{rs},\qquad
 \{b_r,b_s\}=\{b_r^\dagger,b_s^\dagger\}=0.
\end{equation} \tag{3.96}$$

Thus $(b_r^\dagger)^2=0$ and each occupation is zero or one. In the ordered occupation basis let n be the list of occupations and let e with index r be the unit vector for slot r. Then

$$b_r|n\rangle=
\begin{cases}
0,&n_r=0,\\
(-1)^{\sum_{s<r}n_s}|n-e_r\rangle,&n_r=1.
\end{cases} \tag{3.97}$$

The sign is obtained by anticommuting $b_r$ through the earlier occupied creation factors. Parity-even bilinears such as $b_r^\dagger b_s$ belong to the ordinary observable sector; odd fields change fermion parity. These algebras are not assigned to the native Genesis creation/annihilation maps by their names. The corrected native rank-one composition and its two-dimensional domain remain exactly as developed in the unified-gravity treatment.

For a time-independent self-adjoint Hamiltonian $\widehat H$,

$$\begin{equation}
 U(t)=e^{-i\widehat Ht/\hbar},\qquad
 A_H(t)=U(t)^\dagger A_S(t)U(t).
\end{equation} \tag{3.98}$$

Differentiation on a suitable invariant domain gives

$$\begin{equation}
 \frac{dA_H}{dt}=\frac{i}{\hbar}[\widehat H,A_H]
                    +U^\dagger\frac{\partial A_S}{\partial t}U.
\end{equation} \tag{3.99}$$

For an observable without explicit time dependence, a vanishing commutator therefore implies conservation. A native continuation map is not identified with this unitary group without a source-backed representation and clock.



<!-- ATLAS-BEGIN AERA-V03-0094 -->
<figure class="atlas-figure" id="figure-3-19" data-atlas-id="AERA-V03-0094">
<img src="../assets/derived/3bde5130d7d72067e2a970f618b079dfd742fbff5d193202be4863c711329e61.svg" style="width:100%" alt="Fermionic ordering fixes the occupation signs" />
<figcaption><strong>Figure 3.19. Fermionic ordering fixes the occupation signs.</strong> The ordered two-mode basis is $|n_1\,n_2\rangle=(b_1^\dagger)^{n_1}(b_2^\dagger)^{n_2}|0\rangle$. Its annihilation matrices obey all canonical anticommutation relations, and each creation operator squares to zero. In particular $b_2^\dagger|10\rangle=-|11\rangle$, whereas $b_1^\dagger|01\rangle=|11\rangle$; the sign comes from the fixed ordering. The color distinguishes even and odd fermion parity. Ordinary even bilinears such as $b_1^\dagger b_2$ commute with parity, while an individual odd mode operator changes it. This is a finite conventional fermionic Fock representation. The source native Genesis annihilation map instead acts on its own mote-to-vacuum carriers and has a rank-one composition; it is not identified with these CAR matrices. <span class="figure-conditions">Conditions: Two ordered fermionic modes; basis order 00,10,01,11; Matrix columns denote input basis vectors; changing the basis convention changes individual sign placements consistently.</span> <span class="figure-status">Exact finite CAR representation.</span> <a class="figure-section" href="#section-3-40">§3.40</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V03-0094 -->

## 3.41 Local actions, boundary terms and conservation {#section-3-41}

For specified tensor or scalar field components $\phi^A$ and a fixed background, a first-derivative local action is

$$\begin{equation}
 S[\phi]=\int_M\sqrt{|g|}\,
      \mathcal L(\phi^A,\nabla_\mu\phi^A,g)\,d^dx.
\end{equation} \tag{3.100}$$

Write $P_A^\mu=\partial\mathcal L/\partial(\nabla_\mu\phi^A)$. Variation and the product rule give

$$\begin{equation}
 \delta S=\int_M\sqrt{|g|}\,
 \left[\left(\frac{\partial\mathcal L}{\partial\phi^A}
                 -\nabla_\mu P_A^\mu\right)\delta\phi^A
              +\nabla_\mu(P_A^\mu\delta\phi^A)\right]d^dx.
\end{equation} \tag{3.101}$$

With compactly supported variations, or boundary data and boundary action that cancel the surface term, the field equation is the vanishing of the coefficient of each independent $\delta\phi^A$. Higher derivatives, constraints and nonlocal actions require their corresponding variation rules. In a selected time chart the canonical momentum is $\pi_A=\partial\mathcal L/\partial(\partial_0\phi^A)$ for the chosen Lagrangian-density convention; density factors must be kept if they are included in the canonical Lagrangian.

If $\delta\phi^A=\epsilon\Delta\phi^A$ and the action-density variation is a divergence $\epsilon\nabla_\mu K^\mu$, subtracting the first-variation identity proves the on-shell Noether current

$$\begin{equation}
 j^\mu=P_A^\mu\Delta\phi^A-K^\mu,\qquad
 \nabla_\mu j^\mu=0.
\end{equation} \tag{3.102}$$

Integration over the region between Cauchy surfaces gives

$$\begin{equation}
 Q_{\mathrm{Noether}}=\int_\Sigma d\Sigma_\mu j^\mu,
 \qquad Q_{\mathrm{Noether}}(t_2)-Q_{\mathrm{Noether}}(t_1)
       =-\int_{\mathrm{side}}d\Sigma_\mu j^\mu.
\end{equation} \tag{3.103}$$

Conservation of the charge therefore includes the side-flux condition. For a bounded self-adjoint generator and a bounded observable, in the dimensionless convention $U(\alpha)=e^{-i\alpha\widehat Q}$, the induced observable change $U^\dagger A U-A=i\alpha[\widehat Q,A]+O(\alpha^2)$ follows in operator norm by multiplying the exponential series. For unbounded generators the same expansion on a vector requires additional domain and remainder control, for example a common invariant domain on which the product rule applies and the conjugated observable is twice continuously differentiable on each vector near zero. An energy-valued generator uses the corresponding $\hbar$ and parameter units.

The metric source is $T_{\mu\nu}=-2\delta S_m/(
\sqrt{|g|}\,\delta g^{\mu\nu})$. Diffeomorphism invariance and the matter equations give its covariant conservation with the declared boundary data. Interacting components may exchange source terms even when the complete tensor is conserved, as proved in the unified-gravity treatment. A total variational problem may require $S_{\mathrm{bulk}}+S_{\mathrm{boundary}}$; this does not identify a historical object named shell action with a boundary term or with the Time Shell.



<!-- ATLAS-BEGIN AERA-V03-0031 -->
<figure class="atlas-figure" id="figure-3-20" data-atlas-id="AERA-V03-0031">
<img src="../assets/derived/34c3354f125111b459cf30da4bff9acac76328e416edb032c85d3b3fd4dda7c9.svg" style="width:100%" alt="Conservation includes the boundary flux" />
<figcaption><strong>Figure 3.20. Conservation includes the boundary flux.</strong> A declared 1+1-dimensional free massless scalar pulse, φ(t,x)=exp[-(x-t)<sup>2</sup>/(2 σ<sup>2</sup>)], solves the flat wave equation in c=1 units. With σ=1 and L=2.5, its energy density and energy flux are u=j=[f′(x-t)]<sup>2</sup>. Integrating over [-L,L] gives the plotted energy; its change equals the negative net outward flux. The entire decaying pulse has conserved energy, while this finite region exchanges energy through its sides. The source variation separates the Euler-Lagrange term from a surface term, and its Noether identity requires the field equations and declared boundary data. Bulk, boundary and an independently named Time Shell are not identified by this illustration. The same scope applies to complete stress-energy conservation and action-based generators. <span class="figure-conditions">Conditions: Declared flat massless scalar solution, per unit transverse area; c=1, σ=1, L=2.5; Spatial decay controls global flux; a finite region retains its side-flux term.</span> <span class="figure-status">Exact scalar solution / finite-region flux.</span> <a class="figure-section" href="#section-3-41">§3.41</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V03-0031 -->

## 3.42 A complete conventional scalar realization {#section-3-42}

Choose a real scalar field on a Lorentzian spacetime of signature $(-+++)$, and set $c=\hbar=1$ in this realization. The supplied conventional action is

$$\begin{equation}
 S_\phi=\int\sqrt{-g}\,
       \left[-\tfrac12g^{\mu\nu}\partial_\mu\phi\partial_\nu\phi
                     -V(\phi)\right]d^4x.
\end{equation} \tag{3.104}$$

At fixed metric its variation is

$$\delta S_\phi=\int\sqrt{-g}
   [-\nabla^\mu\phi\,\nabla_\mu\delta\phi-V'(\phi)\delta\phi]\,d^4x. \tag{3.105}$$

Integrating the first term by parts under the stated boundary conditions gives

$$\begin{equation}
 \Box_g\phi-V'(\phi)=0,
 \qquad
 V(\phi)=\tfrac12m^2\phi^2+\frac{\lambda_3}{3!}\phi^3
                              +\frac{\lambda_4}{4!}\phi^4+\cdots.
\end{equation} \tag{3.106}$$

Metric variation gives

$$\begin{equation}
 T^{(\phi)}_{\mu\nu}=\partial_\mu\phi\partial_\nu\phi
       -g_{\mu\nu}\left[\tfrac12(\nabla\phi)^2+V(\phi)\right],
 \quad
 \nabla^\mu T^{(\phi)}_{\mu\nu}
       =(\Box_g\phi-V'(\phi))\partial_\nu\phi.
\end{equation} \tag{3.107}$$

The divergence identity follows by the product rule, metric compatibility and commuting second derivatives of the scalar. It vanishes on the displayed equation, not for an arbitrary off-shell field.

For the free flat equation $(-\partial_t^2+\nabla^2-m^2)\phi=0$, the positive-frequency modes $e^{-i\omega t+i\mathbf k\cdot\mathbf x}$ obey $\omega_{\mathbf k}^2=|\mathbf k|^2+m^2$. A chosen Fock representation is

$$\begin{equation}
 \widehat\phi(t,\mathbf x)=
 \int\frac{d^3\mathbf k}{(2\pi)^3\sqrt{2\omega_{\mathbf k}}}
 \left[a_{\mathbf k}e^{-i\omega_{\mathbf k}t+i\mathbf k\cdot\mathbf x}
       +a_{\mathbf k}^\dagger e^{i\omega_{\mathbf k}t-i\mathbf k\cdot\mathbf x}\right].
\end{equation} \tag{3.108}$$

With $[a_{\mathbf k},a_{\mathbf q}^\dagger]=(2\pi)^3
\delta^3(\mathbf k-\mathbf q)$ and conjugate momentum $\widehat\pi=\partial_t\widehat\phi$, the two cross terms give $[\widehat\phi(t,\mathbf x),\widehat\pi(t,\mathbf y)]
=i\delta^3(\mathbf x-\mathbf y)$; the field--field and momentum--momentum commutators cancel at equal time. Restoring units restores the factor $\hbar$. These are operator-valued distributions, interpreted after smearing on a common domain. A general time-dependent geometry need not select these modes or this vacuum.

For $L=\Box_g-m^2$, a selected Green function solves

$$\begin{equation}
 L_xG(x,y)=\frac{\delta^{(4)}(x-y)}{\sqrt{|g(x)|}},\qquad
 \phi(x)=\phi_{\mathrm{hom}}(x)
       +\int\sqrt{|g(y)|}\,G(x,y)J(y)\,d^4y.
\end{equation} \tag{3.109}$$

Applying $L_x$ verifies the inhomogeneous equation. The support/boundary prescription distinguishes retarded, advanced and other inverses; a Feynman convention may also place an $i$ in the defining distribution. The differential equation alone does not identify these inverses. On an admitted globally hyperbolic background, Cauchy data are

$$\begin{equation}
 \phi|_\Sigma=\phi_0,\qquad
 n^\mu\nabla_\mu\phi|_\Sigma=\pi_0.
\end{equation} \tag{3.110}$$

Existence, uniqueness and continuous dependence are statements in specified function spaces with a well-posed equation. An evolution family then obeys $U(t_3,t_2)U(t_2,t_1)=U(t_3,t_1)$ on compatible data. This does not identify the temporal diffeomorphism $C$ with a Cauchy propagator.

The formal path-integral notation is

$$\begin{equation}
 Z=\int\mathcal D\phi\,e^{iS[\phi]/\hbar},\qquad
 \langle\mathcal O\rangle=Z^{-1}
                 \int\mathcal D\phi\,\mathcal O[\phi]e^{iS[\phi]/\hbar}.
\end{equation} \tag{3.111}$$

It is not a defined measure merely because the classical action is known. Regularization, gauge treatment where present, boundary data and a limiting construction are model dependent. Nor do the coefficients $m,\lambda_3,
\lambda_4$ above supply the native mass, Higgs or chirality parameters.

For completeness, the historical scalar mirror proposal is $\phi(x)\mapsto\eta_\chi\phi(r x)$ with $\eta_\chi=\pm1$. It is a conventional reflection realization only after specifying $r$, parity, invariant inner product and boundary conditions. If $r^2=1$ and the constant sign squares to one, applying it twice gives the identity; the source does not make that conditional calculation a definition of the native chirality-mirror object.



<!-- ATLAS-BEGIN AERA-V03-0032 -->
<figure class="atlas-figure" id="figure-3-21" data-atlas-id="AERA-V03-0032">
<img src="../assets/derived/f63f4ff4eddad46cb56f7edf05386ae72dd5fcc9dd9c00a06c923cc124042f5e.svg" style="width:100%" alt="A scalar action fixes its energy landscape" />
<figcaption><strong>Figure 3.21. A scalar action fixes its energy landscape.</strong> With signature $(-,+,+,+)$ the real-scalar equation is $\Box\phi-V'(\phi)=0$. In the homogeneous Minkowski example, $c=\hbar=1$, $m^2=1$, $\lambda_3=0$ and $\lambda_4=6$ give $V(\phi)=\phi^2/2+\phi^4/4$. The canonical momentum conjugate to $\phi$ is $\pi=\dot\phi$ here. The surface plots the energy per unit spatial volume $H=\pi^2/2+V(\phi)$. Starting at $(\phi,\pi)=(1,0)$ gives $H=3/4$ and the computed orbit follows this level. The Hilbert tensor has divergence $[\Box\phi-V'(\phi)]\,\partial_\nu\phi$, which vanishes on solutions. <span class="figure-conditions">The axes are phase-space coordinates. The variation assumes compatible compact support or boundary treatment. The one-component real field is a selected bundle realization and the coefficients are illustrative. No native masses or couplings are inferred.</span> <span class="figure-status">Calculated conventional scalar example.</span> <a class="figure-section" href="#section-3-42">§3.42</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V03-0032 -->



<!-- ATLAS-BEGIN AERA-V03-0070 -->
<figure class="atlas-figure" id="figure-3-22" data-atlas-id="AERA-V03-0070">
<img src="../assets/derived/c1e2d7674020f892fa119ae9a8723e2d2717ff35aebaef19f9ebd01a6f56e100.svg" style="width:100%" alt="Action phases can reinforce or cancel" />
<figcaption><strong>Figure 3.22. Action phases can reinforce or cancel.</strong> The manuscript writes the formal field-space weight exp(iS/ℏ) while retaining its measure, regularization and boundary obligations. This declared one-dimensional illustration instead has the fully defined integral I<sub>ε</sub>=∫ exp(-ε x<sup>2</sup>/2) exp(ix<sup>2</sup>/2) dx with ε=0.35. Its complex weight spirals and its partial sum shows cancellation; the exact result is √[2π/(ε-i)] on the continuous principal branch. The drawing truncates the integrand to [-5,5], while the recorded numerical check evaluates the integral on the entire real line. This is an ordinary regulated Gaussian integral, not a construction of Dphi, a Wick rotation, a selected vacuum, or the native quantum-gravity path integral. <span class="figure-conditions">Conditions: Declared finite-dimensional action S=x<sup>2</sup>/2, ℏ=1 and positive Gaussian regulator ε=0.35; Display interval [-5,5]; exact analytic and numerical integral use the full real line.</span> <span class="figure-status">Finite-dimensional phase-weight illustration.</span> <a class="figure-section" href="#section-3-42">§3.42</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V03-0070 -->

## 3.43 A constructed propagator and its exact domains {#section-3-43}

The free scalar equation, Green equation, Cauchy data and evolution-family law are constructed together on their explicitly admitted flat model below. This neither identifies native continuation with scalar evolution nor supplies a vacuum on arbitrary curved spacetime.

### 3.44 Fourier solution of the Cauchy and source problem {#section-3-44}

Use the real scalar realization of Section 3.42, signature $(-+++)$ and $c=\hbar=1$. Let $m^2\geq0$ and take smooth rapidly decreasing initial data and a source smooth in time and rapidly decreasing in space on each compact time interval. With

$$\widehat f(\mathbf k)=\int_{\mathbb R^3}e^{-i\mathbf k\cdot\mathbf x}
                         f(\mathbf x)\,d^3\mathbf x,
 \qquad
 f(\mathbf x)=\int\frac{d^3\mathbf k}{(2\pi)^3}
            e^{i\mathbf k\cdot\mathbf x}\widehat f(\mathbf k), \tag{3.112}$$

the equation $(\Box-m^2)\phi=J$ becomes

$$\begin{equation}
 \partial_t^2\widehat\phi+\omega_{\mathbf k}^2\widehat\phi
       =-\widehat J,
 \qquad \omega_{\mathbf k}^2=|\mathbf k|^2+m^2.
\end{equation} \tag{3.113}$$

Define $\mathrm{CosKernel}_\omega(t)=\cos(\omega t)$ and $\mathrm{SineKernel}_\omega(t)=\sin(\omega t)/\omega$ for $\omega\ne0$. Set $\mathrm{SineKernel}_0(t)=t$ by continuity. Direct differentiation gives $\mathrm{SineKernel}_\omega(0)=0$, $\mathrm{SineKernel}_\omega'(0)=1$, and $\mathrm{SineKernel}_\omega''+\omega^2\mathrm{SineKernel}_\omega=0$. For initial time zero the solution is therefore

$$\begin{equation}
 \begin{aligned}
 \widehat\phi(t,\mathbf k)
  ={}&\mathrm{CosKernel}_\omega(t)\widehat\phi_0(\mathbf k)
       +\mathrm{SineKernel}_\omega(t)\widehat\pi_0(\mathbf k)\\
    &-\int_0^t \mathrm{SineKernel}_\omega(t-u)\widehat J(u,\mathbf k)\,du .
 \end{aligned}
\end{equation} \tag{3.114}$$

The derivative of the integral has no endpoint term at first order because $\mathrm{SineKernel}_\omega(0)=0$. Its second derivative has endpoint $\widehat J(t,\mathbf k)$ because $\mathrm{SineKernel}_\omega'(0)=1$. Substitution proves Equation (3.113) with its minus sign; evaluation at zero proves both initial conditions. Fourier inversion produces the real solution when the initial data and source obey the usual conjugate symmetry. Smooth decrease permits the indicated differentiations and integrals; distributional or lower-regularity extensions require their own function-space justification.

For the homogeneous equation, the data vector evolves by

$$\begin{equation}
 \begin{pmatrix}\widehat\phi(t)\\\widehat\pi(t)\end{pmatrix}
 =\mathcal U_\omega(t)
  \begin{pmatrix}\widehat\phi_0\\\widehat\pi_0\end{pmatrix},
 \quad
 \mathcal U_\omega(t)=
 \begin{pmatrix}
 \mathrm{CosKernel}_\omega(t)&\mathrm{SineKernel}_\omega(t)\\
 -\omega^2\mathrm{SineKernel}_\omega(t)&\mathrm{CosKernel}_\omega(t)
 \end{pmatrix}.
\end{equation} \tag{3.115}$$

The addition identities for sine and cosine give $\mathcal U_\omega(t)\mathcal U_\omega(u)
=\mathcal U_\omega(t+u)$, including the limit $\omega=0$. Its determinant is one, and its inverse is $\mathcal U_\omega(-t)$. Thus the compatible Cauchy-data maps satisfy

$$\begin{equation}
 U(t_3,t_2)U(t_2,t_1)=U(t_3,t_1),
 \qquad U(t_1,t_2)=U(t_2,t_1)^{-1}.
\end{equation} \tag{3.116}$$

The inhomogeneous solution is affine in the initial data for a fixed nonzero source. Dropping the forcing integral and calling that affine map the homogeneous linear propagator would lose a mathematical component.



<!-- ATLAS-BEGIN AERA-V03-0033 -->
<figure class="atlas-figure" id="figure-3-23" data-atlas-id="AERA-V03-0033">
<img src="../assets/derived/e01ba82ff9f38ab56e2e22f37afa32b26bf81d1160b1309485660284ad631dca.svg" style="width:100%" alt="Cauchy data propagate by an exact matrix" />
<figcaption><strong>Figure 3.23. Cauchy data propagate by an exact matrix.</strong> The source Fourier solution uses ω<sub>k</sub><sup>2</sup>=|k|<sup>2</sup>+m<sup>2</sup>, CosKernel=cos(ω t) and $\mathrm{SineKernel}_{\omega}(t)=\sin(\omega t)/\omega$ for nonzero ω. The homogeneous Cauchy matrix in (3.115) has determinant one. For time steps s and u, U(u)U(s)=U(u+s). Here k=1.2, m=0.8 and initial data ($\widehat\phi$,$\widehat\pi$)=(1,0) give the phase-space helix and two successive steps s=0.6 and u=0.9. At ω=0 the continuous limit is the shear $\begin{bmatrix}1 & t \\ 0 & 1\end{bmatrix}$. This is a mode-level classical data map. A nonzero prescribed source adds the separate convolution in equation (3.114), making the complete map affine. A Fock expansion additionally chooses its mode normalization, positive-frequency split and vacuum; the Cauchy map is not a native continuation operator or a unitary on Hilbert rays by terminology. <span class="figure-conditions">Conditions: Real Fourier-mode data; chosen k=1.2, m=0.8, natural units; The full spatial theorem assumes the smoothness and decay stated in the manuscript; the plot displays one mode, not a normalizable plane-wave state.</span> <span class="figure-status">Exact Fourier-mode Cauchy evolution.</span> <a class="figure-section" href="#section-3-44">§3.44</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V03-0033 -->

### 3.45 The Green distribution and the energy estimate {#section-3-45}

In spatial Fourier variables a retarded Green distribution is

$$\begin{equation}
 \widehat G_{\mathrm{ret}}(t,\mathbf k)
       =-\theta(t)\mathrm{SineKernel}_\omega(t).
\end{equation} \tag{3.117}$$

Indeed its value is continuous at zero and its first derivative jumps by $-1$. Distributional differentiation gives $(\partial_t^2+\omega^2)\widehat G_{\mathrm{ret}}=-\delta(t)$, so the Fourier transform of $\Box-m^2$ gives $\delta(t)$ as required. Inverting in space proves $(\Box_x-m^2)G_{\mathrm{ret}}(x-y)=\delta^{(4)}(x-y)$. For a source supported after the initial surface, its convolution is exactly the final term of Equation (3.114). This verifies the source's Green-function formula and its sign convention; it does not turn this retarded inverse into a Feynman two-point function.

For real fields define

$$\begin{equation}
 E(t)=\frac12\int_{\mathbb R^3}
       \bigl[(\partial_t\phi)^2+|\nabla\phi|^2+m^2\phi^2\bigr]\,d^3x.
\end{equation} \tag{3.118}$$

Differentiate and integrate the gradient term by parts. Spatial decay removes its boundary flux, and the equation gives

$$\begin{equation}
 \frac{dE}{dt}=-\int J\partial_t\phi\,d^3x,
 \qquad |E'(t)|\leq\sqrt{2E(t)}\,\|J(t)\|_{L^2}.
\end{equation} \tag{3.119}$$

Apply this bound first to $\sqrt{E+\varepsilon}$ and let $\varepsilon\downarrow0$ to avoid division at zero. For $t\geq0$ it yields

$$\begin{equation}
 \sqrt{E(t)}\leq\sqrt{E(0)}
       +\frac1{\sqrt2}\int_0^t\|J(u)\|_{L^2}\,du.
\end{equation} \tag{3.120}$$

For two solutions, apply the identity and estimate to their difference. Equal data and equal source imply zero difference: its time derivative and spatial gradient vanish; for $m=0$ a spatial constant is excluded on $\mathbb R^3$ by the admitted decay, and its initial value is in any case fixed. The same estimate controls dependence on the initial energy data and source. For a massless field the energy does not control the spatial $L^2$ norm by itself; one may additionally use $\|\phi(t)\|_{L^2}\leq\|\phi(0)\|_{L^2}
+\int_0^t\|\partial_u\phi(u)\|_{L^2}du$. This is a proved well-posed linear realization under the stated data conditions, not a nonlinear or curved-spacetime theorem for every native propagation operator.



<!-- ATLAS-BEGIN AERA-V03-0034 -->
<figure class="atlas-figure" id="figure-3-24" data-atlas-id="AERA-V03-0034">
<img src="../assets/derived/5f797a2845aabb62fe2c108928e63b60ff2c006ef201db0da8c2709cc4735368.svg" style="width:100%" alt="A retarded inverse fixes the sign of the response" />
<figcaption><strong>Figure 3.24. A retarded inverse fixes the sign of the response.</strong> For the source convention L=□−m<sup>2</sup>, Fourier transformation gives <span style="white-space:nowrap">$\widehat\phi$″+ω<sup>2</sup> $\widehat\phi$=-$\widehat J$</span>. Consequently the retarded kernel is -Θ(t) sin(ω t)/ω, with derivative jump -1. The left panel compares three declared frequencies. The right panels use ω=1.3, zero Cauchy data and J(t)=exp[-((t-2)/0.5)<sup>2</sup>]; numerical evolution agrees with the source convolution. For this real normalized mode with momentum π equal to its time derivative, E=(π<sup>2</sup>+ω<sup>2</sup> φ<sup>2</sup>)/2, E′=-J π and √(E(t)) is bounded by the integral of |J|/√(2). The manuscript proves its spatial analogue for admitted decaying data; the massless energy alone does not control the spatial $L^2$ norm. Retarded support and this sign do not specify an advanced or Feynman inverse. <span class="figure-conditions">Conditions: A real Fourier-mode analogue of the stated spatial energy estimate; ω=1.3; Zero initial data; the Gaussian forcing starts from the chosen initial time zero.</span> <span class="figure-status">Calculated retarded mode / exact energy identity.</span> <a class="figure-section" href="#section-3-45">§3.45</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V03-0034 -->

## 3.46 Descent to gauge classes and record-level expansion {#section-3-46}

The source's continuation test "Gauge-Field Realization" (source §52.14) can be stated without conflating a physical quotient with a record operation. Let $X,Y$ have equivalence relations $\sim_X,\sim_Y$, and let $C:X\to Y$ be an admitted map. There is a well-defined map

$$\begin{equation}
 \overline C:X/{\sim_X}\longrightarrow Y/{\sim_Y},
 \qquad \overline C([x])=[C(x)]
\end{equation} \tag{3.121}$$

if and only if $x\sim_Xx'$ implies $C(x)\sim_YC(x')$. Necessity follows because $[x]=[x']$ must have one image. For sufficiency the implication makes the displayed value independent of the representative, and every quotient class has a representative. For group actions, an equivariance law $C(gx)=\varphi(g)C(x)$ is a sufficient condition when $\varphi(g)$ acts in the target group; it is stronger than merely preserving orbits and must not be assumed from the map's name. For compatible evolution maps satisfying this test, evaluating on $[x]$ proves that their composition law descends as well. Existence, continuity and stability of the underlying evolution still require their own proofs.

The target RealRecs collects the realization records returned by this construction.

Historical "Scalar-Field Realization" (source §51.12) separately proposes the record signatures

$$\begin{equation}
 \mathcal E_{\mathrm{prov}}:\mathcal R_{\mathrm{rec}}\to
                         \mathcal R_{\mathrm{rec}}^{+},
 \qquad
 \mathcal E_{\mathrm{real}}:\mathcal O_{\mathrm{rec}}\to
                         \operatorname{RealRecs}(\mathcal O_{\mathrm{rec}}).
\end{equation} \tag{3.122}$$

The suffixes specify the record carriers intended in that source proposal; they are not the physical response operator or quantum observable algebra. The first operation augments provenance, while the second lists realization records. A physical state expansion in a basis, a physical time evolution and a software enumeration have distinct domains even when all use the word expansion. These proposed record signatures preserve the historical mathematics without claiming a recovered physical operator or modifying any QMO identity.



<!-- ATLAS-BEGIN AERA-V03-0035 -->
<figure class="atlas-figure" id="figure-3-25" data-atlas-id="AERA-V03-0035">
<img src="../assets/derived/cc1324064d31f71acbebb12c1336c1d174f71ed07bac68f883b77612359eb6b0.svg" style="width:100%" alt="A quotient map must preserve entire orbits" />
<figcaption><strong>Figure 3.25. A quotient map must preserve entire orbits.</strong> For the declared U(1) action z → exp(i θ)z on the complex plane, an orbit is specified by its radius. The example C(z)=(1+0.2|z|<sup>2</sup>)z is equivariant and sends each complete circle to one complete circle; its induced radius map is r → r+0.2r<sup>3</sup>. A translation z → z+1 sends points on the unit circle to different radii, so it does not define a map on this orbit quotient. These exact examples visualize the source necessary-and-sufficient representative-independence test. A gauge continuation or stabilization map must pass its own such test; stability also needs a specified dynamics and estimate. The vertical separation of the circles is a display coordinate and is not a native evolution parameter. <span class="figure-conditions">Conditions: Illustrative U(1) orbit quotient in coefficient space; no native gauge group is selected; The equivariant example demonstrates descent only, not a stability theorem.</span> <span class="figure-status">Exact orbit-quotient examples.</span> <a class="figure-section" href="#section-3-46">§3.46</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V03-0035 -->

## 3.47 Instruments, environments and the measured record {#section-3-47}

The probability, state-update and readable-record formulas in "Measurement and Readable Quantum Structure" (source §56.1)--"Measurement and Readable Quantum Structure" (source §56.8) describe different maps. A finite-dimensional realization makes those maps explicit. It does not derive the native measurement interaction or select a physical pointer basis. Infinite-dimensional instruments require additional normality, measure and convergence conditions.

### 3.48 Constructing an instrument from its effects {#section-3-48}

Let $E_i\geq0$ and $\sum_iE_i=I$ on a finite-dimensional Hilbert space. The finite spectral theorem constructs the positive square root of each $E_i$. Choose unitaries $V_i$ on that same space and define

$$\begin{equation}
 M_i=V_i\sqrt{E_i},\qquad
 \mathcal I_i(\rho)=M_i\rho M_i^*,\qquad
 p_i=\operatorname{Tr}(\rho E_i).
\end{equation} \tag{3.123}$$

Since $M_i^*M_i=E_i$, cyclicity of trace proves $\operatorname{Tr}\mathcal I_i(\rho)=p_i$. Every amplified map is conjugation by $M_i\otimes I$, hence positive on positive operators. Each branch is completely positive. Their sum is trace preserving because $\sum_iM_i^*M_i=I$; an individual branch is trace nonincreasing because $0\leq E_i\leq I$. For $p_i>0$ the normalized conditional state is $\rho_i=\mathcal I_i(\rho)/p_i$.

This proves existence of an instrument for these effects, not uniqueness. Even the one-outcome POVM $E_1=I$ admits both $\rho\mapsto\rho$ and $\rho\mapsto V\rho V^*$; they have identical outcome probability one and generally different output states. Thus the POVM is not sufficient data to recover a physical disturbance law.

The record channel itself has an explicit Kraus construction. For an orthonormal input basis $\{|a\rangle\}$ and an orthonormal record basis $\{|i\rangle\}$, put

$$\begin{equation}
 K_{ia}=|i\rangle\langle a|\sqrt{E_i}.
\end{equation} \tag{3.124}$$

Summing $K_{ia}^*K_{ia}$ first over $a$ gives $E_i$ and then $I$. Summing the output gives

$$\begin{equation}
 \sum_{i,a}K_{ia}\rho K_{ia}^*
    =\sum_i\operatorname{Tr}(\rho E_i)|i\rangle\langle i|.
\end{equation} \tag{3.125}$$

This establishes complete positivity and normalization of the displayed quantum-to-classical channel. It does not identify a software address assignment with a physical quantum instrument.



<!-- ATLAS-BEGIN AERA-V03-0118 -->
<figure class="atlas-figure" id="figure-3-26" data-atlas-id="AERA-V03-0118">
<img src="../assets/derived/70a185344c0518fcb90e88a4ecb49cdc84f766ecb12f5e691b4e199eabb61909.svg" style="width:100%" alt="The same outcome probabilities allow different updates" />
<figcaption><strong>Figure 3.26. The same outcome probabilities allow different updates.</strong> Take the mixed input with Bloch vector (0.6,0.2,0.5) and effects E<sub>±</sub>=(I ± 0.7 σ<sub>z</sub>)/2. The left instrument uses M<sub>i</sub>=√(E<sub>i</sub>). The right uses the same square roots followed by V<sub>+</sub>=I and V<sub>−</sub>=exp(-i π σ<sub>y</sub>/4). Both have probabilities 0.675 and 0.325, but their minus conditional states differ. Every selective branch is completely positive and trace-nonincreasing; their sum is trace-preserving. The corresponding classical record is diag(0.675,0.325), with the source record-channel Kraus construction, and does not contain the whole conditional quantum state. Environmental reduction is treated separately in Figure 3.27. These are specified finite instruments, not a recovered native measurement coupling or a rule selecting a unique outcome. <span class="figure-conditions">Conditions: Mixed qubit input r=(0.6,0.2,0.5); unsharpness 0.7; minus-branch π/2 Bloch rotation.</span> <span class="figure-status">Calculated declared quantum instruments.</span> <a class="figure-section" href="#section-3-48">§3.48</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V03-0118 -->

### 3.49 The complete environmental reduction {#section-3-49}

In a finite idealized premeasurement, take orthonormal system vectors $|s_i\rangle$, normalized apparatus/environment vectors and $\sum_i|c_i|^2=1$. Write

$$\begin{equation}
 |\Psi\rangle=\sum_i c_i|s_i\rangle|A_i\rangle|E_i\rangle.
\end{equation} \tag{3.126}$$

The system orthogonality makes this state normalized without assuming environment orthogonality. Expanding its rank-one density and evaluating the environment trace gives the full reduced operator

$$\begin{equation}
 \rho_{SA}=\sum_{i,j}c_i\overline{c_j}
       \langle E_j|E_i\rangle
       |s_i,A_i\rangle\langle s_j,A_j|.
\end{equation} \tag{3.127}$$

The diagonal terms have coefficient $|c_i|^2$; the off-diagonal terms have the actual environmental overlap, not an automatically zero coefficient. For $v_i=|s_i,A_i\rangle$ the $v_i$ are orthonormal. Consequently, if $|\langle E_j|E_i\rangle|\leq\varepsilon$ for $i\ne j$,

$$\begin{equation}
 \left\|\rho_{SA}-\sum_i|c_i|^2|v_i\rangle\langle v_i|\right\|_2^2
 \leq\varepsilon^2\left(1-\sum_i|c_i|^4\right),
\end{equation} \tag{3.128}$$

where $\|X\|_2^2=\operatorname{Tr}(X^*X)$ is the Hilbert--Schmidt norm. To prove the bound, square the coefficient magnitudes in the orthonormal matrix basis $|v_i\rangle\langle v_j|$ and sum over $i\ne j$. The identity $\sum_{i\ne j}|c_i|^2|c_j|^2=1-\sum_i|c_i|^4$ completes it. No dimension-independent trace-norm bound or unique realized outcome is being asserted. An interaction model must still justify these overlaps and the selected stable record basis.

The historically proposed pipeline "Measurement and Readable Quantum Structure" (source §56.14) starts with a Hilbert space but then takes an environment trace without displaying an environment carrier. A fully typed conventional realization, after fixing an apparatus/environment preparation $\sigma_{AE}$ and an admitted joint unitary, uses a separate POVM $E_i^{SA}$ on $\mathcal H_S\otimes\mathcal H_A$, with $E_i^{SA}\geq0$ and $\sum_iE_i^{SA}=I_{SA}$. Its maps are

$$\begin{equation}
 \begin{aligned}
 \rho_S&\longmapsto
 U_{SAE}(\rho_S\otimes\sigma_{AE})U_{SAE}^*
       =\rho_{SAE},\\
 \rho_{SAE}&\longmapsto\operatorname{Tr}_E\rho_{SAE}
       =\rho_{SA},\\
 \rho_{SA}&\longmapsto
       \bigl(\operatorname{Tr}(\rho_{SA}E_i^{SA})\bigr)_i
       \in\Delta(\Omega_{\mathrm{out}}).
 \end{aligned}
\end{equation} \tag{3.129}$$

These arrows act on states, with each carrier displayed. Any further map from outcomes or distributions to addressed records requires its own declared information rule. This repairs the exposition's type omission without claiming that the native theory has supplied this chosen unitary, preparation or detector. The original proposed diagram remains unchanged in the source edition.



<!-- ATLAS-BEGIN AERA-V03-0192 -->
<figure class="atlas-figure" id="figure-3-27" data-atlas-id="AERA-V03-0192">
<img src="../assets/derived/72976ea50840657b00ef80d2b48c284e6c9dabbeb0f8aa2fd91914d4263b9302.svg" style="width:100%" alt="The qubit coherence decreases as the conditional environment states become distinguishable." />
<figcaption><strong>Figure 3.27. Environment overlap controls the surviving coherence.</strong> Take the normalized joint state $\sqrt{p}|0,0,E_0\rangle+\sqrt{1-p}|1,1,E_1\rangle$, p=0.65, with $E_0=|0\rangle$ and $E_1=\cos(\theta)|0\rangle+\sin(\theta)|1\rangle$. Tracing out the environment multiplies the two record coherences by cos(θ). In the orthonormal system-apparatus record basis, the squared Hilbert-Schmidt distance to the dephased state is exactly 2p(1-p)cos²(θ), saturating the source bound with ε=|cos(θ)|. The environment pure-state trace distance is sin(θ) on the shown interval. Orthogonal environment records remove the off-diagonal terms, while coincident environment states retain them. The overlap is explicitly calculated rather than set to zero by assumption. No dimension-independent trace-norm bound or unique-outcome rule follows from this particular Hilbert-Schmidt calculation. <span class="figure-conditions">Conditions: Two orthogonal system-apparatus records; normalized environment vectors; p=0.65; θ between 0 and π/2.</span> <span class="figure-status">Calculated finite environment-trace example.</span> <a class="figure-section" href="#section-3-49">§3.49</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V03-0192 -->

## 3.50 The supplied proto-product and the distinct observable algebra {#section-3-50}

Historical "Measurement and Readable Quantum Structure" (source §56.13) reports no recovered product in its older assignment. That absence is not the current authority. COMPLETE explicitly supplies configuration functionals and the native proto-product

$$\begin{equation}
 f:\mathcal M_{\mathrm{pre}}\to\mathbb C,
 \qquad
 (f\star g)(x)=\int_{\mathcal M_{\mathrm{pre}}}
                K(x,y)f(y)g(y)\,d\mu(y),
\end{equation} \tag{3.130}$$

and explicitly defines its associator

$$\begin{equation}
 \mathfrak a(f,g,h)=(f\star g)\star h-f\star(g\star h).
\end{equation} \tag{3.131}$$

Definition 18.4, Operator 18.5 and Diagnostic 18.6 specify a propagation kernel and a measure but do not select every analytic realization or assert that this product is always associative.

For a sufficient explicit domain, let the kernel define a bounded operator $T:L^\infty(\mu)\to L^\infty(\mu)$ with norm at most $C_K$. For example, an appropriately measurable kernel with $\operatorname*{ess\,sup}_x\int|K(x,y)|d\mu(y)\leq C_K<\infty$ has that property, on the declared measure space where these integrals are defined. Then $f\star g=T(fg)$ is well defined for bounded functions and

$$\begin{equation}
 \|f\star g\|_\infty\leq C_K\|f\|_\infty\|g\|_\infty,
 \qquad f\star g=g\star f.
\end{equation} \tag{3.132}$$

Linearity of $T$ and pointwise scalar multiplication prove bilinearity and commutativity. They do not prove associativity. In this domain,

$$\begin{equation}
 \begin{aligned}
 \mathfrak a(f,g,h)&=T\bigl(T(fg)h-fT(gh)\bigr),\\
 \|\mathfrak a(f,g,h)\|_\infty
   &\leq2C_K^2\|f\|_\infty\|g\|_\infty\|h\|_\infty.
 \end{aligned}
\end{equation} \tag{3.133}$$

Both follow by substituting the actual product and applying the norm bound twice. The bound is not a claim that the defect is physically small.

A two-point counting-measure example shows why a separate associativity condition is indispensable. Let $T=\begin{pmatrix}1&1\\0&1\end{pmatrix}$, $f=(1,0)$ and $g=h=(0,1)$. Then $f\star g=0$, $g\star h=(1,1)$, and $\mathfrak a(f,g,h)=-(1,0)\ne0$. This is an analytic counterexample to automatic associativity, not a proposed native kernel. For a discrete identity kernel, by contrast, $T=I$ and the product is ordinary associative pointwise multiplication. Kernel, carrier, measure and domain are therefore part of every claimed realization.

Current A11 separately stipulates a unital $*$-algebra $\mathcal A_p\subseteq\operatorname{End}(F_p)$ and identifies its self-adjoint elements as observables (Axiom A11, lines 22633–22660 in the embedded r01 provenance file <code>current_authorized_mathematics.md</code>, corresponding to A11, lines 22694–22721 in <code>GR_QMO_CURRENT_r04a.md</code>). That adopted associative operator structure is not identified with Equation (3.130) by a common use of the word algebra. A representation preserving product, involution and unit would have to be supplied before such an identification. A11 is present and used in this chapter; its historical absence is superseded.

The record-level operator requirement in "Field Actions, Operators, and Conservation" (source §55.12) remains separately expressible as

$$\begin{equation}
 \mathfrak R_{\mathrm{op}}=
 \{(O_i,D_i,C_i,\circ_i,\dagger_i,
                       \mathrm{status}_i,\mathrm{provenance}_i)\}_{i\in I}.
\end{equation} \tag{3.134}$$

This is the source's proposed operator-record contract, not a claim that the live SQLite schema consists of these seven columns. A populated record must state its actual domains, compositions and adjoints; an empty or unproved field cannot be completed by the existence of an address.



<!-- ATLAS-BEGIN AERA-V03-0037 -->
<figure class="atlas-figure" id="figure-3-28" data-atlas-id="AERA-V03-0037">
<img src="../assets/derived/e8f06f5377d16d19e8d9efe5e242d204ba3620a1992325a3a200d1cf33589981.svg" style="width:100%" alt="The proto-product need not be associative" />
<figcaption><strong>Figure 3.28. The proto-product need not be associative.</strong> The current native proto-product is f star g=T(fg), where T is the supplied kernel operator. On its bounded L-infinity domain, the manuscript proves bilinearity, commutativity and norm bounds, but not automatic associativity. This figure calculates the source counterexample with two-point counting measure, T=$\begin{bmatrix}1 & 1 \\ 0 & 1\end{bmatrix}$, f=(1,0), and g=h=(0,1). Its two bracketings give (0,0) and (1,0), hence associator (-1,0). The right panel uses the declared interpolation T<sub>s</sub>=$\begin{bmatrix}1 & s \\ 0 & 1\end{bmatrix}$ to show the defect continuously vanishing at the identity kernel s=0. This interpolation is illustrative, not a proposed native kernel. The adopted associative A11 observable algebra and ordinary operator composition remain distinct structures; no representation identifying their product with star is assumed. <span class="figure-conditions">Conditions: Two-point counting measure; source kernel counterexample, not a proposed physical realization; T has L-infinity norm 2; the native general formula retains its kernel, measure and domain.</span> <span class="figure-status">Calculated source counterexample.</span> <a class="figure-section" href="#section-3-50">§3.50</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V03-0037 -->

## 3.51 Gauge connections and their exact conventional dynamics {#section-3-51}

The output $\mathrm{FieldOut}_{\mathrm{out}}$ is the ordered structure of (3.10). Additional choices enter a gauge realization.

A gauge realization requires a principal bundle, a structure group, a representation and its normalization. The general connection entry of $\mathrm{FieldOut}_{\mathrm{out}}$ does not select these data. We use the coherent Hermitian generator convention

$$\begin{equation}
 [T_a,T_b]=if_{ab}{}^cT_c,\qquad
 D_\mu=\nabla_\mu-i g_{\mathrm{YM}}A_\mu^aT_a.
\end{equation} \tag{3.135}$$

Here $g_{\mathrm{YM}}$ is the gauge coupling. In deriving (3.136) from covariance we require nonzero coupling. At zero coupling the scalar covariant derivative alone cannot determine a transformation of the potential. The coupling is distinct from the spacetime metric and Newton constant. For a scalar multiplet the background $\nabla_\mu$ is ordinary differentiation; additional geometric curvature must be included when the field also carries spacetime or spinor indices.

Requiring $D'\psi'=U D\psi$ for $\psi'=U\psi$ gives

$$\begin{equation}
 A'_\mu=UA_\mu U^{-1}
        -\frac{i}{g_{\mathrm{YM}}}(\partial_\mu U)U^{-1}.
\end{equation} \tag{3.136}$$

Indeed differentiating $U\psi$ produces $(\partial_\mu U)\psi$; the inhomogeneous term cancels it. Expanding the commutator yields

$$\begin{equation}
 \begin{aligned}
 [D_\mu,D_\nu]\psi&=-i g_{\mathrm{YM}}F_{\mu\nu}\psi,\\
 F_{\mu\nu}&=\partial_\mu A_\nu-\partial_\nu A_\mu
                        -i g_{\mathrm{YM}}[A_\mu,A_\nu],\\
 F_{\mu\nu}^a&=\partial_\mu A_\nu^a-\partial_\nu A_\mu^a
              +g_{\mathrm{YM}}f^a{}_{bc}A_\mu^bA_\nu^c.
 \end{aligned}
\end{equation} \tag{3.137}$$

The first equality is for a scalar multiplet; a curved spinor has its spin-curvature term as well. Applying the transformed covariant derivative twice proves $F'_{\mu\nu}=UF_{\mu\nu}U^{-1}$. Thus the curvature is covariant, whereas an invariant trace of its products is gauge invariant. The commutator Jacobi identity gives

$$\begin{equation}
 D_{[\mu}F_{\nu\rho]}=0,
 \qquad D_\mu F=\nabla_\mu F-i g_{\mathrm{YM}}[A_\mu,F].
\end{equation} \tag{3.138}$$

This is a curvature identity, distinct from a field equation.

For $U(1)$, choose $U=e^{iq\alpha}$ and $D=\partial-iqA$. Then $A\mapsto A+d\alpha$, $\psi\mapsto e^{iq\alpha}\psi$, $F=dA$ and $dF=0$. These signs agree with Equation (3.136); historical formulas using the opposite sign in $D$ require the corresponding opposite transformation convention. They are not combined unmodified into one model.



<!-- ATLAS-BEGIN AERA-V03-0038 -->
<figure class="atlas-figure" id="figure-3-29" data-atlas-id="AERA-V03-0038">
<img src="../assets/derived/28c0312c8ebbb1b8b8a33add6097408ed5e80cdfb303dfb5ce8273f84e717095.svg" style="width:100%" alt="Different potentials can have the same curvature" />
<figcaption><strong>Figure 3.29. Different potentials can have the same curvature.</strong> The declared U(1) example on the plane uses B=1, A=(-y/2,x/2) and gauge parameter α=0.8xy. Adding $d\alpha$ changes the potential arrows but preserves $F=dA=dx\wedge dy$. The unit-circle integral in either representative is π, equal to the enclosed flux. In the source Hermitian convention, with charge $q$, the derivative $D_\mu=\partial_\mu-iqA_\mu$ transforms covariantly under $\psi^\prime=\exp(iq\alpha)\psi$. The diagram shows internal gauge freedom, not a coordinate transformation or time evolution. The Abelian Bianchi identity follows from d<sup>2</sup>=0. A generic handoff connection does not choose this particular group, charge or field configuration. <span class="figure-conditions">Conditions: Declared smooth Abelian potential on a plane; B=1 and α=0.8xy; Both panels share one quiver scale and the same coordinates; the field strength is the invariant object.</span> <span class="figure-status">Exact abelian gauge example.</span> <a class="figure-section" href="#section-3-51">§3.51</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V03-0038 -->

### 3.52 Action, equations and constraints {#section-3-52}

Fix an invariant Lie-algebra pairing with component normalization $\langle T_a,T_b\rangle=\delta_{ab}$. In $(-+++)$ signature the gauge field and matter have the following total action. In the superscript, YM denotes the pure gauge part and m denotes the matter contribution.

$$\begin{equation}
 S_{\mathrm{total}}^{\mathrm{YM+m}}=-\tfrac14\int\sqrt{-g}\,
                       F_{\mu\nu}^aF_a^{\mu\nu}\,d^4x+S_m.
\end{equation} \tag{3.139}$$

Equivalently its gauge part is $-\tfrac12\int\langle F\wedge *F\rangle$ in this pairing convention. Changing a matrix trace normalization changes its prefactor. Define the matter current by the variation $\delta S_m=-\int\sqrt{-g}\,\langle J^\nu,\delta A_\nu\rangle d^4x$. Since $\delta F_{\mu\nu}=D_\mu\delta A_\nu-D_\nu\delta A_\mu$, antisymmetry and covariant integration by parts give

$$\begin{equation}
 \delta S_{\mathrm{total}}^{\mathrm{YM+m}}=
   \int\sqrt{-g}\,\langle D_\mu F^{\mu\nu}-J^\nu,
                                     \delta A_\nu\rangle d^4x
     +\text{boundary term}.
\end{equation} \tag{3.140}$$

Admissible boundary variations therefore yield $D_\mu F^{\mu\nu}=J^\nu$. Covariant divergence gives $D_\nu J^\nu=0$ with the compatible matter equations. Antisymmetry reduces the double derivative to commutators: the background Ricci contraction with $F$ vanishes by symmetry, and the gauge contribution contracts a commutator of the same curvature components. This is the gauge compatibility identity, not independent conservation of arbitrary external color sources.

In the Abelian case with $S_m=-\int\sqrt{-g}\,J^\mu A_\mu d^4x$, gauge variation of the source term is $-\int\sqrt{-g}\,J^\mu\partial_\mu\alpha$. It vanishes up to boundary data precisely when $\nabla_\mu J^\mu=0$. The Lorenz condition gives

$$\begin{equation}
 \nabla_\mu A^\mu=0,\qquad
 \Box_g A^\nu-R^\nu{}_{\mu}A^\mu=J^\nu.
\end{equation} \tag{3.141}$$

To obtain the Ricci term, expand $\nabla_\mu(\nabla^\mu A^\nu-\nabla^\nu A^\mu)$ and commute the derivatives of the vector. Residual parameters satisfy $\Box_g\alpha=0$ and the required boundary conditions. Lorenz gauge is a condition on a representative, not the field equation or the entire gauge group.

Writing $F=F^{(1)}+g_{\mathrm{YM}}F^{(2)}$, the component contraction in the action displays every interaction order:

$$\begin{equation}
 -\tfrac14F^2=-\tfrac14(F^{(1)})^2
       -\tfrac12g_{\mathrm{YM}}\langle F^{(1)},F^{(2)}\rangle
       -\tfrac14g_{\mathrm{YM}}^2(F^{(2)})^2.
\end{equation} \tag{3.142}$$

These are quadratic, cubic and quartic in the potential. They organize perturbation theory without proving weak coupling of a given quantum model. Varying the pure Yang–Mills term with respect to the metric gives the gauge stress alone. The matter term contributes its own metric variation.

$$\begin{equation}
 T^{\mathrm{YM}}_{\mu\nu}
  =F_{\mu\alpha}^aF_\nu{}^\alpha{}_a
       -\tfrac14g_{\mu\nu}F_{\alpha\beta}^aF_a^{\alpha\beta}.
\end{equation} \tag{3.143}$$

The derivation is the Hilbert variation already given for the Abelian example, with the invariant pairing carried through each term.

The temporal component is a constraint multiplier in a canonical description. With electric variables normalized compatibly with the action, the Gauss condition has the form

$$\begin{equation}
 \mathcal G^a=(D_iE^i)^a-\rho^a=0,
 \qquad\widehat{\mathcal G}^a|\Psi_{\mathrm{phys}}\rangle=0.
\end{equation} \tag{3.144}$$

An operator on an unreduced Fock space need not map physical states to physical states. The field-configuration quotient and an invariant observable obey

$$\begin{equation}
 \mathcal C_{\mathrm{phys}}=\mathcal C_{\mathrm{fields}}/
                              \mathcal G_{\mathrm{gauge}},\qquad
 \mathcal O[A^U]=\mathcal O[A].
\end{equation} \tag{3.145}$$

A gauge choice need not provide a global section of that quotient. Residual symmetries and global orbit obstructions remain relevant. For the proposed stabilization, let $\mathcal{S}_{\mathrm{stab}}$ act on a set of representatives whose admissibility is gauge invariant. It induces $\overline{\mathcal{S}}_{\mathrm{stab}}([A])=[\mathcal{S}_{\mathrm{stab}}(A)]$ exactly when it preserves gauge equivalence as in (3.121). See (3.300) for the two signatures. A stability criterion and estimate are separate requirements.

For a closed piecewise smooth curve $\gamma$ and representation $R$, with a well-defined holonomy trace, parallel transport gives the Wilson observable

$$\begin{equation}
 W_R(\gamma)=\operatorname{Tr}_R\,\mathrm{P}_{\mathrm{ord}}
          \exp\left(i g_{\mathrm{YM}}\oint_\gamma A\right).
\end{equation} \tag{3.146}$$

The path-ordered exponential solves the transport ordinary differential equation. A gauge transformation conjugates closed transport at its base point, and the trace is invariant. The ordering symbol is not a spectral or Time-Shell projection. Local zero curvature does not remove global holonomy without further topology.

After an admitted gauge reduction and mode choice, a perturbative expansion can be written

$$\begin{equation}
 \widehat A_\mu^a(x)=\sum_\lambda\int d\mu(k)
 \left[\epsilon_\mu^{(\lambda)}(k)a_{k\lambda}^a e^{-ikx}
  +\epsilon_\mu^{(\lambda)*}(k)a_{k\lambda}^{a\dagger}e^{ikx}\right].
\end{equation} \tag{3.147}$$

Its polarizations, measure, vacuum, constraints and validity regime are part of the realization. Internal transformations of these fields differ from the linearized diffeomorphism $h_{\mu\nu}\mapsto h_{\mu\nu}+2\bar\nabla_{(\mu}\xi_{\nu)}$ and from the transverse-traceless restriction in the gravitational radiative sector. No native Yang--Mills model or universal physical creation operator is inferred from this conventional example.



<!-- ATLAS-BEGIN AERA-V03-0039 -->
<figure class="atlas-figure" id="figure-3-30" data-atlas-id="AERA-V03-0039">
<img src="../assets/derived/571191195ce00678f9ac01074cf5d27515f71267feb677e0be1bc8554ac90b61.svg" style="width:100%" alt="Non-Abelian curvature generates three action orders" />
<figcaption><strong>Figure 3.30. Non-Abelian curvature generates three action orders.</strong> Throughout this panel the plotted coupling is $g=g_{\mathrm{YM}}$. In the source Hermitian convention choose SU(2) generators T<sub>a</sub>=σ<sub>a</sub>/2 and potentials A<sub>x</sub>=λ T<sub>1</sub>, A<sub>y</sub>=λ(0.6 T<sub>2</sub>+0.8 x T<sub>3</sub>). At x=0 the exact curvature is F<sub>xy</sub>=(0.8 λ+0.6g λ<sup>2</sup>)T<sub>3</sub>. Using the invariant component pairing $\langle T_a,T_b\rangle=\delta_{ab}$, its magnetic energy density is half the squared coefficient. The plotted expansion therefore has quadratic, cubic and quartic powers of λ with their actual coefficients. It is a local declared connection fixture, not an asserted source-free Yang-Mills solution. The action variation gives D<sub>μ</sub> F<sup>μν</sup>=J<sup>ν</sup> only when the corresponding matter action is included; pure gauge variation has zero external current. Pairing normalization, boundary terms and matter compatibility remain part of the source realization. <span class="figure-conditions">Conditions: Declared SU(2) connection; component pairing δ<sub>ab</sub>, distinct from the fundamental matrix trace normalization; Energy evaluated at x=0; The plotted parameters are λ and the gauge coupling $g=g_{\mathrm{YM}}$. Neither is inferred from native data.</span> <span class="figure-status">Calculated conventional connection example.</span> <a class="figure-section" href="#section-3-52">§3.52</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V03-0039 -->



<!-- ATLAS-BEGIN AERA-V03-0102 -->
<figure class="atlas-figure" id="figure-3-31" data-atlas-id="AERA-V03-0102">
<img src="../assets/derived/7cd3bec7e13cf4d29473ed1bb24accbdef77e297c6371187c3fc921b112706c9.svg" style="width:100%" alt="A Gauss constraint selects a physical subspace" />
<figcaption><strong>Figure 3.31. A Gauss constraint selects a physical subspace.</strong> After an admitted gauge reduction the physical-state condition is $G^a|\Psi_{\mathrm{phys}}\rangle=0$. For two fundamental $\mathrm{SU}(2)$ doublets at one illustrative vertex, $T^a=\sigma^a/2$ uses the Pauli matrices. The total generators are $G^a=T^a\otimes I+I\otimes T^a$. Their common kernel is spanned by the normalized singlet $|s\rangle=(|01\rangle-|10\rangle)/\sqrt{2}$. The summed constraint Casimir has eigenvalues $0,2,2,2$. The singlet correlations of the Pauli matrices, with one Pauli matrix acting on each factor, form the matrix $-I$. They do not specify two fixed classical arrows. Acting on one factor alone can take the singlet outside the kernel, so an operator on the unreduced space need not be physical. <span class="figure-conditions">The two factors are internal representation labels. No physical spin or spacetime lattice is inferred. A gauge-field creation expansion additionally requires its modes, vacuum, polarization and perturbative domain. This four-dimensional calculation establishes neither continuum Yang–Mills quantization nor a selected native gauge sector.</span> <span class="figure-status">Exact finite constraint illustration.</span> <a class="figure-section" href="#section-3-52">§3.52</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V03-0102 -->



<!-- ATLAS-BEGIN AERA-V03-0103 -->
<figure class="atlas-figure" id="figure-3-32" data-atlas-id="AERA-V03-0103">
<img src="../assets/derived/4f467a897d046b4597891f317c43d1aef437f3c3b74780f366872f9808acb411.svg" style="width:100%" alt="Flat local curvature can retain global holonomy" />
<figcaption><strong>Figure 3.32. Flat local curvature can retain global holonomy.</strong> The declared U(1) connection A=α dϕ on the punctured plane has F=dA=0 away from the excluded origin, yet a unit-winding loop has W=exp(i2π q α). With q=1 and α=1/4 the transported phase is i. The base loop lies in the annulus; its lifted curve displays phase vertically as a fiber coordinate. This coordinate is not an extra physical dimension, and the omitted center is not silently filled by a smooth global potential. The source non-Abelian Wilson observable replaces the Abelian exponential by path-ordered transport and an invariant representation trace; curvature and global holonomy have distinct roles. <span class="figure-conditions">Conditions: U(1) connection on R<sup>2</sup> minus the origin; q=1, α=1/4 and winding number one; Phase height is a display of the associated fiber; local flatness does not imply trivial global topology.</span> <span class="figure-status">Exact global connection example.</span> <a class="figure-section" href="#section-3-52">§3.52</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V03-0103 -->

## 3.53 Spinor and fermionic realizations {#section-3-53}

An arbitrary complex bundle is not a spinor bundle. On a spacetime admitting the required spin structure, let $S\to M$ be a spinor bundle and $c:T^*M\to\operatorname{End}(S)$ its Clifford multiplication. To keep the historical Dirac action's $i\gamma^\mu\nabla_\mu-m$ convention coherent, this subsection uses the auxiliary signature $(+---)$, denoted $g_D$:

$$\begin{equation}
 \{\gamma^\mu,\gamma^\nu\}=2g_D^{\mu\nu}I.
\end{equation} \tag{3.148}$$

Relative to the earlier $(-+++)$ convention on the same metric geometry, $g_D=-g$. The Levi-Civita coefficients are unchanged by this constant sign flip, while metric contractions and curvature scalars must be translated with their declared convention. This explicit local choice avoids importing an inconsistent mass-shell sign from formulas written in different signatures.

In an orthonormal spin frame,

$$\begin{equation}
 \nabla_\mu^S\psi=\partial_\mu\psi
     +\tfrac14\omega_{\mu ab}\gamma^{ab}\psi,\qquad
 \gamma^{ab}=\tfrac12[\gamma^a,\gamma^b].
\end{equation} \tag{3.149}$$

Its curvature action is $[\nabla_\mu^S,\nabla_\nu^S]\psi
=\tfrac14R_{\mu\nu ab}\gamma^{ab}\psi$ in this compatible frame. An independent internal gauge factor adds its own curvature action; the spin representation does not turn the spacetime connection into an internal Yang--Mills gauge field.

With $c=\hbar=1$, choose the Dirac adjoint in this signature and use the manifestly symmetrized action

$$\begin{equation}
 S_D=\int\sqrt{|g_D|}\left[
 \frac{i}{2}\left(\bar\psi\gamma^\mu\nabla_\mu^S\psi
                   -(\nabla_\mu^S\bar\psi)\gamma^\mu\psi\right)
                         -m\bar\psi\psi\right]d^4x.
\end{equation} \tag{3.150}$$

The difference between the unsymmetrized and symmetrized kinetic terms is one half of the imaginary unit times the covariant divergence of the current in (3.152), a surface term under compatible boundary conditions. Independent variation of $\bar\psi$ and $\psi$ gives

$$\begin{equation}
 (i\gamma^\mu\nabla_\mu^S-m)\psi=0,\qquad
 i(\nabla_\mu^S\bar\psi)\gamma^\mu+m\bar\psi=0.
\end{equation} \tag{3.151}$$

In flat space multiplying by the conjugate first-order operator yields $(\Box_D+m^2)\psi=0$, since the antisymmetric Clifford part contracts commuting derivatives to zero. Because $\Box_D=-\Box_g$ under the declared signature translation, this agrees with the earlier physical scalar mass-shell sign. In curved space the spin-curvature commutator contributes; squaring does not turn a spinor into a scalar.

The phase-symmetry current is

$$\begin{equation}
 j^\mu=\bar\psi\gamma^\mu\psi,\qquad \nabla_\mu j^\mu=0.
\end{equation} \tag{3.152}$$

Compatibility gives $\nabla_\mu\gamma^\nu=0$. The two terms in the divergence are $+im\bar\psi\psi$ and $-im\bar\psi\psi$ by the adjoint and field equations, so they cancel. This proof uses both equations and their actual mass/connection convention.

In even dimension an admitted chirality operator has $\gamma_*^2=I$ and anticommutes with each Clifford generator. In an oriented orthonormal frame in four dimensions with the displayed signature one may use $\gamma_*=i\gamma^0\gamma^1\gamma^2\gamma^3$. Then

$$\begin{equation}
 P_L=\tfrac12(I-\gamma_*),\qquad P_R=\tfrac12(I+\gamma_*),\qquad
 P_LP_R=0,\quad P_L+P_R=I.
\end{equation} \tag{3.153}$$

The projector identities follow by expanding their products and using $\gamma_*^2=I$. The Dirac adjoint interchanges the relevant chiral projector, so the scalar mass bilinear decomposes as

$$\begin{equation}
 m\bar\psi\psi
       =m(\bar\psi_L\psi_R+\bar\psi_R\psi_L).
\end{equation} \tag{3.154}$$

A possible scalar interaction is $\mathcal L_Y=-y\phi\bar\psi\psi$, with representation indices and invariant tensors when multiplets are used. Charges and symmetries determine whether such a term is allowed. These are conventional field-realization statements, not the native mass/Higgs construction developed in the Higgs-field discussion and the Mass discussion, and not an identification of organizational $\chi$ with $\gamma_*$.

Fermionic quantization uses the CAR and exterior-power Fock space already constructed. Even bilinears such as $\bar\psi\gamma^\mu\psi$ and $\bar\psi\psi$ have the appropriate parity for ordinary observables. A full quantum observable algebra additionally needs its representation, domains, topology and superselection data. A metadata expansion or historical trial operator is not thereby an endomorphism of fermionic Fock space.



<!-- ATLAS-BEGIN AERA-V03-0040 -->
<figure class="atlas-figure" id="figure-3-33" data-atlas-id="AERA-V03-0040">
<img src="../assets/derived/43ddb3564a66a0a17bd9cb9a195a22aa6b1640c0df26846e7e08cc00a9766920.svg" style="width:100%" alt="Clifford geometry fixes the free Dirac mass shell" />
<figcaption><strong>Figure 3.33. Clifford geometry fixes the free Dirac mass shell.</strong> This declared four-component Weyl representation obeys {γ<sup>μ</sup>,γ<sup>ν</sup>}=2g<sub>D</sub><sup>μν</sup>I with the source spinor signature (+,-,-,-). The right matrix is one quarter of Tr(γ<sup>μ</sup> γ<sup>ν</sup>); the left surfaces are the two free-energy branches at p<sub>y</sub>=0 and m=1. Diagonalizing H=α · p+β m gives each sign twice. In this convention the first-order Dirac equation implies (□<sub>D</sub>+m<sup>2</sup>)ψ=0 in flat space; translating g<sub>D</sub>=-g restores the earlier scalar mass-shell sign. On curved backgrounds the admitted spin structure and spin connection contribute curvature when the operator is squared. The source symmetrized action and its adjoint equation yield the conserved current. The energy surfaces are in momentum space and do not identify an arbitrary handoff bundle with a spinor bundle. <span class="figure-conditions">Conditions: Four-dimensional Weyl γ representation; signature (+,-,-,-), c=ℏ=1; Flat free-field dispersion, m=1, p<sub>y</sub>=0 slice; a curved spinor remains a spinor after squaring its operator.</span> <span class="figure-status">Calculated conventional Clifford representation.</span> <a class="figure-section" href="#section-3-53">§3.53</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V03-0040 -->



<!-- ATLAS-BEGIN AERA-V03-0090 -->
<figure class="atlas-figure" id="figure-3-34" data-atlas-id="AERA-V03-0090">
<img src="../assets/derived/7493c9a95d59dc02cf0a4c72dfd4be63ccd38593645171fedb425a2366f00351.svg" style="width:100%" alt="A frame rotation has a spinorial lift" />
<figcaption><strong>Figure 3.34. A frame rotation has a spinorial lift.</strong> The spin connection acts through the Clifford representation of an admitted frame connection. This declared spatial rotation subgroup illustrates its double-cover structure: the frame rotates by θ, while a spin-1/2 component is acted on by U(θ)=exp(-i θ σ<sub>z</sub>/2). The chosen component has phase exp(-i θ/2), producing the complex-coefficient helix. U(2π)=-I and U(4π)=I, whereas the corresponding frame has already closed at 2π. The minus sign is not by itself a distinguishable change of an isolated projective ray; relative phases matter in an interference comparison. This is a local representation illustration, not a claim that every background admits the required spin structure or that internal Yang-Mills curvature equals spin curvature. <span class="figure-conditions">Conditions: A declared spatial rotation subgroup and its Spin(3) lift; no spacetime trajectory is plotted; The helix axes are frame angle and real/imaginary spinor coefficient.</span> <span class="figure-status">Exact spin-representation geometry.</span> <a class="figure-section" href="#section-3-53">§3.53</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V03-0090 -->



<!-- ATLAS-BEGIN AERA-V03-0092 -->
<figure class="atlas-figure" id="figure-3-35" data-atlas-id="AERA-V03-0092">
<img src="../assets/derived/0b8ed225306de7b25546cf32768b8d5e59fc05752c25071c9944afb8a6500c15.svg" style="width:100%" alt="Chiral projection and mass have different roles" />
<figcaption><strong>Figure 3.35. Chiral projection and mass have different roles.</strong> In the declared Weyl representation γ<sub>*</sub>=diag(-I<sub>2</sub>,I<sub>2</sub>), so P<sub>L</sub>=(I-γ<sub>*</sub>)/2 and P<sub>R</sub>=(I+γ<sub>*</sub>)/2 are orthogonal complementary projectors. The vector (1,i/2,√(2),-i) has squared norm 17/4. Dividing by its norm gives the displayed left and right weights 5/17 and 12/17. The Dirac adjoint contains γ<sup>0</sup>, whose off-diagonal blocks produce the opposite-chirality mass terms exactly as in the source. These plots concern a representation and a bilinear, not an asserted time-dependent chirality oscillation or a selected particle state. Gauge representations and invariant tensors determine whether a proposed mass or Yukawa term is allowed. Native organizational chirality and the native mass/Higgs construction are not identified with these conventional matrices by shared terminology. <span class="figure-conditions">Conditions: Four-dimensional Weyl γ representation with the source (+,-,-,-) convention; One explicitly declared normalized coefficient vector; no physical preparation or mass-generation mechanism is inferred.</span> <span class="figure-status">Calculated chiral projector and bilinear identities.</span> <a class="figure-section" href="#section-3-53">§3.53</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V03-0092 -->

## 3.54 A specified free graviton representation and its boundary {#section-3-54}

The native graviton and its readable spin-two image were constructed in the graviton construction. A conventional quantum representation is an additional structure. On a suitable flat asymptotic background, after constraints and gauge have selected the two physical helicities, a free field may be represented by

$$\begin{equation}
 \widehat h^{q}_{\mu\nu}(x)=
 \sum_{\lambda=\pm2}\int d\mu(k)
 \left[\epsilon^{(\lambda)}_{\mu\nu}(k)a_{k\lambda}e^{-ikx}
   +\epsilon^{(\lambda)*}_{\mu\nu}(k)a_{k\lambda}^\dagger e^{ikx}\right].
\end{equation} \tag{3.155}$$

The measure, polarization normalization, vacuum and physical-mode inner product are specified by that representation. Its canonical algebra is

$$\begin{equation}
 [a_{k\lambda},a_{k'\lambda'}^\dagger]
       =\delta_{\lambda\lambda'}\delta_\mu(k,k'),\qquad
 [a,a]=[a^\dagger,a^\dagger]=0,
\end{equation} \tag{3.156}$$

where the delta distribution is normalized to the chosen measure. This is not deduced from a finite adjacency mode or a graph edge. It requires the canonical or symplectic normalization of the selected physical sector.

The source's leading conserved-source coupling can be realized with the field-normalization convention $g_{\mu\nu}=\bar g_{\mu\nu}
-\kappa_q h^q_{\mu\nu}$, giving

$$\begin{equation}
 S_{\mathrm{int}}=-\frac{\kappa_q}{2}
       \int h^q_{\mu\nu}T^{\mu\nu}\,d^4x,\qquad
 \partial_\mu T^{\mu\nu}=0.
\end{equation} \tag{3.157}$$

This sign follows from the Hilbert variation $\delta S_m=\tfrac12\int\sqrt{-g}\,T^{\mu\nu}\delta g_{\mu\nu}$. With the opposite field-normalization sign the interaction sign changes together with the field. The readable metric perturbation of the graviton construction is therefore $-\kappa_qh^q$ in this convention, not an independently changed native object. The scale $\kappa_q$ must be fixed by the canonical kinetic normalization and physical correspondence; it is not a new inferred native calibration. Under $\delta h^q_{\mu\nu}=2\partial_{(\mu}\xi_{\nu)}$, integration by parts gives $\delta S_{\mathrm{int}}=\kappa_q\int\xi_\nu\partial_\mu T^{\mu\nu}$ up to boundary terms. Conservation thus decouples this pure-gauge variation.

In a conventional harmonic-gauge flat-space realization, use $k_D^2=\omega^2-|\mathbf k|^2$ and the corresponding $(+---)$ momentum convention. A schematic massless Feynman kernel has the specified pole form

$$\begin{equation}
 D_{\mu\nu\rho\sigma}(k)
   =\frac{iP_{\mu\nu\rho\sigma}(k)}{k_D^2+i0}
        +\text{declared gauge-dependent terms}.
\end{equation} \tag{3.158}$$

The source does not select a universal numerator, gauge, normalization or causal prescription by giving this target. These must match the quadratic action and constraints. The native soft-factor and radiative-stability obligations remain those stated in the graviton construction; a free pole does not prove a complete interacting or ultraviolet-finite gravitational theory.



<!-- ATLAS-BEGIN AERA-V03-0041 -->
<figure class="atlas-figure" id="figure-3-36" data-atlas-id="AERA-V03-0041">
<img src="../assets/derived/e39c5f46fa227c6640f02b1a8184f72f26b110717e2411612752f745555f28f4.svg" style="width:100%" alt="Two transverse tensors carry helicity two" />
<figcaption><strong>Figure 3.36. Two transverse tensors carry helicity two.</strong> The source free quantum representation is built after constraints and gauge select two physical helicities on a suitable flat radiative background. Here e<sub>+</sub>=diag(1,-1,0)/√(2) and e<sub>×</sub> has xy=yx=1/√(2); both are transverse to k along z and trace free. The plotted small deformations use amplitude 0.24 cos(kz) only to display their real tensor action. Each transverse inset compares the undeformed dashed circle with the same tensor action at kz=0, exposing the 45-degree difference between the principal axes. Their complex combinations transform with exp(± 2i θ), giving helicity magnitude two. Quantizing these modes additionally retains the source measure, vacuum, canonical algebra and normalization. The declared metric convention g=$\bar g$-κ<sub>q</sub> h<sub>q</sub> fixes the sign of the conserved-source coupling. Internal gauge modes, this spacetime TT restriction, and native graviton identity retain their separate roles. <span class="figure-conditions">Conditions: Flat radiative TT sector, orthonormal polarization tensors; displayed ring deformation is a linear illustration; Amplitude 0.24 is a plotting choice; no detector calibration or native κ<sub>q</sub> is inferred.</span> <span class="figure-status">Calculated conventional TT polarization geometry.</span> <a class="figure-section" href="#section-3-54">§3.54</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V03-0041 -->

## 3.55 Semiclassical backreaction as a coupled problem {#section-3-55}

A chosen quantum matter state on a classical metric gives the conventional semiclassical equation

$$\begin{equation}
 G_{\mu\nu}[g]+\Lambda g_{\mu\nu}
   =\frac{8\pi G_N}{c^4}
        \langle\widehat T_{\mu\nu}\rangle_{\rho,g,\mathrm{ren}}.
\end{equation} \tag{3.159}$$

The subscript retains three separate inputs: the state, the background and the renormalization prescription. Changing the geometry changes the field problem defining the state and the expectation value. The equation is therefore a self-consistency problem, not a one-way annotation of a metric. The Bianchi identity requires the renormalized source to obey the compatible covariant conservation law, including any counterterm contributions placed on the geometric side. State selection, regularization, boundary conditions, stress fluctuations and approximation control remain necessary. Neither the current sectorwise classical tensor construction nor a recovery address supplies all of these quantum data.

### 3.56 Mode changes and particle production {#section-3-56}

For specified complete bosonic in/out mode bases, a Bogoliubov change can be written on compatible domains as

$$\begin{equation}
 b_i=\sum_j(\alpha_{ij}a_j+\beta_{ij}a_j^\dagger),\qquad
 \alpha\alpha^\dagger-\beta\beta^\dagger=I,\qquad
 \alpha\beta^{\mathsf T}-\beta\alpha^{\mathsf T}=0.
\end{equation} \tag{3.160}$$

The two matrix identities follow by inserting the expansion into $[b_i,b_k^\dagger]=\delta_{ik}$ and $[b_i,b_k]=0$. In the in-vacuum, only the $a_ja_k^\dagger$ contribution survives in $\langle b_i^\dagger
b_i\rangle$, so

$$\begin{equation}
 \langle0_{\mathrm{in}}|N_i^{\mathrm{out}}|0_{\mathrm{in}}\rangle
    =\sum_j|\beta_{ij}|^2.
\end{equation} \tag{3.161}$$

For infinitely many modes, the convergence and unitary implementability of the transformation are additional requirements. The formula is relative to the chosen modes, not an observer-independent particle count on every geometry. The ER interface "ER Foam and Pre-Geometric Connectivity" (source §5.10) separately requires $\rho_{\mathrm{ER}}\ge0$ and $\operatorname{Tr}\rho_{\mathrm{ER}}=1$ on a specified Hilbert space. ER connectivity alone selects neither this state nor a temperature: a Hamiltonian or modular generator, equilibrium or detector prescription, and unit normalization are additional data.



<!-- ATLAS-BEGIN AERA-V03-0042 -->
<figure class="atlas-figure" id="figure-3-37" data-atlas-id="AERA-V03-0042">
<img src="../assets/derived/5fbf8469ee06ef2a5fe5ebb06a33c4976c45115831021f11a67c89276ad510ea.svg" style="width:100%" alt="Squeezing preserves the canonical area" />
<figcaption><strong>Figure 3.37. Squeezing preserves the canonical area.</strong> The declared real one-mode family has α=cosh(r), β=sinh(r), so α² minus β² is exactly one and the second bosonic compatibility identity is automatic. In the a-vacuum, the b-mode occupation is sinh(r)². With Q=(b+b†)/√(2), P=(b-b†)/(i √(2)), its covariance is diag(exp(2r),exp(-2r))/2. The displayed unit covariance contours have constant area because det(V)=1/4, although their axes change. These are quadrature-state coordinates, not physical orbits. The mode bases and vacuum are specified for this finite example; infinite-mode convergence and implementability are additional conditions. <span class="figure-conditions">Conditions: One bosonic mode; real r; ℏ=1 for quadratures; a-vacuum input; No native mode basis, spacetime trajectory, or particle flux is inferred.</span> <span class="figure-status">Calculated conventional mode family.</span> <a class="figure-section" href="#section-3-56">§3.56</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V03-0042 -->

## 3.57 Horizon temperature, entropy and radiation {#section-3-57}

For a stationary nonextremal horizon, let $\kappa_H^{\mathrm{geom}}$ be the positive magnitude of the surface gravity in inverse-length units and the generator normalization used in the unified-gravity treatment. The semiclassical temperature and area entropy are

$$\begin{equation}
 T_H=\frac{\hbar c\,\kappa_H^{\mathrm{geom}}}{2\pi k_B},\qquad
 S_{\mathrm{BH}}=\frac{k_B A_H}{4\ell_P^2},\qquad
 \ell_P^2=\frac{G_N\hbar}{c^3}.
\end{equation} \tag{3.162}$$

For Schwarzschild,

$$\begin{equation}
 T_H=\frac{\hbar c^3}{8\pi G_NMk_B},\qquad
 S_{\mathrm{BH}}=\frac{4\pi k_BG_NM^2}{\hbar c}.
\end{equation} \tag{3.163}$$

The area formula alone is not a microscopic state count. The thermal scale can be checked geometrically near a simple static horizon: with length-valued Euclidean time $\tau$, the regular near-horizon two-metric is $d\rho^2+(\kappa_H^{\mathrm{geom}}\rho)^2d\tau^2$. Absence of a conical defect requires period $2\pi/\kappa_H^{\mathrm{geom}}$. Identifying it with the equilibrium Euclidean-time period $\hbar c/(k_BT)$ yields the displayed temperature. This check assumes the regular equilibrium/analytic continuation conditions; it is not a proof of particle flux for arbitrary dynamical horizons.

The thermodynamic first law and four-dimensional asymptotically flat Einstein--Maxwell Smarr relation are, with physical energy retained,

$$\begin{align}
 \delta(Mc^2)&=T_H\delta S_{\mathrm{BH}}
                  +\Omega_H\delta J+\Phi_H\delta Q,\\
 Mc^2&=2T_HS_{\mathrm{BH}}+2\Omega_HJ+\Phi_HQ.
\end{align} \tag{3.164}$$

They are statements about the stationary family and its charge normalization; different actions or asymptotics can alter them. In the neutral Schwarzschild case differentiating the explicit entropy gives $T_H\,dS_{\mathrm{BH}}=c^2dM$, directly checking the factors.

For an ideal bosonic mode of positive energy $\epsilon=\hbar\omega$, the normalized Gibbs probabilities are $(1-e^{-\beta\epsilon})e^{-n\beta\epsilon}$, with $\beta=(k_BT_H)^{-1}$. Differentiating the geometric series gives

$$\begin{equation}
 \langle N_\omega\rangle=\frac1{e^{\beta\hbar\omega}-1}.
\end{equation} \tag{3.165}$$

For a fermionic two-occupation mode the analogous partition sum gives $1/(e^{\beta\epsilon}+1)$. Greybody factors, rotation and charge modify the asymptotic spectrum. For a specified species the conventional form is

$$\begin{equation}
 \frac{dN}{dt\,d\omega}
   =\frac1{2\pi}\sum_{\ell,m_\varphi}
    \frac{\mathcal T_{\ell m_\varphi}(\omega)}
    {\exp\!\left[(\hbar\omega-\hbar m_\varphi\Omega_H-q\Phi_H)
                                /(k_BT_H)\right]\mp1}.
\end{equation} \tag{3.166}$$

$m_\varphi$ is the total axial angular momentum eigenvalue in units of the reduced Planck constant. Periodic modes have integer labels. Modes changing sign under a full turn have half-integer labels. In the denominator the upper minus sign applies to bosons and the lower plus sign to fermions. The rotational energy term includes $\hbar$. The transmission/absorption convention must be chosen consistently in superradiant regimes; the simple positive-frequency thermal formula cannot be applied with an unexamined sign. These factors and species content are inputs, not values recovered from a source address alone.

Power and mass balance are

$$\begin{equation}
 L_H=\int_0^\infty\hbar\omega\,
                      \frac{dN}{dt\,d\omega}\,d\omega,\qquad
 \frac{dM}{dt}=-\frac{L_H}{c^2},
\end{equation} \tag{3.167}$$

when accretion and other energy exchanges are neglected. If the admitted semiclassical model has $L_H=\mathcal C/M^2$ with a fixed positive coefficient, integration gives

$$\begin{equation}
 M(t)^3=M_0^3-\frac{3\mathcal C}{c^2}t.
\end{equation} \tag{3.168}$$

This explains the $M_0^3$ lifetime scaling in that approximation. It does not justify continuing the approximation to a microscopic endpoint or determine the coefficient without the spectrum. Compare "Black-Hole Thermodynamics and Radiation" (source §§84.5--84.11). Here $c^2$ converts a mass rate to a power, and $\hbar m_\varphi$ is the axial angular momentum in the repaired historical spectrum.

For an exact de Sitter horizon of radius $L$, the same conventional normalization gives

$$\begin{equation}
 T_{\mathrm{dS}}=\frac{\hbar c}{2\pi k_BL},\qquad
 S_{\mathrm{dS}}=\frac{\pi k_BL^2}{\ell_P^2}.
\end{equation} \tag{3.169}$$

This is a cosmological-horizon thermodynamic example. Its background dynamics and general cosmological interpretation remain in the cosmology discussion; it is not a black-hole event horizon by another name.

For a specified surface and renormalized bulk state, generalized entropy is

$$\begin{equation}
 S_{\mathrm{gen}}[X]=\frac{k_B\operatorname{Area}(X)}{4\ell_P^2}
                         +S_{\mathrm{bulk}}[X].
\end{equation} \tag{3.170}$$

The generalized second law $dS_{\mathrm{gen}}/dt\geq0$ has its appropriate semiclassical hypotheses; it is not a consequence of the area term alone during evaporation. A quantum extremal surface satisfies

$$\begin{equation}
 \delta_XS_{\mathrm{gen}}[X]=0.
\end{equation} \tag{3.171}$$

The surface class, homology, renormalization and state dependence are part of this variational problem. A stationary condition is not itself a proof of global minimization or of a native information-recovery map.



<!-- ATLAS-BEGIN AERA-V03-0043 -->
<figure class="atlas-figure" id="figure-3-38" data-atlas-id="AERA-V03-0043">
<img src="../assets/derived/10d86a0e278adcd3a8201d926ad8b3f096f136181a5f6d5fec0d0d93173b6220.svg" style="width:100%" alt="Regularity fixes the thermal period" />
<figcaption><strong>Figure 3.38. Regularity fixes the thermal period.</strong> The local Euclidean metric is d(ρ)<sup>2</sup>+(κ ρ)<sup>2</sup> d(τ)<sup>2</sup> with length-valued Euclidean time. For period β<sub>τ</sub>, set α=κ β<sub>τ</sub>/(2π). The embedded surface (α ρ cos(θ),α ρ sin(θ),√(1-α²)ρ) realizes the displayed cone for 0&lt;α≤1. α=1 gives a regular plane; α=0.78 has a conical deficit. Equating the regular period with ℏ c/(k<sub>B</sub> T) gives the source temperature. The right panel evaluates only the neutral Schwarzschild scalings $T/T_0=M_0/M$ and $S/S_0=(M/M_0)^2$. The area entropy requires the stated semiclassical assumptions and is not an evaluated microscopic count; equilibrium regularity alone does not determine an arbitrary dynamical particle flux. <span class="figure-conditions">Conditions: Stationary nonextremal horizon with fixed generator normalization; Euclidean regularity assumptions; neutral Schwarzschild family on the right; no microstate count.</span> <span class="figure-status">Conditional semiclassical geometry.</span> <a class="figure-section" href="#section-3-57">§3.57</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V03-0043 -->



<!-- ATLAS-BEGIN AERA-V03-0126 -->
<figure class="atlas-figure" id="figure-3-39" data-atlas-id="AERA-V03-0126">
<img src="../assets/derived/d96933a051dfbb82718121af75b495f926f66b70aadc9da32e4fd39a3ca85dc9.svg" style="width:100%" alt="Transmission reshapes the emitted spectrum" />
<figcaption><strong>Figure 3.39. Transmission reshapes the emitted spectrum.</strong> For one neutral, nonrotating channel set x=ℏ ω/(k<sub>B</sub> T) and choose Γ(x)=x²/(1+x²). This is an explicitly illustrative transmission function, not a numerical solution of a black-hole scattering potential. The occupation spectrum is Γ/(exp(x) − 1) for bosons and Γ/(exp(x) + 1) for fermions, with the common 1/(2π) restored in the dimensional formula. Multiplying by x gives the plotted energy integrands; integration gives L=(k<sub>B</sub> T)<sup>2</sup>/(2π ℏ) times their dimensionless areas. Rotation, charge, species multiplicities and superradiant sign conventions have been excluded from this example rather than assigned arbitrary values. <span class="figure-conditions">Conditions: One channel; neutral nonrotating limit; fixed positive T; Chosen bounded Γ is illustrative; no actual species luminosity or evaporation coefficient claimed.</span> <span class="figure-status">Declared spectral example.</span> <a class="figure-section" href="#section-3-57">§3.57</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V03-0126 -->



<!-- ATLAS-BEGIN AERA-V03-0128 -->
<figure class="atlas-figure" id="figure-3-40" data-atlas-id="AERA-V03-0128">
<img src="../assets/derived/1f7c0815467e9eb37cd9829ea65f219ca7019754a063c610bf1d2623722ee7cb.svg" style="width:100%" alt="The mass-loss model has a controlled time range" />
<figcaption><strong>Figure 3.40. The mass-loss model has a controlled time range.</strong> With a fixed positive coefficient C and no accretion or other exchange, dM/dt=-C/(c² M²) integrates to M(t)³=M<sub>0</sub>³-3Ct/c². The left family varies the initial mass in units of an arbitrary reference M<sub>*</sub>; its horizontal time coordinate is 3Ct/(c² M<sub>*</sub>³). The right curves use u=t/t<sub>*</sub> and the inherited Schwarzschild temperature scaling: M/M<sub>0</sub>=(1-u)<sup>1/3</sup>, T/T<sub>0</sub>=(1-u)<sup>−1/3</sup>, $L/L_0=(1-u)^{-2/3}$. Rendering stops at u=0.94. Neither the terminal continuation nor C follows without species, transmission and validity information. The formal lifetime scale is proportional to M<sub>0</sub>³ within this declared approximation. <span class="figure-conditions">Conditions: Fixed C&gt;0; neutral Schwarzschild scaling; no accretion; 0≤t/t<sub>*</sub>≤0.94 displayed; C is not inferred from native fields.</span> <span class="figure-status">Conditional semiclassical scaling.</span> <a class="figure-section" href="#section-3-57">§3.57</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V03-0128 -->



<!-- ATLAS-BEGIN AERA-V03-0129 -->
<figure class="atlas-figure" id="figure-3-41" data-atlas-id="AERA-V03-0129">
<img src="../assets/derived/adbd9194aa5359d6a4a464a3524c51deabb9e8342d7ea24d9f59e00e762e5400.svg" style="width:100%" alt="A cosmological horizon has its own thermal scale" />
<figcaption><strong>Figure 3.41. A cosmological horizon has its own thermal scale.</strong> For an exact four-dimensional de Sitter background the cosmological horizon has area 4π L². Applying the source normalization gives T=ℏ c/(2π k<sub>B</sub> L) and S=π k<sub>B</sub> L²/$\ell_P^2$. The sphere depicts a chosen horizon cross-section and its radius; it is not an embedding of the complete de Sitter spacetime. Relative to any fixed reference radius $L_0$, temperature decreases as $L_0/L$ and the area entropy increases as $(L/L_0)^2$. This is a conventional cosmological-horizon thermodynamic example with its equilibrium and background assumptions, not a relabeling of a black-hole event horizon or a new cosmological dynamics. <span class="figure-conditions">Conditions: Exact de Sitter background in four dimensions; Fixed horizon-generator convention; spatial cross-section illustration only.</span> <span class="figure-status">Exact conventional de Sitter example.</span> <a class="figure-section" href="#section-3-57">§3.57</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V03-0129 -->



<!-- ATLAS-BEGIN AERA-V03-0193 -->
<figure class="atlas-figure" id="figure-3-42" data-atlas-id="AERA-V03-0193">
<img src="../assets/derived/4871ed1331457bb70ef8a2e2fca6a7784f0ee45a7e0af16f2c28ec08a74de103.svg" style="width:100%" alt="Stationarity does not select a unique minimum" />
<figcaption><strong>Figure 3.42. Stationarity does not select a unique minimum.</strong> This declared two-parameter functional illustration uses dimensionless entropy units: the area contribution is u²+v²+2 and the bulk contribution is (u²-1)²+0.15u+1. Their sum is u⁴-u²+v²+0.15u+4. Stationary points have v=0 and 4u³-2u+0.15=0. The two outer roots are minima, while the middle root is a saddle because its u Hessian is negative and its v Hessian is positive. The lower outer minimum is the global minimum of this chosen polynomial family. The source quantum-extremal-surface equation imposes stationarity; admissible surfaces, homology, renormalization and the quantum state must still be supplied to select a physical solution. Neither plotting parameter is time, so the landscape does not test the generalized second law or construct a native recovery map. <span class="figure-conditions">Conditions: Explicit positive area and bulk terms in a mathematical two-parameter family; No physical surface/state assignment; source variational and generalized-second-law hypotheses retained.</span> <span class="figure-status">Declared variational-functional example.</span> <a class="figure-section" href="#section-3-57">§3.57</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V03-0193 -->

## 3.58 Interior geometry and quantum information are separate data {#section-3-58}

In the static spherical chart of the unified-gravity treatment, the sign of $f$ distinguishes its exterior/interior coordinate regions. Charged or rotating families can have distinct roots $r_+$ and $r_-$; an inner Cauchy horizon bounds prediction from initial data rather than providing an information-recovery theorem. A trapping tube $\bigcup_vS_v$ has marginal leaves with $\theta_{(\ell)}|_{S_v}=0$ and the additional outer/causal conditions already stated. These geometric facts do not define a factorization of the quantum state space.

The source's mass-inflation template

$$\begin{equation}
 m(v)\sim m_0e^{\kappa_-v}
\end{equation} \tag{3.172}$$

is a conditional asymptotic model for specified perturbations near an unstable inner horizon. The sign/normalization of $\kappa_-$ and the advanced parameter must match that approximation. It is not an exact native interior equation or a universal law for every black-hole state.

For an admitted factorization, the reduced exterior state is $\rho_{\mathrm{out}}=\operatorname{Tr}_{\mathrm{in}}\rho_{\mathrm{total}}$. A Gibbs representation

$$\begin{equation}
 \rho_{\mathrm{HH}}=Z^{-1}e^{-\beta_H\widehat H}
\end{equation} \tag{3.173}$$

describes an equilibrium state when the trace exists and the geometric regularity/analyticity requirements are satisfied. In general field theory thermal equilibrium is formulated by the KMS condition rather than assuming a trace-class Gibbs density. With $A(t)=e^{iHt/\hbar}Ae^{-iHt/\hbar}$, the analytic equilibrium relation is

$$\begin{equation}
 \langle A(t)B\rangle_\beta
      =\langle B A(t+i\hbar\beta)\rangle_\beta.
\end{equation} \tag{3.174}$$

Where Gibbs traces and analytic products are valid, it follows by cyclicity and $A(t+i\hbar\beta)=e^{-\beta H}A(t)e^{\beta H}$. These hypotheses matter near horizons and on infinite systems.

BulkHorMap is the proposed encoding that takes bulk states to horizon states.

A proposed bulk-to-horizon encoding must supply an actual map

$$\begin{equation}
 \mathrm{BulkHorMap}_{B\to H}:\mathcal X_{\mathrm{bulk}}
                     \longrightarrow\mathcal X_{\mathrm{horizon}}.
\end{equation} \tag{3.175}$$

Exact recovery on a domain $\mathcal D$ would require $\mathcal R\circ\mathrm{BulkHorMap}_{B\to H}=\operatorname{id}_{\mathcal D}$. The left inverse would prove injectivity on $\mathcal D$: equal images imply equal inputs after applying $\mathcal R$. The area entropy and an address for this map do not establish the map or that injectivity. Likewise closed unitary evolution $\rho_f=U\rho_iU^\dagger$ preserves the state spectrum, but an evaporating geometry and its readable subsystem need an explicit realization of that closure. The native horizon-state count, evaporation dynamics and information-transfer curve remain the supplied open scientific obligations; the unresolved White-State interaction is not filled by a Gibbs state or an entropy formula.

## 3.59 Complete thermal and recovery contracts {#section-3-59}

The historical thermodynamic and interior records have different types:

$$\begin{equation}
 \begin{aligned}
 \mathfrak T_{\mathrm{rec}}={}&(A_H,\kappa_H,T_H,S_{\mathrm{BH}},
                       \Gamma,L_H,S_{\mathrm{gen}},\\
                      &\mathcal A,\mathcal P,\mathcal U),\\
 \mathfrak I_{\mathrm{rec}}={}&(\mathcal X_{\mathrm{in}},\mathcal X_{\mathrm{out}},
                   \mathcal H_C,\mathcal H_T,\Pi,\mathcal R,\\
                      &S_{\mathrm{gen}},\mathcal A,\mathcal P,\mathcal U).
 \end{aligned}
\end{equation} \tag{3.176}$$

In the first, $\Gamma$ denotes the source's spectral transmission data, not a connection or QFT field section. It is represented by $\mathcal T_{\ell m}$ in the species-dependent spectrum already displayed. In the second, state spaces, Cauchy/trapping horizons, encoding and recovery maps remain separate. Both records retain assumptions, provenance and unresolved data. The equations preceding them evaluate conventional instances; none of their fields supplies the missing native microscopic state count or an evaporation endpoint.

### 3.60 An explicit finite equilibrium check {#section-3-60}

The KMS identity above can be checked without an unspoken cyclic exchange of unbounded operators. In a finite-dimensional example let $H|a\rangle=E_a|a\rangle$, $Z=\sum_a e^{-\beta E_a}$, and let $A,B$ be arbitrary matrices. With real time in physical units, direct expansion gives

$$\begin{equation}
 \langle A(t)B\rangle_\beta
 =Z^{-1}\sum_{a,b}e^{-\beta E_a}
       e^{i(E_a-E_b)t/\hbar}A_{ab}B_{ba}.
\end{equation} \tag{3.177}$$

For the reversed product at complex time, the matrix element carries the factor $e^{i(E_b-E_a)t/\hbar}e^{-\beta(E_b-E_a)}$. Consequently

$$\begin{equation}
 \begin{aligned}
 \langle B A(t+i\hbar\beta)\rangle_\beta
  &=Z^{-1}\sum_{a,b}e^{-\beta E_b}
          e^{i(E_b-E_a)t/\hbar}B_{ab}A_{ba}\\
  &=\langle A(t)B\rangle_\beta,
 \end{aligned}
\end{equation} \tag{3.178}$$

where the last step exchanges the two finite summation indices. This is a full proof on the stated finite carrier. Infinite systems instead require the analytic-domain, state and convergence conditions of the source's KMS formulation; the finite proof does not establish those missing data on every black-hole background.



<!-- ATLAS-BEGIN AERA-V03-0139 -->
<figure class="atlas-figure" id="figure-3-43" data-atlas-id="AERA-V03-0139">
<img src="../assets/derived/3f1c8153e0779022af68f20879ecac3a4cbec1fad6d1f83f6c76ff8ac6c37254.svg" style="width:100%" alt="Thermal equilibrium passes a finite KMS check" />
<figcaption><strong>Figure 3.43. Thermal equilibrium passes a finite KMS check.</strong> The finite carrier has H=diag(0,1,2.4), β=0.8 and ℏ=1. The normalized Gibbs probabilities are plotted at right. The left curve evaluates Tr(ρ<sub>β</sub> A(t)B), while the points evaluate Tr(ρ<sub>β</sub> B A(t+i β)) using the same explicitly declared Hermitian, noncommuting matrices in the rendering script. The two evaluations agree to numerical precision by the source finite spectral proof. $A_{01}=0.9$, $A_{12}=0.65i$, $A_{22}=0.25$; $B_{00}=0.1$, $B_{01}=0.6i$, $B_{02}=0.4$, $B_{12}=0.7$, $B_{22}=-0.2$, with conjugate transpose entries and remaining entries zero. The three-dimensional curve uses real correlation, imaginary correlation and time as display axes. It is a finite equilibrium demonstration; it does not construct a Hartle-Hawking state on an unspecified spacetime or settle infinite-system KMS domains. <span class="figure-conditions">Conditions: Three-dimensional Hilbert space; declared Hamiltonian and matrices; β=0.8; ℏ=1; Finite Gibbs trace; no identification with native horizon microstates.</span> <span class="figure-status">Exact finite-dimensional equilibrium example.</span> <a class="figure-section" href="#section-3-60">§3.60</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V03-0139 -->

### 3.61 What an entropy value cannot recover {#section-3-61}

Even complete entropy data at a single state are not an encoding dictionary. For example the two distinct qubit states

$$\begin{equation}
 \rho_0=|0\rangle\langle0|,\qquad
 \rho_1=|1\rangle\langle1|,\qquad S(\rho_0)=S(\rho_1)=0
\end{equation} \tag{3.179}$$

have the same spectrum and entropy. A proposed recovery function of the entropy alone would have to send the same input zero to both states, which is impossible. More generally $U\rho U^\dagger$ has the same spectrum as $\rho$, but may be a distinct density operator in the fixed observable representation. This proves the specific nonimplication from an area/entropy value to a state dictionary. It does not rule out a richer supplied encoding on an admitted domain. Such an encoding must pass the explicit left-inverse test already stated, while preserving subsystem, algebra and provenance data.

## 3.62 Constructed channels and the complete recovery contracts {#section-3-62}

This section completes the finite-dimensional constructions used in "Holographic Transfer Law"--"Information Conservation Across Projections" and the convention record "Quantum and Field-Theory Conventions". The proofs concern explicitly defined linear maps on matrix algebras. They neither identify a native phase encoder nor quantize a source object merely because its title contains "information." The historical record fields below are comparison schemas, not newly installed QMO objects.

### 3.63 From complete positivity to an explicit finite channel {#section-3-63}

Let $\mathcal E:\mathcal B(\mathcal H_X)\to\mathcal B(\mathcal H_Y)$ be complex linear, with both Hilbert spaces finite-dimensional. Choose an orthonormal input basis $|i\rangle$, and use the unnormalized vector $|\Omega\rangle=\sum_i|i\rangle\otimes|i\rangle$. Its Choi matrix is

$$\begin{equation}
 J_{\mathcal E}=\sum_{i,j}|i\rangle\langle j|\otimes
          \mathcal E(|i\rangle\langle j|)
       =(\operatorname{id}\otimes\mathcal E)
          (|\Omega\rangle\langle\Omega|).
\end{equation} \tag{3.180}$$

Complete positivity makes this matrix positive semidefinite. Conversely, suppose $J_{\mathcal E}\succeq0$. Its finite spectral decomposition can be written $J_{\mathcal E}=\sum_a|v_a\rangle\langle v_a|$, with square roots of positive eigenvalues included in $v_a$. Define $K_a$ uniquely by $|v_a\rangle=\sum_i|i\rangle\otimes K_a|i\rangle$. Equating the $(i,j)$ input blocks and extending linearly gives

$$\begin{equation}
 \mathcal E(X)=\sum_a K_aXK_a^\dagger .
\end{equation} \tag{3.181}$$

For any auxiliary dimension $r$ and positive $Z$ on $\mathbb C^r\otimes\mathcal H_X$, its image is the sum of the positive matrices $(I_r\otimes K_a)Z(I_r\otimes K_a)^\dagger$. This proves complete positivity in every auxiliary dimension, not merely positivity on the input space. Trace preservation is equivalent to

$$\begin{equation}
 \operatorname{Tr}\mathcal E(X)
   =\operatorname{Tr}\!\left(X\sum_aK_a^\dagger K_a\right)
   =\operatorname{Tr}X\quad\hbox{for every }X
 \quad\Longleftrightarrow\quad
 \sum_aK_a^\dagger K_a=I_X .
\end{equation} \tag{3.182}$$

The converse uses nondegeneracy of the matrix trace pairing; it is not an assertion from the name of the map. With this condition, $W\psi=\sum_aK_a\psi\otimes|a\rangle$ satisfies $W^\dagger W=I_X$, and partial trace of $WXW^\dagger$ gives $\mathcal E(X)$. This explicitly constructs a finite environment for every such channel. An arbitrary infinite-dimensional field algebra requires its own normality, domain and representation hypotheses; the finite proof does not supply them.

For the image decoder in Section 3.67, put $Q=I_Y-VV^\dagger$ and diagonalize $\rho_*=\sum_jp_j|j\rangle\langle j|$. If $|a\rangle$ is an orthonormal basis of $Q\mathcal H_Y$, its Kraus operators can be taken as

$$\begin{equation}
 K_0=V^\dagger,\qquad
 K_{ja}=\sqrt{p_j}|j\rangle\langle a|,\qquad
 K_0^\dagger K_0+\sum_{j,a}K_{ja}^\dagger K_{ja}=VV^\dagger+Q=I_Y.
\end{equation} \tag{3.183}$$

They yield exactly $\mathcal R(X)=V^\dagger XV+\operatorname{Tr}(QX)\rho_*$. Since $QV=0$, recovery of $V\rho V^\dagger$ is $\rho$. This verifies both complete positivity and the extension outside the encoded image.



<!-- ATLAS-BEGIN AERA-V03-0045 -->
<figure class="atlas-figure" id="figure-3-44" data-atlas-id="AERA-V03-0045">
<img src="../assets/derived/7890f986ef93219fd04f0779e8e504dc9e51b421b5d7809374aa9baa9ac65d84.svg" style="width:100%" alt="A channel reshapes quantum-state geometry" />
<figcaption><strong>Figure 3.44. A channel reshapes quantum-state geometry.</strong> This declared qubit amplitude-damping channel uses $K_0=\operatorname{diag}(1,\sqrt{1-\gamma})$ and $K_1=\sqrt{\gamma}|0\rangle\langle1|$, with γ=0.35. Its Bloch image is (√(1-γ)x,√(1-γ)y,(1-γ)z+γ). The outer sphere denotes the original state ball; the teal ellipsoid is its image. The input-first, output-second Choi matrix is built from the unnormalized maximally entangled vector and has eigenvalues 0,0,γ,2-γ. Its output partial trace is $I_{2}$. Stacking the Kraus maps constructs an environment-first Stinespring isometry W with W† W=$I_{2}$. These calculations instantiate the source finite-channel construction, including complete positivity and trace preservation. They do not choose a native phase encoder or assign an infinite-dimensional field algebra this finite carrier. <span class="figure-conditions">Conditions: Qubit matrices over C; γ=0.35; input-first Choi ordering; state-space embedding only.</span> <span class="figure-status">Calculated declared finite-dimensional example.</span> <a class="figure-section" href="#section-3-63">§3.63</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V03-0045 -->

### 3.64 Distinguishability and repeated recovery budgets {#section-3-64}

For Hermitian $X$, write its spectral positive and negative parts as $X=X_+-X_-$, where $X_\pm\succeq0$ and $\|X\|_1=\operatorname{Tr}X_++\operatorname{Tr}X_-$. A positive trace-preserving map therefore obeys

$$\begin{equation}
 \|\mathcal E(X)\|_1
 \le\|\mathcal E(X_+)\|_1+\|\mathcal E(X_-)\|_1
 =\operatorname{Tr}X_++\operatorname{Tr}X_-=\|X\|_1.
\end{equation} \tag{3.184}$$

The equality uses positivity, for which trace norm equals trace. Applied to $X=\rho-\sigma$, this bounds state distinguishability. It is not a claim that arbitrary non-Hermitian operators contract under every positive map. Complete positivity permits the same Hermitian argument after adjoining any reference system.

For a sequence of actual CPTP steps $\mathcal E_j$ and ideal CPTP steps $\mathcal F_j$ with matching spaces, suppose $\|\mathcal E_j(\rho)-\mathcal F_j(\rho)\|_1\le\varepsilon_j$ for every state in the stated step domain. Set $\rho_j=\mathcal E_j(\rho_{j-1})$ and $\sigma_j=\mathcal F_j(\sigma_{j-1})$, with equal initial states. If all ideal intermediate states lie in those domains, then

$$\begin{align}
 \|\rho_j-\sigma_j\|_1
 &\le\|\mathcal E_j(\rho_{j-1}-\sigma_{j-1})\|_1
       +\|(\mathcal E_j-\mathcal F_j)(\sigma_{j-1})\|_1\\
 &\le\|\rho_{j-1}-\sigma_{j-1}\|_1+\varepsilon_j,\qquad
 \|\rho_n-\sigma_n\|_1\le\sum_{j=1}^n\varepsilon_j .
\end{align} \tag{3.185}$$

For a code-restricted estimate, remaining inside the admitted code at every use is an additional hypothesis. A bound including all entangled references must itself hold after stabilization; a state-only estimate does not imply it. These are usable sufficient tests for a proposed cycle-memory process, not a construction of that still-unspecified process.



<!-- ATLAS-BEGIN AERA-V03-0046 -->
<figure class="atlas-figure" id="figure-3-45" data-atlas-id="AERA-V03-0046">
<img src="../assets/derived/69675a543a39438c042fc056b6a5e450ce14bdf37b5c8cb9d2bb39118ae48a9a.svg" style="width:100%" alt="The unhalved trace-norm error stays below both the summed step budget and the state trace-norm ceiling of two." />
<figcaption><strong>Figure 3.45. Repeated errors have a controlled total budget.</strong> The ideal step is the identity and the declared actual step is E(ρ)=(1-η)ρ+η $I_{2}$/2, η=0.07. Beginning with a pure qubit, n actual steps produce an unhalved trace-norm error 1-(1-η)<sup>n</sup> from the ideal state. The dashed line is the source telescoping budget n η; it may exceed the universal state trace-norm ceiling 2 and then becomes loose. The source proof applies positive trace-preserving contraction to Hermitian state differences and requires every ideal intermediate state to remain inside the stated step domain. A guarantee with arbitrary entangled reference systems must be supplied on that stabilized domain; this state-only calculation does not establish one. The steps are a declared channel example, not a recovered native cycle process. <span class="figure-conditions">Conditions: Qubit depolarization; pure initial state; η=0.07; unhalved trace norm.</span> <span class="figure-status">Calculated state-only error budget.</span> <a class="figure-section" href="#section-3-64">§3.64</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V03-0046 -->

### 3.65 Quantum domains and variational conventions {#section-3-65}

Our finite proofs choose $\mathbb K=\mathbb C$ and an inner product conjugate-linear in its first argument. Self-adjoint observables retain their domains. For unbounded $A$, the pure-state expression $\langle\psi,A\psi\rangle$ requires $\psi\in D(A)$; a mixed-state expectation requires integrability against its spectral measure, not just the formal string $\operatorname{Tr}(\rho A)$. For bounded Borel projections, $\operatorname{Tr}(\rho E_A(\Delta))$ is always defined for a trace-class density operator. The commutator $AB-BA$ requires the intersection of the product domains. A self-adjoint Hamiltonian defines $U(t)=e^{-itH/\hbar}$ by spectral functional calculus; differentiating a state trajectory requires the appropriate generator domain.

For a first-derivative field Lagrangian density, the general stationarity calculation underlying the scalar examples is

$$\begin{align}
 S[\phi]&=\int_X\mathcal L(\phi^a,\partial_\mu\phi^a,x)\,d^nx,\\
 \delta S&=\int_X\left[
    \frac{\partial\mathcal L}{\partial\phi^a}
    -\partial_\mu\frac{\partial\mathcal L}
                            {\partial(\partial_\mu\phi^a)}
                          \right]\delta\phi^a\,d^nx,
 \qquad
 \pi_a=\frac{\partial\mathcal L}{\partial(\partial_0\phi^a)} .
\end{align} \tag{3.186}$$

Integration by parts removes the boundary term for compactly supported variations. For sufficiently regular fields, the fundamental lemma applied to each independent variation sets the displayed bracket to zero. Curved measures may be absorbed into a density or treated covariantly; boundary actions and constrained Legendre transforms require their own analysis. This proves the conditional Euler--Lagrange statement, not an action or quantization for every named native object.

## 3.66 Boundary encoding, tensor networks and exact recovery {#section-3-66}

"Holographic Transfer Law"--"Information Conservation Across Projections" supply a conventional quantum-information scaffold and separate native obligations. We give the mathematics of that scaffold, including the recoverability conditions, without identifying an arbitrary ER graph with a constructed quantum code. Finite dimensions are assumed throughout this section unless a stronger domain is explicitly stated.

### 3.67 Isometric encodings and the information-loss distinction {#section-3-67}

Let $V:\mathcal H_C\to\mathcal H_B$ obey $V^\dagger V=I_C$. Then

$$\begin{equation}
 P_C=VV^\dagger,\qquad P_C^2=VV^\dagger VV^\dagger=P_C,
 \qquad P_C^\dagger=P_C .
\end{equation} \tag{3.187}$$

Thus $P_C$ is the orthogonal projector onto the encoded image, not necessarily the identity on the full boundary space. The map $\rho\mapsto V\rho V^\dagger$ preserves trace and nonzero eigenvalues: if $\rho|j\rangle=p_j|j\rangle$, the orthonormal vectors $V|j\rangle$ have the same eigenvalues in the image. It therefore preserves von Neumann entropy and inner products of pure states. A decoder on the image is $X\mapsto V^\dagger XV$; a trace-preserving extension to all boundary states is

$$\begin{equation}
 \mathcal R(X)=V^\dagger P_CXP_CV+
        \operatorname{Tr}[(I-P_C)X]\,\rho_* ,
\end{equation} \tag{3.188}$$

where $\rho_*$ is any fixed density operator on the code. The two positive contributions form a completely positive trace-preserving map, and $\mathcal R(V\rho V^\dagger)=\rho$.

By contrast, a general channel $\mathcal E(\rho)=\sum_aK_a\rho K_a^\dagger$ with $\sum_aK_a^\dagger K_a=I$ preserves total probability but need not preserve information. For example a qubit reset

$$\begin{equation}
 K_0=|0\rangle\langle0|,\quad
 K_1=|0\rangle\langle1|,\qquad
 \mathcal E(\rho)=|0\rangle\langle0|\operatorname{Tr}\rho
\end{equation} \tag{3.189}$$

maps two different pure inputs to the same output. No decoder can recover both, since applying it to the common output would have to give two different results. This explicitly distinguishes trace conservation from recoverability across a projection.

For a linear map $\Pi:X\to Y$, the ambiguity directions are $\ker\Pi$. A left inverse on a nonempty admissible set $A$ requires

$$\begin{equation}
 \ker\Pi\cap(A-A)=\{0\}.
\end{equation} \tag{3.190}$$

Indeed $\Pi x_1=\Pi x_2$ is equivalent to $x_1-x_2\in\ker\Pi$; injectivity on $A$ is precisely this condition. Auxiliary records can enlarge the output and restore injectivity, but their contents and preservation rule must be specified. A formal information invariant would separately require $I_Y(\Pi x)=I_X(x)$ or a quantified loss bound. A graph connection or vertical-chain relation proves neither assertion.



<!-- ATLAS-BEGIN AERA-V03-0048 -->
<figure class="atlas-figure" id="figure-3-46" data-atlas-id="AERA-V03-0048">
<img src="../assets/derived/5c2bf1c1d841e06b6acd938ddfe0421ff90e1f59e8943e38573f83be1497f2d7.svg" style="width:100%" alt="A dashed diagonal joins cube vertices 000 and 111. The two columns select these endpoints." />
<figcaption><strong>Figure 3.46. A logical qubit has a recoverable encoded image.</strong> The declared encoder sends |0⟩ to |000⟩ and |1⟩ to |111⟩. The cube is only an arrangement of eight computational-basis labels; its two highlighted vertices span a two-dimensional logical image in $\mathbb{C}^8$. V† V=$I_{2}$, whereas P=VV† is a rank-two projector on $\mathbb{C}^8$. The complete decoder R(X)=V† X V+Tr[($I_{8}$-P)X]ρ<sub>∗</sub> uses ρ<sub>∗</sub>=$I_{2}$/2 and recovers every encoded state exactly. The source supplies a Kraus construction for this trace-preserving extension. The encoder also factors into the directed isometries |b⟩ to |bb⟩ and |ab⟩ to |abb⟩; arbitrary closed tensor contractions do not inherit that property. This mathematical code does not assert that a native ER graph is the same network or that a horizon has this physical error model. <span class="figure-conditions">Conditions: $\mathbb{C}^2$ to $\mathbb{C}^8$; repetition basis; ρ<sub>∗</sub>=$I_{2}$/2; directed isometric composition; no native code identification.</span> <span class="figure-status">Calculated declared isometric code.</span> <a class="figure-section" href="#section-3-67">§3.67</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V03-0048 -->



<!-- ATLAS-BEGIN AERA-V03-0185 -->
<figure class="atlas-figure" id="figure-3-47" data-atlas-id="AERA-V03-0185">
<img src="../assets/derived/24af7a61e730415f61bffe4d6548bc1ed9f09b6e5c297606c8717360d9a1bf6e.svg" style="width:95%" alt="Recoverability depends on the admitted states" />
<figcaption><strong>Figure 3.47. Recoverability depends on the admitted states.</strong> For the declared linear projection Π(x,y,z)=(x,y), the full kernel is the vertical axis. On the admitted graph z=0.32(x²+y²), every readout has exactly one lift, so kernel(Π) intersects the admitted difference set only at zero. On the union of the two shifted graphs z=0.32(x²+y²) ± 0.32, the two displayed points have the same readout and differ by a nonzero kernel vector. The source restricted-injectivity criterion therefore succeeds in the first case and fails in the second. Auxiliary records could distinguish the sheets, but would have to be specified. These are exact Euclidean examples of the general criterion, not claims that a classical metric alone reconstructs the entire native state. <span class="figure-conditions">Conditions: Explicit Euclidean projection; one-graph and two-sheet admitted sets; display heights for outputs are arbitrary.</span> <span class="figure-status">Calculated declared restricted-injectivity geometry.</span> <a class="figure-section" href="#section-3-67">§3.67</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V03-0185 -->

### 3.68 The exact error-correction criterion and its proof {#section-3-68}

Let $P$ be the orthogonal projector onto a nonzero code in finite dimensions and let a trace-preserving error channel have Kraus operators $E_a$. Exact recovery of every code state is characterized by

$$\begin{equation}
 PE_a^\dagger E_bP=c_{ab}P .
\end{equation} \tag{3.191}$$

Let $\mathrm{ErrorMatrix}=(c_{ab})_{a,b}$ with row and column indices given by the Kraus labels. This matrix is positive semidefinite. Indeed, for coefficients $z_a$ and any normalized code vector $\psi$, $\sum_{a,b}\bar z_ac_{ab}z_b
=\|\sum_bz_bE_b\psi\|^2\ge0$. Unitary mixing of the Kraus operators diagonalizes $\mathrm{ErrorMatrix}$, giving errors $F_r$ with

$$\begin{equation}
 PF_r^\dagger F_sP=d_r\delta_{rs}P,\qquad d_r\ge0.
\end{equation} \tag{3.192}$$

For $d_r>0$, put $W_r=F_rP/\sqrt{d_r}$, viewed as an isometry from the code. Then $W_r^\dagger W_s=\delta_{rs}I_C$ and their image projectors $P_r=W_rW_r^\dagger$ are mutually orthogonal. The zero $d_r$ errors vanish on the code. Measuring these orthogonal syndrome subspaces and applying $W_r^\dagger$ gives

$$\begin{equation}
 \mathcal R\mathcal N(\rho)
 =\sum_r d_r\rho=\rho,\qquad \sum_rd_r=1,
\end{equation} \tag{3.193}$$

where the final equality follows by restricting $\sum_rF_r^\dagger F_r=I$ to the code. Measure the orthogonal complement of the syndrome sum as an additional branch, returning a fixed code density operator there. Together these branches give a completely positive trace-preserving recovery as in (3.183). This proves sufficiency without choosing a native error model.

For necessity, take a Stinespring isometry $W|\psi\rangle=\sum_aE_a|\psi\rangle\otimes|a\rangle$. Compose the error isometry with a recovery isometry acting on its output system and the identity on its environment. Exact recovery makes the reduced code state pure for each unit code vector. Thus the joint vector factors as that code vector times a unit vector in the combined environments, with any overall phase absorbed into the latter. Apply linearity to a normalized sum of two distinct orthonormal code basis vectors. Comparing their coefficients with the required product for the sum forces their environment vectors to agree, including phase. Linearity then gives the same environment vector for every code input. Tracing out the recovered code and the added environment gives the original error-environment marginal, since the recovery isometry acts only on the channel output. Consequently the original complementary-channel matrix elements $\langle\psi|E_b^\dagger E_a|\psi\rangle$ are constant on the unit code sphere. Polarization extends this equality to all cross matrix elements and gives Equation (3.191). A one-dimensional code has the same scalar condition automatically. This proof establishes a conditional finite-dimensional theorem, not that a named native code already satisfies it.

An approximate claim instead requires a registered noise channel, decoder, norm and tolerance, for example

$$\begin{equation}
 \sup_{\rho\in\mathcal D(\mathcal H_C)}
 \|\mathcal R\mathcal N(\rho)-\rho\|_1\le\varepsilon,
 \qquad
 F(\rho,\sigma)=\|\sqrt\rho\sqrt\sigma\|_1^2 .
\end{equation} \tag{3.194}$$

This state-only bound is weaker than a guarantee including arbitrary entangled reference systems; such a guarantee needs the corresponding stabilized channel norm. Neither is inferred from the word "code."



<!-- ATLAS-BEGIN AERA-V03-0160 -->
<figure class="atlas-figure" id="figure-3-48" data-atlas-id="AERA-V03-0160">
<img src="../assets/derived/a318f8525d84147df537a6ccb6d69e63e5e44dc000e2909a202bcf71f722d1ec.svg" style="width:100%" alt="Recovery fidelity depends on the error model" />
<figcaption><strong>Figure 3.48. Recovery fidelity depends on the error model.</strong> Use the three-qubit repetition encoder and majority-syndrome decoder of Figure 3.49, but let each physical qubit independently flip with probability p. Two or three flips act as a logical Pauli operator $X$ after recovery, with total probability $q=3p^2-2p^3$. On the logical input state $\rho$ the channel gives $(1-q)\rho+q\,X\rho X$. For a pure input with Bloch coordinate $x$, fidelity is $1-q(1-x^2)$, shown at $p=0.16$. The worst unhalved state trace-norm error is 2q, while one unencoded qubit has worst error 2p. The plotted bound is explicitly a state-domain guarantee. The source requires the stronger norm and domain to be registered separately for a guarantee with arbitrary entangled references. The chosen code and independent-flip model are declared examples, not recovered native horizon noise. <span class="figure-conditions">Conditions: Three-qubit repetition code; independent Pauli-X errors; majority recovery; state trace norm; p=0.16 surface.</span> <span class="figure-status">Calculated approximate code recovery.</span> <a class="figure-section" href="#section-3-68">§3.68</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V03-0160 -->



<!-- ATLAS-BEGIN AERA-V03-0191 -->
<figure class="atlas-figure" id="figure-3-49" data-atlas-id="AERA-V03-0191">
<img src="../assets/derived/875d7bb6ddc7e3fac74179bfc40673bd63b244867450917b950a33ab7ce9d04d.svg" style="width:100%" alt="Four differently colored lines distinguish the error subspaces. The adjacent matrix shows the density blocks." />
<figcaption><strong>Figure 3.49. Orthogonal error syndromes make exact recovery possible.</strong> Use $V|0\rangle=|000\rangle$, $V|1\rangle=|111\rangle$ and set $X_0=I_8$. For the single-qubit Pauli flips the subscript labels the qubit. Take the noise channel $\mathcal N$ with errors $E_0=\sqrt{0.64}\,X_0$ and $E_a=\sqrt{0.12}\,X_a$ for $a\in\{1,2,3\}$. Their code images are four mutually orthogonal two-dimensional syndrome subspaces, arranged as opposite basis-label pairs in the cube. The noisy density matrix is displayed in syndrome-pair order; only magnitudes are drawn, while the computation retains complex phases. $V^\dagger E_a^\dagger E_b V=c_{ab}I_2$ with $\mathrm{ErrorMatrix}=(c_{ab})=\operatorname{diag}(0.64,0.12,0.12,0.12)$. For an eight-dimensional input operator $Y$, the decoder $\mathcal R(Y)=\sum_{a=0}^3 W_a^\dagger Y W_a$ uses $W_a=X_a V$ for all four branches, including $W_0=V$. It preserves trace because the image projectors sum to $I_{8}$. Their orthogonality gives $\mathcal R(\mathcal N(V\rho V^\dagger))=\rho$ for every two-dimensional logical state $\rho$. Conjugating this output by $V$ returns the encoded state. This supplies an explicit instance of the source recovery test. It does not install the chosen code or single-flip noise as native black-hole evaporation dynamics; independent multiple flips instead lead to Figure 3.48. <span class="figure-conditions">Conditions: The repetition code has four branches, including the identity, with the stated probabilities. The cube shows only basis labels. The decoder returns a logical qubit.</span> <span class="figure-status">Calculated declared exact quantum code.</span> <a class="figure-section" href="#section-3-68">§3.68</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V03-0191 -->

### 3.69 Contraction, entanglement capacity and perfect tensors {#section-3-69}

A tensor network specifies a graph, each oriented index space and its dimension, local tensors, open physical legs and the contraction rule. Its elementary contraction and a periodic matrix-product state are

$$\begin{align}
 C_{ij}&=\sum_aA_{ia}B_{aj},\\
 |\Psi\rangle&=\sum_{i_1\cdots i_N}
       \operatorname{Tr}(A_1^{i_1}\cdots A_N^{i_N})
       |i_1\cdots i_N\rangle .
\end{align} \tag{3.195}$$

The second formula specifies amplitudes; a nonzero state still needs normalization. Cut $n$ bonds of dimensions $d_1,\ldots,d_n$. Summing the cut indices writes the state as at most $D=\prod_ed_e$ product vectors. Its Schmidt rank is at most $D$, hence the entropy of a normalized pure state across this cut satisfies

$$\begin{equation}
 S_{\mathrm{cut}}\le\log D=\sum_e\log d_e
 \le n\log\chi\quad(d_e\le\chi).
\end{equation} \tag{3.196}$$

The entropy bound follows because the probability distribution of at most $D$ Schmidt eigenvalues has maximal entropy at the uniform distribution. It is a capacity bound, not an area law with a gravitational coefficient.

An isometric component obeys $W^\dagger W=I_{\mathrm{in}}$. Composing such components in a compatible directed circuit gives an isometric encoder, since $(W_2W_1)^\dagger(W_2W_1)=I$. Arbitrary closed contractions or postselected legs do not inherit this property without a separate calculation. For a perfect tensor regarded across a selected input partition, the source's map normalization is $T_{A\to A^c}^\dagger T_{A\to A^c}=I_A$. If instead $T$ is a unit-normalized state tensor, maximal mixing gives $T^\dagger T=I_A/d_A$; multiplying the map by $\sqrt{d_A}$ restores the isometric convention. These normalization roles must not be silently identified.

A physical tensor-network realization requires a specified vertex-tensor family, bond dimensions, contraction, code subspace and error model. These inputs are not supplied by the word "tensor" or by a formal similarity between constructions.



<!-- ATLAS-BEGIN AERA-V03-0155 -->
<figure class="atlas-figure" id="figure-3-50" data-atlas-id="AERA-V03-0155">
<img src="../assets/derived/d98f1003d4263e58a397ec97f2974ada0b094e329fbe1e469c824c20573da141.svg" style="width:100%" alt="Shared indices determine a tensor contraction" />
<figcaption><strong>Figure 3.50. Shared indices determine a tensor contraction.</strong> The declared arrays are A=$\begin{bmatrix}1 & 2 & -1 \\ 0 & 1 & 2\end{bmatrix}$ and B=$\begin{bmatrix}2 & -1 \\ 1 & 3 \\ 2 & 1\end{bmatrix}$. Their shared three-dimensional index is summed, producing C=$\begin{bmatrix}2 & 4 \\ 5 & 5\end{bmatrix}$. The lower panels show the three outer products A[:,a]B[a,:], whose sum is C. The index orientation and dimensions determine which contraction is legal; the drawing does not replace them with an arbitrary geometric connection. This finite example evaluates the elementary contraction used in the source tensor-network construction. A full network additionally needs its local tensors, open physical legs, normalization and contraction rule, while an encoder requires the separate isometry and recovery conditions. <span class="figure-conditions">Conditions: Explicit real matrices; contracted index dimension 3; open dimensions 2 and 2.</span> <span class="figure-status">Calculated declared finite tensor example.</span> <a class="figure-section" href="#section-3-69">§3.69</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V03-0155 -->



<!-- ATLAS-BEGIN AERA-V03-0156 -->
<figure class="atlas-figure" id="figure-3-51" data-atlas-id="AERA-V03-0156">
<img src="../assets/derived/75276122c0034afb9cb95615162b3d4ed23a9db31ee128136737003cb26a2593.svg" style="width:100%" alt="A small bond space carries global correlations" />
<figcaption><strong>Figure 3.51. A small bond space carries global correlations.</strong> At each of four sites choose $A_{0}$=diag(1,0) and $A_{1}$=diag(0,1), each with bond dimension 2. The source periodic trace contraction has nonzero amplitudes only for 0000 and 1111; normalization gives their equal GHZ superposition. For the displayed two-site versus two-site partition, the reduced spectrum is (1/2,1/2,0,0), so entropy is ln 2 nats. The vertical cut crosses two periodic bonds and permits Schmidt rank at most 4, giving the looser ceiling 2 ln 2. The figure distinguishes the actual entanglement from the bond capacity. These are explicit local tensors and a specified contraction, not an identification of an arbitrary native graph with a holographic code. <span class="figure-conditions">Conditions: Four qubit sites; periodic trace contraction; bond dimension 2; natural-log entropy.</span> <span class="figure-status">Calculated declared periodic tensor network.</span> <a class="figure-section" href="#section-3-69">§3.69</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V03-0156 -->



<!-- ATLAS-BEGIN AERA-V03-0157 -->
<figure class="atlas-figure" id="figure-3-52" data-atlas-id="AERA-V03-0157">
<img src="../assets/derived/72deadbee2e200243e53347562c4bcf1b48e4659696fee5ce5d822b760c0b0bf.svg" style="width:100%" alt="Cut bonds limit entanglement capacity" />
<figcaption><strong>Figure 3.52. Cut bonds limit entanglement capacity.</strong> The declared state is a product of two bipartite pairs, each of the form √(p)|00⟩+√(1-p)|11⟩, with p replaced by q in the second pair. Across the A-versus-B cut its Schmidt probabilities are pq,p(1-q),(1-p)q,(1-p)(1-q). The entropy is h(p)+h(q), with natural logarithms, and reaches ln4 only at p=q=1/2. Each cut bond has dimension 2, so the source rank bound gives at most four Schmidt terms and S≤ln4. The surface evaluates both the actual entropy and the capacity ceiling in the same declared example. This is a finite pure-state bipartition, not an unrestricted mixed-state entropy bound or a gravitational area coefficient. <span class="figure-conditions">Conditions: Two independent qubit pairs; normalized pure global state; stated bipartition; entropy in nats.</span> <span class="figure-status">Calculated declared Schmidt spectrum.</span> <a class="figure-section" href="#section-3-69">§3.69</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V03-0157 -->



<!-- ATLAS-BEGIN AERA-V03-0161 -->
<figure class="atlas-figure" id="figure-3-53" data-atlas-id="AERA-V03-0161">
<img src="../assets/derived/6283f92301b2515ae0c33f01674a0cf327897e088640b922af80ccc913961950.svg" style="width:100%" alt="Perfect tensors require every admissible partition" />
<figcaption><strong>Figure 3.53. Perfect tensors require every admissible partition.</strong> Choose the four-qutrit state (1/3) sum over a,b in $\mathbb{Z}_3$ of |a,b,a+b,a+2b⟩, with arithmetic modulo 3. Its nine nonzero amplitudes give unit norm. Every one of the six two-leg reductions is $I_{9}$/9, and every one-leg reduction is $I_{3}$/3, so the complete allowed partition family has the required maximal mixing. For the displayed two-to-two reshaping, T† T=$I_{9}$/9; W=3T is the isometric normalization. The comparison four-qubit GHZ state has maximal one-leg entropy but only half the maximal two-leg entropy, proving why a single partition is insufficient. These finite tensors are declared mathematical examples; neither is assigned to a native ER graph or a physical holographic code. <span class="figure-conditions">Conditions: Four qutrits; modular 3 arithmetic; all 1|3 and 2|2 partitions verified; natural-log entropies normalized for comparison.</span> <span class="figure-status">Calculated declared perfect-tensor example.</span> <a class="figure-section" href="#section-3-69">§3.69</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V03-0161 -->

## 3.70 Information inequalities and phase-boundary data {#section-3-70}

### 3.71 Relative entropy, accessible information and their scope {#section-3-71}

For density matrices with $\operatorname{supp}\rho\subseteq\operatorname{supp}\sigma$,

$$\begin{equation}
 D(\rho\Vert\sigma)=\operatorname{Tr}\rho(\log\rho-\log\sigma).
\end{equation} \tag{3.197}$$

If the support condition fails, the relative entropy is infinite. For trace-class states satisfying the support condition, let $(p_i,u_i)$ and $(q_j,v_j)$ be orthonormal spectral data on the positive supports of $\rho$ and $\sigma$ respectively, with eigenvalues listed with multiplicity. Interpret (3.197) in the extended sense by summing $p_i|\langle u_i,v_j\rangle|^2\log(p_i/q_j)$ over both indices. For natural logarithms each negative part is bounded by $q_j|\langle u_i,v_j\rangle|^2/e$, since $x\log x\ge -1/e$ for positive $x$. The total negative part is at most $1/e$ by orthonormality and unit trace. Thus the result is defined even if the positive part diverges. Other logarithm bases greater than one rescale the expression and bound by the same positive factor. The standard data-processing theorem for a completely positive trace-preserving map states

$$\begin{equation}
 D(\rho\Vert\sigma)\ge
 D(\mathcal E(\rho)\Vert\mathcal E(\sigma)).
\end{equation} \tag{3.198}$$

"Holographic Transfer Law"/"Black-Hole Information"/"Information Conservation Across Projections" invoke this established theorem, not a source-specific proof. Its applicability requires an actual channel; no untyped geometrical projection inherits the result merely by its name.

For a classical ensemble, use the block-diagonal state $\rho_{XB}=\sum_xp_x|x\rangle\langle x|\otimes\rho_x$ and $\bar\rho=\sum_xp_x\rho_x$. For a discrete ensemble, define $\chi_{\mathrm{Hol}}$ by the relative entropy in (3.199), as in §3.39. On each block with $p_x>0$ the two $\log p_x$ terms cancel, giving $\sum_{x:p_x>0}p_xD(\rho_x\Vert\bar\rho)$. Use this form even if individual entropies diverge. When $S(\bar\rho)$ and $\sum_xp_x S(\rho_x)$ are finite, expansion gives

$$\begin{equation}
 I(X:B)=D(\rho_{XB}\Vert\rho_X\otimes\bar\rho)
       =S(\bar\rho)-\sum_xp_xS(\rho_x)=\chi_{\mathrm{Hol}} .
\end{equation} \tag{3.199}$$

A measurement on $B$ is a channel into a classical record $Y$. Data processing therefore gives $I(X:Y)\le\chi_{\mathrm{Hol}}$; maximizing over measurements gives the accessible-information bound. This is the source's Holevo quantity, displayed with a suffix so that it is not the native chirality map. It bounds a specified ensemble, not the capacity of an unspecified native phase code.



<!-- ATLAS-BEGIN AERA-V03-0151 -->
<figure class="atlas-figure" id="figure-3-54" data-atlas-id="AERA-V03-0151">
<img src="../assets/derived/7279df5f27aad541a991a693b04eb3c1aebcd1ac18a7ad3f1bb3fe0bc0106773.svg" style="width:100%" alt="Four phase labels fit inside one qubit" />
<figcaption><strong>Figure 3.54. Four phase labels fit inside one qubit.</strong> The four equiprobable pure qubit states have equatorial phases 0,π/2,π,3π/2. Their average is $I_{2}$/2, so the Holevo quantity is one bit despite the two-bit classical label alphabet. The displayed measurement uses effects E<sub>y</sub>=ρ<sub>y</sub>/2, which sum to $I_{2}$, and conditional probabilities (1+cos(φ<sub>x</sub>-φ<sub>y</sub>))/4. Direct evaluation gives mutual information 0.5 bits for this chosen readout. The figure does not claim that this measurement is optimal; it displays its value below the one-bit Holevo ceiling. The resource is one finite-dimensional transmitted qubit without an additional entanglement-assisted resource. A continuous phase parameter or a larger label alphabet therefore does not by itself establish unlimited readable classical information. <span class="figure-conditions">Conditions: Equal four-state ensemble; one qubit; bits; no entanglement-assisted resource; specified POVM.</span> <span class="figure-status">Calculated finite ensemble and measurement.</span> <a class="figure-section" href="#section-3-71">§3.71</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V03-0151 -->



<!-- ATLAS-BEGIN AERA-V03-0182 -->
<figure class="atlas-figure" id="figure-3-55" data-atlas-id="AERA-V03-0182">
<img src="../assets/derived/9c70fe0ca98e65e7de1e602672376bcd3fe36f25b4d2664605429c714ef70b15.svg" style="width:100%" alt="Information inequalities keep their equality conditions" />
<figcaption><strong>Figure 3.55. Information inequalities keep their equality conditions.</strong> Compare the diagonal state $\rho(\epsilon)=(0.42+\epsilon,0.28-\epsilon,0.12,0.18)$ with the positive diagonal reference $\sigma=(0.3,0.2,0.2,0.3)$. The channel groups entries (0,1) and (2,3). Its output is (0.7,0.3) for every shown displacement $\epsilon$, so the after-channel relative entropy is constant. At $\epsilon=0$ the ratios $\rho_i/\sigma_i$ are constant inside each pair; redistributing an output using σ’s pairwise conditional probabilities recovers ρ exactly. Away from zero it loses the within-pair distinction. With $\Delta S=S(\rho)-S(\sigma)$ and $\Delta\langle K_\sigma\rangle$ the expectation in $\rho$ minus that in $\sigma$, the right panel evaluates both terms independently and verifies $D(\rho\Vert\sigma)=\Delta\langle K_\sigma\rangle-\Delta S\ge0$. Equality under data processing at $\epsilon=0$ implies neither $\rho=\sigma$ nor $D=0$. All logarithms are natural. The modular Hamiltonian here is $K_\sigma=-\ln\sigma$; interpreting it as a physical energy requires the additional geometric and state hypotheses stated by the source. <span class="figure-conditions">Conditions: Four positive diagonal states; explicit pair-summing channel; $\epsilon\in[-0.25,0.20]$; natural logarithms.</span> <span class="figure-status">Calculated declared information inequalities.</span> <a class="figure-section" href="#section-3-71">§3.71</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V03-0182 -->

### 3.72 Phase records and entropy balance {#section-3-72}

Given a genuine subsystem factorization, a boundary state can be $\rho_\partial=\operatorname{Tr}_{\mathrm{bulk}}\rho$ with $S_\partial=-\operatorname{Tr}\rho_\partial\log\rho_\partial$. The generalized gravitational entropy was separately defined in Section 3.57; an entanglement cut is not automatically a native phase boundary. For a locally defined complex field and a finite phase record,

$$\begin{equation}
 \psi=R e^{i\phi},\quad k_\mu=\partial_\mu\phi,\quad
 \mathbf z=(e^{i\phi_1},\ldots,e^{i\phi_N}),\quad
 r e^{i\Phi}=\frac1N\sum_je^{i\phi_j} .
\end{equation} \tag{3.200}$$

The triangle inequality gives $0\le r\le1$; this coherence statistic does not determine entropy. An encoder $\mathcal E_\phi:\mathbf z\mapsto c_\partial$ must supply an alphabet, finite resolution, redundancy, noise and decoder before it can be compared to the information bounds above.

For a stated continuum entropy density and current, in flat coordinates the local balance law and its integrated form are

$$\begin{align}
 \partial_ts+\nabla\cdot\mathbf J_S&=\sigma_S,\quad\sigma_S\ge0,\\
 \frac{dS_\Sigma}{dt}&=-\int_{\partial\Sigma}\mathbf J_S\cdot d\mathbf A
                      +\int_\Sigma\sigma_S\,dV .
\end{align} \tag{3.201}$$

The second follows from integration and the divergence theorem for a fixed region. In curved spacetime the geometric volume and covariant divergence are required. A conserved information-like density would instead have $\partial_tq+\nabla\cdot\mathbf J_q=0$; that template does not prove that microscopic information has such a local current. The source does supply the conditional current family



$$
J_s^\mu=s u^\mu+\kappa\nabla^\mu\tau,
\qquad
\nabla_\mu J_s^\mu=u^\mu\partial_\mu s+s\nabla_\mu u^\mu
 +(\partial_\mu\kappa)\nabla^\mu\tau+\kappa\Box\tau. \tag{3.201a}
$$



The divergence is the covariant product rule, with the coefficient-gradient term retained if $\kappa$ is not constant. This family appears in the current source equation collection and in the declared comparison of Figure 3.56. Its interpretation still requires an entropy density, velocity field, constitutive coefficient and phase solution. Nonnegative production is an additional condition on that realization, not a consequence of the current's name or of Hilbert-stress conservation. In particular, no universal entropy-from-phase-gradient law or recoverable phase encoder follows from this formula.



<!-- ATLAS-BEGIN AERA-V03-0146 -->
<figure class="atlas-figure" id="figure-3-56" data-atlas-id="AERA-V03-0146">
<img src="../assets/derived/00a9ebd8bb3e758ae013b32c45dbcf9ccb8067aef2348dc21f2c4c2f38010f6a.svg" style="width:100%" alt="Entropy balance separates flux from production" />
<figcaption><strong>Figure 3.56. Entropy balance separates flux from production.</strong> Choose flat dimensionless coordinates, u=(1,0), s=1+0.08t, constant κ=0.12 and τ=x²/2. The supplied current family J<sub>s</sub><sup>μ</sup>=s u<sup>μ</sup>+κ ∂<sup>μ</sup> τ becomes (s,κ x), with positive divergence σ=0.20. Over x in [-1,1], integrated production is 0.40, outward flux is 0.24, and entropy increases at 0.16. The arrows use an explicit display scale and show the time and spatial current components, not particle trajectories. The divergence theorem gives the plotted budget exactly. Nonnegative production is a condition on this chosen realization; arbitrary phase fields need not satisfy it. The source Hilbert-stress conservation identity is separate and does not force this sign, determine an entropy-from-phase-gradient law, or specify a native cycle-memory channel. <span class="figure-conditions">Conditions: Flat 1+1-dimensional coordinates; stated dimensionless parameters; fixed region; positive entropy density on shown domain.</span> <span class="figure-status">Calculated declared entropy-current realization.</span> <a class="figure-section" href="#section-3-72">§3.72</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V03-0146 -->



<!-- ATLAS-BEGIN AERA-V03-0148 -->
<figure class="atlas-figure" id="figure-3-57" data-atlas-id="AERA-V03-0148">
<img src="../assets/derived/969cc862627e40b0cf7f1fb02e764cf42d9dfb9607a4bb4a54759f5958695678.svg" style="width:100%" alt="A complex field separates amplitude from local phase" />
<figcaption><strong>Figure 3.57. A complex field separates amplitude from local phase.</strong> The declared smooth complex field is ψ=(x+i y)² exp[-(x²+y²)]. Its amplitude is r² exp(-r²), while a local phase away from the origin is twice the polar angle. The surface height shows amplitude and cyclic hue shows phase; the right vectors show the coordinate gradient of that phase. The origin is a zero of the complex field and has no defined phase, and a real-valued phase branch needs a cut although exp(i φ) is well defined. The circulation of dphi around a positively oriented unit circle is 4π. These facts evaluate the source local amplitude-phase decomposition. The winding and plotted coordinates are explicitly chosen; this figure does not identify phase with entropy, derive a native phase encoder, or assign a physical topological charge. <span class="figure-conditions">Conditions: Euclidean display coordinates; winding-two fixture; gradient domain excludes the origin; hue is cyclic.</span> <span class="figure-status">Calculated declared local phase geometry.</span> <a class="figure-section" href="#section-3-72">§3.72</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V03-0148 -->



<!-- ATLAS-BEGIN AERA-V03-0149 -->
<figure class="atlas-figure" id="figure-3-58" data-atlas-id="AERA-V03-0149">
<img src="../assets/derived/cff8d364405c0f36c8e1115ee2b7e482b55b99fb33bf2dfccc75dffa0235b160.svg" style="width:95%" alt="Equal alignment can conceal different phase records" />
<figcaption><strong>Figure 3.58. Equal alignment can conceal different phase records.</strong> Record 1 has ordered phases (π/3,-π/3,π/3,-π/3); record 2 has (0,0,π/2,-π/2). Both have exactly the same mean phasor 1/2, hence r=1/2 and mean angle 0, although the phase records differ. Tiny vertical arrow offsets make coincident phasors visible and carry no mathematical meaning. The source statistic obeys 0≤r≤1 by the triangle inequality, but it is not an injective encoding of the record and does not determine entropy or recoverability. The later network-synchronization expression is the same order parameter; no unspecified synchronization dynamics is added here. A physical phase code still needs its alphabet, resolution, noise and readout model. <span class="figure-conditions">Conditions: Two explicit ordered phase quadruples; fixed reference phase; display offsets only.</span> <span class="figure-status">Calculated finite-record example.</span> <a class="figure-section" href="#section-3-72">§3.72</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V03-0149 -->

### 3.73 Black-hole information: the exact conditional test {#section-3-73}

For an admitted factorization $\mathcal H_{\mathrm{tot}}=\mathcal H_{\mathrm{BH}}\otimes
\mathcal H_{\mathrm{rad}}$, define

$$\begin{equation}
 \rho_{\mathrm{rad}}(t)=\operatorname{Tr}_{\mathrm{BH}}\rho_{\mathrm{tot}}(t),
 \qquad S_{\mathrm{rad}}(t)=-\operatorname{Tr}
                     \rho_{\mathrm{rad}}(t)\log\rho_{\mathrm{rad}}(t).
\end{equation} \tag{3.202}$$

A pure total state has equal nonzero Schmidt eigenvalues in the two reduced states, hence equal reduced entropies; total unitary evolution does not force either reduced entropy to stay constant. A Page-curve claim needs a specified evaporation dynamics and fine-grained state, not this identity alone. Gauge constraints and gravitational dressing can complicate the assumed tensor factorization and must be addressed by the physical model.

An actual proposed radiation channel $\mathcal N_t$ can be tested with a recovery $\mathcal R_t$, the fidelity above and a uniform error bound. The current real symmetric SLD metric, its complex companion and its antisymmetric part are the source-backed construction of Section 2.63; for a single parameter,

$$\begin{equation}
 \partial_\theta\rho=\frac12(\rho L+L\rho),\qquad
 F_Q=\operatorname{Tr}(\rho L^2),\qquad
 ds_Q^2=\frac14F_{Q,ab}\,d\theta^ad\theta^b
\end{equation} \tag{3.203}$$

in the specified Bures normalization and regularity regime. A positive statistical metric is not by itself Lorentzian curvature. The historical questions $w^{\mathrm{ER}}_{ij}\stackrel?=f(I(i:j))$ and $\mathcal C(t)\dashrightarrow\mathrm{Interior\,Growth}(t)$ still require the function, units, complexity definition and geometrical correspondence. They are not derived by the available entropy equations.

Similarly cycle-memory transfer $\mathcal T_{n\to n+1}$, meta-encoding of code families and a complete native holographic transfer law require source and target spaces, invariant content, loss budget and a decoder. The historical chapter tuples record those obligations rather than constructing the maps. None of the conventional proofs here establishes a native evaporation endpoint, universal information conservation, White-Core dynamics or experimentally validated quantum gravity.

## 3.74 The scope of the quantum construction {#section-3-74}

The structural handoff is given by its full primitive, axiom, lemma and conditional theorem sequence. The conventional realizations in this chapter add explicit states, channels, fields, actions, constraints, quantization and recovery procedures with their own hypotheses. The current native spin--2 and sector stress constructions remain intact. What is not supplied is a universal Time-Shell-to-physical-QFT instance, a missing Lemma 14 proof, a chosen interacting quantization or renormalization scheme, a UV completion, an independently calibrated native quantum coupling, or a resolved White-Core Hamiltonian.

### 3.75 Global purity and subsystem correlations {#section-3-75}

In a quantum realization with unitary global evolution,

$$\rho_{AB}'=U\rho_{AB}U^\dagger,
\qquad
S(\rho_{AB}')=S(\rho_{AB}),
\qquad
\rho_A=\operatorname{Tr}_B\rho_{AB}. \tag{3.204}$$

Here $S(\rho)=-\operatorname{Tr}(\rho\log_2\rho)$ is entropy in bits. The last operation is a reduced description; it is not generally reversible. Quantum information theory distinguishes such a channel from an isometry or a recoverable encoding. \[E5\]

For an explicit example, take

$$|\Psi_\eta\rangle
=\cos\eta\,|00\rangle+\sin\eta\,|11\rangle,
\qquad 0\le\eta\le\frac\pi4. \tag{3.205}$$

The joint density operator is pure, while its reduced state is

$$\rho_A=\cos^2\eta\,|0\rangle\langle0|
+\sin^2\eta\,|1\rangle\langle1|. \tag{3.206}$$

Writing $p=\sin^2\eta$ and $h_2(p)=-p\log_2p-(1-p)\log_2(1-p)$, direct diagonalization gives

$$S(AB)=0,
\qquad S(A)=S(B)=h_2(p),
\qquad I(A:B)=2h_2(p). \tag{3.207}$$

The local entropies grow from zero to one bit, although the joint state remains pure. Information about the joint system is carried in correlations that either subsystem alone does not reveal. This model illustrates the distinction needed for global inheritance and local readability. It does not assert that the native five-dimensional state space is this two-qubit system, or that a metric readout is a partial trace.



<!-- ATLAS-BEGIN AERA-V03-0166 -->
<figure class="atlas-figure" id="figure-3-59" data-atlas-id="AERA-V03-0166">
<img src="../assets/derived/f9e39a06b689fe22292e170aefd7b0dde6960efcab7c5a96b07530a9d975b16e.svg" style="width:100%" alt="The whole stays pure as local entropy grows" />
<figcaption><strong>Figure 3.59. The whole stays pure as local entropy grows.</strong> The supplied family is $|\Psi_\eta\rangle=\cos(\eta)|00\rangle+\sin(\eta)|11\rangle$ for 0≤η≤π/4 and base-two entropy. The joint state stays pure with S(AB)=0. Either reduction has eigenvalues cos(η)² and sin(η)², local entropy $h_2(\sin^2\eta)$, and mutual information $2h_2(\sin^2\eta)$. Its Bloch vector is (0,0,cos(2η)); the left sphere is a quantum-state coordinate display. The two-qubit tensor factorization is explicit. At η=π/4 the local entropy is one bit and mutual information two bits. η is not evaporation or cosmological time, so these curves are not a native Page curve. A partial trace is generally not reversible; global unitary spectrum preservation alone does not give an accessible decoder or a physical gravitational factorization. <span class="figure-conditions">Conditions: Source state family and domain; logarithms base 2; Two-qubit factorization; Bloch sphere is state geometry; η is not physical time.</span> <span class="figure-status">Exact source two-qubit example.</span> <a class="figure-section" href="#section-3-75">§3.75</a></figcaption>
</figure>

The dimensionless entangling parameter $0\le\eta\le\pi/4$ labels the explicit two-qubit pure-state family (3.205), not cosmological time. The global entropy is zero, while either subsystem has entropy $h_2(\sin^2\eta)$ bits and the mutual information is twice that value. The lower-right panel shows the eigenvalues $\cos^2\eta,\sin^2\eta$. At the maximally entangled endpoint these give one local bit and two bits of mutual information. The model illustrates incomplete local readability with globally preserved information; it is not a physical aera solution or a new information bound.

<!-- ATLAS-END AERA-V03-0166 -->



### 3.76 Curvature and admissible quantum states {#section-3-76}

Geometry also enters the equations defining quantum fields and their physical states. As a standard illustrative model, take a scalar field on a globally hyperbolic spacetime, with metric signature $(-+++)$ and the chosen curvature-coupling convention

$$\left(\Box_g-\mu_\phi^2-\xi R[g]\right)\phi=0,
\qquad \mu_\phi=\frac{m_\phi c}{\hbar}. \tag{3.208}$$

The metric determines the wave operator; curvature supplies the additional term when $\xi\ne0$. Admissible Cauchy data and the field equation determine solutions. Quantization also requires the commutation relations and a positive, normalized state on the observable algebra. For the free-field setting, the Hadamard condition selects states with the appropriate local singularity structure. These are substantive restrictions on physical states, even though the resulting state space need not be finite-dimensional. \[E11\]

This scalar example explains a way in which geometry constrains quantum behavior. It does not replace aera's native gravitational sector by a scalar theory. Applying the example on a Genesis--GR matched metric requires that its additional field dynamics and state assumptions actually be adopted. A capacity conclusion still needs an operational encoding and the hypotheses of a relevant bound; satisfying a curved-spacetime wave equation alone does not impose a universal maximum number of bits per state. \[N1, E11\]



<!-- ATLAS-BEGIN AERA-V03-0053 -->
<figure class="atlas-figure" id="figure-3-60" data-atlas-id="AERA-V03-0053">
<img src="../assets/derived/b18c8b5d6e3b777dd4e8dfd78c8d20299b174ad9542df3518269aaf043a47eab.svg" style="width:100%" alt="Curvature changes the admitted field spectrum" />
<figcaption><strong>Figure 3.60. Curvature changes the admitted field spectrum.</strong> The source scalar equation is $[\Box_g-\mu_\phi^2-\xi R]\phi=0$ on an admitted globally hyperbolic background. The ultrastatic Einstein example uses $ds^2=-dt^2+a^2\,d\Omega_3^2$, where $d\Omega_3^2$ is the round metric on the unit three-sphere. The radius is $a=1$ and the mass parameter is $\mu_\phi=0.4$. Scalar harmonics of degree $n$ have Laplacian eigenvalues $-n(n+2)/a^2$. With $R=6/a^2$, the plot compares curvature couplings $\xi=0$ and $\xi=1/6$. The sphere is a two-sphere cross-section used to depict the curved spatial geometry, not an embedding of all of S<sup>3</sup>. Its color provides height shading for depth; the curvature is constant. Positive, normalized quantum states and the appropriate Hadamard singularity condition are further inputs. Neither this wave equation nor the visual mode count establishes a finite information capacity or replaces the native gravitational sector by a scalar theory. <span class="figure-conditions">Conditions: Explicit conventional ultrastatic metric; standard sphere-curvature sign; $a=1$, $\mu_\phi=0.4$; The finite range n=0,...,6 is a display window of an infinite harmonic family.</span> <span class="figure-status">Calculated curved-background scalar example.</span> <a class="figure-section" href="#section-3-76">§3.76</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V03-0053 -->

### 3.77 What a bound on information capacity means {#section-3-77}

A finite capacity concerns operationally distinguishable alternatives under specified resources. It is not obtained by counting the continuous coefficients used to write a state vector. For a classical message encoded as an ensemble $\{p_x,\rho_x\}$, the Holevo bound gives

$$I_{\mathrm{accessible}}
\le\chi_{\mathrm{Hol}}
=S\!\left(\sum_xp_x\rho_x\right)
-\sum_xp_xS(\rho_x)
\le\log_2d \tag{3.209}$$

when the transmitted system has finite Hilbert-space dimension $d$, without an additional entanglement-assisted resource. An arbitrary pure qubit has continuously variable amplitudes, yet one isolated qubit used in this manner cannot transmit unlimited classical information. This is a quantum communication statement; no gravitational field is needed to obtain it. \[E6\]

Gravity enters through the admissibility of the physical system carrying the information. For an isolated bounded system with weak self-gravity in the appropriate regime, the Bekenstein bound relates entropy, energy and size:

$$\frac{S_{\mathrm{phys}}}{k_B}
\le\frac{2\pi ER}{\hbar c}. \tag{3.210}$$

Here $E$ is the specified total energy and $R$ the effective size used in that formulation. The relation does not assign a universal entropy to an individual pure vector. Its hypotheses and the definition of entropy matter; a local quantum-field entropy generally requires suitable subtraction or regulation. \[E7\]

The covariant construction instead follows a light-sheet generated by surface-orthogonal null rays of nonpositive expansion. Its proposed entropy bound takes the area form

$$\frac{S_{\mathrm{phys}}(L)}{k_B}
\le\frac{A(B)}{4\ell_P^2},
\qquad
\ell_P^2=\frac{G\hbar}{c^3}. \tag{3.211}$$

This is a bound associated with an appropriate null surface, not an unrestricted rule for every spatial volume. Classical proofs require additional entropy-flux hypotheses. A quantum version gives $\Delta S_{\mathrm{nat}}\le(A-A')/(4\ell_P^2)$, with vacuum-subtracted entropy in natural units and initial and final areas $A,A'$; the cited proof applies to free fields with weak gravitational backreaction. These statements connect geometry to entropy with precisely identified regimes. \[E8, E4, E9\]

For clarity, positivity of quantum relative entropy yields another precise relation. If $\sigma$ is the reference state, define its modular Hamiltonian $K_\sigma=-\ln\sigma$, $\Delta\langle K_\sigma\rangle=\operatorname{Tr}[(\rho-\sigma)K_\sigma]$, and $\Delta S_{\mathrm{nat}}=S_{\mathrm{nat}}(\rho)-S_{\mathrm{nat}}(\sigma)$. Whenever these expressions are well defined,

$$D(\rho\Vert\sigma)
=\Delta\langle K_\sigma\rangle
-\Delta S_{\mathrm{nat}}\ge0,
\qquad
\Delta S_{\mathrm{nat}}
\le\Delta\langle K_\sigma\rangle. \tag{3.212}$$

Natural logarithms are used here. Identifying the modular quantity with a physical energy-weighted expression is a further geometric and state-dependent step; it is not an automatic replacement of $K_\sigma$ by every Hamiltonian. This formulation helps state an entropy restriction without comparing divergent absolute entropies. \[E10\]

If a gravitational entropy bound applies to the uniform mixture of $D$ distinguishable orthogonal states in an admitted code, then

$$\ln D\le\frac{S_{\max}}{k_B},
\qquad
\log_2D\le\frac{S_{\max}}{k_B\ln2}. \tag{3.213}$$

The admissibility of that mixture is essential. Equation (3.213) is the connection between an entropy bound and a distinguishable-state count under those assumptions. It does not establish a finite-dimensional Hilbert space for the entire theory merely from the existence of a gravitational field.



<!-- ATLAS-BEGIN AERA-V03-0194 -->
<figure class="atlas-figure" id="figure-3-61" data-atlas-id="AERA-V03-0194">
<img src="../assets/derived/5b2da4990c9250774adf85399127aa7bc49e7454f82c6234bb735aed9c3f5bd2.svg" style="width:100%" alt="Geometric entropy bounds use specified domains" />
<figcaption><strong>Figure 3.61. Geometric entropy bounds use specified domains.</strong> The declared Minkowski ingoing radial generators use t=λ and r=1-λ, before the caustic at λ = 1. The three-dimensional cone is an angular slice of the spherical light-sheet, not an entire four-dimensional spacetime embedding. Spherical cross-sectional area is $A_0(1-\lambda)^2$ and expansion is -2/(1-λ), hence nonpositive. The plotted curves are geometric area fractions, not measured or assigned entropy flux. The entropy difference $\Delta S_{\mathrm{nat}}$ is the state entropy minus the vacuum reference entropy, in nats. The bound $\Delta S_{\mathrm{nat}}\le(A_0-A)/(4\ell_P^2)$ uses the initial area $A_0$, final area $A$ and Planck length $\ell_P$ in the free-field, weak-backreaction regime. Separately, $S_{\mathrm{phys}}/k_B\le2\pi E R/(\hbar c)$ concerns a bounded weakly self-gravitating system. An applicable entropy bound on an admitted uniform mixture of $D$ distinguishable orthogonal states gives $\ln D\le S_{\max}/k_B$. Neither the light-sheet plot nor continuous state amplitudes alone fixes a universal Hilbert-space dimension. <span class="figure-conditions">Conditions: Minkowski radial-null display; 0≤λ≤0.8; spherical area despite angular-slice drawing; bounds keep their distinct hypotheses.</span> <span class="figure-status">Calculated geometry with conditional entropy bounds.</span> <a class="figure-section" href="#section-3-77">§3.77</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V03-0194 -->

### 3.78 Connecting the restrictions to five-dimensional inheritance {#section-3-78}

The proposed connection has a definite mathematical form. The native theory specifies which complete structures and histories are admitted. A readout selects the metric, matter fields and accessible observables. On its GR-equivalent branch, that metric governs null propagation and focusing. Where a particular entropy theorem applies, its hypotheses constrain the corresponding entropy or distinguishable code. Global information inheritance describes the retention of complete structure through this process; local capacity describes what a chosen physical subsystem can encode or expose.

To express this without confusing the roles, let $\mathcal N$ be the admitted complete state set and $\mathcal R$ a specified readout. The equivalence relation

$$N_1\sim_{\mathcal R}N_2
\quad\Longleftrightarrow\quad
\mathcal R(N_1)=\mathcal R(N_2) \tag{3.214}$$

groups states indistinguishable to that readout. A reversible evolution of complete states can preserve their distinctions even when $\mathcal R$ does not resolve them. This notation states a general property of a readout. A numerical capacity bound additionally needs an admissible ensemble or code, an information measure, the relevant physical resources and a theorem relating them to the geometry.

The supplied Time-Space inheritance statement and the reversible sphere-lift domain support discussion of retained information and limited local recovery. They do not alone fix an entropy-area coefficient, a maximal number of bits in a quantum state, or a universal finite state count. Such a result would require a specified bridge from native inheritance and admissibility to the relevant entropy and geometric quantities. The GR correspondence makes that bridge meaningful on matched realizations; it does not replace its hypotheses. \[N1, N3, N4\]

The resulting connection has four mathematical components: native admissibility constrains realizable structure; the GR-equivalent geometry constrains light propagation; quantum distinguishability and gravitational entropy bounds constrain information access in their respective regimes; complete inheritance can remain intact while a local projection reveals only part of it. Each statement is expressed through its governing equation and the physical question that equation answers.

## 3.79 Further mathematical specializations {#section-3-79}

The following constructions retain their own carriers and hypotheses. They refine the preceding argument where the indicated realization applies; a comparison model does not become a native dynamical law by sharing its notation.

## 3.80 The exact interface object {#section-3-80}

The Canonical Quantum-Field Handoff Object is the completed mathematical structure that the recovered aera source presents to the quantum-field interface. Its exact tuple is

$$\mathrm{QuantumPass}=(M,F,\pi_F,h,\nabla,R_{\nabla},\Gamma,\mathcal{A},\mathbb{P},\mathcal{S}). \tag{3.215}$$

It is a structured object, not a single scalar, field, particle, or equation. The tuple collects a projective base manifold, a field bundle, its bundle projection, a Hermitian metric, a compatible connection, its curvature, a field section, an observable algebra, a spectral projection family and an action functional. The source describes $\mathrm{QuantumPass}$ as the completed field-level handoff structure. It does not describe $\mathrm{QuantumPass}$ as a replacement for quantum field theory.

## 3.81 Type signature and scientific role {#section-3-81}

PassSig gives the type of each constituent of the quantum handoff in its stated order.

The source-defined constituent roles can be displayed without adding new mathematics:

$$\operatorname{PassSig}(\mathrm{QuantumPass})=
\bigl(
\mathrm{Manifold},\mathrm{Bundle},\mathrm{Bundle\,Map},\mathrm{Hermitian\,Metric},
\mathrm{Connection},\mathrm{Curvature},\mathrm{Section},
\mathrm{Observable\,Algebra},\mathrm{Spectral\,Family},\mathrm{Action\,Functional}
\bigr). \tag{3.216}$$

It is not an asserted categorical product or a new universal type theory. Its purpose is to prevent role collapse: $M$ is not $F$; $\Gamma$ is not the bundle; $\mathbb{P}$ is not the boundary projection; and the action $\mathcal{S}$ is not the total object. This separation is necessary because several assigned named constructions use overlapping words such as field, projection, state, action, and operator.

The Quantum-Field Input Class $\mathrm{QFieldInput}$ is likewise not a physical theory. It specifies the class of compatible mathematical objects that aera can present to established quantum-field machinery. The handoff object is distinguished by

$$\mathrm{QuantumPass}\in\mathrm{QFieldInput}. \tag{3.217}$$

Membership requires the recovered compatibility conditions; the tuple notation alone does not prove them.

## 3.82 Projective target and boundary projection {#section-3-82}

The construction begins with a persistent boundary $\partial\mathrm{PersLocus}$, an admissible projection-symmetry group $G_{\Pi}$, and the quotient

$$M=\partial\mathrm{PersLocus}/G_{\Pi},\qquad
\Pi:\partial\mathrm{PersLocus}\longrightarrow M,\qquad
\Pi(x)=[x]. \tag{3.218}$$

The Projective Target Manifold is obtained by identifying boundary configurations related by the admissible projection symmetry. The source permits local complex-projective or real-projective realizations and adopts the complex-projective case at the quantum-field interface. This is a construction of the receiving geometry; it is not evidence that all boundary information survives projection.

The distinction between the boundary projection $\Pi$ and the spectral family $\mathbb{P}$ is exact and indispensable. The first maps boundary organization into $M$. The second acts inside bundle fibers to resolve observables spectrally. Their shared association with projection does not type them as the same operator.

The smooth-manifold assertion is conditional on the quotient hypotheses. A free proper smooth action is a standard sufficient setting; singular actions require an appropriate singular or stratified treatment. Neither quotient notation nor the name Projective Target proves these hypotheses for every native boundary.

## 3.83 Invariant residue {#section-3-83}

For $p\in M$, the exact recovered residue construction is

$$F_p=\operatorname{FibreInv}\!\left(\Pi^{-1}(p)\right). \tag{3.219}$$

The notation $\operatorname{FibreInv}$ selects organizational content invariant under the admissible action of $G_{\Pi}$ on the projection preimage. The residue is therefore what is preserved by projection, not a leftover material substance and not the whole boundary configuration.

Projection can discard structure; the invariant residue identifies what survives the admitted action on a projection fiber. It need not recover the complete preimage configuration. Two distinct representatives in one orbit cannot be distinguished by data constant on that orbit.

## 3.84 Residue or quantum-field bundle {#section-3-84}

The residues assemble fiberwise into the recovered bundle structure

$$\pi_F:F\longrightarrow M,\qquad F_p=\pi_F^{-1}(p). \tag{3.220}$$

Primitive P12 and the selected constructions Residue / Quantum Field Bundle and Primitive P12 --- Residue / Quantum Field Bundle identify this stage of the handoff. The bundle is not an independent postulate detached from the projection: its local fibers are built from the invariant residues associated with points of the target manifold.

The construction also clarifies a common ambiguity in the word *field*. The total space $F$, an individual fiber $F_p$, a section $\Gamma$, and a field operator have different mathematical roles. The field operator, its state space and its realization map have separate roles; identifying them requires explicit hypotheses.

## 3.85 Hermitian metric, connection, and curvature {#section-3-85}

The tuple equips $F$ with a Hermitian metric $h$, a compatible Hermitian connection $\nabla$, and curvature $R_{\nabla}$. Their structural relation is conventionally summarized by

$$\nabla h=0,\qquad R_{\nabla}=\nabla^2. \tag{3.221}$$

Equation (3.221) records compatibility conditions for the handoff components. It does not supply a unique local connection, a gauge choice, a normalization, or a dynamical field equation. Those require the hypotheses and local constructions of the underlying source records.

The curvature here is bundle curvature. It must not be silently equated with spacetime curvature, the weak-field metric perturbation recovered in Volume V, or a gravitational observable. A later representation may relate these structures, but such a map needs its own provenance and typing.

## 3.86 Field section and observable structure {#section-3-86}

Here $\Gamma$ denotes a single section. The notation $\Gamma(F)$ denotes the space of smooth sections of $F$. Equation (3.224) uses an admissible subset of that space. The chosen section is a smooth map satisfying

$$\Gamma:M\longrightarrow F,\qquad \pi_F\circ\Gamma=\operatorname{id}_M. \tag{3.222}$$

The assigned objects Field Section, Primitive P16 --- Field Section, and Quantum State over Geometry organize related evidence without making every state, section, and geometry statement synonymous.

The observable algebra $\mathcal{A}$ supplies admissible observables. For a self-adjoint $O\in\mathcal{A}$, the finite-dimensional fiber hypothesis of L8 gives the discrete spectral decomposition in (3.24). In the following notation the projections act on that same fiber.

$$O=\sum_{\lambda}\lambda\mathbb{P}_{\lambda},\qquad
\mathbb{P}=\{\mathbb{P}_{\lambda}\},\qquad
\mathbb{P}_{\lambda}:F_p\longrightarrow F_p. \tag{3.223}$$

The spectral family resolves an existing observable into measurable components; it does not create an observable and does not perform the upstream boundary projection.

## 3.87 Action functional and variational interface {#section-3-87}

The final component $\mathcal{S}$ is the Quantum Action Functional of (3.20). Fix the compatible connection $\nabla$ of (3.215). Let $\Gamma_{\mathrm{adm}}(F;\nabla)\subseteq\Gamma(F)$ consist of the sections admissible for this connection and the specified boundary data, with finite action. At the chosen section, the restriction of axiom A14 to admissible section variations at fixed connection reads

$$\mathcal{S}[\cdot,\nabla]:\Gamma_{\mathrm{adm}}(F;\nabla)\longrightarrow\mathbb{R},\qquad
\delta\mathcal{S}[\Gamma,\nabla]=0. \tag{3.224}$$

If the realization permits variations of the connection, stationarity in those directions requires a separate check. The premise in (3.20) still applies to all variations admitted by the realization. It neither selects a unique Lagrangian density nor establishes correspondence with every quantum field theory. The selected constructions Quantum Action Functional, Quantum Action Principle, Total action, Core Field Lagrangian, Unified Lagrangian, and Tri-Field Master Action preserve several action-related scopes. Their names and dependency records must not be collapsed into one exact formula.

The distinction is scientific rather than merely editorial. An action functional can be formally well typed while its physical interpretation, normalization, coupling constants, or empirical adequacy remain unresolved. Conversely, an equation named a master action in a historical source does not automatically become the action component of $\mathrm{QuantumPass}$.

## 3.88 Structured-time projection pipeline {#section-3-88}

For each admitted input in TimeManifold, $\mathrm{OrgMap}$ assigns a compatible field description in QFieldInput. As in (3.11), evaluation on the whole manifold requires a separate domain justification. The canonical input is a distinguished member of that class.

The source defines a framework-level organization map

$$\mathrm{OrgMap}:\mathrm{TimeManifold}\longrightarrow\mathrm{QFieldInput}. \tag{3.225}$$

Here $\mathrm{TimeManifold}$ is the Structured Temporal Manifold and $\mathrm{QFieldInput}$ is the Quantum-Field Input Class. The source explicitly distinguishes $\mathrm{OrgMap}$ from physical time evolution: it is a structure-preserving projection pipeline into an admissible mathematical class.

This distinction prevents two overclaims. First, Equation (3.225) does not itself select the unique object $\mathrm{QuantumPass}$; the canonical object is introduced separately as a distinguished member of $\mathrm{QFieldInput}$. Second, the existence of a framework-level map does not prove that every historical Time Shell construction satisfies its input requirements.

## 3.89 The theorem dependency spine {#section-3-89}

The source states a Field-Level Handoff Theorem both through Field-Level Handoff Theorem and as Theorem T4. Its declared dependency spine includes the Primitive, Definition, Axiom, and Lemma layers together with Theorems T1, T2, and T3. The deterministic dependency graph is

$$\{\mathsf{Primitive},\mathsf{Definition},\mathsf{Axiom},\mathsf{Lemma},
\mathsf{T1},\mathsf{T2},\mathsf{T3}\}
\longrightarrow \mathsf{T4}. \tag{3.226}$$

This arrow records dependencies, while the actual source supplies the conditional assembly proof. Theorem T1 assembles the compatible geometric, bundle, Hermitian, operator, spectral, connection and stationary-action entries under their axioms. Theorem T2 identifies the declared structural field-interface roles. Theorem T3 verifies membership in the specified input class. Those same entries then form a well-typed complete input to that interface, which is the Field-Level Handoff Theorem T4. The complete conditional proof is given in Section 3.14. Stationarity is the actual A14 assumption, and the historical unresolved L14 reference is not promoted to a new lemma. The theorem neither constructs an input outside the admitted domain nor establishes equivalence with every physical quantum field theory.

## 3.90 Scope of the field-level handoff claim {#section-3-90}

The strongest recoverable theorem-level scope can be normalized as

$$\begin{gathered}\bigl[
M,F,\pi_F,h,\nabla,R_{\nabla},\Gamma,\mathcal{A},\mathbb{P},\mathcal{S}
\text{ satisfy the declared compatibilities}
\bigr]
\\ \Longrightarrow \mathrm{QuantumPass}\in\mathrm{QFieldInput}.\end{gathered} \tag{3.227}$$

The bracketed antecedent is essential. Removing it would turn an admissibility theorem into an unconditional physical assertion. Likewise, the conclusion is membership in an input class, not proof of a particular quantum theory, not empirical confirmation, and not a claim that all conventional quantum fields have been derived.

The quantum-field deduction and correspondence statements require their explicit hypotheses and constituent definitions. An emergence claim must identify both its native data and its quantum-field realization.

## 3.91 Scope of the upstream quantum-field map {#section-3-91}

The quantum-field bundle construction does not by itself specify the complete map from the Time Shell to its quantum carrier. Its domain, codomain, normalization and intertwining conditions require an explicit realization. This limitation does not retract the separately supplied native spin-two construction or the evaluated gravitational handoff.

## 3.92 Cross-domain assignments and scope discipline {#section-3-92}

The unusually broad construction assignment includes field mathematics, foundational Genesis-language records, narrative or analogy constructions, observational interfaces, and recovery-control records. The correct inference rule is

$$\mathrm{assigned\ to\ chapter}
\not\Rightarrow
\mathrm{constituent\ of}\ \mathrm{QuantumPass}. \tag{3.228}$$

Each constituent requires an explicit definition or a typed mathematical relation. Black-hole phenomenology, cosmology and historical narrative models are not automatically constituents of the quantum-field object.

Enrichment, phase fields and total actions can occur in distinct formulations. Identifying any of them with the manifold, fiber or action of the quantum-field object requires a specified mathematical map.

## 3.93 Compatibility of a field realization {#section-3-93}

The projective construction yields a field input when one realization supplies the manifold, invariant residue bundle and field data with compatible regularity. Applying an action to this input further fixes the physical domain, normalization and gauge treatment. A realization from shell data needs an explicit map into the same class. These conditions ensure that the two sides of the evolution test are comparable. Their equality is a separate test.

## 3.94 The state-space layer {#section-3-94}

Chapter 3 established the Canonical Quantum-Field Handoff Object as a structured bundle, observable, spectral, and action package. The next layer asks how states are represented, how probabilities arise, and how a field description is quantized. The standard mathematical setting is a complex Hilbert space

$$\mathcal{H}\ \text{complete},\qquad
\langle\psi,\phi\rangle\in\mathbb{C},\qquad
\|\psi\|^2=\langle\psi,\psi\rangle. \tag{3.229}$$

The conventional definition is therefore supplied as mathematical context, not misrepresented as an exact aera source equation.

Completeness matters because state limits must remain inside the state space. The inner product supplies both geometry and probability amplitudes. A Hilbert space is not automatically the configuration space of the upstream framework, the bundle total space $F$, or the projective target $M$. A bridge among those spaces requires an explicit construction.

## 3.95 Pure states are rays {#section-3-95}

A normalized vector represents a pure state, but its physically irrelevant global phase means that the state is the ray

$$[\psi]=\{e^{i\alpha}\psi:\alpha\in\mathbb{R}\},\qquad
\langle\psi,\psi\rangle=1. \tag{3.230}$$

This quotient is conceptually compatible with projective geometry, yet compatibility is not identity. The Projective Target Manifold $M$ in the handoff object arises from a boundary quotient by $G_{\Pi}$. The projective Hilbert space arises from quotienting nonzero state vectors by nonzero complex scaling. A source-level map between them must specify which bundle or section data produces a quantum ray.

The distinction prevents a common overreach: a projective manifold in the upstream construction does not, by its name alone, become the space of quantum pure states. The source must establish the representation.



<!-- ATLAS-BEGIN AERA-V03-0028 -->
<figure class="atlas-figure" id="figure-3-62" data-atlas-id="AERA-V03-0028">
<img src="../assets/derived/b51341f32c5e2a62a6c28c50da93b4fb656b1996347ba973bf68b673557ebcd2.svg" style="width:100%" alt="Multiplying both amplitudes by a common phase keeps the Bloch representative fixed." />
<figcaption><strong>Figure 3.62. Global phase leaves the quantum ray unchanged.</strong> The declared normalized qubit has amplitudes (cos(1.1/2),exp(0.6i)sin(1.1/2)). Multiplying both by a common phase traces their amplitude circles but leaves the rank-one density operator and the single Bloch-sphere point unchanged. Pure states are rays after quotienting nonzero complex vectors by nonzero complex scaling; on the unit sphere the remaining equivalence is global phase. The drawing realizes this conventional $\mathbb{C}^2$ geometry. It does not identify that quotient with M=boundary/G<sub>Π</sub> from the native interface, whose group action and domain are separately specified. A bridge from bundle or section data to a quantum ray remains a map with its own assumptions. <span class="figure-conditions">Conditions: Normalized $\mathbb{C}^2$ qubit; declared polar angle 1.1 and relative phase 0.6; Bloch sphere represents a quantum ray, not physical three-space.</span> <span class="figure-status">Calculated conventional pure-state geometry.</span> <a class="figure-section" href="#section-3-95">§3.95</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V03-0028 -->

## 3.96 Born probability {#section-3-96}

For an orthogonal projector $P$, the Born probability in the pure state $\psi$ is

$$\Pr(P\mid\psi)=\langle\psi,P\psi\rangle,\qquad
0\leq\Pr(P\mid\psi)\leq1. \tag{3.231}$$

It connects the Hilbert-space inner product with the spectral projection family $\mathbb{P}$ recovered as a constituent of $\mathrm{QuantumPass}$. The equation supplies the standard probability rule once a state representation and projector are known; it does not derive those ingredients from the Time Shell or from an upstream organizational state.

Normalization and positivity are not optional conventions. They are the conditions that make the measure probabilistic. Any aera translation into this language must therefore preserve norm, positivity, and the total probability of the identity projector.

## 3.97 Observables and spectral measures {#section-3-97}

A bounded observable is represented by a self-adjoint operator $A=A^{\dagger}$. Its spectral theorem representation is

$$A=\int_{\sigma(A)}\lambda\,dP_A(\lambda),\qquad
\langle A\rangle_{\psi}=\langle\psi,A\psi\rangle. \tag{3.232}$$

In the discrete case the integral becomes a sum. Unbounded operators require a dense domain and additional care. The handoff tuple's observable algebra and spectral projection family provide the right structural locations, but a complete correspondence must identify the admissible operators, their domains, and the relation between the source algebra $\mathcal{A}$ and its representation on $\mathcal{H}$.

This is also where operator names must be separated from operator proofs. The presence of an object identifier does not establish self-adjointness, essential self-adjointness, spectral resolution, or a measurement interpretation.

## 3.98 Density operators {#section-3-98}

Mixed states and reduced states are represented by positive trace-class operators

$$\rho\geq0,\qquad \operatorname{Tr}\rho=1,\qquad
\langle A\rangle_{\rho}=\operatorname{Tr}(\rho A). \tag{3.233}$$

This uses the conventional Hilbert-space and density-operator formulation. It supplies a reference model for subsequent constructions.

A density operator is not simply uncertainty about a pure vector. It also represents reduced states obtained by discarding access to a subsystem. For the tensor-product realization in (3.235), a reduced density operator covers mixed as well as pure marginals of a joint density operator. A loss of access or a partition of a bundle alone does not specify a quantum subsystem or its state.

## 3.99 Ensembles and nonunique decompositions {#section-3-99}

An ensemble $\{p_i,\psi_i\}$ produces

$$\rho=\sum_i p_i|\psi_i\rangle\langle\psi_i|,\qquad
p_i\geq0,\qquad \sum_i p_i=1. \tag{3.234}$$

Different ensembles can yield the same density operator, so an ensemble decomposition is not generally an intrinsic physical label. The operator $\rho$, rather than one preferred decomposition, controls all expectation values.

This fact matters for aera interpretation. If several upstream configurations project to one readable quantum state, the distinction among those configurations cannot be recovered from $\rho$ unless additional observables or provenance data survive. A many-to-one projection should therefore not be mistaken for a unique inverse dictionary.

## 3.100 Subsystems and partial trace {#section-3-100}

For a composite state on $\mathcal{H}_A\otimes\mathcal{H}_B$, the reduced state of subsystem $A$ is

$$\rho_A=\operatorname{Tr}_B(\rho_{AB}),\qquad
\operatorname{Tr}_{A}(\rho_A A)
=\operatorname{Tr}_{AB}\!\left(\rho_{AB}(A\otimes I_B)\right). \tag{3.235}$$

It separates loss of access from stochastic ignorance and provides the standard basis for entanglement and open-system descriptions.

For the stated tensor factorization, (3.235) must hold for every bounded observable on the retained subsystem and every admitted input. These expectations determine the reduced trace-class operator uniquely, since rank-one tests recover all its matrix elements. Positivity and trace preservation are necessary but insufficient. For example, a channel that always prepares a fixed pure state preserves trace but fails (3.235) on inputs with a different marginal. A quantum channel on states must also be completely positive, including when extended by the identity on an ancillary system, as in §3.38.

## 3.101 Quantum channels {#section-3-101}

A deterministic quantum state transformation is modeled by a completely positive trace-preserving map

$$\mathcal{E}(\rho)=\sum_a K_a\rho K_a^{\dagger},\qquad
\sum_a K_a^{\dagger}K_a=I. \tag{3.236}$$

Unitary evolution has one unitary Kraus operator. A single Kraus operator satisfying $K^\dagger K=I$ is in general an isometry; surjectivity, or equal finite input/output dimension, is needed to infer unitarity. This formulation provides a precise target for any proposed translation, coarse-graining, or projection mechanism that acts on quantum states.

The framework must distinguish three possibilities: a reversible unitary map, an irreversible channel, and a map into a state space that is not yet quantum. Their domains and codomains must be specified. A unitary channel and an irreversible reset can even act on the same state space. Calling all three projection would conceal the central typing question.

The current optional quantized native sector supplies an explicit preservation contract. On the admitted Helicon state space, $P_A\psi=\psi$ and $U_A^\dagger U_A=P_A$. Therefore

$$\|U_A\psi\|^2=\langle\psi,P_A\psi\rangle=\|\psi\|^2. \tag{3.237}$$

For the gravitational transduction map $\mathrm{GravTrans}=\mathrm{MetricProj}_TP_{\mathrm{TT}}$, the supplied condition $\mathrm{GravTrans}^\dagger\mathrm{GravTrans}=\mathrm{GravFamProj}$ similarly preserves the norm of $\mathrm{GravFamProj}\psi_g=\psi_g$. For a positive trace-class state supported in that sector, cyclicity gives $\operatorname{Tr}(\mathrm{GravTrans}\rho\mathrm{GravTrans}^\dagger)=\operatorname{Tr}(\rho \mathrm{GravFamProj})=\operatorname{Tr}\rho$. When unreadable degrees of freedom are discarded, the source instead retains a trace-preserving readable-state channel. The isometric inverse on its image need not invert that channel. These are the source's conditional optional quantum representation; they do not redefine native transduction as fundamentally quantum or derive a universal measurement interpretation.

## 3.102 Fock space for variable particle number {#section-3-102}

Quantum fields require states with variable excitation number. For a one-particle Hilbert space $\mathfrak{h}$, the bosonic or fermionic Fock space is

$$\mathcal{F}_{\pm}(\mathfrak{h})
=\bigoplus_{n=0}^{\infty}\operatorname{Sym}_{\pm}\!\left(\mathfrak{h}^{\otimes n}\right). \tag{3.238}$$

The plus sign denotes symmetric bosonic sectors and the minus sign antisymmetric fermionic sectors. The vacuum is the $n=0$ sector.

Fock space is not required for every interacting or curved-background formulation, but it is the cleanest setting for the recovered outgoing-mode number operator. It also clarifies the ontological boundary: particle number labels excitations of a mode representation; it need not define a fundamental particle ontology.

## 3.103 Creation and annihilation algebra {#section-3-103}

For bosonic modes,

$$[a_k,a_{\ell}^{\dagger}]=\delta_{k\ell},\qquad
[a_k,a_{\ell}]=[a_k^{\dagger},a_{\ell}^{\dagger}]=0. \tag{3.239}$$

Fermionic modes use anticommutators. These relations encode the statistics and normalization of the mode operators; they do not follow merely from the existence of a field bundle or an action functional.

To derive them within the aera handoff, one would need a symplectic or canonical structure, a mode decomposition, a positive-frequency choice where relevant, and a representation of the resulting algebra. Those ingredients form the mathematical bridge between a classical field section and quantum excitations.

For the native Genesis maps, the symmetric mote state is $\lvert s\rangle=\lvert\mathrm{MoteBright}\rangle$. Its projector is $P_s=\lvert s\rangle\langle s\rvert=\mathrm{MoteProj}$. Figure 3.63 abbreviates the separate vacuum projector $\mathrm{VacProj}_{\Omega}$ as VacProj. With $\mathrm{MoteAnnih}^\dagger=\lvert s\rangle\langle\mathrm{VacState}\rvert$, $\mathrm{MoteAnnih}=\lvert\mathrm{VacState}\rangle\langle s\rvert$, one has $\mathrm{MoteAnnih}^\dagger \mathrm{MoteAnnih}=P_s$ and $\mathrm{MoteAnnih}\,\mathrm{MoteAnnih}^\dagger=\mathrm{VacProj}_\Omega$ on the vacuum-plus-mote direct sum. Thus $[\mathrm{MoteAnnih},\mathrm{MoteAnnih}^\dagger]=\mathrm{VacProj}_\Omega-P_s$, not the bosonic identity. The two-dimensional mote space remains intact, including its antisymmetric state. Equation (3.239) is not imposed on these native operators merely because both use creation/annihilation language.



<!-- ATLAS-BEGIN AERA-V03-0030 -->
<figure class="atlas-figure" id="figure-3-63" data-atlas-id="AERA-V03-0030">
<img src="../assets/derived/1ab622c3cefee355925cd8a624862e25e75c1e4243b882dc19a2c90702b2c374.svg" style="width:100%" alt="Mode ladders and native maps have different algebras" />
<figcaption><strong>Figure 3.63. Mode ladders and native maps have different algebras.</strong> The left panel displays the first five levels of the conventional infinite bosonic ladder, with number eigenvalues n and creation weights √(n + 1); the continuation marker is essential. The right panel retains the source native maps MoteAnnih† = |MoteBright⟩⟨VacState| and MoteAnnih = |VacState⟩⟨MoteBright| on the vacuum-plus-mote direct sum. In the order shown below the diagram, [MoteAnnih, MoteAnnih†] = VacProj − MoteProj. The orthogonal antisymmetric mote state |MoteDark⟩ remains in the two-dimensional mote sector. The number operator of a chosen outgoing bosonic mode and this native partial isometry therefore have distinct algebraic carriers. A finite drawn ladder is not an assertion that finite matrices satisfy the exact bosonic commutator on their top state. <span class="figure-conditions">Conditions: Infinite bosonic finite-particle domain; only its first five levels are drawn; Orthonormal vacuum, symmetric mote and antisymmetric mote basis; no oscillator identity imposed on native maps.</span> <span class="figure-status">Specified source operators with conventional ladder comparison.</span> <a class="figure-section" href="#section-3-103">§3.103</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V03-0030 -->

## 3.104 Particle number operator {#section-3-104}

The source corpus preserves one exact definition for particle number operator "Number operator for an outgoing mode." The standard operator realizing that role is

$$N_k=a_k^{\dagger}a_k,\qquad
N_k|n_k\rangle=n_k|n_k\rangle,\qquad n_k\in\mathbb{N}_0. \tag{3.240}$$

Once an outgoing mode is chosen, its number operator counts the quanta in that mode. The source graph records where this observable is used. Those links neither select a unique basis nor determine a particle-production rate.

The distinction between exact definition and conventional realization is deliberate. The source supplies the role. The standard formula supplies a mathematically compatible operator once the mode algebra is fixed.

## 3.105 Canonical quantization {#section-3-105}

For a canonical bosonic field $\phi$ with conjugate momentum density $\mathrm{FieldMom}$, the hatted field and hatted pi in (3.241) denote the corresponding field and momentum operators. We seek equal-time commutation relations as distributional identities on a common domain, with the delta distribution normalized to the spatial measure

$$[\widehat{\phi}(t,\mathbf{x}),\widehat{\pi}(t,\mathbf{y})]
=i\hbar\,\delta(\mathbf{x}-\mathbf{y}),\qquad
[\widehat{\phi},\widehat{\phi}]=[\widehat{\pi},\widehat{\pi}]=0. \tag{3.241}$$

It requires a time slicing or equivalent canonical framework and is not automatically available on every background. Gauge systems introduce constraints; interacting theories can require renormalization; curved backgrounds can lack a preferred vacuum.

The aera handoff therefore reaches a quantum input interface before it reaches a unique quantization. A field bundle, connection, section, algebra, and action supply much of the required structure, but the choice of representation and the construction of physical states remain additional operations.

## 3.106 Action and path-integral representation {#section-3-106}

A formal path-integral expression is

$$Z=\int\mathcal{D}\phi\,
\exp\!\left(\frac{i}{\hbar}S[\phi]\right),\qquad
\langle\mathcal{O}\rangle
=Z^{-1}\int\mathcal{D}\phi\,\mathcal{O}[\phi]\,
\exp\!\left(\frac{i}{\hbar}S[\phi]\right). \tag{3.242}$$

Equation (3.242) is formal and the normalized expression requires a nonzero denominator. The name “bulk action” cannot determine that the action component $\mathcal{S}$ of $\mathrm{QuantumPass}$ is a bulk action, nor can it select a measure, boundary conditions, gauge fixing, or regularization.

Path integrals are useful because they connect action data to amplitudes, but their mathematical definition is model dependent. No claim of a complete aera path-integral construction is made here.

## 3.107 Backreaction on geometry {#section-3-107}

The conventional semiclassical coupling between quantum matter and a classical geometry is represented schematically by

$$G_{\mu\nu}[g]+\Lambda g_{\mu\nu}
=8\pi G\,\langle T_{\mu\nu}\rangle_{\rho,g}. \tag{3.243}$$

Equation (3.243) illustrates semiclassical backreaction. It serves as a comparison under the assumed semiclassical prescription. No native identification is used. The displayed convention sets $c=1$. It shows the typing challenge: the state and background determine a renormalized stress-energy expectation value, while that expectation value modifies the geometry on which the state was defined.

Backreaction is therefore a self-consistency problem, not a one-way annotation. A complete treatment needs a state prescription, renormalization scheme, field equations, boundary data, conservation, and a controlled approximation. Quantum gravity would require more than the semiclassical equation.

## 3.108 Quantization assumptions {#section-3-108}

A quantized realization fixes a Hilbert representation, state map, constraints and gauge treatment, with the vacuum, positive frequencies and regularization specified where required. On an admitted isometric sector the inner product is preserved, hence the norm and the trace of an encoded density operator are preserved. This implication neither chooses a quantization nor entails general backreaction.

## 3.109 From a bundle section to a scalar field {#section-3-109}

The handoff object supplies a bundle $F\to M$, a connection, curvature, a section, and an action. In a line bundle, choosing a local frame gives a scalar component on the frame domain. To use one scalar function on all of $M$, choose a global frame or specify the scalar independently. A real component of a complex line requires a choice of real direction. With the appropriate choice, the global scalar has type

$$\phi:M\longrightarrow\mathbb{R}
\quad\text{or}\quad
\phi:M\longrightarrow\mathbb{C}. \tag{3.244}$$

It is a realization choice, not an exact recovered definition attached to one of the eleven objects in the historical scalar-field assignment. A real scalar has one real component; a complex scalar has two real components and can carry a continuous phase symmetry.

The distinction between field and realization remains important. The abstract section $\Gamma$ in $\mathrm{QuantumPass}$ need not be scalar. Choosing a scalar target fixes a representation sector and makes the variational and propagation structures explicit enough to test.

## 3.110 Covariant scalar action {#section-3-110}

For the conventional model in (3.245) and (3.249), let $(M_{\mathrm{spacetime}},g)$ be a $d$-dimensional Lorentzian spacetime with one negative direction, so the four-dimensional signature is $(-+++)$. Identifying this spacetime with the projective target $M$ requires additional data. For a real scalar $\phi$ on this spacetime, the minimally coupled action is

$$S[\phi;g]
=\int_{M_{\mathrm{spacetime}}} d^dx\,\sqrt{|g|}
\left[
-\frac12 g^{\mu\nu}\nabla_{\mu}\phi\,\nabla_{\nu}\phi
-V(\phi)
\right]. \tag{3.245}$$

The action specifies the kinetic pairing, background geometry, volume form, and potential. The named constructions Shell Action, Interaction Action, and Action and variation do not contain a recovered exact formula establishing that any one of them equals Equation (3.245).

The formula instead supplies the conventional mathematical target against which an aera scalar realization can be typed. A source-level identification would have to specify the field, metric, dimension, sign convention, potential, units, and boundary terms.

The native phase sector supplies

$$S_\tau=-\frac12\int\sqrt{-g}\,
\bigl[\mathrm{PhaseKin} g^{\mu\nu}\partial_\mu\mathrm{PhaseSlot}\partial_\nu\mathrm{PhaseSlot}+V(\mathrm{PhaseSlot})\bigr]\,d^4x. \tag{3.246}$$

The supplied endpoint derivation resolves the variation without hiding the source branches. Define the physical phase potential $W_\tau=\zeta V$. The displayed action (3.246) has $\zeta=\tfrac12$; the separately supplied action with $-V$ has $\zeta=1$. The two choices are not asserted to be the same physical potential while holding the symbol $V$ fixed. With constant $\mathrm{PhaseKin}$ and compactly supported variations,

$$\mathcal L_\tau=-\tfrac12\mathrm{PhaseKin}\,\partial_\mu\mathrm{PhaseSlot}\partial^\mu\mathrm{PhaseSlot}-W_\tau(\mathrm{PhaseSlot}),
\qquad \mathcal E_\tau^{(0)}=\mathrm{PhaseKin}\Box\mathrm{PhaseSlot}-W_\tau'(\mathrm{PhaseSlot}). \tag{3.247}$$

Thus (3.246) gives $\mathrm{PhaseKin}\Box\mathrm{PhaseSlot}-\tfrac12V'=0$; the $\zeta=1$ action gives $\mathrm{PhaseKin}\Box\mathrm{PhaseSlot}-V'=0$. The latter is not used as the equation of (3.246). On a local real lift of the circle-valued phase these variations are well-defined; a globally used potential must respect the chosen circle structure.

As in §2.10, let $\boldsymbol\chi=(\mathrm{ChromField}_1,\ldots,\mathrm{ChromField}_7)$ be the chromatic field vector and set $b^a=\mathrm{ChromMetric}^{ab}(\boldsymbol\chi)\mathrm{ChromField}_b$. For the supplied mixed term $\mathcal L_{\mathrm{mix}}=-\mathrm{PhaseMix} b^a\partial_\mu\mathrm{PhaseSlot}\partial^\mu\mathrm{ChromField}_a$, the derivative of the Lagrangian with respect to $\partial_\mu\mathrm{PhaseSlot}$ is $-\mathrm{PhaseKin}\partial^\mu\mathrm{PhaseSlot}-\mathrm{PhaseMix} b^a\partial^\mu\mathrm{ChromField}_a$. Integration by parts therefore yields

$$\mathcal E_\tau
=\mathrm{PhaseKin}\Box\mathrm{PhaseSlot}-W_\tau'(\mathrm{PhaseSlot})
+\mathrm{PhaseMix}\nabla_\mu\!\left(b^a\partial^\mu\mathrm{ChromField}_a\right)=0. \tag{3.248}$$

For constant symmetric $\mathrm{ChromMetric}^{ab}$, its last term contains both $\mathrm{PhaseMix}\,\mathrm{ChromMetric}^{ab}\mathrm{ChromField}_b\Box\mathrm{ChromField}_a$ and $\mathrm{PhaseMix}\,\mathrm{ChromMetric}^{ab}\partial_\mu\mathrm{ChromField}_b\partial^\mu\mathrm{ChromField}_a$. The printed source equation omitting the gradient product is not the variation of this action alone, independently of the choice of $\zeta$. Chapter 2 derives all seven chromatic residuals, the mixed stress and conservation identity. These are complete for the displayed phase--chromatic sector; no additional ER contribution is silently canceled or invented. The authorized chromatic Hilbert plus sign is preserved.



PhasePot is the potential of the phase in the selected scalar action.

<!-- ATLAS-BEGIN AERA-V03-0072 -->
<figure class="atlas-figure" id="figure-3-64" data-atlas-id="AERA-V03-0072">
<img src="../assets/derived/10127c6b152e2ad14b8fdc1c1ff8371b72b206803f7a581c637ba831ec6507e4.svg" style="width:100%" alt="The line ChromField equals x. The quadratic PhaseSlot equals minus PhaseMix x squared divided by twice PhaseKin. With one active unit coefficient and zero potential, the kinetic term −0.6 cancels the gradient product +0.6. The phase residual alone is zero." />
<figcaption><strong>Figure 3.64. The mixed variation retains its gradient product.</strong> In (3.248) the kinetic contribution is PhaseKin □(PhaseSlot). The mixed term is PhaseMix ∇<sub>μ</sub>(b<sup>a</sup> ∂<sup>μ</sup> ChromField<sub>a</sub>), where b<sup>a</sup> = ChromMetric<sup>ab</sup> ChromField<sub>b</sub>. For constant ChromMetric the divergence contains both b<sup>a</sup> □ChromField<sub>a</sub> and ChromMetric<sup>ab</sup> ∂<sub>μ</sub> ChromField<sub>b</sub> ∂<sup>μ</sup> ChromField<sub>a</sub>. Here G = 1 is the coefficient of the single active chromatic channel. Set PhaseKin = 2, PhaseMix = 0.6 and W<sub>τ</sub> = 0. With ChromField = x and PhaseSlot = −PhaseMix x²/(2 PhaseKin), bars 1–3 show the phase kinetic term (−0.6), the mixed term containing the second derivative of ChromField (0) and the mixed gradient square (+0.6). Bar 4 gives their sum, the phase residual (0). Here τ denotes PhaseSlot and primes on the profiles denote spatial derivatives. Separately, PhasePot = W<sub>τ</sub> = 0 throughout this example, so the potential contributes nothing. Omitting the gradient product leaves a residual of −0.6. Only the phase equation is tested. The branch with −V/2 uses W<sub>τ</sub> = V/2. The branch with −V uses W<sub>τ</sub> = V. <span class="figure-conditions">Conditions: Static flat spatial example; one channel of the stated mixed sector, with all remaining chromatic channels fixed; Only the phase Euler-Lagrange residual is tested; no complete coupled solution is claimed.</span> <span class="figure-status">Calculated source action variation.</span> <a class="figure-section" href="#section-3-110">§3.110</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V03-0072 -->

## 3.111 Variation and equation of motion {#section-3-111}

For compactly supported variations or boundary conditions that cancel the surface term,

$$\delta S
=\int_{M_{\mathrm{spacetime}}} d^dx\,\sqrt{|g|}
\left(\nabla_{\mu}\nabla^{\mu}\phi-V'(\phi)\right)\delta\phi,
\qquad
\square_g\phi-V'(\phi)=0. \tag{3.249}$$

Equation (3.249) holds for the generic action (3.245). The actual native phase branch and interaction variation are given separately in (3.247)--(3.248). The boundary qualification is essential: the Euler-Lagrange equation follows only after the variational problem is well posed.

This also defines what an action construction must eventually provide. A name alone does not determine the varied variables, admissible variations, boundary conditions, or whether the field equation is classical, effective, or operator-valued.

## 3.112 Mass and interaction terms {#section-3-112}

A common potential expansion is

$$V(\phi)
=\frac12 m^2\phi^2
+\frac{\lambda_3}{3!}\phi^3
+\frac{\lambda_4}{4!}\phi^4+\cdots . \tag{3.250}$$

The quadratic term fixes the free mass parameter, while higher powers introduce local self-interactions. Stability, symmetry, dimension, and renormalizability constrain the admissible coefficients.

The historical titles Interaction Action and Origin-Fractal Interaction can direct later recovery, but they cannot select $\lambda_3$, $\lambda_4$, a nonlocal kernel, or a fractal interaction law. No such identification is made.

## 3.113 Stress-energy and geometric response {#section-3-113}

Metric variation defines the scalar stress-energy tensor,

$$T_{\mu\nu}
=-\frac{2}{\sqrt{|g|}}\frac{\delta S}{\delta g^{\mu\nu}}
=\nabla_{\mu}\phi\,\nabla_{\nu}\phi
-g_{\mu\nu}
\left[
\frac12\nabla_{\alpha}\phi\,\nabla^{\alpha}\phi+V(\phi)
\right]. \tag{3.251}$$

Equation (3.251) holds for the convention used in Equation (3.245). It supplies the object that can participate in the backreaction problem introduced in Chapter 3. Conservation $\nabla^{\mu}T_{\mu\nu}=0$ follows on shell under the corresponding covariance assumptions.

The result does not prove that a Time-Shell or Helicon variable is a scalar matter field. It shows what must be recovered if one is to claim that such a variable sources readable geometry through a scalar realization.

## 3.114 Free-field mode expansion {#section-3-114}

In a stationary flat-background example, a free real field may be expanded as

$$\widehat{\phi}(x)
=\int\frac{d^{d-1}\mathbf{k}}{(2\pi)^{d-1}\sqrt{2\omega_{\mathbf{k}}}}
\left[
a_{\mathbf{k}}e^{-ik\cdot x}
+a_{\mathbf{k}}^{\dagger}e^{ik\cdot x}
\right],
\qquad
\omega_{\mathbf{k}}^2=\mathbf{k}^2+m^2. \tag{3.252}$$

It connects a scalar field to the Fock-space and particle-number structures of Chapter 3. The expansion depends on a positive-frequency split and is not globally canonical on a general time-dependent geometry.

This limitation is directly relevant to realization. A propagation operator does not by itself choose a vacuum, a mode basis, or a particle interpretation. Those require additional geometric and state data.

This flat free-field comparison uses $c=\hbar=1$, $V=\tfrac12m^2\phi^2$, positive $\omega_{\mathbf k}$, and Fourier phase $k\cdot x:=\omega_{\mathbf k}t-\mathbf k\cdot\mathbf x$ in the exponent. That phase notation is not the $(-+++)$ metric contraction of two contravariant vectors. The operators obey the corresponding $(2\pi)^{d-1}\delta$-normalized continuum CCR. The native interacting phase field is not replaced by this free expansion.

## 3.115 Green functions and propagation {#section-3-115}

For the linear operator $L=\square_g-m^2$, take a prescribed fundamental solution where it exists, with source data for which the distributional pairing is defined. The integration manifold in (3.253) is the Lorentzian spacetime of (3.245). With unit delta normalization,

$$L_xG(x,y)=\frac{\delta^{(d)}(x-y)}{\sqrt{|g(x)|}},
\qquad
\phi(x)=\phi_{\mathrm{hom}}(x)+\int_M d^dy\,\sqrt{|g(y)|}\,G(x,y)J(y). \tag{3.253}$$

Retarded, advanced, Feynman, and other Green functions differ through boundary or state prescriptions. Their shared differential equation does not make them interchangeable.

A propagation operator must be specified on its admitted state space. The six indexed equation windows for Propagation Operator in the historical scalar-field assignment are broad canonical blocks, not clean scalar-propagation definitions. Equation (3.253) is therefore a conventional model of what a propagation structure can do, not a recovered formula for that identifier.

## 3.116 Abstract propagation operator {#section-3-116}

An abstract evolution family can be typed as

$$U(t_2,t_1):\mathcal{S}_{t_1}\longrightarrow\mathcal{S}_{t_2},
\qquad
U(t_3,t_2)U(t_2,t_1)=U(t_3,t_1). \tag{3.254}$$

It identifies the minimum domain, codomain, and composition data needed for an object to act as a propagation operator. It does not assert that Propagation Operator already has this exact typing.

If the dynamics is unitary on a Hilbert space, $U^{\dagger}U=I$. If it evolves classical Cauchy data, its state spaces are solution-data spaces rather than Hilbert rays. If it transports bundle sections, compatibility with the connection must be stated. These cases cannot be merged by terminology.

## 3.117 Initial-value formulation {#section-3-117}

On a smooth globally hyperbolic spacetime with smooth spacelike Cauchy surface $\Sigma$, a solution of the normally hyperbolic scalar equation with operator and fixed smooth source as in (3.253) is determined by its smooth Cauchy data. With the future-directed unit normal, these are

$$\phi|_{\Sigma}=\phi_0,\qquad
n^{\mu}\nabla_{\mu}\phi|_{\Sigma}=\pi_0. \tag{3.255}$$

Well-posedness requires existence, uniqueness, and continuous dependence in specified function spaces. These conditions turn a formal differential equation into a propagation law.

Primitive P2 is declared as the Continuation Operator. That title is structurally adjacent to an evolution map, but no exact source record in this chapter establishes that P2 is the Cauchy propagator of Equation (3.255). The relation remains one of possible representation, not identity.

## 3.118 Chirality mirror as a candidate field operation {#section-3-118}

The source records a direct arrow from Boundary Reflection to chirality mirror operator. A scalar-field model could represent a reflection by

$$(\mathcal{M}_{\chi}\phi)(x)=\eta_{\chi}\,\phi(r x),
\qquad
\eta_{\chi}\in\{+1,-1\}. \tag{3.256}$$

Equation (3.256) is a scalar-field comparison, not an identification of the native configuration carrier with a scalar Hilbert space. The current source separately supplies



$$
M_\chi:C_\chi\to C_\chi,\qquad
M_\chi(\mathrm{LEFT})=\mathrm{RIGHT},\quad
M_\chi(\mathrm{RIGHT})=\mathrm{LEFT},\qquad M_\chi^2=\operatorname{id}_{C_\chi}. \tag{3.256a}
$$



It requires occupancy cardinality to be preserved while orientation and handedness are reversed. On the two displayed labels, applying the two rules in succession proves involution. If those labels are encoded by $b(\mathrm{LEFT})=+1$ and $b(\mathrm{RIGHT})=-1$, then $b(M_\chi x)=-b(x)$ on that two-label subset. The full-configuration involution and occupancy rule remain supplied contract requirements, rather than a construction of every configuration-level implementation. No linearity, antilinearity or inner product is specified by that set-level contract. The conventional scalar realization in the figure obeys its own involution because $r^2=I$ and $\eta_\chi^2=1$; its norm preservation additionally uses the stated reflection-invariant measure and domain. Neither construction silently supplies the other's action on fields, boundaries or interactions.



<!-- ATLAS-BEGIN AERA-V03-0079 -->
<figure class="atlas-figure" id="figure-3-65" data-atlas-id="AERA-V03-0079">
<img src="../assets/derived/26f29de46b137cb83bf26b041f6088498bbe6af6eb137e590929656970bca5ab.svg" style="width:100%" alt="One reflection acts with the assigned scalar or pseudoscalar sign. Two reflections return the original profile." />
<figcaption><strong>Figure 3.65. A declared reflection acts twice as the identity.</strong> A reflection, a parity sign and a reflection-invariant domain give the scalar mirror involution. The inner product enters the separate norm test. This declared full-line example chooses r(x)=-x, η<sub>χ</sub>=+1 or -1 and φ(x)=exp[-(x-1)<sup>2</sup>]+0.4exp[-(x+1.5)<sup>2</sup>]. The first application reflects the profile and may change its sign; the second returns the original because r<sup>2</sup>=I and η<sub>χ</sub><sup>2</sup>=1. Reflection preserves the full-line $L^2$ norm. A finite physical boundary would also have to be reflection compatible. This example does not identify the broad native chirality object with ordinary scalar parity or define its missing action on other fields. <span class="figure-conditions">Conditions: Real scalar function on R with the usual $L^2$ inner product; reflection-invariant domain; Profiles are displayed on [-4,4]; the norm check uses the full line.</span> <span class="figure-status">Declared scalar parity realization.</span> <a class="figure-section" href="#section-3-118">§3.118</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V03-0079 -->

## 3.119 Bulk, shell, and boundary action {#section-3-119}

For a region $M$ with boundary $\partial M$, a well-posed variational principle may require

$$S_{\mathrm{total}}
=S_{\mathrm{bulk}}+S_{\mathrm{boundary}},
\qquad
\delta S_{\mathrm{total}}\big|_{\mathrm{admissible\ data}}=0. \tag{3.257}$$

It gives a conventional scope distinction for Shell Action and the bulk-action material encountered in Chapter 3. It does not establish that shell means Time Shell, that a shell action is a boundary term, or that either source construction has this decomposition.

Those claims require exact field content, integration domain, induced geometry, orientation, matching conditions, and a derivation of the surface term. Until then, bulk, shell, and boundary remain separate labels.

## 3.120 Evidence and domain guardrails {#section-3-120}

The historical scalar-field assignment also includes a market-network adapter chapter, a Genesis Creation Operator, and an Origin-Fractal Interaction. Their assignment does not make them scalar-field constituents:

$$\mathrm{chapter\ assignment}
\not\Rightarrow
\mathrm{scalar\ field\ definition,\ action,\ or\ propagator}. \tag{3.258}$$

Narrative, economic, adapter, Genesis-language, and physical-field domains may share structural analogies, but a scalar-field import needs an explicit variable, state space, action, and typed map. No analogy is promoted into mathematical identity.

## 3.121 Scalar realizations {#section-3-121}

For a specified scalar field and fiber representation, the potential and action determine the field equation on its variation domain. The units, propagation domain and initial or boundary data distinguish the solution problem. A quantized example must also fix the mode and vacuum choices. The phase and chromatic equations use their respective action normalizations. They supply no universal potential or shell propagation law for other fields.

## 3.122 Gauge potential as a connection {#section-3-122}

A gauge field is most naturally represented by a connection on a principal or associated bundle. For an Abelian $U(1)$ realization, the local connection one-form is

$$A=A_{\mu}dx^{\mu}. \tag{3.259}$$

It gives a conventional realization of the connection component already present in the handoff object $\mathrm{QuantumPass}$, but it is not an exact formula recovered from the historical gauge-field assignment.

The potential depends on a local trivialization. The field strength and gauge-invariant observables, rather than one chosen potential, carry physical content. This difference between representation and invariant object is the organizing principle of gauge theory.

## 3.123 Abelian gauge transformation {#section-3-123}

For a scalar gauge parameter $\alpha$,

$$A_{\mu}\longmapsto A_{\mu}+\partial_{\mu}\alpha,
\qquad
\psi\longmapsto e^{iq\alpha}\psi. \tag{3.260}$$

The transformation changes the local representative while preserving the gauge-equivalence class. A charged matter field transforms in a representation with charge $q$.

This is internal gauge symmetry. It must not be identified with a change of spacetime coordinates or the linearized metric transformation discussed later. Both use redundant descriptions, but their objects, groups, and representations differ.

## 3.124 Curvature or field strength {#section-3-124}

The Abelian curvature is

$$F=dA,\qquad
F_{\mu\nu}=\partial_{\mu}A_{\nu}-\partial_{\nu}A_{\mu},
\qquad
dF=0. \tag{3.261}$$

The Bianchi identity $dF=0$ follows directly from $d^2=0$. Under Equation (3.260), $F$ is invariant.

Within the handoff tuple, the connection $\nabla$ and curvature $R_{\nabla}$ provide the abstract locations for this structure. An exact $U(1)$ identification still requires the structure group, representation, coupling, and relation between $R_{\nabla}$ and $F$.

## 3.125 Maxwell action {#section-3-125}

In (3.262) and (3.265), integrate over the chosen spacetime, with a smooth metric and admissible variations that cancel the surface term. The standard Abelian action with a fixed external current $J^{\mu}$ is

$$S[A]
=\int_M d^dx\,\sqrt{|g|}
\left(
-\frac14 F_{\mu\nu}F^{\mu\nu}
-J^{\mu}A_{\mu}
\right). \tag{3.262}$$

Gauge invariance of the source coupling requires current conservation under the usual boundary assumptions.

The action converts the geometric connection into dynamics. It still leaves sign conventions, units, boundary terms, background geometry, and admissible field space to be specified. No representation title alone fixes these choices.



<!-- ATLAS-BEGIN AERA-V03-0083 -->
<figure class="atlas-figure" id="figure-3-66" data-atlas-id="AERA-V03-0083">
<img src="../assets/derived/834e270677235e972d97b18469bdb82abb861f0989b14c36472a6045cb577f9e.svg" style="width:100%" alt="A Maxwell wave carries a null energy flux" />
<figcaption><strong>Figure 3.66. A Maxwell wave carries a null energy flux.</strong> In a declared flat vacuum Maxwell example set c=1 and choose E=(cos(kz-kt),0,0), B=(0,cos(kz-kt),0), with k=1. The plotted t=0 fields are transverse and solve the vacuum equations. Their energy density u=(E<sup>2</sup>+B<sup>2</sup>)/2 equals the positive z-directed Poynting flux; the stress has the null-dust form T<sup>μν</sup>=u k<sup>μ</sup> k<sup>ν</sup> with k=(1,0,0,1). It is traceless and conserved. A sourced Maxwell action instead requires the corresponding conserved current. The source Yang-Mills stress carries its declared invariant pairing; its quantum expectation enters a semiclassical metric equation only after state and renormalization choices are made. This classical plane wave is not a self-consistent quantum backreaction solution. <span class="figure-conditions">Conditions: Flat Maxwell vacuum, signature (-,+,+,+), c=1, k=1 and unit amplitude; Displayed quantities are local densities; the infinite plane wave is not assigned a finite total energy.</span> <span class="figure-status">Exact conventional vacuum wave.</span> <a class="figure-section" href="#section-3-125">§3.125</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V03-0083 -->

## 3.126 Field equation and constraint {#section-3-126}

Variation of Equation (3.262) yields

$$\nabla_{\mu}F^{\mu\nu}=J^{\nu},
\qquad
\nabla_{\nu}J^{\nu}=0. \tag{3.263}$$

The second relation is a compatibility condition. It illustrates what gauge consistency means in a concrete field model: sources, constraints, and symmetry must fit together.

A gauge condition is not the field equation. It selects representatives or simplifies evolution, while Equation (3.263) governs gauge-equivalence classes of solutions.

## 3.127 Non-Abelian connection and curvature {#section-3-127}

Use the coupling $g_{\mathrm{YM}}$ of (3.135) with anti-Hermitian generators as in §3.129. For the Lie-algebra-valued connection $A=A_{\mu}^aT_a\,dx^{\mu}$,

$$F=dA+g_{\mathrm{YM}}A\wedge A,\qquad
F_{\mu\nu}^a
=\partial_{\mu}A_{\nu}^a-\partial_{\nu}A_{\mu}^a
+g_{\mathrm{YM}} f^{a}{}_{bc}A_{\mu}^bA_{\nu}^c. \tag{3.264}$$

The nonlinear term distinguishes Yang-Mills curvature from the Abelian case. For nonzero coupling, gauge transformations act by $A\mapsto UAU^{-1}-g_{\mathrm{YM}}^{-1}(dU)U^{-1}$.

The group, representation, coupling, and invariant bilinear form are indispensable data. A general connection in $\mathrm{QuantumPass}$ does not determine them without a recovered structure-group declaration.



<!-- ATLAS-BEGIN AERA-V03-0085 -->
<figure class="atlas-figure" id="figure-3-67" data-atlas-id="AERA-V03-0085">
<img src="../assets/derived/37a604177c5b95b3f36ee4256e2c0a7a63a47fd578284fd31fc931f3c855d366.svg" style="width:100%" alt="Constant gauge potentials can have curvature" />
<figcaption><strong>Figure 3.67. Constant gauge potentials can have curvature.</strong> Use the fundamental $\mathrm{SU}(2)$ generators $T_a=\sigma_a/2$ with $[T_1,T_2]=iT_3$. The coefficients $a,b$ set the constant potentials $A_x=aT_1$ and $A_y=bT_2$. In the Hermitian convention $D=\partial-ig_{\mathrm{YM}}A$, the drawing abbreviates the coupling as $g=g_{\mathrm{YM}}$. Although derivatives vanish, $F_{xy}=-ig_{\mathrm{YM}}[A_x,A_y]=g_{\mathrm{YM}}\,a\,b\,T_3$. The plot fixes $b=0.8$ and $g_{\mathrm{YM}}=1$. Commuting potentials would give zero curvature in the same constant-potential comparison. The anti-Hermitian convention of (3.264) uses $T_{\mathrm{anti}}=-iT_{\mathrm{Herm}}$. Thus $D=\partial+g_{\mathrm{YM}}A_{\mathrm{anti}}$ and $F_{\mathrm{anti}}=-iF_{\mathrm{Herm}}$ describe the translated representation. A spacetime-scalar multiplet has no additional spin-curvature term; a spinor or tensor can. The three axes label Lie-algebra coefficients, not spatial directions or a selected native gauge group. <span class="figure-conditions">Conditions: Declared SU(2) fundamental representation, a=1 in the left glyph, b=0.8, gauge coupling fixed to unity. A constant connection fixture is not assumed to solve a source-free field equation.</span> <span class="figure-status">Calculated non-abelian connection example.</span> <a class="figure-section" href="#section-3-127">§3.127</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V03-0085 -->

## 3.128 Yang-Mills action {#section-3-128}

The conventional gauge action is

$$S_{\mathrm{YM}}[A]
=-\frac14\int_M d^dx\,\sqrt{|g|}\,
F_{\mu\nu}^{a}F^{\mu\nu}_{a},
\qquad
D_{\mu}F^{\mu\nu}=J^{\nu}. \tag{3.265}$$

As in (3.138), $D_{\mu}$ acts by the adjoint gauge connection on internal indices and by the Levi-Civita connection on spacetime indices. The current in (3.265) requires a matter source. The displayed gauge action alone gives zero source. Quantization must address the constraints through gauge fixing or a gauge-invariant construction. Ghost contributions and renormalization must be included where the chosen prescription requires them.

Nothing in the current assignment recovers a unique aera gauge group or proves that a particular upstream field realizes Equation (3.265).

In four dimensions with the specified pairing, the pure action in (3.265) agrees with the gauge part of (3.139) and with (3.292). Its variation alone gives $D_\mu F^{\mu\nu}=0$. The sourced equation in (3.265) instead refers to $S_{\mathrm{total}}^{\mathrm{YM+m}}=S_{\mathrm{YM}}+S_{\mathrm m}$, with the current defined in the same Lie-algebra pairing by $J^\nu_a=-|g|^{-1/2}\delta S_{\mathrm m}/\delta A^a_\nu$. Varying the sum gives the stated source term. No external current is produced by variation of the pure gauge action alone.

## 3.129 Gauge-covariant matter coupling {#section-3-129}

Assume the background covariant derivative acts independently of the internal generators in (3.266). If it does not, the commutator must retain the additional terms from differentiating those generators. For a matter field $\psi$, the ordinary derivative is replaced by

$$D_{\mu}\psi
=\left(\nabla_{\mu}+g_{\mathrm{YM}}A_{\mu}^{a}T_a\right)\psi,
\qquad
[D_{\mu},D_{\nu}]\psi
=R^{(\nabla)}_{\mu\nu}\psi+g_{\mathrm{YM}}F_{\mu\nu}^{a}T_a\psi. \tag{3.266}$$

It links representation data, connection, and curvature. This is the type of exact bridge required to turn the abstract handoff connection into an interaction-carrying gauge field.

The commutator relation is representation dependent. It must not be generalized to every propagation or continuation operator without specifying how the operator acts on sections.

The non-Abelian convention in (3.264) and (3.266) uses anti-Hermitian generators with $[T_a,T_b]=f_{ab}{}^cT_c$. It gives $F=dA+g_{\mathrm{YM}}A\wedge A$ and the displayed transformation $A'=UAU^{-1}-g_{\mathrm{YM}}^{-1}(dU)U^{-1}$. For the Abelian transformation (3.260), take $D_\mu=\nabla_\mu-iqA_\mu$: direct substitution yields $D'_\mu(e^{iq\alpha}\psi)=e^{iq\alpha}D_\mu\psi$. The background curvature term in (3.266) vanishes for a spacetime-scalar field with a flat background connection; it cannot be omitted for an arbitrary spinor or tensor connection. Equations (3.136–137) and (3.287–289) use Hermitian generators. The conversion is $T_a^{\mathrm{anti}}=-iT_a^{\mathrm{Herm}}$. These are declared conventions, not two different gauge interactions.

## 3.130 Lorenz gauge {#section-3-130}

For an Abelian potential, the Lorenz condition is

$$\nabla_{\mu}A^{\mu}=0,
\qquad
\square_g A^{\nu}-R^{\nu}{}_{\mu}A^{\mu}=J^{\nu}
\ \text{under this condition}. \tag{3.267}$$

Equation (3.267) holds for the displayed curvature convention. This formula is presented as conventional mathematics rather than an exact-source import.

Lorenz gauge does not remove all gauge freedom. Residual parameters satisfy the homogeneous equation compatible with the background and boundary conditions.

## 3.131 Gauge fixing and physical modes {#section-3-131}

The physical configuration space is a quotient,

$$\mathcal{C}_{\mathrm{phys}}
=\mathcal{C}_{\mathrm{fields}}/\mathcal{G}_{\mathrm{gauge}},
\qquad
\mathcal{O}[A]=\mathcal{O}[A^{g}]. \tag{3.268}$$

A gauge choice selects representatives, while observables descend to the quotient. This conventional distinction supplies the mathematical scope for Gauge Choices and Physical Modes.

A successful gauge condition should intersect admissible orbits appropriately and preserve the constraints. Global obstructions, residual symmetry, and Gribov-type ambiguities can prevent a single gauge choice from defining a global section of configuration space.

## 3.132 Linearized spacetime gauge transformation {#section-3-132}

For a perturbation $g_{\mu\nu}=\bar g_{\mu\nu}+h_{\mu\nu}$, an infinitesimal pullback generated by a vector field with background-lowered components $\xi_{\mu}$ acts as

$$h_{\mu\nu}
\longmapsto
h_{\mu\nu}
+\bar\nabla_{\mu}\xi_{\nu}
+\bar\nabla_{\nu}\xi_{\mu}. \tag{3.269}$$

It provides the standard target for gauge transformation linearized. It is a spacetime-gauge transformation of a metric perturbation, not the internal $U(1)$ transformation of Equation (3.260).

The two transformation laws may coexist in a theory with matter and gravity. Their parameters and constraints remain separate unless a larger unified structure is explicitly constructed.

## 3.133 Transverse-traceless gauge {#section-3-133}

For radiative perturbations on a suitable background, the TT conditions are

$$\bar\nabla^{\mu}h_{\mu\nu}^{\mathrm{TT}}=0,
\qquad
\bar g^{\mu\nu}h_{\mu\nu}^{\mathrm{TT}}=0. \tag{3.270}$$

The conventional conditions isolate radiative degrees of freedom only under appropriate background, field-equation, and boundary assumptions.

TT projection is therefore not a universal replacement for gauge reduction. It applies to a specified perturbative sector and must preserve the upstream provenance of the perturbation being projected.

## 3.134 Gauge consistency is a typed condition {#section-3-134}

Internal gauge transformations, linearized diffeomorphisms and gauge fixing have distinct mathematical roles:

$$\mathcal{G}_{\mathrm{internal}}
\neq
\mathcal{G}_{\mathrm{linearized\ diffeomorphism}}
\neq
\mathrm{Gauge\,Condition}. \tag{3.271}$$

The first two are transformation groups or their infinitesimal actions; the last is a condition on representatives. Gauge consistency requires that the action, field equations, constraints, observables, and quantization respect the relevant symmetry.

## 3.135 Continuation and gauge transport {#section-3-135}

Write the continuation between the indicated times with subscript “phys” when it acts on gauge classes and “rep” when it acts on field representatives. Both maps refer to the same fixed time pair. A map on classes must satisfy

$$\begin{gathered}
 C_{\mathrm{phys}}:\mathcal C_{\mathrm{phys}}(t_1)\longrightarrow\mathcal C_{\mathrm{phys}}(t_2),\qquad
 C_{\mathrm{phys}}([A^g])=C_{\mathrm{phys}}([A]).\\
 \text{If a representative lift is supplied,}\qquad
 C_{\mathrm{phys}}([A])=[C_{\mathrm{rep}}(A)].
\end{gathered} \tag{3.272}$$

For the lift to induce a map on classes, both admissibility and the output class must be independent of the chosen input representative. The first line alone specifies no lift.

For descent, preservation of gauge equivalence on an invariant domain suffices by (3.121). If the physical model also requires equivariance, state and verify that stronger law on representatives. If it acts after quotienting, existence and well-posedness on the quotient must be proved. The source collection construction alone does not select one construction.

## 3.136 Gauge realizations {#section-3-136}

The gauge equations apply after fixing the structure group, representations, charges, connection, action and constraint algebra. The admitted gauge transformations preserving the gauge condition form the residual freedom on that domain. The physical state and observable spaces depend on the reduction, including any required ghost treatment. Internal gauge transformations act in a different role from changes of spacetime gauge. The conventional equations select no unique native gauge theory.

## 3.137 Clifford structure {#section-3-137}

The relativistic spinor fields considered here require more than a scalar bundle. On a spacetime with metric $g_{\mu\nu}$, gamma matrices provide a representation of the Clifford algebra,

$$\{\gamma^{\mu},\gamma^{\nu}\}
=\gamma^{\mu}\gamma^{\nu}+\gamma^{\nu}\gamma^{\mu}
=2g^{\mu\nu}I. \tag{3.273}$$

It is a reference model rather than a derived native field equation. The relation ties spinor representation theory directly to geometry and fixes the principal algebraic condition a spinor realization must satisfy.

A choice of gamma matrices is representation dependent; the Clifford relation is invariant. Confusing one matrix representation with the underlying Clifford module would repeat the identity-versus-representation error guarded against throughout the TOME.

For the displayed $\{\gamma^\mu,\gamma^\nu\}=2g^{\mu\nu}$ and $i\gamma^\mu\nabla_\mu-m$ convention, this spinor example uses signature $(+---)$ and $c=\hbar=1$. In flat space, multiplication by $i\gamma^\mu\partial_\mu+m$ gives $(-\Box-m^2)\psi=0$, equivalent to $(\Box+m^2)\psi=0$, the expected dispersion in this signature. The scalar and gravity examples use their explicitly stated $(-+++)$ convention. Their component signs must be translated, not mixed. This is a conventional spinor comparison and does not change the native GR metric.

## 3.138 Spinor bundle {#section-3-138}

Given the stated spin structure, CliffMult maps covectors to endomorphisms of the corresponding spinor fibers.

Given an admissible spin structure, spinor fields are sections

$$\psi\in\Gamma(S),\qquad
\pi_S:S\longrightarrow M,\qquad
\mathrm{CliffMult}:T^*M\longrightarrow\operatorname{End}(S). \tag{3.274}$$

Here $S$ is a spinor bundle and $\mathrm{CliffMult}$ is Clifford multiplication. The existence of $S$ imposes topological conditions; it is not guaranteed by the existence of an arbitrary complex vector bundle $F$.

Therefore the handoff object $\mathrm{QuantumPass}$ can host this spinor realization only after a spin or related structure and its representation inside $F$ are established.

## 3.139 Spin connection {#section-3-139}

Using a local orthonormal frame, the covariant derivative on spinors takes the form

$$\nabla_{\mu}^{S}\psi
=\partial_{\mu}\psi
+\frac14\omega_{\mu ab}\gamma^{ab}\psi,
\qquad
\gamma^{ab}=\frac12[\gamma^a,\gamma^b]. \tag{3.275}$$

The spin connection lifts the geometric connection to the spinor representation. Its curvature acts on spinors through the corresponding Clifford generators.

This is an explicit example of action through geometry: the background connection affects fermionic propagation through $\omega_{\mu ab}$. The spin connection formula is conventional. The historical Action Through Geometry entry does not supply it.

## 3.140 Dirac action {#section-3-140}

A conventional curved-spacetime Dirac action is

$$S_D[\psi,\bar\psi;g]
=\int_M d^dx\,\sqrt{|g|}\,
\bar\psi\left(i\gamma^{\mu}\nabla_{\mu}^{S}-m\right)\psi. \tag{3.276}$$

Hermiticity and boundary conditions may require an explicitly symmetrized derivative form. The action depends on the spin structure, gamma representation, mass, orientation, and volume form.

No current source record proves that Interaction Term or ZER0 Interaction is the mass or interaction part of Equation (3.276).

## 3.141 Dirac equation {#section-3-141}

Variation with respect to $\bar\psi$ gives

$$\left(i\gamma^{\mu}\nabla_{\mu}^{S}-m\right)\psi=0. \tag{3.277}$$

It is first order in derivatives, unlike the scalar equation of Chapter 3. Squaring the Dirac operator produces curvature-dependent second-order structure, but this does not make a spinor a scalar.

A complete aera realization must identify the spinor variable, its bundle, the operator domain, boundary conditions, and the relation between upstream chirality and spinorial chirality.

## 3.142 Conserved current {#section-3-142}

For the global phase symmetry of the free Dirac action,

$$j^{\mu}=\bar\psi\gamma^{\mu}\psi,
\qquad
\nabla_{\mu}j^{\mu}=0. \tag{3.278}$$

The current illustrates how an observable bilinear descends from spinor fields.

Conservation is not inferred from an operator name. It follows from the action, symmetry, equations of motion, and boundary assumptions.

## 3.143 Chirality projectors {#section-3-143}

In an even-dimensional setting with a chirality operator $\gamma_*$,

$$P_L=\frac12(I-\gamma_*),\qquad
P_R=\frac12(I+\gamma_*),\qquad
P_LP_R=0,\qquad P_L+P_R=I. \tag{3.279}$$

It defines left- and right-chiral spinor components in this representation. The framework's broader chirality QMO carries organizational meaning beyond ordinary handedness, so the two notions must not be identified by shared terminology.

An exact translation would need a typed map from organizational chirality into the eigenstructure of $\gamma_*$, together with covariance and interaction compatibility.

## 3.144 Mass and chirality coupling {#section-3-144}

A Dirac mass couples opposite chiralities,

$$m\bar\psi\psi
       =m(\bar\psi_L\psi_R+\bar\psi_R\psi_L).$$

The same relation is displayed in equation (3.154).

Chiral gauge theories can restrict which mass terms are allowed before symmetry breaking. This makes representation and charge assignments inseparable from the interaction structure.

No source evidence in this assignment fixes an aera fermion mass-generation mechanism, chirality representation, or symmetry-breaking sector.

## 3.145 Fermionic anticommutation relations {#section-3-145}

Quantized fermionic modes satisfy the canonical anticommutation relations

$$\{b_r,b_s^{\dagger}\}=\delta_{rs},\qquad
\{b_r,b_s\}=\{b_r^{\dagger},b_s^{\dagger}\}=0. \tag{3.280}$$

Anticommutation enforces fermionic statistics and finite occupation per mode. It is categorically different from the bosonic commutator algebra discussed in Chapter 3.

The algebra requires a mode space and inner product. A generic object called an annihilation operator does not become fermionic until these relations and the relevant domain are established.

## 3.146 Fermionic Fock space {#section-3-146}

For one-particle space $\mathfrak{h}$, the fermionic Fock space is

$$\mathcal{F}_{-}(\mathfrak{h})
=\bigoplus_{n=0}^{\infty}\wedge^n\mathfrak{h},
\qquad
N=\sum_r b_r^{\dagger}b_r. \tag{3.281}$$

The antisymmetric exterior powers encode the Pauli exclusion structure. The number operator counts excitations relative to the selected mode representation. It acts first on finite-particle vectors. The domain of its closure consists of vectors whose squared sector norms, weighted by the square of the particle number, have finite sum.

Fock space is a representation tool, not proof that fermions are fundamental points or that a unique particle interpretation exists on every background.

## 3.147 Annihilation and fermionic occupation {#section-3-147}

In an ordered fermionic basis let n be the list of occupations, each zero or one. Here e with index r is the unit vector for slot r. The sign counts the occupied slots s preceding r.

$$b_r|n\rangle=
\begin{cases}
0,&n_r=0,\\
(-1)^{\sum_{s<r}n_s}|n-e_r\rangle,&n_r=1.
\end{cases} \tag{3.282}$$

The phase sign depends on mode ordering. The formula is not a recovered definition of the Genesis operator. With $\lvert s\rangle=\lvert\mathrm{MoteBright}\rangle$ from §3.103, the native operator is $\mathrm{MoteAnnih}=\lvert\mathrm{VacState}\rangle\langle s\rvert$ and $\mathrm{MoteAnnih}\lvert\pm\rangle=\lvert\mathrm{VacState}\rangle/\sqrt2$. It maps the two-dimensional mote space to the vacuum subspace. Extend it by zero on the vacuum when working on their direct sum. Then $\{\mathrm{MoteAnnih},\mathrm{MoteAnnih}^\dagger\}=P_s+\mathrm{VacProj}_\Omega$, which annihilates the antisymmetric mote state and is not the identity on the complete three-dimensional space. It is therefore not identified with the one-mode CAR operator merely from its name.

Shared use of the word annihilation is insufficient for identity.

## 3.148 Yukawa interaction {#section-3-148}

A standard scalar-fermion coupling is

$$\mathcal{L}_{Y}
=-y\,\phi\,\bar\psi\psi,
\qquad
\mathcal{L}_{\mathrm{int}}
\ \text{must respect the declared symmetries}. \tag{3.283}$$

More general chiral or multiplet couplings require representation indices and invariant tensors. Coupling constants, dimensions, and renormalization depend on the theory.

Equation (3.283) is a candidate interaction model. Neither the interaction-term construction nor ZER0 Interaction is identified with it without an explicit defining equation.

## 3.149 Observable operator algebra {#section-3-149}

Fermionic observables lie in an even subalgebra generated by bilinears such as

$$\mathcal{A}_{\mathrm{obs}}
\supset
\operatorname{span}\{b_r^{\dagger}b_s,\,
\bar\psi\gamma^{\mu}\psi,\,
\bar\psi\psi\}. \tag{3.284}$$

Equation (3.284) is a schematic inclusion. A full algebra needs topology, involution, representation, domain, and superselection data.

Odd field operators can change fermion parity, while observables are normally parity even. That distinction must be preserved in any aera operator registry.

## 3.150 Geometry, interaction, and field content {#section-3-150}

The conventional fermionic pipeline can be summarized without asserting an aera identity:

$$(M,g,\mathrm{Spin})
\longrightarrow
(S,\nabla^S,\gamma)
\longrightarrow
S_D
\longrightarrow
\mathrm{CAR\ representation}
\longrightarrow
\mathcal{A}_{\mathrm{obs}}. \tag{3.285}$$

Equation (3.285) is a construction spine. Each arrow requires explicit compatibility. The abstract bundle and connection in $\mathrm{QuantumPass}$ occupy the beginning of the pipeline but do not complete its spinorial data.

## 3.151 Expansion and trial operators remain scope-distinct {#section-3-151}

The assigned alias expansion operator, dependent expansion operator, and The Trial Operator are not automatically physical operators:

$$\mathrm{metadata\ or\ recovery\ operator}
\not\Rightarrow
\mathrm{operator\ on}\ \mathcal{F}_{-}(\mathfrak{h}). \tag{3.286}$$

Alias expansion can resolve naming; dependent expansion can traverse graph relations; a trial operator may belong to a historical or interpretive domain. A physical fermion operator requires a state space, domain, adjoint, algebra, and source-level role.

## 3.152 Spinor realizations {#section-3-152}

The spacetime model uses an admissible spin, Pin or other lift, a Clifford representation, connection and action. Quantization uses a representation of the canonical anticommutation relations with specified modes and vacuum. The chirality assignment and interaction enter independently. A Genesis annihilation operator would have to satisfy the mode relations on this representation before it could play that role. The interaction need not have Yukawa form.

## 3.153 Lie algebra data {#section-3-153}

Take a Lie group $G$, its Lie algebra $\mathfrak{g}$ and the gauge coupling $g_{\mathrm{YM}}$ of (3.135). We return to the Hermitian convention with generators satisfying

$$[T_a,T_b]=if_{ab}{}^{c}T_c. \tag{3.287}$$

The structure constants encode the local algebra in a chosen basis. The group, representation, normalization of generators, and coupling are independent inputs; none is fixed by the three object identifiers in the historical Yang–Mills assignment.

The noncommutativity of the generators is the source of gauge-field self-interaction. It distinguishes Yang-Mills structure from an Abelian superposition of independent vector fields.

## 3.154 Connection transformation {#section-3-154}

For a Lie-algebra-valued connection $A_{\mu}=A_{\mu}^{a}T_a$, a local gauge transformation $U(x)\in G$ acts as

$$A_{\mu}\longmapsto
UA_{\mu}U^{-1}
-\frac{i}{g_{\mathrm{YM}}}(\partial_{\mu}U)U^{-1}. \tag{3.288}$$

Equation (3.288) assumes a nonzero coupling. The inhomogeneous term is required for the covariant derivative to transform covariantly.

Gauge transformation is a change of local representative, not a physical propagation law. A representation operator needs an explicitly declared action on the bundle before it can be identified with Equation (3.288).

## 3.155 Non-Abelian curvature {#section-3-155}

The field strength is

$$F_{\mu\nu}
=\partial_{\mu}A_{\nu}-\partial_{\nu}A_{\mu}
-ig_{\mathrm{YM}}[A_{\mu},A_{\nu}],
\qquad
F=dA-ig_{\mathrm{YM}}A\wedge A. \tag{3.289}$$

The commutator term makes the field strength nonlinear in the potential and produces three- and four-gauge-boson vertices when the action is expanded.

The connection and curvature entries of $\mathrm{QuantumPass}$ provide an abstract home for this pair, but a source-level Yang-Mills realization still requires the principal bundle, structure group, and representation map.

## 3.156 Covariance of curvature {#section-3-156}

Under Equation (3.288),

$$F_{\mu\nu}\longmapsto UF_{\mu\nu}U^{-1}. \tag{3.290}$$

The curvature transforms homogeneously, so invariant traces of products of $F$ can define gauge-invariant action densities and observables.

This is the precise distinction between covariance and invariance. A matrix-valued field strength changes by conjugation, while a properly normalized trace such as $\operatorname{tr}(F_{\mu\nu}F^{\mu\nu})$ is invariant.



<!-- ATLAS-BEGIN AERA-V03-0100 -->
<figure class="atlas-figure" id="figure-3-68" data-atlas-id="AERA-V03-0100">
<img src="../assets/derived/721decc155f05dcb0becb0b83572d874140676a9c4a8bb4f46c156427ed62d37.svg" style="width:100%" alt="Curvature rotates; its invariant traces stay fixed" />
<figcaption><strong>Figure 3.68. Curvature rotates; its invariant traces stay fixed.</strong> The source curvature transforms covariantly by conjugation, whereas invariant traces are gauge invariant. This declared SU(2) coefficient example takes F=0.4T<sub>1</sub>+0.2T<sub>2</sub>+T<sub>3</sub> and U(θ)=exp(-i θ T<sub>2</sub>), with T<sub>a</sub>=σ<sub>a</sub>/2. The internal coefficient vector rotates on its fixed-radius sphere. Both matrix eigenvalues remain ± √(1.2)/2, and the fundamental trace Tr(F<sup>2</sup>)=0.6 stays fixed. The plot uses that matrix trace, not the separately normalized component pairing in the action. A change of gauge representative is not physical propagation; the sphere is an internal Lie-algebra diagram, not spacetime or a native chirality fabric. <span class="figure-conditions">Conditions: Declared SU(2) fundamental representation and one curvature matrix; Gauge rotation parameter θ has no assigned physical time or native update depth.</span> <span class="figure-status">Exact gauge-conjugation example.</span> <a class="figure-section" href="#section-3-156">§3.156</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V03-0100 -->

## 3.157 Bianchi identity {#section-3-157}

On adjoint-valued spacetime tensors use $D_{\mu}=\nabla_{\mu}-ig_{\mathrm{YM}}[A_{\mu},\,\cdot\,]$ as in (3.138). In the fully antisymmetric derivative of the curvature, the torsion-free Christoffel terms cancel in pairs. Consequently the following identity also holds with a coordinate partial derivative in the spacetime part,

$$D_{[\mu}F_{\nu\rho]}=0. \tag{3.291}$$

The identity follows from the geometric definition of curvature and the Jacobi identity. It is not an additional dynamical equation.

Any claimed aera non-Abelian sector must preserve this identity or explain a mathematically controlled modification.



<!-- ATLAS-BEGIN AERA-V03-0101 -->
<figure class="atlas-figure" id="figure-3-69" data-atlas-id="AERA-V03-0101">
<img src="../assets/derived/fb6a7b1d467b6089c2097f3295a51d84f631bf529dfd9c33cf72bf3f7389a61f.svg" style="width:100%" alt="The Bianchi identity closes by the Jacobi identity" />
<figcaption><strong>Figure 3.69. The Bianchi identity closes by the Jacobi identity.</strong> The source covariant Bianchi identity follows from the Jacobi identity for covariant derivatives. In this declared constant SU(2) connection choose A<sub>x</sub>=T<sub>1</sub>, A<sub>y</sub>=T<sub>2</sub>, A<sub>z</sub>=T<sub>1</sub>+T<sub>2</sub>+T<sub>3</sub>. Each of the three nested commutators shown is nonzero; their coefficient vectors are (0,-1,0), (1,0,0), and (-1,1,0), so they form a closed triangle. The corresponding constant-connection terms in D<sub>x</sub> F<sub>yz</sub>+D<sub>y</sub> F<sub>zx</sub>+D<sub>z</sub> F<sub>xy</sub> share the same overall factor and sum to zero. This is a geometric identity of the connection, not a Yang-Mills field equation or a claim that this fixture is source free. <span class="figure-conditions">Conditions: Declared constant SU(2) matrices in the source Hermitian convention; The triangle is in Lie-algebra coefficient space; its ordering follows the written cyclic sum.</span> <span class="figure-status">Exact non-abelian curvature identity.</span> <a class="figure-section" href="#section-3-157">§3.157</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V03-0101 -->

## 3.158 Yang-Mills action {#section-3-158}

Using an invariant bilinear form on $\mathfrak{g}$,

$$S_{\mathrm{YM}}[A]
=-\frac12\int_M\operatorname{tr}(F\wedge *F)
=-\frac14\int_M d^dx\,\sqrt{|g|}\,
F_{\mu\nu}^{a}F_a^{\mu\nu}. \tag{3.292}$$

Gauge invariance depends on the invariance of the trace. Boundary terms, topology, theta terms, matter couplings, and quantum corrections can enlarge the action.

No assigned object supplies an exact recovered Yang-Mills action. The formula is the conventional target for testing whether the handoff connection realizes a gauge field.

In (3.292), $\operatorname{tr}$ denotes the chosen invariant bilinear pairing normalized by $\operatorname{tr}(T_aT_b)=\delta_{ab}$. With $F=\tfrac12F^a_{\mu\nu}T_a\,dx^\mu\wedge dx^\nu$, one has $\operatorname{tr}(F\wedge *F)=\tfrac12F^a_{\mu\nu}F_a^{\mu\nu}\,\mathrm{vol}_g$, proving the displayed equality. If the matrix trace instead has $\operatorname{Tr}(T_aT_b)=\tfrac12\delta_{ab}$, the trace-form prefactor must be changed accordingly. The action and stress tensor here use $(-+++)$.

## 3.159 Yang-Mills equation {#section-3-159}

For the divergence use the full derivative of (3.138) on both curvature and current. Antisymmetry of the curvature gives $\nabla_\mu F^{\mu\nu}=|g|^{-1/2}\partial_\mu(\sqrt{|g|}\,F^{\mu\nu})$ with $g$ the metric determinant. The Christoffel term symmetric in the two curvature indices drops out. The connection trace produces the volume factor. Variation of (3.292) with admissible boundary data gives zero current for the pure action. With matter, define the current by the negative gauge-field variation of the matter action per invariant volume, in the pairing of (3.140). The field equation and its on-shell compatibility condition are

$$D_{\mu}F^{\mu\nu}=J^{\nu},
\qquad
D_{\nu}J^{\nu}=0. \tag{3.293}$$

Equation (3.293) holds under the corresponding matter equations and conventions. The covariant conservation law is the compatibility condition required by gauge symmetry.

Unlike the Abelian equation, the gauge field itself contributes to the nonlinear dynamics through $D_{\mu}$ and $F_{\mu\nu}$.

## 3.160 Gauss constraint and physical states {#section-3-160}

In canonical form, the temporal gauge component acts as a constraint multiplier and physical states obey a Gauss-law condition of the form

$$\mathcal{G}^{a}(x)
=\left(D_iE^i\right)^a-\rho^a,
\qquad
\mathcal{G}^{a}(x)|\Psi_{\mathrm{phys}}\rangle=0. \tag{3.294}$$

Quantization must retain the constraint algebra and remove gauge redundancy without removing physical degrees of freedom.

The condition makes clear why a creation operator on an unconstrained mode space is not automatically a physical Yang-Mills operator.

## 3.161 Wilson loops {#section-3-161}

For a closed piecewise smooth curve and a representation in which the holonomy trace exists, a basic gauge-invariant nonlocal observable is the Wilson loop

$$W_R(C)
=\operatorname{Tr}_R\,
\mathcal{P}\exp\!\left(ig_{\mathrm{YM}}\oint_C A\right). \tag{3.295}$$

The path-ordering symbol $\mathcal{P}$ is required because connection values at different points need not commute. The representation $R$ and closed curve $C$ are part of the observable.

Wilson loops expose global and topological information not captured by a local field-strength value alone.

## 3.162 Matter representation {#section-3-162}

For a spacetime scalar multiplet in the gauge representation $R$, the derivative and its commutator are

$$D_{\mu}\psi
=\left(\partial_{\mu}-ig_{\mathrm{YM}}A_{\mu}^{a}T_a^{(R)}\right)\psi,
\qquad
[D_{\mu},D_{\nu}]\psi=-ig_{\mathrm{YM}}F_{\mu\nu}^{a}T_a^{(R)}\psi. \tag{3.296}$$

Charges become representation data. A complete realization must specify which upstream fields occupy which representations and how chirality and mass terms respect the group.



<!-- ATLAS-BEGIN AERA-V03-0104 -->
<figure class="atlas-figure" id="figure-3-70" data-atlas-id="AERA-V03-0104">
<img src="../assets/derived/2d5107e6fc1456c07f36708dbf3af97182717c75b0b653f7594256b44b814046.svg" style="width:100%" alt="One connection acts through different representations" />
<figcaption><strong>Figure 3.70. One connection acts through different representations.</strong> The matter derivative in the panel abbreviates the coupling in (3.296) as $g=g_{\mathrm{YM}}$. A gauge connection acts on matter through a specified representation. This declared SU(2) comparison uses the eigenvalues m=± 1/2 in the fundamental and m=-1,0,1 in the adjoint rotation subgroup. The traces of exp(i θ T<sub>z</sub>) are respectively 2cos(θ/2) and 1+2cos(θ), as plotted. The same coefficient A<sub>μ</sub><sup>a</sup> therefore produces representation-dependent matrix action, and charges, invariant tensors and allowed couplings cannot be inferred from the abstract connection alone. These labels are internal weights of conventional examples, not assignments of a native field to either representation. <span class="figure-conditions">Conditions: The panel uses the gauge coupling $g=g_{\mathrm{YM}}$ and the stated SU(2) fundamental and adjoint weights. The angle θ is a group parameter. Characters use the unnormalized representation trace; action-pairing normalizations are separate.</span> <span class="figure-status">Exact representation comparison.</span> <a class="figure-section" href="#section-3-162">§3.162</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V03-0104 -->

## 3.163 Creation operators and gauge modes {#section-3-163}

After gauge reduction and a mode choice, a perturbative gauge field can be expanded schematically as

$$\widehat A_{\mu}^{a}(x)
=\sum_{\lambda}\int d\mu(k)
\left[
\epsilon_{\mu}^{(\lambda)}(k)a_{k\lambda}^{a}e^{-ik\cdot x}
+\epsilon_{\mu}^{(\lambda)*}(k)a_{k\lambda}^{a\dagger}e^{ik\cdot x}
\right]. \tag{3.297}$$

The created excitation depends on gauge fixing, polarization, constraints, vacuum, and perturbative regime.

A creation operator requires a specified vacuum, mode space and operator algebra. A name alone does not determine its action.

## 3.164 Self-interaction structure {#section-3-164}

Expanding the curvature term in Equation (3.292) produces schematic orders

$$\mathcal{L}_{\mathrm{YM}}
=\mathcal{L}_2
+g_{\mathrm{YM}}\,\mathcal{L}_3
+{g_{\mathrm{YM}}}^2\mathcal{L}_4. \tag{3.298}$$

The quadratic term controls free propagation, while the cubic and quartic terms encode non-Abelian self-interaction. Their explicit coefficients follow from the structure constants and conventions.

This hierarchy is a perturbative organization, not a claim that the full quantum theory is weakly coupled.

## 3.165 Stress-energy and backreaction {#section-3-165}

Metric variation yields a gauge-field stress tensor of the form

$$T_{\mu\nu}^{\mathrm{YM}}
=F_{\mu\alpha}^{a}F_{\nu}{}^{\alpha}{}_{a}
-\frac14 g_{\mu\nu}F_{\alpha\beta}^{a}F^{\alpha\beta}_{a}. \tag{3.299}$$

Equation (3.299) holds for the standard action convention. It supplies the object that can source geometric backreaction.

The historical Backreaction entry alone does not establish a native Yang-Mills backreaction equation. Its indexed passages would have to supply the actual coupling and field equations.

## 3.166 Stabilization as an operator target {#section-3-166}

Let $\mathcal{C}_{\mathrm{admissible}}$ and $\mathcal{C}_{\mathrm{stable}}$ be the proposed input and output sets of representatives. Write $\sim$ for gauge equivalence on each set and use an overbar for the induced map. The required signatures and their relation are

$$\begin{gathered}
\mathcal{S}_{\mathrm{stab}}:\mathcal{C}_{\mathrm{admissible}}\longrightarrow\mathcal{C}_{\mathrm{stable}},\\
\overline{\mathcal{S}}_{\mathrm{stab}}:\mathcal{C}_{\mathrm{admissible}}/{\sim}\longrightarrow\mathcal{C}_{\mathrm{stable}}/{\sim},\\
\overline{\mathcal{S}}_{\mathrm{stab}}([A])=[\mathcal{S}_{\mathrm{stab}}(A)].
\end{gathered} \tag{3.300}$$

Admissibility must be independent of the chosen representative, and equivalent inputs must yield equivalent outputs. Stability itself needs a norm, energy, flow, fixed point, or spectral criterion.

## 3.167 Non-Abelian realizations {#section-3-167}

Fix a gauge group, principal bundle, representations, charges, connection and action. Only states surviving the prescribed constraint reduction belong to the physical state space. A creation operation defines a gauge-boson mode only in a representation satisfying the requisite mode algebra. Stabilization and backreaction depend on the evolution equations and their bounds.

## 3.168 Action as the dynamical organizer {#section-3-168}

For fields $\phi^A$ on a spacetime region $M$, a local action has the conventional form

$$S[\phi]=\int_M d^d x\,\sqrt{|g|}\,\mathcal{L}(\phi^A,\nabla_\mu\phi^A,g_{\mu\nu}). \tag{3.301}$$

Together with a choice of admissible variations and boundary data, the action defines the variational problem. Its variation gives the equations of motion and, for variational symmetries, the corresponding conservation identities. The field content, dimensions, couplings, and admissible variations must therefore be stated before a native aera action can be considered complete.

This chapter collects operator constructions and their applicable domains. The supplied phase and phase--chromatic actions in Sections 3.110--3.121 and Chapter 2 remain operative within their declared sectors. The collected operator constructions do not independently establish a single universal action functional covering every construction in this chapter.

## 3.169 Euler-Lagrange equations {#section-3-169}

Stationarity under compactly supported variations gives

$$\frac{\partial\mathcal{L}}{\partial\phi^A}
-\nabla_\mu\!\left(\frac{\partial\mathcal{L}}
{\partial(\nabla_\mu\phi^A)}\right)=0. \tag{3.302}$$

Its use requires differentiability of the action and controlled boundary terms. Constraints, gauge freedom, higher derivatives, and nonlocal kernels change the precise variational analysis.

A mathematical object called an operator becomes dynamical only after its domain, codomain, action on fields, and relation to $S$ are supplied. A registry construction alone does not establish Equation (3.302) for its entries.

## 3.170 Noether current {#section-3-170}

The infinitesimal parameter $\epsilon$ multiplies the generator’s action $\Delta\phi^A$ on component $A$. Write the change in the Lagrangian as $\epsilon\nabla_\mu K^\mu$ to first order. Current conservation uses the equations of motion from (3.100)–(3.102).

For a continuous transformation $\delta\phi^A=\epsilon\,\Delta\phi^A$ under which the Lagrangian changes by a divergence, a Noether current may be written schematically as

$$j^\mu
=\frac{\partial\mathcal{L}}{\partial(\nabla_\mu\phi^A)}
\Delta\phi^A-K^\mu,
\qquad \nabla_\mu j^\mu=0. \tag{3.303}$$

Global charges require appropriate hypersurfaces and boundary falloff. Gauge symmetries also generate constraints and identities, so their conserved quantities must be treated more carefully than ordinary global charges.

Conservation in this chapter means a demonstrated consequence of a stated symmetry and action, not merely persistence suggested by an operator's name.

## 3.171 Charge and generator {#section-3-171}

Given a conserved current and Cauchy surface $\Sigma$, the charge is

$$Q=\int_\Sigma d\Sigma_\mu\,j^\mu,
\qquad \frac{dQ}{dt}=0, \tag{3.304}$$

This assumes finite charge, the equations of motion and vanishing boundary flux. In the dimensionless convention of §3.41 a self-adjoint generator acts by unitary conjugation with the adjoint on the left of the observable. For bounded generator and observable, or on a common invariant domain with differentiable conjugation, the infinitesimal variation is

$$U(\alpha)=e^{-i\alpha\widehat Q},
\qquad \delta\widehat O=i\alpha[\widehat Q,\widehat O]. \tag{3.305}$$

Equations (3.304) and (3.305) hold for the displayed conventions. They distinguish a conserved generator from a generic transformation map. A transformation-expansion operator is not automatically a Noether generator.

## 3.172 Operator domains and adjoints {#section-3-172}

For the Hilbert space adjoint, take $\widehat A$ densely defined. The identity pairs $\varphi\in D(\widehat A)$ with $\psi\in D(\widehat A^\dagger)$. The two vectors need not belong to the same domain.

A quantum operator is specified at minimum by

$$\widehat A:D(\widehat A)\subset\mathcal{H}\longrightarrow\mathcal{H},
\qquad
\langle\psi,\widehat A\varphi\rangle
=\langle\widehat A^\dagger\psi,\varphi\rangle. \tag{3.306}$$

For unbounded operators, the domain is part of the object. Symmetry on a dense domain does not by itself prove self-adjointness, and self-adjoint extensions may encode physical boundary conditions.

This domain discipline is the minimum standard for interpreting Observable Operators or the observable-operator claim named by Lemma L11 --- Observable Operators.



<!-- ATLAS-BEGIN AERA-V03-0109 -->
<figure class="atlas-figure" id="figure-3-71" data-atlas-id="AERA-V03-0109">
<img src="../assets/derived/7348605df5f475cde21af679962ed310bf310bc739ba4d450dacb6e29276de21.svg" style="width:100%" alt="Boundary conditions change an operator spectrum" />
<figcaption><strong>Figure 3.71. Boundary conditions change an operator spectrum.</strong> This explicitly declared comparison realizes the source operator-domain distinction with P<sub>α</sub>=-i d/dx on $L^2$([0,1]) and $H^1$-domain functions satisfying ψ(1)=exp(i α)ψ(0). Its normalized modes exp(i(2 π n+α)x) have eigenvalues 2 π n+α. The left panel shows n=0 for boundary phases 0 and π/2; the right shows five spectral branches. For two functions in the same admitted domain, the integration-by-parts boundary form vanishes. Changing α modulo 2π changes the self-adjoint domain and spectrum while retaining the differential expression. This is a conventional example, not a native operator assignment, and it does not infer self-adjointness from symmetry on an arbitrary dense core. <span class="figure-conditions">Conditions: $L^2$ interval of unit length; phase-matched $H^1$ boundary domain; Declared comparison family; units normalized for display.</span> <span class="figure-status">Calculated conventional operator-domain example.</span> <a class="figure-section" href="#section-3-172">§3.172</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V03-0109 -->

## 3.173 Observables and expectation values {#section-3-173}

For a density operator $\rho$, an observable $\widehat A$ has expectation

$$\langle A\rangle_\rho=\operatorname{Tr}(\rho\widehat A),
\qquad \rho\ge0,
\qquad \operatorname{Tr}\rho=1. \tag{3.307}$$

Equation (3.307) holds when the products are trace class. Superselection sectors restrict which coherent combinations and observable matrix elements are physically available. The native sector decomposition must be specified for each realization.

## 3.174 Time evolution of operators {#section-3-174}

In the Heisenberg picture, assume a common invariant domain for the operators and propagator on which the products and time derivatives exist. Then

$$\frac{d\widehat A}{dt}
=\frac{i}{\hbar}[\widehat H,\widehat A]
+\left(\frac{\partial\widehat A}{\partial t}\right)_{\mathrm{explicit}}. \tag{3.308}$$

If $\widehat A$ has no explicit time dependence, its conservation follows from $[\widehat H,\widehat A]=0$. This is a testable algebraic statement; it cannot be inferred from an operator label or graph proximity.



<!-- ATLAS-BEGIN AERA-V03-0110 -->
<figure class="atlas-figure" id="figure-3-72" data-atlas-id="AERA-V03-0110">
<img src="../assets/derived/541450cbee07284b6b8d66ff81798bb266405babc1d9289acc4075e83a4c6cfc.svg" style="width:100%" alt="The commutator controls observable evolution" />
<figcaption><strong>Figure 3.72. The commutator controls observable evolution.</strong> With ℏ=1 and H=σ<sub>z</sub>/2, the Heisenberg observable starting at σ<sub>x</sub> evolves as cos(t)σ<sub>x</sub>-sin(t)σ<sub>y</sub>, while σ<sub>z</sub> is constant because it commutes with H. The fixed state for the expectation curves is (cos(π/6),sin(π/6)), so the rotating expectation has amplitude √(3)/2 and the conserved expectation is 1/2. The sphere depicts the observable&#x27;s coefficient direction, not motion of a physical object or a native state. The example evaluates the supplied commutator equation under a specified Hamiltonian; an operator label or dependency link alone gives no such conservation result. <span class="figure-conditions">Conditions: Finite $\mathbb{C}^2$ carrier; ℏ=1 and explicit time-independent H; Dimensionless display time; fixed normalized state in the Heisenberg picture.</span> <span class="figure-status">Calculated conventional operator dynamics.</span> <a class="figure-section" href="#section-3-174">§3.174</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V03-0110 -->

## 3.175 Creation and annihilation algebra {#section-3-175}

For bosonic modes one convention is

$$[a_r,a_s^\dagger]=\delta_{rs},\qquad
 [a_r,a_s]=[a_r^\dagger,a_s^\dagger]=0,$$

The same relation is displayed in equation (3.94).

Fermionic modes use anticommutators. On the finite-particle domain the mode number operator obeys

$$\widehat N_r=a_r^\dagger a_r,
\qquad [\widehat N_r,a_r^\dagger]=a_r^\dagger,
\qquad [\widehat N_r,a_r]=-a_r. \tag{3.309}$$

Neither the historical Annihilation Operator entry nor the Hilbert Space and Creation Operator entry alone fixes statistics, vacuum, mode normalization, or a native canonical algebra.

The generic oscillator algebras above remain distinct from the native Genesis partial isometry. The latter has the action and rank-one projector derived in §§3.103 and 3.147; its recovered definition is no longer a missing source. A physical oscillator or fermionic interpretation would require an additional compatible representation and cannot be inferred from the operator name.

## 3.176 Normalization maps {#section-3-176}

For a nonzero Hilbert-space vector, normalization is

$$\mathcal N(\psi)=\frac{\psi}{\sqrt{\langle\psi,\psi\rangle}},
\qquad \psi\ne0. \tag{3.310}$$

It is nonlinear, undefined at zero, and different from unitary evolution, probability conservation, renormalization, or normalization of a measure.

The historical Normalization Operator entry does not by itself identify its map with the Hilbert-space operation (3.310).

The Genesis-language Normalize operator, designated Nor and displayed as **■ .· ■**, carries anchored continuity rebalance, bounded recursive re-centering and stabilization-checkpoint alignment. That semantic definition does not identify it with the vector map (3.310), a unitary, or renormalization. The corrected glyph and its historical variants are recorded in Chapter 12.

## 3.177 Transformations and composition {#section-3-177}

For operators with compatible domains, composition is associative:

$$(\mathcal O_3\circ\mathcal O_2)\circ\mathcal O_1
=\mathcal O_3\circ(\mathcal O_2\circ\mathcal O_1). \tag{3.311}$$

Commutativity, invertibility, and conservation do not follow from associativity. A transformation expansion needs its input space, output space, expansion parameter, convergence criterion, and relationship to the unexpanded transformation.

Its present construction is therefore a recovery target rather than a complete operator construction.



<!-- ATLAS-BEGIN AERA-V03-0112 -->
<figure class="atlas-figure" id="figure-3-73" data-atlas-id="AERA-V03-0112">
<img src="../assets/derived/a2371d72a1fba73c7d23d5c059e4af05cadc5ac727fb54267888de2457cf6801.svg" style="width:100%" alt="Associativity preserves operator order" />
<figcaption><strong>Figure 3.73. Associativity preserves operator order.</strong> The declared $\mathbb{C}^2$ example starts with Bloch vector (1,1,1)/√(3) and uses U<sub>x</sub>=exp(-i π σ<sub>x</sub>/4) and U<sub>z</sub>=exp(-i π σ<sub>z</sub>/6). Continuous arcs display the two orderings: U<sub>z</sub> U<sub>x</sub> and U<sub>x</sub> U<sub>z</sub> end at different rays. Matrix composition remains associative on this common finite carrier. The result illustrates the source distinction between grouping and exchange of operators; it does not infer invertibility, conservation or commutativity merely from associativity. The plotted unitaries are explicit comparison maps, not definitions of an unspecified native transformation-expansion operator. <span class="figure-conditions">Conditions: Finite $\mathbb{C}^2$ carrier; specified Pauli rotations and initial Bloch direction; Both compositions have compatible domains; display paths are unitary interpolation.</span> <span class="figure-status">Calculated conventional composition example.</span> <a class="figure-section" href="#section-3-177">§3.177</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V03-0112 -->

## 3.178 Stress-energy conservation {#section-3-178}

For a diffeomorphism-invariant matter action, the first equality defines the metric stress tensor. The conservation equation holds on shell for the complete source when no external exchange is omitted.

$$T_{\mu\nu}=-\frac{2}{\sqrt{|g|}}
\frac{\delta S_{\mathrm m}}{\delta g^{\mu\nu}},
\qquad \nabla_\mu T^{\mu\nu}=0. \tag{3.312}$$

In interacting theories, individual sectors may exchange energy and momentum even when the total tensor is conserved. A native aera handoff must specify which upstream contributions enter the field action and how exchange terms close.

The current sector-based native source construction is preserved. The chromatic Hilbert variation and the supplied interaction stress are derived in Chapter 12. Chapter 3 fixes the equation appropriate to each explicit phase-potential branch. Chapter 2 gives the complete displayed phase--chromatic action, all scalar residuals and their off-shell conservation identity. Conservation applies to the complete source with its interaction exchanges, and must be checked rather than achieved by defining the source from the Einstein tensor.

## 3.179 Typed registry requirement {#section-3-179}

A mathematically usable operator registry requires a structure such as

$$\mathfrak R_{\mathrm{op}}=
 \{(O_i,D_i,C_i,\circ_i,\dagger_i,
                       \mathrm{status}_i,\mathrm{provenance}_i)\}_{i\in I}.$$

The same relation is displayed in equation (3.134).

It is not a recovered definition of the architect operator registry. The tuple records an operator, domain, codomain, composition rules, adjoint data, status, and provenance. Additional fields are needed for grading, constraints, dimensions, and equivalence relations.

The equations indexed under the historical Architect Operator Registry entry need explicit source correspondence before any can be adopted as a registry axiom.

## 3.180 Conservation boundary {#section-3-180}

The evidentiary implication is

$$\mathrm{Operator\,Address}
\not\Rightarrow
\mathrm{Typed\,Operator}
\not\Rightarrow
\mathrm{Symmetry\,Generator}
\not\Rightarrow
\mathrm{Conserved\,Charge}. \tag{3.313}$$

Each arrow requires additional mathematics: domains and actions, an invariant action, a Noether construction, and boundary conditions. This prevents graph organization from being reported as a recovered conservation theorem.

## 3.181 Operator domains {#section-3-181}

The supplied scalar actions, variations and conservation identity apply on their stated domains. For interactions one also needs the participating actions, boundary conditions and exchange laws. Each product acts where the first operation lands in the domain of the second. A commutator requires both orders there. The adjoints and spectra refer to the chosen operator domains. A collapse or search operation of another type does not enter the observable algebra by name alone.

## 3.182 Measurement as an operational map {#section-3-182}

A quantum measurement begins with a state space, an outcome space, and a rule connecting them. In its most general standard form a measurement is a positive-operator-valued measure (POVM)

$$E:\mathcal{B}(\Omega)\longrightarrow\mathcal{L}(\mathcal{H}),
\qquad E(X)\geq0,
\qquad E(\Omega)=I. \tag{3.314}$$

Here $\mathcal{B}(\Omega)$ is a sigma-algebra of outcomes and $\mathcal{L}(\mathcal{H})$ is an operator space. Readability requires more than a state: it requires an outcome vocabulary and a calibrated map from physical interactions to records.

The historical recovery and expansion operations alone supply neither a physical measurement protocol nor its outcome probabilities.

The POVM must also be countably additive in the weak operator sense: for disjoint measurable sets, each matrix element of the measure of their union equals the sum of the corresponding matrix elements. Positivity and normalization alone do not define a measure.



<!-- ATLAS-BEGIN AERA-V03-0115 -->
<figure class="atlas-figure" id="figure-3-74" data-atlas-id="AERA-V03-0115">
<img src="../assets/derived/b4c035d9209708585051f1ce1b92edacfc4f45814bf1bed399d8088fc8561f78.svg" style="width:100%" alt="Three positive effects resolve the identity. The input phase determines their three outcome probabilities." />
<figcaption><strong>Figure 3.74. A finite POVM turns states into outcome probabilities.</strong> This finite trine POVM has three equatorial unit vectors at phases 0,2π/3,4π/3 and effects E<sub>j</sub>=(I+n<sub>j</sub> dot σ)/3. Each effect has eigenvalues 0 and 2/3, their sum is $I_{2}$, and none is an orthogonal projector. For pure equatorial input phase φ, the plotted probabilities are [1+cos(φ-φ<sub>j</sub>)]/3 and sum to one. This evaluates the source Born rule for a declared finite outcome space. Projective measurements are the separate special case with mutually orthogonal idempotent effects. An instrument must additionally specify the state update; the effects alone do not fix disturbance. The source continuous-outcome definition also requires weak countable additivity, which is automatic only in this finite discrete instance. <span class="figure-conditions">Conditions: Finite three-outcome qubit POVM; equatorial pure inputs; no detector calibration claimed.</span> <span class="figure-status">Calculated declared finite measurement.</span> <a class="figure-section" href="#section-3-182">§3.182</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V03-0115 -->

## 3.183 Born probabilities {#section-3-183}

For a density operator $\rho$, the probability of an outcome in a measurable set $X\subseteq\Omega$ is

$$p(X\mid\rho)=\operatorname{Tr}[\rho E(X)],
\qquad p(\Omega\mid\rho)=1. \tag{3.315}$$

Positivity ensures nonnegative probabilities and normalization ensures unity for the complete outcome space. A native aera account must identify the physical state, observable interface, and meaning of the outcome labels before Equation (3.315) can be applied.

## 3.184 Projective measurement {#section-3-184}

A projective measurement is the special case

$$P_iP_j=\delta_{ij}P_i,
\qquad P_i^\dagger=P_i,
\qquad \sum_iP_i=I. \tag{3.316}$$

Its orthogonal projectors resolve the identity, but not every physical measurement is projective. Coarse graining, detector inefficiency, and indirect coupling naturally lead to general POVMs.

The word "projection" in upstream framework material must not be identified with $P_i$ unless its domain, codomain, idempotence, and measurement role are explicitly recovered.

## 3.185 Instruments and state update {#section-3-185}

For a discrete outcome space, a quantum instrument associates each outcome with a completely positive map $\mathcal{I}_i$. The probability and conditional state are

$$p_i=\operatorname{Tr}[\mathcal{I}_i(\rho)],
\qquad
\rho_i=\frac{\mathcal{I}_i(\rho)}{p_i},
\qquad p_i>0. \tag{3.317}$$

It separates an observed probability from the post-measurement state. A "recover" or "normalize" operation in a metadata architecture is not automatically a physical instrument.

Each selective branch is trace-nonincreasing, and the sum over all outcome branches is trace-preserving. These conditions make the total outcome probability one; a branch with probability below one on some input is not itself a trace-preserving channel.

## 3.186 Unitary system-apparatus coupling {#section-3-186}

An indirect measurement may begin with

$$U_{SA}\bigl(|\psi\rangle\otimes|A_0\rangle\bigr)
=\sum_i c_i|s_i\rangle\otimes|A_i\rangle. \tag{3.318}$$

Equation (3.318) is an idealized premeasurement. The apparatus states must become distinguishable records. Unitary entanglement alone does not select a unique realized outcome; interpretation, conditioning, or an additional dynamical account is still required.

## 3.187 Decoherence and readable records {#section-3-187}

After a specified decohering interaction, environmental reduction is defined by the partial trace below; the off-diagonal approximation additionally requires suppression of the environment-branch overlaps. Partial trace alone does not imply this approximation.

$$\rho_{SA}=\operatorname{Tr}_{E}\rho_{SAE},
\qquad
(\rho_{SA})_{ij}\approx0\quad(i\ne j) \tag{3.319}$$

In a stable pointer basis. Decoherence suppresses observable interference between record branches, but it does not by itself prove a unique outcome rule or choose the pointer basis without a specified interaction.

Readable quantum structure therefore includes environmental stability, redundancy, and a defined observer-access channel.

## 3.188 Measurement channels {#section-3-188}

A measurement can be represented as a quantum-to-classical channel

$$\mathcal{M}(\rho)
=\sum_i\operatorname{Tr}(\rho E_i)|i\rangle\!\langle i|. \tag{3.320}$$

The classical register basis $|i\rangle$ represents distinguishable records, not an additional quantum ontology. "Readable" means that physically different input states produce statistically discriminable record distributions under a declared channel.

## 3.189 Distinguishability {#section-3-189}

Operational distinguishability of states is bounded by trace distance

$$D(\rho,\sigma)=\frac12\|\rho-\sigma\|_1,
\qquad
p_{\mathrm{succ}}^{\max}=\frac12\bigl(1+D(\rho,\sigma)\bigr) \tag{3.321}$$

for equal prior probabilities. It gives a quantitative test for readability: identical output states cannot carry distinct readable labels, while orthogonal records are perfectly distinguishable in principle.

## 3.190 Information and entropy {#section-3-190}

Assume a tensor factorization and finite joint and marginal entropies as in (3.92). Then the von Neumann entropy and mutual information are

$$S(\rho)=-\operatorname{Tr}(\rho\log\rho),\qquad
 I(A:B)=S(\rho_A)+S(\rho_B)-S(\rho_{AB}).$$

For general trace-class states on the tensor product use the relative-entropy definition following (3.92).

These quantities can measure uncertainty and correlations, but they do not automatically assign semantic meaning to a record.

## 3.191 Recovery versus physical reversal {#section-3-191}

A quantum channel $\mathcal{N}$ is exactly recoverable on a code subspace only if there is a channel $\mathcal{R}$ such that

$$(\mathcal{R}\circ\mathcal{N})(\rho)=\rho
\quad\text{for all admissible }\rho. \tag{3.322}$$

The historical Recover Operator entry is not identified with $\mathcal R$; software evidence recovery and physical channel recovery remain scope-distinct.

## 3.192 Expansion and dependency closure {#section-3-192}

For a directed dependency graph $G=(V,E)$, a bounded expansion may be written

$$\operatorname{Expand}_k(S)
=\{v\in V:\operatorname{dist}_G(S,v)\leq k\}. \tag{3.323}$$

Equation (3.323) is a graph-theoretic construction. It is not a recovered definition of expand operator or dependency expansion operator. Those constructions require direction rules, edge-family filters, cycle handling, stopping conditions, and provenance preservation.



<!-- ATLAS-BEGIN AERA-V03-0121 -->
<figure class="atlas-figure" id="figure-3-75" data-atlas-id="AERA-V03-0121">
<img src="../assets/derived/68fee76e7ab7e18b14b1844d8cf8dd95e952affaf80c5b0beb711f098052f87c.svg" style="width:100%" alt="Bounded expansion follows directed reachability" />
<figcaption><strong>Figure 3.75. Bounded expansion follows directed reachability.</strong> The declared directed graph has edges (0,1),(0,2),(1,3),(1,4),(2,4),(2,5),(3,6),(4,7),(5,8),(7,9),(8,10),(9,4),(10,11). The seed is vertex 0; colors indicate shortest directed distance, and the bars count all vertices within each depth. The edge 9 to 4 forms a cycle but does not create extra vertices in the set-valued expansion. The displayed positions serve only the layout. This is an evaluated instance of the source bounded graph expansion formula. Applying it to a native construction would require that construction’s edge families, orientation and stopping conventions; graph reachability does not itself establish a conserved quantity, a quantum channel or a cycle-memory invariant. <span class="figure-conditions">Conditions: Explicit 12-vertex directed graph; seed 0; unweighted directed distance; layout has no physical metric.</span> <span class="figure-status">Calculated declared graph construction.</span> <a class="figure-section" href="#section-3-192">§3.192</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V03-0121 -->

## 3.193 Normalization and semantic invariants {#section-3-193}

For nonnegative weights $w_i$ with $0<\sum_jw_j<\infty$, a standard normalization is

$$p_i=\frac{w_i}{\sum_jw_j},
\qquad \sum_ip_i=1. \tag{3.324}$$

Probability normalization preserves ratios between positive weights and makes their sum one. The historical Normalize Operator entry alone does not specify a quantitative invariant or identify this rule with the semantic role in §3.176.

## 3.194 Algebra products {#section-3-194}

A product $\star:A\times A\to A$ specifies a binary operation. Additional algebraic laws require separate hypotheses or proofs. Associativity is

$$(a\star b)\star c=a\star(b\star c). \tag{3.325}$$

The name Proto-Algebra Product alone cannot establish bilinearity, grading, associativity, identity, involution, or a physical observable product.

For configuration functionals $f,g:\mathcal M_{\mathrm{pre}}\to\mathbb C$, its proto-product is

$$(f\star g)(x)=\int_{\mathcal M_{\mathrm{pre}}}K(x,y)f(y)g(y)\,d\mu(y),
\qquad \mathfrak a(f,g,h)=(f\star g)\star h-f\star(g\star h). \tag{3.326}$$

The carrier is a pre-Genesis categorical/coarse-graining setting; coordinates, metric and smoothness are not assumed. The kernel and measure are required parameters, not guessed substitutes. Where the displayed integrals exist and Fubini's interchange is permitted, direct substitution gives

$$\mathfrak a(f,g,h)(x)
=\iint K(x,y)K(y,z)
\bigl[f(z)g(z)h(y)-f(y)g(z)h(z)\bigr]\,d\mu(z)d\mu(y). \tag{3.327}$$

On an admitted linear domain closed under (3.326), the product is linear in each argument and its associator is trilinear. The product need not be associative. Comparing defect sizes requires a norm, a scale and a specified test class. The source accordingly diagnoses a small associator as an approximately associative regime and a large defect as requiring nonassociative structure. No unit, involution, positivity or observable-algebra identity is inferred. An explicit kernel/measure/domain is still necessary for a particular physical realization.

## 3.195 Typed readability pipeline {#section-3-195}

For discrete outcomes, the initial state spaces refer to the system, the system with apparatus and environment, and the system with apparatus, respectively. The first arrow represents the entire interaction channel, distinct from an individual instrument branch in (3.317). The measurement arrow identifies diagonal register states with outcome distributions. A minimal measurement-to-record pipeline is

$$\mathcal{S}(\mathcal{H}_S)
\xrightarrow{\ \mathcal{I}\ }
\mathcal{S}(\mathcal{H}_{SAE})
\xrightarrow{\ \operatorname{Tr}_E\ }
\mathcal{S}(\mathcal{H}_{SA})
\xrightarrow{\ \mathcal{M}\ }
\Delta(\Omega)
\xrightarrow{\ \mathcal{A}_{\mathrm{QMO}}\ }
\mathcal{R}_{\mathrm{addressed}}. \tag{3.328}$$

It separates physical interaction, environmental reduction, outcome extraction, and mathematical addressing. The final arrow is an information architecture; it must not be confused with a quantum collapse operator.

## 3.196 Physical and informational scope {#section-3-196}

The central boundary is

$$\mathrm{Dependency\,Expansion}
\not\equiv
\mathrm{Quantum\,Evolution},
\qquad
\mathrm{Metadata\,Recovery}
\not\equiv
\mathrm{Physical\,State\,Recovery}. \tag{3.329}$$

## 3.197 Measurement model {#section-3-197}

In a given measurement model, the instrument fixes outcome probabilities and state updates on the admitted states. A conditional update normalized by its probability requires a positive probability. Physical readout also requires an interaction, an outcome space and a stable accessible record. The recovery results above apply to the stated channels. Identifying a native proto-product with this observable algebra would require a compatible kernel, measure and functional domain.

## 3.198 Hawking temperature {#section-3-198}

For a stationary nonextremal horizon with positive surface gravity magnitude kappa,

$$T_H=\frac{\hbar\kappa}{2\pi}. \tag{3.330}$$

Equation (3.330) holds in units with Boltzmann's constant and the speed of light equal to one. Horizon-generator normalization remains essential.

## 3.199 Bekenstein-Hawking entropy {#section-3-199}

The semiclassical entropy is

$$S_{\mathrm{BH}}=\frac{A_H}{4G\hbar}. \tag{3.331}$$

It connects geometric area to thermodynamic entropy without resolving a microscopic state count by itself.

The native count $\mathrm{HorCount}$ is the number of admitted horizon microconfigurations compatible with $\mathrm{HorizonInfo}$. The logarithm assumes a positive finite count. As in §2.47, the derivative acts only on the differentiable thermodynamic entropy $S_{\mathrm{BH}}^{\mathrm{th}}$ obtained under an additional interpolation or limit hypothesis. With those qualifications the relations are

$$S_{\mathrm{BH}}=k_B\ln \mathrm{HorCount},\quad
\ln \mathrm{HorCount}=\frac{A_H}{4\ell_P^2}+\Delta_S,\quad
\frac1{T_H}=\left(\frac{\partial S_{\mathrm{BH}}^{\mathrm{th}}}{\partial E_H}\right)_{J,Q,\ldots}. \tag{3.332}$$

The area relation is a required GR-limit condition, not an already evaluated microscopic count. For Schwarzschild, $A_H=16\pi G^2M^2/c^4$, $E_H=Mc^2$, $\ell_P^2=\hbar G/c^3$. Write $\Delta_S^{\mathrm{th}}=S_{\mathrm{BH}}^{\mathrm{th}}/k_B-A_H/(4\ell_P^2)$ for the thermodynamic correction. Where its energy derivative vanishes,

$$\frac{\partial S_{\mathrm{BH}}^{\mathrm{th}}}{\partial E_H}=\frac{8\pi k_BGM}{\hbar c^3},\qquad T_H=\frac{\hbar c^3}{8\pi GMk_B}. \tag{3.333}$$

Where $\Delta_S^{\mathrm{th}}$ has a nonzero energy derivative, add $k_B\partial\Delta_S^{\mathrm{th}}/\partial E_H$ to the inverse temperature. Pointwise agreement of entropy values alone would not justify agreement of slopes. This preserves the native counting/entropy construction while leaving its explicitly open count, evaporation law and information curve unevaluated.

## 3.200 Thermodynamic first law {#section-3-200}

For the stationary charged rotating family in (3.334–335), return to $c=k_B=1$ and let $S_{\mathrm{BH}}$ denote the standard thermodynamic area entropy. For equilibrium variations,

$$\delta M=T_H\delta S_{\mathrm{BH}}
+\Omega_H\delta J+\Phi_H\delta Q. \tag{3.334}$$

Equation (3.334) holds under its equilibrium hypotheses.

## 3.201 Smarr relation {#section-3-201}

In four-dimensional asymptotically flat Einstein-Maxwell theory,

$$M=2T_HS_{\mathrm{BH}}+2\Omega_HJ+\Phi_HQ. \tag{3.335}$$

Equation (3.335) holds in the stated theory and conventions. Modified actions generally alter the relation.



<!-- ATLAS-BEGIN AERA-V03-0124 -->
<figure class="atlas-figure" id="figure-3-76" data-atlas-id="AERA-V03-0124">
<img src="../assets/derived/2fa6e79cfd0f81cadcdb74a102be654457c6dd76a25b18a34255d47bd2b3b141.svg" style="width:100%" alt="The Smarr terms reconstruct the mass" />
<figcaption><strong>Figure 3.76. The Smarr terms reconstruct the mass.</strong> This evaluated four-dimensional asymptotically flat Einstein-Maxwell example uses natural units, M=1 and the subextremal disk a² plus Q² less than one. Put s=√(1-a²-Q²), r<sub>+</sub>=1+s, J=a, S=π(r<sub>+</sub>²+a²), T=s/[2π(r<sub>+</sub>²+a²)], Ω=a/(r<sub>+</sub>²+a²), and Φ=Q r<sub>+</sub>/(r<sub>+</sub>²+a²). The three Smarr terms sum to one throughout this disk. The left surface is the thermal contribution 2TS=s; the right decomposition holds Q=0.45 fixed. These parameter-space surfaces are not spacetime embeddings. The Smarr relation retains its theory, asymptotic and charge-normalization assumptions; modified actions can change it. <span class="figure-conditions">Conditions: G=c=ℏ=k<sub>B</sub>=1; M=1; subextremal Kerr-Newman parameters; Family calculation, not a microscopic entropy count or native horizon-state construction.</span> <span class="figure-status">Calculated Einstein-Maxwell family.</span> <a class="figure-section" href="#section-3-201">§3.201</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V03-0124 -->

## 3.202 Thermal occupation {#section-3-202}

An ideal bosonic mode of positive frequency at a positive Hawking temperature has occupation

$$\langle N_{\omega}\rangle
=\frac{1}{e^{\hbar\omega/T_H}-1}. \tag{3.336}$$

## 3.203 Bogoliubov production {#section-3-203}

Particle production is encoded by

$$\langle N_i\rangle=\sum_j|\beta_{ij}|^2. \tag{3.337}$$

Vacuum choice, mode normalization, and asymptotic structure determine the coefficients.

## 3.204 Greybody spectrum {#section-3-204}

The asymptotic emission spectrum has the schematic form

$$\frac{dN}{dt\,d\omega}
=\frac{1}{2\pi}\sum_{\ell,m}
\frac{\Gamma_{\ell m}(\omega)}
{e^{(\hbar\omega-\hbar m\Omega_H-q\Phi_H)/T_H}\mp1}. \tag{3.338}$$

Statistics, charge, rotation, and transmission factors must be fixed for each species.

## 3.205 Energy luminosity {#section-3-205}

The radiated power is obtained from

$$L_H=\int_0^{\infty}\hbar\omega\,
\frac{dN}{dt\,d\omega}\,d\omega. \tag{3.339}$$

It does not supply the spectrum without equation (3.338)'s detailed inputs.

## 3.206 Mass loss {#section-3-206}

Neglecting accretion and other exchanges,

$$\frac{dM}{dt}=-L_H. \tag{3.340}$$

Equation (3.340) is an energy-balance law.

## 3.207 Schwarzschild scaling {#section-3-207}

For an idealized four-dimensional Schwarzschild black hole,

$$T_H\propto M^{-1},
\qquad
L_H\propto M^{-2}. \tag{3.341}$$

The luminosity coefficient depends on the radiated species and greybody factors. This scaling holds the species content fixed and the transmission profiles fixed as functions of scaled frequency.

## 3.208 Evaporation-time scaling {#section-3-208}

The corresponding lifetime scales as

$$t_{\mathrm{evap}}\propto M_0^3. \tag{3.342}$$

Equation (3.342) holds for the idealized semiclassical regime; endpoint physics remains outside that scaling.

## 3.209 Generalized entropy {#section-3-209}

The semiclassical generalized entropy is

$$S_{\mathrm{gen}}=\frac{A_H}{4G\hbar}+S_{\mathrm{out}}. \tag{3.343}$$

Renormalization and the chosen surface are part of its specification.

## 3.210 Generalized second law {#section-3-210}

The proposed monotonicity condition is

$$\frac{dS_{\mathrm{gen}}}{dt}\ge0. \tag{3.344}$$

Equation (3.344) holds under appropriate semiclassical hypotheses.

## 3.211 Cosmological-horizon temperature {#section-3-211}

For an exact de Sitter horizon with radius L,

$$T_{\mathrm{dS}}=\frac{\hbar}{2\pi L}. \tag{3.345}$$

A cosmological horizon is not automatically a black-hole event horizon.

## 3.212 Cosmological-horizon entropy {#section-3-212}

The corresponding area entropy is

$$S_{\mathrm{dS}}=\frac{\pi L^2}{G\hbar}. \tag{3.346}$$

Equation (3.346) holds in four dimensions.

## 3.213 Semiclassical backreaction {#section-3-213}

Backreaction is schematically governed by

$$G_{\mu\nu}+\Lambda g_{\mu\nu}
=8\pi G\,\langle T_{\mu\nu}\rangle_{\mathrm{ren}}. \tag{3.347}$$

State choice, renormalization, and validity of the semiclassical approximation remain explicit requirements.

## 3.214 Interpretation and scope {#section-3-214}

The thermodynamic relations depend on their geometric, quantum-state and semiclassical assumptions. Their consistency does not solve the information problem or fix an evaporation endpoint. Microscopic closure, full backreaction and endpoint dynamics remain separate physical questions.

## 3.215 Horizon-separated regions {#section-3-215}

For the spherical chart with $g_{tt}=-f(r)$ and $g_{rr}=1/f(r)$, let $r_+$ be a simple outer root of the continuously differentiable function $f$, positive just outside it. For sufficiently small $\varepsilon>0$ the sign test is local,

$$f(r)>0\quad(r_+<r<r_++\varepsilon),
\qquad
f(r)<0\quad(r_+-\varepsilon<r<r_+). \tag{3.348}$$

The quotient $f(r)/(r-r_+)$ tends to the nonzero derivative at the root, which must be positive by the exterior sign. This proves (3.348) on the two neighboring intervals. In the nonrotating charged example of Figure 3.77, $f(r)=(r-r_+)(r-r_-)/r^2$ for $r>0$. With two positive distinct roots the sign is negative only between them. A double root here has no sign change.

## 3.216 Outer and inner horizons {#section-3-216}

For the stated charged rotating stationary family, in units $c=1$ and the charge normalization used below, real horizon roots require $G^2M^2\ge a^2+GQ^2$; equality is the degenerate-root case. On that domain,

$$r_{\pm}=GM\pm\sqrt{G^2M^2-a^2-GQ^2}. \tag{3.349}$$

For positive mass and positive gravitational constant, two distinct positive radii require $0<a^2+GQ^2<G^2M^2$. Their product is $a^2+GQ^2$. In the uncharged nonrotating limit the zero root is not a regular inner horizon. At equality in the discriminant bound the roots coincide. The separate inner-horizon discussion assumes a distinct inner horizon.



<!-- ATLAS-BEGIN AERA-V03-0131 -->
<figure class="atlas-figure" id="figure-3-77" data-atlas-id="AERA-V03-0131">
<img src="../assets/derived/b87b739b1e0942ad7343ef8714a0ae752eb3265328bad3bf691fbca1b4e0781c.svg" style="width:100%" alt="Two roots separate three static-chart regions" />
<figcaption><strong>Figure 3.77. Two roots separate three static-chart regions.</strong> Choose the nonrotating charged slice of the stated stationary family, with G=c=1, M=1 and Q=0.8. Then f=1-2M/r+Q²/r² has r<sub>−</sub>=0.4 and r<sub>+</sub>=1.6. The chart has f&gt;0 outside r<sub>+</sub> and below r<sub>−</sub>, and f&lt;0 between the roots. Thus the word interior alone does not fix the sign throughout a charged extension. The nested spheres only communicate areal radii; they are not a Euclidean embedding of this spacetime. The outer event-horizon and inner Cauchy-horizon interpretations require the specified stationary extension. Their causal/stability roles differ, and the root locations do not supply an information-recovery channel. <span class="figure-conditions">Conditions: G=c=1; M=1; Q=0.8; a=0; Areal-radius schematic; prescribed stationary extension, not a dynamical interior model.</span> <span class="figure-status">Calculated reissner-nordstrom slice.</span> <a class="figure-section" href="#section-3-216">§3.216</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V03-0131 -->

## 3.217 Predictability boundary {#section-3-217}

An inner Cauchy horizon marks a boundary of a domain of dependence,

$$\mathcal H_C^{+}=H^{+}(\Sigma). \tag{3.350}$$

It concerns predictability from initial data, not information recovery by itself.



<!-- ATLAS-BEGIN AERA-V03-0133 -->
<figure class="atlas-figure" id="figure-3-78" data-atlas-id="AERA-V03-0133">
<img src="../assets/derived/30a9cde7eb3d816fddb35dd90233e4ab2141bc30cffb6805f6ca4eee7e9e986b.svg" style="width:100%" alt="Predictability is bounded by causal reach" />
<figcaption><strong>Figure 3.78. Predictability is bounded by causal reach.</strong> Take an initial unit disk Σ in the t=0 slice of (2+1)-dimensional Minkowski spacetime with c=1. Its future domain of dependence has 0≤t≤1 and radial distance plus t≤1. Null generators bound this cone; the right diagram is a meridional section. The exterior marked point has a past-directed null ray meeting t=0 outside the initial disk, so disk data alone do not determine it. This exactly specified example explains the domain-of-dependence meaning in H<sub>C</sub><sup>+</sup>=H<sup>+</sup>(Σ). It does not identify the drawn flat cone with a Reissner-Nordstrom or native inner horizon, nor does causal predictability imply quantum-state recoverability. <span class="figure-conditions">Conditions: Flat 2+1-dimensional spacetime; c=1; unit initial disk; Finite initial-data domain is chosen for illustration; no native interior topology assigned.</span> <span class="figure-status">Exact illustrative causal geometry.</span> <a class="figure-section" href="#section-3-217">§3.217</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V03-0133 -->

## 3.218 Mass-inflation template {#section-3-218}

Near an unstable inner horizon, a schematic amplification law is

$$m(v)\sim m_0e^{\kappa_-v}. \tag{3.351}$$

Equation (3.351) is an asymptotic model. The perturbation content and approximation domain must be specified.

In this growth template $\kappa_-$ means the positive magnitude of the inner-horizon surface-gravity scale. Using the signed inner-horizon Killing value without changing the exponent would reverse the claimed amplification.



<!-- ATLAS-BEGIN AERA-V03-0134 -->
<figure class="atlas-figure" id="figure-3-79" data-atlas-id="AERA-V03-0134">
<img src="../assets/derived/453c0707c46ba224d9c6c00612f3a6b6c9e1a9819bcd03c296938c6fc20e9b2f.svg" style="width:100%" alt="The inner-horizon template amplifies perturbations" />
<figcaption><strong>Figure 3.79. The inner-horizon template amplifies perturbations.</strong> This figure evaluates only the source template m(v) proportional to exp(|κ<sub>−</sub>| v). The reference v<sub>*</sub> is arbitrary; rates |κ<sub>−</sub>| v<sub>*</sub> of 0.15, 0.30 and 0.50 are declared display choices. The logarithmic slope is the positive magnitude of the inner-horizon scale. A signed negative Killing surface gravity placed unchanged in the exponent would instead predict decay. The source treats this as an asymptotic description for specified perturbations near an unstable inner horizon; the figure supplies neither their spectrum nor a controlled onset time, a backreacted metric, or an exact native evolution law. <span class="figure-conditions">Conditions: Positive magnitude |κ<sub>−</sub>|; declared dimensionless rates; Asymptotic shape only; no assigned physical v<sub>*</sub> or perturbation amplitude.</span> <span class="figure-status">Conditional asymptotic template.</span> <a class="figure-section" href="#section-3-218">§3.218</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V03-0134 -->

## 3.219 Trapping-horizon foliation {#section-3-219}

A trapping horizon is foliated by leaves satisfying

$$\mathcal H_T=\bigcup_vS_v,
\qquad
\theta_{(\ell)}\big|_{S_v}=0. \tag{3.352}$$

Its causal character and outer condition remain part of the exact definition.



<!-- ATLAS-BEGIN AERA-V03-0135 -->
<figure class="atlas-figure" id="figure-3-80" data-atlas-id="AERA-V03-0135">
<img src="../assets/derived/7ccbf8e14a511e62a13e5fd95f22c67bc34f73e9bc055f2b759fa75c70443932.svg" style="width:100%" alt="Marginal leaves form an evolving horizon tube" />
<figcaption><strong>Figure 3.80. Marginal leaves form an evolving horizon tube.</strong> In the ingoing Vaidya metric $ds^2=-(1-2m(v)/r)\,dv^2+2\,dv\,dr+r^2 d\Omega^2$, $d\Omega^2$ denotes the round metric on the unit two-sphere. Set $G=c=1$ and $m(v)=1+0.15v$ for advanced time $0\le v\le4$. The null pair $\ell=\partial_v+(1-2m/r)\partial_r/2$ and $n=-\partial_r$ satisfies $\ell\cdot n=-1$. Its expansions are $\theta_{(\ell)}=(1-2m/r)/r$ and $\theta_{(n)}=-2/r$. Each $r=2m(v)$ sphere is marginal, and the outer derivative $\mathcal L_n\theta_{(\ell)}=-1/(4m^2)$ there is negative. The tangent $\partial_v+2m^\prime\partial_r$ has norm $4m^\prime>0$, making this growing tube spacelike. Circular leaves are equatorial displays of the spheres. The heatmap saturates below $\theta_{(\ell)}=-0.6$, as marked by the colorbar extension. This is an explicitly chosen conventional family, not a computed native horizon dynamics or a claim that every trapping horizon is an event horizon. <span class="figure-conditions">Conditions: G=c=1; ingoing Vaidya metric; prescribed positive mass derivative; Equatorial cross-sections of marginal spheres; stated null normalization.</span> <span class="figure-status">Calculated conventional dynamical example.</span> <a class="figure-section" href="#section-3-219">§3.219</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V03-0135 -->

## 3.220 Bulk-horizon map {#section-3-220}

A general encoding interface must be typed as

$$\mathrm{BulkHorMap}_{B\to H}:\mathcal X_{\mathrm{bulk}}
                     \longrightarrow\mathcal X_{\mathrm{horizon}}.$$

The same relation is displayed in equation (3.175).

Equation (3.175) is a map schema.

## 3.221 Closure criterion {#section-3-221}

Exact recoverability would require a left inverse on an admissible domain,

$$\mathcal R\circ\mathrm{BulkHorMap}_{B\to H}
=\operatorname{id}_{\mathcal D}. \tag{3.353}$$

It states a closure test without claiming that the necessary maps exist.

## 3.222 Horizon entropy {#section-3-222}

The semiclassical area relation is

$$S_{\mathrm{BH}}=\frac{A_H}{4G\hbar}. \tag{3.354}$$

Entropy magnitude alone does not supply the encoding dictionary.

## 3.223 Hartle-Hawking state {#section-3-223}

Under the geometric assumptions of (3.173), when the thermal exponential has a finite, nonzero trace, a Gibbs representation of the equilibrium state is

$$\rho_{\mathrm{HH}}
=Z^{-1}e^{-\beta_H H}. \tag{3.355}$$

Equation (3.355) is a thermal-state form. A full curved-spacetime construction requires mode, analyticity, and regularity conditions.

## 3.224 KMS condition {#section-3-224}

Thermal equilibrium satisfies

$$\langle A(t)B(0)\rangle_{\beta}
=\langle B(0)A(t+i\hbar\beta)\rangle_{\beta}. \tag{3.356}$$

Equation (3.356) uses the analytic equilibrium convention of (3.174). The finite-dimensional proof in §3.60 does not establish the required analytic continuation for every background.

## 3.225 Reduced exterior state {#section-3-225}

Tracing an interior factor gives

$$\rho_{\mathrm{out}}
=\operatorname{Tr}_{\mathrm{in}}\rho_{\mathrm{total}}. \tag{3.357}$$

Equation (3.357) holds when such a factorization is valid.

## 3.226 Entanglement entropy {#section-3-226}

The von Neumann entropy is

$$S(\rho)=-\operatorname{Tr}(\rho\log\rho). \tag{3.358}$$

Regularization and subsystem definition matter in quantum field theory.

## 3.227 Mutual information {#section-3-227}

For regions A and B with a specified tensor factorization and finite joint and marginal entropies, (3.92) gives

$$I(A:B)=S(A)+S(B)-S(AB). \tag{3.359}$$

For trace-class states with divergent entropy terms, use the relative-entropy definition after (3.92) on the specified tensor product. Neither prescription selects a microscopic horizon model.

## 3.228 Unitary closure {#section-3-228}

Closed quantum evolution would satisfy

$$\rho_f=U\rho_iU^{\dagger},
\qquad
U^{\dagger}U=I. \tag{3.360}$$

The information problem asks how such closure is realized through evaporation and semiclassical geometry.

Before emission, InfoStart is the native information account. The three terms that follow distinguish what remains, InfoLeft, what radiation carries away, InfoRadiated, and what ER correlations retain, InfoERCorr.

The current native information account requires

$$\mathrm{InfoStart}_{\mathrm{initial}}=\mathrm{InfoLeft}_{\mathrm{remaining}}\oplus\mathrm{InfoRadiated}_{\mathrm{radiated}}\oplus\mathrm{InfoERCorr}_{\mathrm{ER\text{-}correlation}}. \tag{3.361}$$

This preserves the ER correlation record during composition. The symbol $\oplus$ here is the supplied information-composition relation; it is not by itself a Hilbert-space factorization, entropy additivity, a unitary evaporation operator or an explicit decoding algorithm. The source separately leaves the horizon count, evaporation evolution and recovery curve open. Likewise the restricted isometry of §2.182 and (3.435) does not invert a partial trace or prove (3.353) for horizon data.

## 3.229 Generalized entropy {#section-3-229}

For a candidate surface X,

$$S_{\mathrm{gen}}[X]
=\frac{\operatorname{Area}(X)}{4G\hbar}
+S_{\mathrm{bulk}}[X]. \tag{3.362}$$

Renormalization, homology, and state dependence remain explicit.

## 3.230 Extremal-surface condition {#section-3-230}

A quantum extremal surface satisfies

$$\delta_XS_{\mathrm{gen}}[X]=0.$$

The same relation is displayed in equation (3.171).

It is not a recovered native bulk-horizon map or proof of information closure.

## 3.231 Interpretation and scope {#section-3-231}

Geometric extension, thermodynamic entropy and quantum recovery are different constructions. An interior state space and its evolution must be specified before a proposed recovery map can be tested. The maps considered here do not by themselves prove complete evaporation or information recovery for every native black hole.

## 3.232 Density operator {#section-3-232}

A quantum information state is represented by

$$\rho\ge0,
\qquad
\operatorname{Tr}\rho=1. \tag{3.363}$$

Positivity and unit trace are prerequisites for information-theoretic entropy, not native aera claims.

## 3.233 Von Neumann entropy {#section-3-233}

Taking zero eigenvalues to contribute zero, the von Neumann entropy of a density operator, possibly infinite, is

$$S(\rho)=-\operatorname{Tr}(\rho\log\rho). \tag{3.364}$$

## 3.234 Quantum channel {#section-3-234}

An admissible transfer channel is a completely positive trace-preserving map,

$$\mathcal E:\mathcal T_1(\mathcal H_{\mathrm{src}})
\longrightarrow\mathcal T_1(\mathcal H_{\partial}). \tag{3.365}$$

Here $\mathcal T_1$ denotes trace-class operators; in finite dimensions it coincides with the matrix space. The Heisenberg dual instead acts on bounded observables in the opposite direction. A native transfer law must specify whether its map is quantum, classical, geometric, or a composition of distinct stages.

## 3.235 Kraus representation {#section-3-235}

A finite-dimensional quantum channel admits

$$\mathcal E(\rho)=\sum_a K_a\rho K_a^\dagger,\qquad
 \sum_a K_a^\dagger K_a=I.$$

The same relation is displayed in equation (3.85).

A native holographic realization must specify these channel operators and their domains.

## 3.236 Data processing {#section-3-236}

Relative entropy cannot increase under a quantum channel,

$$D(\rho\Vert\sigma)\ge
 D(\mathcal E(\rho)\Vert\mathcal E(\sigma)).$$

The same relation is displayed in equation (3.198).

It provides a loss constraint once a valid channel has been identified.

## 3.237 Isometric encoding {#section-3-237}

A code embedding may be written

$$V:\mathcal H_{\mathrm{code}}\hookrightarrow\mathcal H_{\partial},
\qquad
V^\dagger V=I_{\mathrm{code}}. \tag{3.366}$$

It separates a logical state from the physical boundary representation.

## 3.238 Code-subspace projector {#section-3-238}

The encoded subspace is selected by

$$P_{\mathrm{code}}=VV^\dagger,
\qquad
P_{\mathrm{code}}^2=P_{\mathrm{code}}. \tag{3.367}$$

## 3.239 Error-correction condition {#section-3-239}

For Kraus operators $E_a$of a trace-preserving channel in the finite-dimensional setting of §3.68, exact correctability on a nonzero code requires

$$P_{\mathrm{code}}E_a^\dagger E_bP_{\mathrm{code}}
=c_{ab}P_{\mathrm{code}}. \tag{3.368}$$

It is a criterion against which a proposed holographic code can be tested; it is not a recovered proof that the native code corrects any declared error set.

## 3.240 Mutual information {#section-3-240}

For the cycle subsystems with a specified tensor factorization and finite joint and marginal entropies, the relative entropy following (3.92) reduces to

$$I(A:B)=S(\rho_A)+S(\rho_B)-S(\rho_{AB}). \tag{3.369}$$

A cycle-to-cycle memory claim needs a specified partition, state, and channel before this quantity becomes operational.

## 3.241 Information transfer between cycles {#section-3-241}

The historical cycle-memory entries suggest a map of the form

$$\mathcal T_{n\to n+1}:\mathcal I_n\longrightarrow\mathcal I_{n+1}. \tag{3.370}$$

A realization must specify both information spaces, the invariant and any allowed loss. If two records with different required histories yield the same output, no function of that output alone can recover both histories.

## 3.242 Horizon restriction and recovery on an image {#section-3-242}

Horizon restriction and recovery on the gravitational image have different domains.

$$\mathrm{HorPhase}=\tau\circ x,\qquad
\mathrm{GravTrans}=\mathrm{MetricProj}_TP_{\mathrm{TT}},\qquad
\mathrm{GravTrans}^\dagger\mathrm{GravTrans}=\mathrm{GravFamProj}. \tag{3.371}$$

The first equation is pullback along the declared horizon embedding $x:\mathcal H\to M$; it need not be injective. The latter two equations concern the optional gravitational Hilbert representation. Restricting to the physical sector gives an isometry and an inverse on its image, as derived in Chapter 3. Neither constructs a universal holographic code for arbitrary bulk states. Current GR/QMO Module 15 records the bulk--horizon field correspondence, but its bidirectional notation does not itself supply a decoder or prove surjectivity. The source-state spaces, error model and recovery rule of a general holographic transfer law remain instance requirements.

## 3.243 Meta-holographic layer {#section-3-243}

A distinct higher-level encoding would require

$$\mathcal E_{\mathrm{meta}}:
\{\mathcal C_i\}_{i\in I}\longrightarrow\mathcal C_{\mathrm{meta}}. \tag{3.372}$$

No native equation establishes whether it encodes codes, histories, cycles, or another object class.

## 3.244 Conservation requirement {#section-3-244}

A lossless claim would require an invariant such as

$$\mathcal I(\mathcal T_{\mathrm{hol}}(x))=\mathcal I(x). \tag{3.373}$$

A general transfer claim still requires its invariant, admissible states, tolerance and proof. The narrower gravitational image inverse does not establish this claim for arbitrary states.

## 3.245 Interpretation and scope {#section-3-245}

A holographic transfer law requires a source space, boundary encoding, noise channel and recovery map with stated domains. The horizon pullback and gravitational-sector image inverse in (3.371) are supplied narrower maps; they are not missing constructions. Neither alone gives a general native holographic code or its physical realization. Such a code must establish its own recovery theorem on the admitted states.

## 3.246 Boundary-data record {#section-3-246}

A boundary information model must keep geometry, state, phase, encoding and entropy distinct. In (3.374) the last entry records what a realization must specify or demonstrate. It covers boundary factorization, phase-state type, entropy functional, shell current, constitutive law, encoding map, code alphabet, decoder, noise model, capacity bound, area relation, conservation proof and operational validation.

$$\mathfrak B=(\partial M,\mathcal H_{\partial},\rho_{\partial},
\phi,\mathcal E_{\phi},J_S,S,\Omega_{101}). \tag{3.374}$$

The boundary components require their stated geometrical and information-theoretic interpretation.

## 3.247 Reduced boundary state {#section-3-247}

For a bipartite state, the boundary subsystem is described by

$$\rho_{\partial}=\operatorname{Tr}_{\mathrm{bulk}}\rho_{\mathrm{bulk}\partial}. \tag{3.375}$$

The decomposition and trace operation must be justified by the model's actual factorization.

## 3.248 Entanglement entropy {#section-3-248}

The entropy of the reduced state is

$$S_{\mathrm{ent}}(\partial)=-\operatorname{Tr}
(\rho_{\partial}\log\rho_{\partial}). \tag{3.376}$$

A phase boundary is not automatically an entanglement cut; that identification requires a specified state space and partition.

## 3.249 Generalized entropy {#section-3-249}

A standard semiclassical boundary quantity has the form

$$S_{\mathrm{gen}}=\frac{A}{4G\hbar}+S_{\mathrm{out}}. \tag{3.377}$$

Equation (3.377) holds in units $c=k_B=1$, with dimensionless entropy.

## 3.250 Entropy production {#section-3-250}

Local nonequilibrium bookkeeping introduces

$$\sigma_S=\nabla_\mu J_S^\mu\ge0. \tag{3.378}$$

The current, metric, coarse-graining, and admissible irreversible processes must be specified.

## 3.251 Boundary entropy balance {#section-3-251}

For a region $\Sigma$ with boundary $\partial\Sigma$,

$$\frac{dS_\Sigma}{dt}
=-\int_{\partial\Sigma}\mathbf J_S\cdot d\mathbf A
+\int_\Sigma\sigma_S\,dV. \tag{3.379}$$

It separates transport across the boundary from internal production.

## 3.252 Phase field {#section-3-252}

A phase field may be represented locally by

$$\psi(x)=R(x)e^{i\phi(x)},
\qquad
k_\mu=\partial_\mu\phi. \tag{3.380}$$

It does not establish that native entropy is a phase-gradient flow.

## 3.253 Phase-data encoding {#section-3-253}

A discrete boundary phase record can be written as

$$\mathbf z=(e^{i\phi_1},\ldots,e^{i\phi_N}),
\qquad
\mathcal E_\phi:\mathbf z\mapsto c_{\partial}. \tag{3.381}$$

Equation (3.381) is an encoding template. The alphabet, redundancy, resolution, and recovery rule must be declared.

## 3.254 Phase alignment {#section-3-254}

A conventional coherence order parameter is

$$r e^{i\Phi}=\frac{1}{N}\sum_{j=1}^{N}e^{i\phi_j},
\qquad 0\le r\le1. \tag{3.382}$$

The construction does not type entropy as a function of this order parameter.

## 3.255 Communication bound {#section-3-255}

For a discrete ensemble $\{p_x,\rho_x\}$, the bound uses the relative entropy in (3.199). When both entropy terms are finite it reads

$$I_{\mathrm{acc}}\le
\chi_{\mathrm{Hol}}=S\!\left(\sum_xp_x\rho_x\right)-\sum_xp_xS(\rho_x). \tag{3.383}$$

A phase communication proposal must provide an ensemble, channel, decoder, and noise model.

## 3.256 Phase data on the horizon {#section-3-256}

Current GR/QMO Module 15 supplies the horizon-restricted phase:

$$\mathrm{HorPhase}(y)=\tau(x(y)),\qquad x:\mathcal H\to M. \tag{3.384}$$

For a tangent vector $v\in T_y\mathcal H$, the chain rule gives $d\,\mathrm{HorPhase}|_y(v)=d\tau|_{x(y)}(dx_yv)$. Thus the boundary differential is the pullback $x^*(d\tau)$. This is an explicit native field restriction, not a quantum channel. Values away from the horizon and derivatives transverse to it are not determined by the restriction alone. The source's bulk--horizon correspondence also names chromatic and ER data; constructing their decoder requires the respective map and admissible domain. For example, adding a local defining coordinate that vanishes on a smooth hypersurface preserves the restriction and changes a transverse derivative.



<!-- ATLAS-BEGIN AERA-V03-0152 -->
<figure class="atlas-figure" id="figure-3-81" data-atlas-id="AERA-V03-0152">
<img src="../assets/derived/6e3b2efd7cb507e1f990a4ef6f9e5908fb171c0861031be8b77de445dda13367.svg" style="width:100%" alt="A boundary phase fixes tangential derivatives" />
<figcaption><strong>Figure 3.81. A boundary phase fixes tangential derivatives.</strong> The source horizon phase is the scalar restriction HorPhase=τ composed with the embedding, and its differential is the pullback of d τ. This declared Euclidean visualization uses ι(u,v)=(cos u,sin u,v), τ<sub>1</sub>=x+0.4z and τ<sub>2</sub>=τ<sub>1</sub>+0.65(x²+y²-1). Both restrictions equal cos u+0.4v, and their tangential derivatives agree. Along a normal radial path their derivatives differ by 1.30 at radius 1. Thus the boundary value does not determine the discarded normal derivative or the off-boundary extension. The cylinder only makes the chain rule visible; it is not a metric solution or a declaration that a native horizon is cylindrical. This field restriction is not itself a quantum channel or a complete recoverable phase encoding. <span class="figure-conditions">Conditions: Explicit Euclidean cylinder and two scalar extensions; tangent and normal directions distinguished.</span> <span class="figure-status">Calculated illustrative restriction geometry.</span> <a class="figure-section" href="#section-3-256">§3.256</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V03-0152 -->

## 3.257 Entropy balance and the phase current {#section-3-257}

The sub-Planck phase-thermodynamic model uses

$$J_s^\mu=su^\mu+\kappa\nabla^\mu\tau,\qquad
\nabla_\mu J_s^\mu=\sigma\ge0. \tag{3.385}$$

Here $s$, $u^\mu$, $\kappa$ and $\tau$ require the model's entropy density, velocity, transport coefficient and phase field. Expanding the divergence gives $\sigma=u^\mu\nabla_\mu s+s\nabla_\mu u^\mu+
(\nabla_\mu\kappa)\nabla^\mu\tau+\kappa\Box\tau$. The inequality is an admissibility condition on the model's solutions; it is not an identity for arbitrary fields. This supplies a source-defined current family, but it does not identify every historical Time-Phase-Shell current construction with this family or establish a holographic encoding law. Such an identification still needs a source-specific shell realization.

Entropy admissibility is separate from variational stress conservation. For the adopted interacting phase--chromatic action, the off-shell identity is $\nabla^\mu T^{s}_{\mu\nu}=\mathscr E_I\partial_\nu\varphi^I$, and it vanishes when all scalar residuals vanish; it does not derive $\sigma\ge0$. In particular, the phase equation contains the coupling divergence as well as the potential derivative. Substituting $\beta\Box\tau=W_\tau'-\gamma\nabla_\mu(b^a\nabla^\mu\mathrm{ChromField}_a)$, where permitted by $\beta\ne0$, into the entropy-current formula does not make its sign definite. The constitutive data and irreversible admissible sector must enforce that inequality independently. The complete action convention and residuals are given in §2.10, equations (2.27)–(2.30), corresponding to the "Derivative interaction" section of "Gravity, Matter, and Field Coupling" and (12.514)--(12.517).

## 3.258 A test of gradient dependence {#section-3-258}

The title Entropy as a Phase-Gradient Flow suggests a relation of the form

$$J_S^\mu\stackrel{?}{=}F^\mu(\nabla\phi). \tag{3.386}$$

For a current to be a function of the gradient alone, equal gradients must give equal currents. This condition is also sufficient on the image, since the value at a gradient can then be read from any representative. For example, in flat space with constant velocity and constant phase, different constant entropy densities give different currents in (3.385) while both divergences vanish. Thus (3.385) alone does not imply (3.386) even if both phase variables represent the same field.

## 3.259 Interpretation and scope {#section-3-259}

Entropy balance, phase restriction and information recovery are distinct operations. The phase restriction and entropy-current family in (3.384)--(3.385) are supplied; their use on a chosen shell still requires an admissible current and a justified encoding invariant. The scalar-sector Noether identity is not a general phase-to-holographic encoding theorem.

## 3.260 Tensor contraction {#section-3-260}

For tensors sharing an index $a$, contraction is

$$C_{ij}=\sum_a A_{ia}B_{aj}. \tag{3.387}$$

A network is fixed only after index orientation, dimensions, symmetries, and normalization are declared.

## 3.261 Matrix-product state {#section-3-261}

For a matrix-product state with periodic contraction, take compatible bond dimensions and tensors giving a normalized vector. Then one has

$$|\Psi\rangle=
\sum_{i_1\cdots i_N}
\operatorname{Tr}(A^{i_1}_1\cdots A^{i_N}_N)
|i_1\cdots i_N\rangle. \tag{3.388}$$

It is an illustrative architecture rather than a recovered aera holographic construction.

## 3.262 Bond-dimension bound {#section-3-262}

Across a cut intersecting $n_{\mathrm{cut}}$ bonds of dimension at most $\chi$,

$$S_{\mathrm{cut}}\le n_{\mathrm{cut}}\log\chi. \tag{3.389}$$

Equation (3.389) holds for a normalized pure network state and the specified bipartition. Cutting the indicated bonds expresses the state as a sum of at most $\chi^{n_{\mathrm{cut}}}$ product terms, so its Schmidt rank $r$ is bounded by that number. The entropy of its Schmidt probabilities obeys $S\le\log r\le n_{\mathrm{cut}}\log\chi$. The cut must separate the chosen physical partition; an arbitrary mixed state or unnormalized network is not covered by this argument.

## 3.263 Isometric tensor {#section-3-263}

An isometric network component obeys

$$W^\dagger W=I_{\mathrm{in}},
\qquad
W:\mathcal H_{\mathrm{in}}\to\mathcal H_{\mathrm{out}}. \tag{3.390}$$

The domain, codomain, and chosen leg partition determine whether a tensor is isometric.

## 3.264 Network encoder {#section-3-264}

Contracting a network of isometries may define

$$V_G:\mathcal H_{\mathrm{bulk}}\hookrightarrow\mathcal H_{\partial},
\qquad
V_G^\dagger V_G=I_{\mathrm{bulk}}. \tag{3.391}$$

It formalizes a possible bulk-to-boundary code map without assigning that map to the native constructions.

## 3.265 Code projector {#section-3-265}

The encoded image is selected by

$$P_{\mathcal C}=V_GV_G^\dagger,
\qquad
P_{\mathcal C}^2=P_{\mathcal C}. \tag{3.392}$$

A native code requires its logical subspace, physical carrier, and admissible errors.

## 3.266 Exact correction condition {#section-3-266}

For a nonzero finite-dimensional code and a trace-preserving channel with Kraus operators $E_a$ , the construction in §3.68 gives exact correction when

$$P_{\mathcal C}E_a^\dagger E_bP_{\mathcal C}
=c_{ab}P_{\mathcal C}. \tag{3.393}$$

A native code realization requires a specified encoder, error model and recovery map.

## 3.267 Approximate recovery {#section-3-267}

An approximate code may be assessed by

$$\sup_{\rho\in\mathcal S(\mathcal C)}
\|\mathcal R\circ\mathcal N(\rho)-\rho\|_1\le\varepsilon. \tag{3.394}$$

The channel, recovery map, norm, and tolerance must be registered before a correction claim is quantitative.

## 3.268 Perfect-tensor criterion {#section-3-268}

For a normalized pure tensor with a maximally mixed reduction on a selected subsystem $A$,

$$\rho_A=\frac{I_A}{d_A},\qquad
T_{A\to A^c}^\dagger T_{A\to A^c}
=\frac{I_A}{d_A},\qquad
W=\sqrt{d_A}\,T_{A\to A^c},\quad W^\dagger W=I_A. \tag{3.395}$$

Here $d_A=\dim\mathcal H_A$, and the tensor-to-map reshaping uses the fixed basis convention. The reshaped unit-normalized state tensor is proportional to an isometry. Its squared Hilbert–Schmidt norm is one, whereas that of an isometry equals $d_A$. The two normalizations agree only for one-dimensional input. A perfect tensor requires the corresponding maximal-entanglement property for every allowed partition up to half of the legs, with compatible leg dimensions. One selected partition alone does not establish perfection. A native realization must additionally specify such a tensor and its complete partition family.

## 3.269 Tensor-network data {#section-3-269}

ContractRule specifies how the tensor network contracts its indices.

One graph can carry different bond dimensions. A realization therefore specifies the vertex tensors, compatible bond spaces, physical spaces and contraction rule together, as in

$$\mathcal G_{\mathrm{native}}
\longmapsto
\{T_v,\mathcal B_e,\mathcal H_p,\operatorname{ContractRule}\}. \tag{3.396}$$

## 3.270 Holographic recovery {#section-3-270}

A tensor-network model of holography must define its encoder, code subspace and recovery map. Recoverability of bulk data requires a proof on that domain; the tensor-network representation alone is insufficient.

## 3.271 Interpretation and scope {#section-3-271}

A tensor-network realization requires explicit local tensors, bond spaces, physical index spaces and a contraction rule. A proposed quantum code further requires a noise model and a recovery proof. The tensor and error-correction criteria above apply to such specified constructions; a common name or geometric analogy cannot supply their missing data.

## 3.272 Composite state space {#section-3-272}

A conventional partition is

$$\mathcal H_{\mathrm{tot}}=
\mathcal H_{\mathrm{BH}}\otimes\mathcal H_{\mathrm{rad}}. \tag{3.397}$$

The factorization, gauge constraints, and gravitational dressing must be justified in any physical application.

## 3.273 Reduced radiation state {#section-3-273}

The exterior state is obtained by

$$\rho_{\mathrm{rad}}(t)=
\operatorname{Tr}_{\mathrm{BH}}\rho_{\mathrm{tot}}(t). \tag{3.398}$$

It establishes the standard reduced-state bookkeeping, not a native evaporation model.

## 3.274 Radiation entropy {#section-3-274}

The information diagnostic is

$$S_{\mathrm{rad}}(t)=-\operatorname{Tr}
\bigl(\rho_{\mathrm{rad}}(t)\log\rho_{\mathrm{rad}}(t)\bigr). \tag{3.399}$$

A Page-curve claim requires a dynamics and a specified fine-grained state.

## 3.275 Mutual information {#section-3-275}

For radiation regions A and B with a specified tensor factorization, use the relative-entropy definition following (3.92). When both marginal entropies and the joint entropy are finite,

$$I(A:B)=S(A)+S(B)-S(AB). \tag{3.400}$$

It measures correlations under a declared factorization; it does not by itself prove geometric linking.

## 3.276 Information channel {#section-3-276}

Evaporation or transfer may be represented abstractly by

$$\mathcal N_t:
\mathcal T_1(\mathcal H_{\mathrm{in}})
\longrightarrow
\mathcal T_1(\mathcal H_{\mathrm{rad}}). \tag{3.401}$$

A loss or recovery statement requires the channel class and its environment.

## 3.277 Recovery fidelity {#section-3-277}

A reconstruction can be scored with

$$F\bigl(\rho,(\mathcal R\circ\mathcal N)(\rho)\bigr)
=\left\|\sqrt{\rho}\sqrt{(\mathcal R\circ\mathcal N)(\rho)}\right\|_1^2. \tag{3.402}$$

The decoder, accessible subsystem, and target state must be fixed before recovery is claimed.

## 3.278 Relative-entropy monotonicity {#section-3-278}

A channel satisfies

$$D(\rho\Vert\sigma)\ge
D(\mathcal N(\rho)\Vert\mathcal N(\sigma)). \tag{3.403}$$

Equality or near-equality can motivate recovery analysis once the states and map are validly typed.

## 3.279 Quantum Fisher information {#section-3-279}

For a parameterized state with symmetric logarithmic derivative L,

$$\partial_\theta\rho_\theta
=\frac{1}{2}(L_\theta\rho_\theta+\rho_\theta L_\theta),
\qquad
F_Q(\theta)=\operatorname{Tr}(\rho_\theta L_\theta^2). \tag{3.404}$$

It quantifies distinguishability, not automatically spacetime curvature.

## 3.280 Information metric {#section-3-280}

For Hermitian symmetric logarithmic derivatives satisfying $\partial_a\rho=(L_a\rho+\rho L_a)/2$, current GR/QMO uses the real symmetric tensor

$$g^{\mathrm{SLD}}_{ab}
=\frac12\operatorname{Tr}\rho\{L_a,L_b\},\qquad
\mathsf Q^{\mathrm{SLD}}_{ab}
=\operatorname{Tr}(\rho L_aL_b)
=g^{\mathrm{SLD}}_{ab}+i\mathsf B^{\mathrm{SLD}}_{ab},
\quad
\mathsf B^{\mathrm{SLD}}_{ab}
=\frac{\operatorname{Tr}\rho[L_a,L_b]}{2i}. \tag{3.405}$$

Conjugation and cyclicity of the trace give $\mathsf Q_{ba}^{\mathrm{SLD}}=(\mathsf Q_{ab}^{\mathrm{SLD}})^*$; therefore $g^{\mathrm{SLD}}$ is real symmetric and $\mathsf B^{\mathrm{SLD}}$ real antisymmetric. For real $v^a$, $v^av^bg^{\mathrm{SLD}}_{ab}=\operatorname{Tr}\rho(v^aL_a)^2\ge0$. This proves positive semidefiniteness, not necessarily strict positivity when a parameter direction is unidentifiable.

The original line element uses the quarter-QFI convention, $ds_Q^2=\tfrac14g^{\mathrm{SLD}}_{ab}d\theta^a d\theta^b$. It is retained as that declared statistical/Bures normalization on a regular differentiable state family; it is not a change of the SLD tensor by a factor of four. At rank changes, SLD existence and metric continuation require separate control. The ordered complex tensor remains a distinct object, and no identification of $\mathsf B^{\mathrm{SLD}}$ with Berry curvature is asserted. A state-parameter metric still requires an independent readout to spacetime curvature.



<!-- ATLAS-BEGIN AERA-V03-0168 -->
<figure class="atlas-figure" id="figure-3-82" data-atlas-id="AERA-V03-0168">
<img src="../assets/derived/9ee2697eba7598893f5ed273daae86b9d00789e6e732a120d7e315ae4735817a.svg" style="width:100%" alt="The SLD metric is a geometry of states" />
<figcaption><strong>Figure 3.82. The SLD metric is a geometry of states.</strong> Take the regular full-rank qubit family ρ=(I+r n(θ,φ) · σ)/2 with 0&lt;r&lt;1. Solving the symmetric logarithmic derivative equations gives g<sub>SLD</sub>=diag(1/(1-r²),r²,r² sin(θ)²). The displayed matrices are evaluated at r=0.65, θ=1.1 and φ=0.7. The ordered tensor Q<sub>ab</sub>=Tr(ρ L<sub>a</sub> L<sub>b</sub>) has real symmetric part g and imaginary antisymmetric part B; here B<sub>θφ</sub>=r³ sin(θ). The source line element uses one quarter of g, as shown, while the SLD tensor itself is unchanged. The sphere depicts Bloch coordinates and tangent parameter directions, not a spacetime metric. At r=0 angular directions become unidentifiable; rank changes at r=1 require separate control. No identification of B with Berry curvature is assumed. <span class="figure-conditions">Conditions: Declared qubit family; 0&lt;r&lt;1; angular chart away from poles; Quarter-QFI/Bures line-element convention; statistical coordinates do not imply physical curvature.</span> <span class="figure-status">Calculated regular qubit state family.</span> <a class="figure-section" href="#section-3-280">§3.280</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V03-0168 -->

## 3.281 Information-geometry boundary {#section-3-281}

The geometry constructions suggest

$$\mathrm{State\,Family}
\longrightarrow
\mathrm{Information\,Metric}
\dashrightarrow
\mathrm{Physical\,Curvature}. \tag{3.406}$$

The first arrow can be standard mathematics; the second requires a native correspondence that is not established by shared terminology.

## 3.282 Complexity-and-interior boundary {#section-3-282}

The complexity titles invite a relation

$$\mathcal C(t)\dashrightarrow\mathrm{Interior\,Growth}(t). \tag{3.407}$$

## 3.283 ER-weight boundary {#section-3-283}

Current GR/QMO records the model relation

$$W_{ij}\propto f(I(i:j)). \tag{3.408}$$

This is a supplied family of mutual-information weightings, rather than no formula at all. The function, proportionality constant, units, state partition and admissibility conditions are still required for an evaluated graph. Positivity and symmetry must follow from those inputs, and must not be inferred solely from the word information. The relation does not identify every cultural, memory or geometric adjacency with a quantum mutual information.



<!-- ATLAS-BEGIN AERA-V03-0171 -->
<figure class="atlas-figure" id="figure-3-83" data-atlas-id="AERA-V03-0171">
<img src="../assets/derived/0493b8bfa1cc97ea0779b417026e484cc0cb3e7bda1e195d0725ed88ee002345.svg" style="width:100%" alt="A declared state gives symmetric information weights" />
<figcaption><strong>Figure 3.83. A declared state gives symmetric information weights.</strong> An explicit classical joint distribution, equivalently a diagonal four-qubit density operator, is generated by a fair latent bit Z and independent flip bits E<sub>i</sub> with probabilities (0.03,0.12,0.25,0.40): X<sub>i</sub>=Z xor E<sub>i</sub>. Its pairwise mutual informations are calculated in bits. For this declared instance choose f(I)=I, proportionality factor one and zero self-edges. Then off-diagonal W<sub>ij</sub>=1-$h_{2}$(e<sub>i</sub>+e<sub>j</sub>-2e<sub>i</sub> e<sub>j</sub>) is nonnegative and symmetric, as checked against the full sixteen-outcome distribution. Edge thickness and color represent these numerical weights. The tetrahedral placement only makes the graph readable; it is not a native ER embedding or a physical length. Other weighting functions, units, partitions and admissibility choices would define different graphs. <span class="figure-conditions">Conditions: Fair latent bit; four independent flip noises with explicitly declared probabilities; Off-diagonal information weights in bits; f identity, factor one; display embedding only.</span> <span class="figure-status">Declared joint-state graph example.</span> <a class="figure-section" href="#section-3-283">§3.283</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V03-0171 -->

## 3.284 Native information invariant {#section-3-284}

The current native black-hole construction supplies a structural state and invariant:

$$\mathrm{HorRecord}=(K_H,\mathrm{HorDatum},C_H,W_H,R_{\mathrm{out}}),\qquad
\mathrm{HorizonInfo}=(\mathrm{HorDatum},C_H,W_H,\mathrm{HorChir},K_H). \tag{3.409}$$

Let $\mathrm{HorCount}$ count the admitted horizon microconfigurations compatible with that invariant. Assume a positive finite count for its logarithm. The thermal slope again requires a differentiable entropy $S_{\mathrm{BH}}^{\mathrm{th}}$ as in (2.158) and (3.332), holding $J$, $Q$ and other independent controls fixed. The entropy construction is

$$S_{\mathrm{BH}}=k_B\ln \mathrm{HorCount},\qquad
\ln \mathrm{HorCount}=\frac{A_H}{4\ell_P^2}+\Delta_S,\qquad
\frac1{T_H}=\left(\frac{\partial S_{\mathrm{BH}}^{\mathrm{th}}}{\partial E_H}\right)_{J,Q,\ldots}. \tag{3.410}$$

Substitution gives $S_{\mathrm{BH}}=k_BA_H/(4\ell_P^2)+k_B\Delta_S$. In the readable GR limit with zero thermodynamic correction slope as in (3.333), the supplied Schwarzschild temperature is $T_H=\hbar c^3/(8\pi GMk_B)$; it is not a formula for arbitrary charged or rotating configurations. During emission, the native bookkeeping retains

$$\mathrm{InfoStart}_{\mathrm{initial}}
=\mathrm{InfoLeft}_{\mathrm{remaining}}\oplus
\mathrm{InfoRadiated}_{\mathrm{radiated}}\oplus
\mathrm{InfoERCorr}_{\mathrm{ER\text{-}correlation}}. \tag{3.411}$$

The composition symbol expresses the source's information accounting, not ordinary scalar addition of entropies. Its remaining calculations are explicit horizon-state counting, the evaporation evolution law and the information-recovery curve. An invariant declaration alone does not compute $\mathrm{HorCount}$, prove a unitary evaporation channel, or establish a Page curve.



<!-- ATLAS-BEGIN AERA-V03-0172 -->
<figure class="atlas-figure" id="figure-3-84" data-atlas-id="AERA-V03-0172">
<img src="../assets/derived/76bcfba395dffff53708aff17779cce4d2d8c34ec6659d964de3be328e39c5d5.svg" style="width:100%" alt="Entropy corrections change the thermal slope" />
<figcaption><strong>Figure 3.84. Entropy corrections change the thermal slope.</strong> The native construction records HorRecord=(K<sub>H</sub>,HorDatum,C<sub>H</sub>,W<sub>H</sub>,R<sub>out</sub>) and HorizonInfo=(HorDatum,C<sub>H</sub>,W<sub>H</sub>,HorChir,K<sub>H</sub>), with HorCount counting admitted horizon configurations at fixed invariant data. Its entropy relation is S=k<sub>B</sub> ln HorCount=k<sub>B</sub> A/(4ℓ<sub>P</sub>²)+k<sub>B</sub> Δ<sub>S</sub>. In the panel, S and Δ<sub>S</sub> denote the differentiable thermodynamic entropy and correction of §3.199. The derivative acts on this illustration alone. Choose natural units, a neutral Schwarzschild area, reference M<sub>*</sub>=1 and the illustrative correction Δ<sub>S</sub>=α ln(M/M<sub>*</sub>), with -2≤α≤2 and 1≤M≤5. Then 1/T=8π M+α/M and T/T<sub>H</sub><sup>(0)</sup>=8π M²/(8π M²+α). α=0 recovers the supplied Schwarzschild temperature. These chosen corrections do not compute HorCount or a native emission law. The separately retained information-composition relation includes remaining, radiated and ER-correlation records; its composition symbol is not ordinary entropy addition or a decoding algorithm. <span class="figure-conditions">Conditions: Natural units; neutral Schwarzschild area; fixed other invariant data; Illustrative logarithmic correction only; no microscopic state count, evaporation evolution or information-recovery curve claimed.</span> <span class="figure-status">Declared logarithmic entropy-correction example; not a derived native correction.</span> <a class="figure-section" href="#section-3-284">§3.284</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V03-0172 -->

## 3.285 Interpretation and scope {#section-3-285}

The native horizon-state and invariant construction is given in (3.409)--(3.411). Its mathematical existence is distinct from evaluating the microstate count, evaporation dynamics and recovery channel. These remaining calculations cannot be inferred from the invariant declaration, an information metric or a complexity analogy.

## 3.286 Cycle transition {#section-3-286}

A discrete memory process may be written

$$x_{n+1}=\mathcal T_n(x_n,\eta_n). \tag{3.412}$$

The state type, noise, and transition rule must be declared before information inheritance is meaningful.



The mixture assigns weight BranchWt to unitary evolution and the complementary weight to a reset.

<!-- ATLAS-BEGIN AERA-V03-0174 -->
<figure class="atlas-figure" id="figure-3-85" data-atlas-id="AERA-V03-0174">
<img src="../assets/derived/2a9aff071fd9f143a47ba0f0fe4b0cf565fc998c19dc7f159e80073d86dd065d.svg" style="width:100%" alt="A specified channel gives a testable memory process" />
<figcaption><strong>Figure 3.85. A specified channel gives a testable memory process.</strong> The declared qubit channel is E(ρ)=BranchWt U ρ U†+(1-BranchWt)τ Tr(ρ), with BranchWt=0.82, τ=(I+0.4σ<sub>z</sub>)/2 and U=exp(-0.35i σ<sub>z</sub>). Both terms are channels and the coefficients form a convex mixture. τ is fixed because U commutes with it. Starting from Bloch vector (0.8,0,-0.3), the displacement from τ rotates by 0.7 radians per step and shrinks by BranchWt. Thus D(ρ<sub>n</sub>,τ)=BranchWt<sup>n</sup> D(ρ<sub>0</sub>,τ), with a unique attracting fixed state on this finite state ball. The source cycle-memory formulas become quantitative only after such a transition and observable domain are chosen. This example does not claim a native cycle-to-cycle channel, a protected cosmological memory or a White-State imprint law. <span class="figure-conditions">Conditions: Qubit affine reset-rotation channel; BranchWt=0.82; fixed Bloch vector (0,0,0.4); discrete step is not physical time.</span> <span class="figure-status">Calculated declared quantum channel.</span> <a class="figure-section" href="#section-3-286">§3.286</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V03-0174 -->

## 3.287 State-transfer channel {#section-3-287}

For quantum states, one admissible transition is

$$\rho_{n+1}=\mathcal E_n(\rho_n),
\qquad
\mathcal E_n\ \mathrm{CPTP}. \tag{3.413}$$

Treating cycle memory as a quantum channel requires a specified quantum state space and completely positive trace-preserving evolution.

## 3.288 Persistent fixed state {#section-3-288}

Exact persistence can be represented by

$$\mathcal T(x_\star)=x_\star. \tag{3.414}$$

A physical claim also needs stability, basin, uniqueness, and perturbation analysis.

## 3.289 Transfer fidelity {#section-3-289}

For a target state and recovered state,

$$F_n=F\bigl(\rho_n,\mathcal R_n(\rho_{n+1})\bigr). \tag{3.415}$$

The reconstruction map and accessible data determine what memory survives.

## 3.290 Correlation retention {#section-3-290}

For a real observable with finite second moments, a classical memory diagnostic at a fixed starting step is the connected correlation. To treat it as a function of lag alone across starting steps, assume second-order stationarity. Then

$$C(k)=\langle O_nO_{n+k}\rangle
-\langle O_n\rangle\langle O_{n+k}\rangle. \tag{3.416}$$

Persistence requires a registered observable and comparison ensemble.

## 3.291 Entropy-current balance {#section-3-291}

Information transport can be expressed through

$$\nabla_\mu J_S^\mu=\sigma_S,
\qquad
\sigma_S\ge0. \tag{3.417}$$

Equation (3.417) is an entropy-balance template. Current GR/QMO supplies the source-specific family $J_s^\mu=su^\mu+\kappa\nabla^\mu\tau$, with nonnegative covariant divergence required on admitted states. It does not specify a unique cycle-to-cycle channel, coarse-graining, memory invariant or decoder. On a curved background the covariant divergence includes the volume-element contribution; the flat-coordinate partial derivative is a specialization.

The entropy-production requirement remains independent of the stress-conservation identity of the adopted matter action (§3.257 and equation (2.33)). A conserved Hilbert stress does not by itself select a cycle-memory channel or impose a sign on this entropy current.

## 3.292 Network synchronization {#section-3-292}

For a positive number of phase-bearing nodes on an ER-type network, let the order parameter be the mean phasor. Its direction is defined only when the mean is nonzero. Then

$$r e^{i\Phi}=\frac{1}{N}\sum_{j=1}^{N}e^{i\phi_j}. \tag{3.418}$$

Synchronization is not equivalent to stored information without an encoding and readout rule.

## 3.293 Memory kernel {#section-3-293}

A non-Markovian response may be expressed as

$$y(t)=\int_{-\infty}^{t}K(t-s)x(s)\,ds. \tag{3.419}$$

A physical kernel requires units, causality, normalization, and a derivation.



<!-- ATLAS-BEGIN AERA-V03-0177 -->
<figure class="atlas-figure" id="figure-3-86" data-atlas-id="AERA-V03-0177">
<img src="../assets/derived/e14e1adcaa7d49de8a82410010c2474556fd2c47cc67f8e5394726216caa02a5.svg" style="width:100%" alt="A causal kernel produces a calculable lag" />
<figcaption><strong>Figure 3.86. A causal kernel produces a calculable lag.</strong> The declared kernel is K(u)=Θ(u)exp(-u/τ)/τ, with τ=0.45 or 1.3 in the chosen time unit. Its integral is one and it vanishes for negative delay. For the all-past input cos(1.4t), direct convolution gives y=[cos(ω t)+ω τ sin(ω t)]/[1+(ω τ)²]. The right ellipses show its attenuation and lag, rather than an invented microscopic memory trajectory. In dimensional units K has inverse-time units. The source exponential correlation-retention template is a separate diagnostic and is not automatically the same object as a response kernel. Neither formula by itself supplies a native cycle transition or a completely positive quantum dynamics. <span class="figure-conditions">Conditions: Causal normalized exponential kernel; stated time unit and ω=1.4; periodic input from the infinite past.</span> <span class="figure-status">Calculated declared convolution model.</span> <a class="figure-section" href="#section-3-293">§3.293</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V03-0177 -->

## 3.294 Retention time {#section-3-294}

For nonnegative lag and positive retention time in matching units, an exponential decay model is

$$C(k)=C(0)e^{-k/\tau_{\mathrm{mem}}}. \tag{3.420}$$

Equation (3.420) is a phenomenological model. A native cycle memory may follow another law.

## 3.295 Scalar survival and the cycle state {#section-3-295}

The scalar holographic transfer law multiplies the previous information by an exponential factor and adds a weighted source, with survival conditioned on a threshold. A scalar recurrence by itself does not specify the evolution of the full record. Appending a hidden bit and either preserving or reversing it gives two different updates with the same scalar output. The full update requires a map of the form

$$\mathcal T_{\mathrm{cycle}}:
\mathrm{Cycle\,State}_n
\longrightarrow
\mathrm{Cycle\,State}_{n+1}. \tag{3.421}$$

## 3.296 Comparison with unassisted storage {#section-3-296}

The proposed ER memory depends on pair weight, phase and chirality. A gain in recovery requires an actual dependence law, matched storage conditions and a lower recovery error than the unassisted model under the same criterion. The following arrow describes the proposed comparison.

$$\mathcal G_{\mathrm{ER}}+\mathrm{Stored\,State}
\longrightarrow
\mathrm{Protected\,Or\,Transferred\,State}. \tag{3.422}$$

## 3.297 Global synchronization boundary {#section-3-297}

The global ER memory title suggests

$$\mathrm{Local\,Records}+\mathrm{ER\,Coupling}
\dashrightarrow
\mathrm{Synchronized\,Global\,Record}. \tag{3.423}$$

The exponential dependence of coherence lifetime on the coupling weight supplies a timescale once its parameters are specified. It does not define a synchronization map or a memory invariant.

## 3.298 White-state imprint boundary {#section-3-298}

The white-state construction calls for an imprint map

$$\mathcal I_{\mathrm{WS}}:
\mathrm{Precursor\,Data}\longrightarrow\mathrm{White\,State\,Memory}. \tag{3.424}$$

The core imprint is given by a volume integral of the squared white-state phase gradient. Nucleation adds a scaled foam perturbation to that phase field. For a fixed integration domain, contraction and volume measure where the integral exists, the imprint is unchanged by adding a constant to the field. It cannot distinguish such precursors if both are admitted as distinct states. A cycle-memory construction still needs the admitted carrier, a persistence condition and a readout on the data to be retained.

## 3.299 Dependency boundary {#section-3-299}

Within the historical cycle-memory assignment, only Memory Effect and Memory Persistence carry the recorded graph links. This does not establish a conservation theorem.

$$\mathrm{Dependency\,Reach}
\ne
\mathrm{Cycle\,To\,Cycle\,Conservation\,Proof}. \tag{3.425}$$

Adapter and white-state relationships require their own exact typed records.

## 3.300 Interpretation and scope {#section-3-300}

A cycle-memory claim requires a carrier, transition, retained invariant and readout. The native entropy-current family is specified immediately after (3.417), but its admissible realization for a chosen cycle and readout must be established. Cycle-specific stability and recovery are not consequences of the separate gravitational Hilbert-image theorem.

## 3.301 Unitary preservation {#section-3-301}

For closed quantum evolution,

$$\rho'=U\rho U^\dagger,
\qquad
U^\dagger U=UU^\dagger=I. \tag{3.426}$$

It gives a strict conservation setting when source and target share one Hilbert space.

## 3.302 Isometric encoding {#section-3-302}

An information-preserving embedding obeys

$$V:\mathcal H_X\hookrightarrow\mathcal H_Y,
\qquad
V^\dagger V=I_X. \tag{3.427}$$

An isometry may preserve distinguishability on its image without being surjective.

## 3.303 Trace-preserving channel {#section-3-303}

In finite dimensions, or with a Kraus representation whose state sum converges in trace norm and whose normalization sum converges strongly, a quantum channel satisfies

$$\mathcal E(\rho)=\sum_a K_a\rho K_a^\dagger,\qquad
 \sum_a K_a^\dagger K_a=I.$$

The same relation is displayed in equation (3.85).

Trace preservation conserves total probability, not necessarily recoverable information.

## 3.304 Entropy under unitary evolution {#section-3-304}

Unitary conjugation preserves the spectrum and therefore

$$S(U\rho U^\dagger)=S(\rho). \tag{3.428}$$

A projection that discards degrees of freedom need not satisfy this equality.

## 3.305 Data-processing inequality {#section-3-305}

For a channel,

$$D(\rho\Vert\sigma)\ge
 D(\mathcal E(\rho)\Vert\mathcal E(\sigma)).$$

The same relation is displayed in equation (3.198).

It shows that operational distinguishability cannot increase under processing.

## 3.306 Exact recovery condition {#section-3-306}

Information is exactly recoverable on a code space when

$$(\mathcal R\circ\mathcal E)(\rho)=\rho
\quad\text{for every admissible }\rho. \tag{3.429}$$

For exact recovery of every input, a many-to-one encoding must be restricted to a domain on which it separates states, or supplemented by distinguishing data. In either case the resulting encoding must admit a decoder of the required type.

## 3.307 Local conservation current {#section-3-307}

A continuous information-like density can satisfy

$$\partial_t q+\boldsymbol\nabla\cdot\mathbf J_q=0. \tag{3.430}$$

Equation (3.430) is a continuity template. Whether information admits this local density and current is a separate physical question.

## 3.308 Coarse-graining boundary {#section-3-308}

For a coarse-graining map,

$$\bar x=\Pi(x),
\qquad
\Pi(x_1)=\Pi(x_2)\ \text{may hold with}\ x_1\ne x_2. \tag{3.431}$$

Many-to-one projection loses microscopic distinguishability unless extra records preserve the fibers.

## 3.309 Information-loss kernel {#section-3-309}

The unresolved directions of a linear projection form

$$\ker\Pi=\{x\in\mathcal X\mid\Pi x=0\}. \tag{3.432}$$

Exact recovery of the entire input requires either a trivial kernel on admissible differences or auxiliary data sufficient for recovery. An individual invariant can instead be constant on each fiber.

## 3.310 Bidirectional connection boundary {#section-3-310}

For the Conservation of Information entry, two incoming and two outgoing CONNECTS_TO relations are recorded. In particular,

$$\mathrm{CONNECTS\_TO}(A,B)
\ne
\mathrm{INFORMATION\_EQUIVALENCE}(A,B). \tag{3.433}$$

A connection edge supplies neither an invertible map nor a conserved quantity.

## 3.311 Vertical-chain boundary {#section-3-311}

For the same entry, both the original and resolved vertical-chain records occur on the incoming link from Time-Space and on the outgoing link to Global Inheritance.

$$\mathrm{Vertical\,Chain\,Reach}
\not\Rightarrow
\mathrm{Projection\,Intertwiner}. \tag{3.434}$$

Hierarchical placement cannot silently define operator domains, codomains, or commutation laws.

## 3.312 Norm on the physical gravitational sector {#section-3-312}

In the optional gravitational representation the transfer satisfies

$$\mathrm{GravTrans}=\mathrm{MetricProj}_TP_{\mathrm{TT}},\qquad
\mathrm{GravTrans}^\dagger\mathrm{GravTrans}=\mathrm{GravFamProj}. \tag{3.435}$$

On the physical gravitational Hilbert sector $\mathcal H_g$, set $\mathrm{GravIsom}=\mathrm{GravTrans}|_{\mathcal H_g}$. Then $\mathrm{GravIsom}^\dagger \mathrm{GravIsom}=I_{\mathcal H_g}$, so $\|\mathrm{GravIsom}\,x\|^2=\langle x,\mathrm{GravIsom}^\dagger \mathrm{GravIsom}\,x\rangle=\|x\|^2$. This is the current native norm-preservation contract, not an assertion about every upstream projection or about the complete classical metric.



<!-- ATLAS-BEGIN AERA-V03-0188 -->
<figure class="atlas-figure" id="figure-3-87" data-atlas-id="AERA-V03-0188">
<img src="../assets/derived/58537f6e9135f5754c74fa241849f2e51256b89733e46f2b0e8a3108a8a880f6.svg" style="width:100%" alt="Left, the dashed segment takes y to Qy in the represented image. Right, input and encoded bars have equal nonzero density eigenvalues. The inverse is restricted to the isometric image." />
<figcaption><strong>Figure 3.87. An isometric image has an exact adjoint return.</strong> The source gravitational map T<sub>g</sub> = Π<sub>T</sub> P<sub>TT</sub> restricts to an isometry GravIsom on the physical gravitational Hilbert sector. On that sector the adjoint gives an exact return. The orthogonal projector onto the closed image is GravRangeProj = GravIsom · GravIsom†. The drawing abbreviates this projector as Q, so Qy denotes the projected point. Only on the image is GravIsom† the inverse. The drawing illustrates these identities using real orthonormal columns u = (1, 1, 0)/√2 and v = (−1, 1, 2)/√6; its dimensions are not assigned to the native Hilbert spaces. A point outside the plane returns only after image projection. Encoding diag(0.8,0.2) preserves its nonzero eigenvalues and adds a zero eigenvalue in the complement. The native theorem applies to its represented gravitational sector and the matched norm. It does not invert a trace-out channel, recover a whole native state from an arbitrary classical metric, or replace the stronger full-action field-redefinition conditions. <span class="figure-conditions">Conditions: Source physical Hilbert sector retained; finite real display matrix only; density support in the encoded image; bounded finite observables in the example.</span> <span class="figure-status">Source isometric-image theorem with a finite illustration.</span> <a class="figure-section" href="#section-3-312">§3.312</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V03-0188 -->

## 3.313 Invariant comparison {#section-3-313}

An invariant comparison uses the condition

$$\mathcal I_Y(\Pi x)=\mathcal I_X(x)
\quad\text{or a bounded alternative}. \tag{3.436}$$

Use a common normalization and admissible domain. In the exact case, two inputs with one projected output have equal invariant values. If each comparison instead has error at most a fixed tolerance in the same norm, the two input values differ by at most twice that tolerance by the triangle inequality.

## 3.314 Proof boundary {#section-3-314}

Let $Y_g=\operatorname{Im}\mathrm{GravIsom}$. The current source-relative recovery theorem is

$$\mathrm{GravIsom}^{-1}|_{Y_g}=\mathrm{GravIsom}^\dagger|_{Y_g},\qquad
\mathrm{GravRangeProj}=\mathrm{GravIsom}\,\mathrm{GravIsom}^\dagger,\qquad \mathrm{GravRangeProj}^2=\mathrm{GravRangeProj}=\mathrm{GravRangeProj}^\dagger. \tag{3.437}$$

Indeed, $\mathrm{GravIsom}^\dagger \mathrm{GravIsom}\,x=x$ for $x\in\mathcal H_g$, and for $y=\mathrm{GravIsom}\,x$, $\mathrm{GravIsom}\,\mathrm{GravIsom}^\dagger y=\mathrm{GravIsom}\,\mathrm{GravIsom}^\dagger \mathrm{GravIsom}\,x=\mathrm{GravIsom}\,x=y$. Idempotence follows by inserting $\mathrm{GravIsom}^\dagger \mathrm{GravIsom}=I$ between the two factors of $\mathrm{GravRangeProj}$. The image is closed because an isometry from a complete Hilbert space carries every convergent image sequence back to a Cauchy sequence. A readable candidate belongs to the represented image exactly when $\mathrm{GravRangeProj}y=y$.

For a density operator supported on $\mathcal H_g$, the encoded operator $\rho_Y=\mathrm{GravIsom}\rho \mathrm{GravIsom}^\dagger$ has the same nonzero eigenvalues; hence trace and entropy are retained. For a pair of states, the same isometry carries their self-adjoint difference to a unitarily equivalent operator on the image, extended by zero on its orthogonal complement. Its trace norm, and thus trace-distance distinguishability, is unchanged. Recovery is $\mathrm{GravIsom}^\dagger\rho_Y \mathrm{GravIsom}=\rho$. Unbounded observables require matched domains before operator transport can be applied.

This inverse does not invert a trace-out channel. For example, the two distinct product states $\rho_A\otimes|0\rangle\langle0|$ and $\rho_A\otimes|1\rangle\langle1|$ have the same partial trace $\rho_A$; a readable-only decoder cannot distinguish their discarded factor. Nor does a classical metric alone identify the entire native state. Thus conservation of the represented information holds for the stated isometry. It does not extend by this argument to arbitrary readouts.

This sector theorem also remains distinct from a regular field-redefinition theorem for the full action. The latter comparison must specify the native metric map, match matter fields and boundary data and account for every explicit ER-action contribution. For the pure pullback, surjectivity on admissible variations is a sufficient test for recovering stationarity. Equation (2.233) gives the more general adjoint test. Coverage of the claimed stationary set remains a separate question. When a metric depends on both ER weights and their covectors, its derivative contains their separate variations. An inverse at fixed covector context cannot silently discard those terms. These limitations do not revoke the proved isometric image inverse above; they delimit a different, stronger full-native-equivalence question.

## 3.315 Interpretation and scope {#section-3-315}

The gravitational-sector result in (3.435)--(3.437) specifies its physical sector, image, norm invariant and adjoint recovery. Other projection families need their own domains, channels, invariants and proofs. The restricted image inverse does not establish a universal inverse across all projections.
