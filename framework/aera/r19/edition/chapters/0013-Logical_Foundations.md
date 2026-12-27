# Chapter 13 --- Definitions, inference and dimensional consistency {#chapter-13}

### 13.1 Definition elimination and semantic proof preservation {#section-13-1}

A definitional extension has a precise conservativity proof under the following hypotheses. Let $T$ be an old-language theory and introduce a fresh symbol $t$ solely as an abbreviation for a well-typed old-language expression $d$. For expressions with bound variables, substitution is capture-avoiding and $d$ has the declared free-variable interface. Define an elimination map $E$ recursively on expressions: replace $t$ by $d$ and commute with each old connective, quantifier and operation, renaming bound variables where required. Suppose the only new inference rules are admissible abbreviation expansion/contraction rules, and every old rule is preserved by $E$.

Induct on the length of a derivation in the extended theory. Old axioms eliminate to old axioms. If the abbreviation is expressed by an axiom, require its elimination to be a reflexive identity provable in the old theory. If the eliminated premises are derivable and the next step uses an old rule, its preservation under $E$ yields the eliminated conclusion. If it uses an abbreviation rule, the two eliminated expressions coincide, so the already derived expression suffices. Thus each derived $\psi$ has $T\vdash E(\psi)$. For an old-language conclusion $\varphi$, $E(\varphi)=\varphi$, proving the claimed conservativity. This proof does not extend automatically to a fresh constant chosen from an unproved existence claim, a recursive equation, or a symbol with extra axioms. Those require existence, uniqueness or their own conservativity argument. In particular, $t=F(t)$ may have no solution (translation on $\mathbb R$) or many (the identity map).

Soundness is established by an induction on proof trees. Fix an interpretation class, suppose each admitted axiom is true in it, and suppose every inference rule preserves truth of its premises. At a leaf the assertion follows from the axiom or an assumed hypothesis. At an internal finite proof node, the induction hypotheses make every premise true, and the rule makes its conclusion true. Hence the root conclusion holds in every such model satisfying the hypotheses. This proves the metatheoretic implication under those assumptions; it neither proves that an arbitrary recovered rule is sound nor supplies an empirically realized model. Conversely, with an empty theory over an unconstrained propositional atom $p$, there are models making $p$ true and models making it false. No proof of $p$ is therefore a distinct condition from a proof or semantic entailment of $\neg p$.

Finite testing has the same logical boundary: if a finite tested subset $X_N$ is proper in $X$, choose $x_*\in X\setminus X_N$ and define a predicate true on $X_N$ but false at $x_*$. It passes all those tests without being universal. If $X_N=X$, exhaustive finite verification can instead prove the finite-domain claim, provided the test predicate and enumeration are correct. The distinction is between exhaustive verification of a finite domain and testing a proper subset of a larger domain.



<!-- ATLAS-BEGIN AERA-V13-0004 -->
<figure class="atlas-figure" id="figure-13-1" data-atlas-id="AERA-V13-0004">
<img src="../assets/derived/45f1b19a9c16bcd812632aecc4ca484803c939dbc918699b0d5db6aa03461292.svg" style="width:100%" alt="A conservative abbreviation can be eliminated from a proof" />
<figcaption><strong>Figure 13.1. A conservative abbreviation can be eliminated from a proof.</strong> Take classical propositional theory T with axiom p∧q and introduce fresh abbreviation t:=(p∧q). An extended derivation contracts the axiom to t, expands it, and applies conjunction elimination to derive p. Eliminating t replaces the intermediate abbreviation by p∧q; the old-language conclusion is unchanged. This finite example illustrates the source induction on derivation length. Conservativity requires a noncircular well-typed abbreviation, capture-avoiding substitution where binders occur, preserved old rules, and only admissible abbreviation rules. It does not follow for additional axioms, an unproved existential choice or an arbitrary recursive definition. <span class="figure-conditions">Conditions: Classical propositional example with old axiom p∧q; t is a fresh abbreviation, not a new assumption; The general source proof uses induction; the example truth check is not a replacement for that proof.</span> <span class="figure-status">Declared mathematical example with source-scoped interpretation.</span> <a class="figure-section" href="#section-13-1">§13.1</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V13-0004 -->



<!-- ATLAS-BEGIN AERA-V13-0005 -->
<figure class="atlas-figure" id="figure-13-2" data-atlas-id="AERA-V13-0005">
<img src="../assets/derived/cea28ae77e08e8180974dea90ff8e5e6462a1c6fd5268ffc9a0c4d87e43e7cf7.svg" style="width:100%" alt="Semantic models distinguish entailment from missing proof" />
<figcaption><strong>Figure 13.2. Semantic models distinguish entailment from missing proof.</strong> For the empty propositional theory over one unconstrained atom p, the model M<sub>0</sub> assigns p=false and M<sub>1</sub> assigns p=true. Both are admitted. Thus neither p nor ¬p is entailed, whereas p∨¬p is true in both classical models. Under sound inference rules, neither p nor its negation is derivable from this empty theory. The right-hand proof tree states the source conditional soundness argument: true admitted axioms or hypotheses and truth-preserving rules make each finite proof-node conclusion true by induction. This does not establish the soundness of arbitrary recovered rules or an empirically realized model. Missing proof evidence alone is not a counterexample. <span class="figure-conditions">Conditions: Two classical truth-valued models for an unconstrained atom; The nonderivability conclusion assumes sound rules; Soundness is conditional on admitted axioms and truth-preserving inference.</span> <span class="figure-status">Declared mathematical example with source-scoped interpretation.</span> <a class="figure-section" href="#section-13-1">§13.1</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V13-0005 -->



<!-- ATLAS-BEGIN AERA-V13-0006 -->
<figure class="atlas-figure" id="figure-13-3" data-atlas-id="AERA-V13-0006">
<img src="../assets/derived/316451554d30bb2900b341f6851edd8dd2f9f9a4de361c15b5b698dc72551ed9.svg" style="width:100%" alt="Finite testing depends on the stated domain" />
<figcaption><strong>Figure 13.3. Finite testing depends on the stated domain.</strong> Choose five exact sample points D={0,1/4,1/2,3/4,1}. The smooth function h(x)=C∏a∈D(x−a)², with a positive plotting normalization C, vanishes at every sampled point and is positive elsewhere in [0,1]. Consequently the statement h(x)=0 passes every test in D but fails at the displayed x*=0.11. If the declared universe is exactly D, testing these five points is exhaustive for that finite predicate. If the universe is [0,1], D is a proper subset. This is a constructed mathematical counterexample, not experimental data. The source also requires a correct enumeration and test predicate for exhaustive finite verification. <span class="figure-conditions">Conditions: The two candidate universes are exactly D and [0,1]; The curve is explicitly constructed, with no observational interpretation; All sample points are exact dyadic values; C only sets the vertical plotting scale.</span> <span class="figure-status">Declared mathematical example with source-scoped interpretation.</span> <a class="figure-section" href="#section-13-1">§13.1</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V13-0006 -->

### 13.2 Dependency orientation and explicit derivation sharing {#section-13-2}

A root-to-child organizational tree, a premise-to-conclusion inference graph and a node-to-dependency API graph can use different arrow conventions. A claim about indegree must specify which is intended. With the root-to-child convention, every nonroot node of a rooted tree has one incoming parent edge. More than one incoming edge violates that tree representation, but does not alone prove acyclicity or the existence of multiple valid proofs. In a premise-to-conclusion graph, one inference with several premises already has several incoming edges; that fact alone does not mean several alternative derivations. An acyclic shared representation therefore requires its own cycle check, rule labels and statement of whether incoming edges are simultaneous premises or alternatives. A finite unfolding can preserve separate occurrences of a shared assertion without counting it as independent new evidence. Indegree alone therefore does not imply that a graph is acyclic.

The current COMPLETE package includes the native observable algebra and its product and involution assumptions, discussed in [Quantum Gravity](#chapter-3).



<!-- ATLAS-BEGIN AERA-V13-0001 -->
<figure class="atlas-figure" id="figure-13-4" data-atlas-id="AERA-V13-0001">
<img src="../assets/derived/960c6a8a11a174b22cbe14468096c185046ba0c72e73806cdf72daeb785109eb.svg" style="width:100%" alt="Arrow direction is part of the mathematical statement" />
<figcaption><strong>Figure 13.4. Arrow direction is part of the mathematical statement.</strong> Compare three explicitly declared graph conventions. The organizational tree points from a root to its children, giving each nonroot one incoming parent edge. The premise-to-conclusion diagram uses the conjunction-introduction rule: both p and q are premises of one conclusion p∧q, so two incoming edges describe one inference. The dependency diagram points from a record to its prerequisites and is not a proof by itself. Indegree alone neither establishes acyclicity nor counts valid alternative derivations. The graph model needs a cycle check, while an inference needs rule labels and discharged hypotheses. The source parent map is a graph convention, not a native projection. <span class="figure-conditions">Conditions: Finite loop-free directed examples; the labels are illustrative records; The inference panel uses classical conjunction introduction; An edge has only the relation role stated in its panel.</span> <span class="figure-status">Declared mathematical example with source-scoped interpretation.</span> <a class="figure-section" href="#section-13-2">§13.2</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V13-0001 -->

### 13.3 Definitions, axioms and inference roles {#section-13-3}

A symbol is interpreted on a declared type and domain. A scoped definition may reuse a letter without identifying its objects with those in another theory. In particular, an inherited-state operation and a boundary-reflection operation are not one operation merely because their lists assign them the same ordinal.

The deductive closure contains the formulas $\varphi$ derivable from the axiom set under the given rules. An interpretation $\mathfrak M$ satisfies the set when it satisfies each axiom $A$.

For axioms $\mathcal A$ and rules $R$,

$$\begin{equation}
 \operatorname{Cl}(\mathcal A,R)=\{\varphi:\mathcal A\vdash_R\varphi\},
 \quad \mathfrak M\models\mathcal A\ \Longleftrightarrow\
        \forall A\in\mathcal A,\ \mathfrak M\models A .
\end{equation} \tag{13.1}$$

A primitive is relative to a presentation, $t:=d$ is a scoped definition, and an axiom is an admitted premise. These roles do not assert empirical truth. Consistency excludes simultaneous derivability of a formula and its negation; independence needs both nonderivability obligations against the remaining axioms. Neither is proved by a title.

The proof record $\mathrm{ProofLog}$ lists steps and their rules. It ends at conclusion $\mathrm{ProofEnd}$ under hypotheses $\mathrm{ProofPremise}$ in the formal system $F$.

For a fresh well-typed noncircular abbreviation, replacing every occurrence of $t$ by $d$ translates an old-language conclusion into the old theory under the hypotheses of §13.1, including capture avoidance and preservation of the old rules under elimination. This is a conditional conservativity argument, not a proof for arbitrary recursive definitions. In particular $t:=F(t)$ does not imply unique existence. In this fixed-point example the letter F denotes a map on the carrier, separately from the formal system in (13.2). Equivalent predicate definitions need a bidirectional derivation in the same scope; one version does not automatically bind another version's term. A proof preserves justified steps:

$$\begin{equation}
 \mathrm{ProofLog}=(s_0\xrightarrow{r_1}s_1\longrightarrow\cdots
           \xrightarrow{r_n}s_n=\mathrm{ProofEnd}),\qquad \mathrm{ProofPremise}\vdash_{F,\mathrm{ProofLog}}\mathrm{ProofEnd}.
\end{equation} \tag{13.2}$$

Applications discharge every hypothesis and typing condition. Dependency is not consequence. Soundness is required to pass from proof to validity in models. Missing proof evidence is not a counterexample; one admissible counterexample refutes a universal statement, whereas agreement on a proper finite sample alone does not prove it. Exhaustive exact checks on a finite domain are subject to the conditions of §13.1. The transverse-traceless and represented-gravity derivations retain the hypotheses stated in their own arguments.



<!-- ATLAS-BEGIN AERA-V13-0007 -->
<figure class="atlas-figure" id="figure-13-5" data-atlas-id="AERA-V13-0007">
<img src="../assets/derived/54163641e6fe45eba94d06f3255567e5edd5624079462511ada5a00e3ef711f2.svg" style="width:100%" alt="Recursive notation does not choose its own solution" />
<figcaption><strong>Figure 13.5. Recursive notation does not choose its own solution.</strong> On the declared carrier R, the fixed-point equation x=F(x) has no solution for F(x)=x+1, every real number as a solution for F(x)=x, and the unique solution zero for the added comparison F(x)=x/2. Intersections with the diagonal make these cases explicit. The first two are the source counterexamples; the third is a chosen elementary contrast. Writing t:=F(t) does not supply an existence or uniqueness theorem and is not equivalent to a fresh noncircular abbreviation. No convergence or physical evolution is inferred merely from these intersections. <span class="figure-conditions">Conditions: All three maps have domain and codomain R; The x/2 comparison is explicitly added for illustration; The figure concerns fixed points, not an unspecified dynamical process.</span> <span class="figure-status">Declared mathematical example with source-scoped interpretation.</span> <a class="figure-section" href="#section-13-3">§13.3</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V13-0007 -->

### 13.4 Graphs, categories and derivation structures {#section-13-4}

For directed multigraphs the vertex map $f_V$ and edge map $f_E$ must agree on both endpoints. The primes on $s'$ and $t'$ identify the source and target functions of the receiving graph.

A directed multigraph $G=(V,E,s,t)$ has $s,t:E\to V$ and a declared loop/multiplicity policy. A path $(e_1,\ldots,e_n)$ requires $t(e_k)=s(e_{k+1})$; an induced graph on $W$ keeps exactly edges with both endpoints in $W$. A graph map obeys

$$\begin{equation}
 f_V\circ s=s'\circ f_E,\qquad f_V\circ t=t'\circ f_E.
\end{equation} \tag{13.3}$$

Preserving weights, labels and relation types is additional. Categories require associative composition and identities. Functors satisfy $F(g\circ f)=F(g)\circ F(f)$ and $F(1_A)=1_{F(A)}$. Naturality of $\eta:F\Rightarrow G$ requires $G(f)\circ\eta_A=\eta_B\circ F(f)$ for every admitted $f:A\to B$. A pair of related constructions does not satisfy these laws merely by being associated; the maps and equalities must be supplied.

A finite rooted tree has one path from $r$ to each node, parent map $\pi_{\rm parent}:N\setminus\{r\}\to N$ and depth $\max_n\operatorname{dist}(r,n)$. The local parent map is not a native projection. Reachability is $R_{\rm dep}^{+}=\bigcup_{k\ge1}R_{\rm dep}^{\,k}$. A nonempty finite DAG has an indegree-zero vertex: following predecessors otherwise revisits a vertex and creates a cycle. Remove it and repeat to construct a topological order. This proves existence, not uniqueness or historical chronology. Cyclic graphs are not rooted trees, while DAG unfolding repeats occurrences without multiplying evidence. Inference further needs the admissible rule $\frac{P_1\ \cdots\ P_k}{C}\,R$ and its discharged premises. Every inference must identify its premises and discharged hypotheses.



<!-- ATLAS-BEGIN AERA-V13-0002 -->
<figure class="atlas-figure" id="figure-13-6" data-atlas-id="AERA-V13-0002">
<img src="../assets/derived/3c13bf4fbd79b3709d23f657cca79a1b329907947c777fc220e7a4129c5aec85.svg" style="width:100%" alt="The two parallel edges from A to B both map to α. Their two endpoints map to u and v." />
<figcaption><strong>Figure 13.6. A multigraph map must preserve both edge endpoints.</strong> Let the source have vertices A,B,C and edges a,b:A→B, c:B→C and d:C→A. The target has u,v,w and α:u→v, γ:v→w and δ:w→u. The vertex map has $f_V(A)=u$, $f_V(B)=v$ and $f_V(C)=w$. The edge map has $f_E(a)=f_E(b)=\alpha$, $f_E(c)=\gamma$ and $f_E(d)=\delta$. Both source and target endpoint equations hold for every edge. The source admits parallel edges; neither graph has a loop. The orange vertices select W={A,B}; its induced subgraph retains exactly a and b. Incidence preservation does not imply injectivity, preservation of degree, weights or other labels. These finite graphs are chosen mathematical carriers, not a native physical network. <span class="figure-conditions">Conditions: Declared loop-free graphs with parallel source edges allowed; The edge map is deliberately many-to-one; The induced subgraph keeps all edges with both endpoints in W.</span> <span class="figure-status">Declared mathematical example with source-scoped interpretation.</span> <a class="figure-section" href="#section-13-4">§13.4</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V13-0002 -->



<!-- ATLAS-BEGIN AERA-V13-0008 -->
<figure class="atlas-figure" id="figure-13-7" data-atlas-id="AERA-V13-0008">
<img src="../assets/derived/a771869e365b233f70d9906487a94ab704953f61cf02d8c01e9736fc410340f8.svg" style="width:100%" alt="The orange test point reaches the same image by both routes. Each vertical component is its object’s basis change." />
<figcaption><strong>Figure 13.7. Functor transport and naturality require explicit maps.</strong> Use the finite path category A→B→C with identities and the composite path. F sends each object to a separately tagged copy of $\mathbb R^2$ and the two generators to the displayed matrices f and g. Choose invertible $S_A=I$, $S_B=\operatorname{diag}(2,1)$ and $S_C=\begin{bmatrix}1 & 1 \\ 0 & 1.5\end{bmatrix}$. Define $G(f)=S_B f S_A^{-1}$, $G(g)=S_C g S_B^{-1}$ and components $\eta_A=S_A$, $\eta_B=S_B$, $\eta_C=S_C$. The functor composition and identity laws and both naturality squares follow by matrix multiplication. The contours track one chosen unit circle through F and G; they are test subsets, not drawings of the entire vector spaces. Invertibility alone does not preserve a common Euclidean metric. This explicit construction supplies more than a verbal association of two representations. <span class="figure-conditions">Conditions: f=$\begin{bmatrix}1 & 0.5 \\ 0 & 0.8\end{bmatrix}$ and g=$\begin{bmatrix}0.7 & 0 \\ 0.2 & 1.1\end{bmatrix}$; The source category is the finite path category with its declared identities/composite; The contour is a transported test circle and does not identify the carriers with circles.</span> <span class="figure-status">Declared mathematical example with source-scoped interpretation.</span> <a class="figure-section" href="#section-13-4">§13.4</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V13-0008 -->



<!-- ATLAS-BEGIN AERA-V13-0009 -->
<figure class="atlas-figure" id="figure-13-8" data-atlas-id="AERA-V13-0009">
<img src="../assets/derived/fd4ba583fae88ea0e0b821ee992f7e57a20884a79ee411d2324819628d19f18e.svg" style="width:100%" alt="Unfolding a shared DAG repeats occurrences, not evidence" />
<figcaption><strong>Figure 13.8. Unfolding a shared DAG repeats occurrences, not evidence.</strong> Use the directed acyclic graph r→A, r→B, A→D, B→D, D→E. Its root-to-child convention is explicitly declared. Unfolding root paths makes two occurrences D₁,D₂ and two occurrences E₁,E₂; their underlying identities remain D and E. The DAG has five vertices, while the unfolded tree has seven occurrences. Both r,A,B,D,E and r,B,A,D,E are valid topological orders, so the order is not unique. Repeated prerequisite occurrences do not multiply independent evidence. The cycle check and graph convention are supplied separately; neither acyclicity nor alternative proofs follows from an indegree count alone. These organizational paths do not assert chronology or a valid inference rule. <span class="figure-conditions">Conditions: Finite acyclic organizational graph with root-to-child arrows; Occurrence subscripts retain a shared underlying identity; Topological orders are dependency-compatible listings, not historical timelines.</span> <span class="figure-status">Declared mathematical example with source-scoped interpretation.</span> <a class="figure-section" href="#section-13-4">§13.4</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V13-0009 -->

### 13.5 Dimensions and reversible normalization {#section-13-5}

The brackets give the dimension of $q$. The four exponents count length, time, mass and charge respectively. The exponent $c$ here is local to the dimensional expression.

Value, dimension, unit, normalization and scale play distinct roles:

$$\begin{equation}
 [q]=\mathsf L^a\mathsf T^b\mathsf M^c\mathsf Q^d\cdots,\quad
 [xy]=[x][y],\quad[\partial_\mu q]=[q][x^\mu]^{-1}.
\end{equation} \tag{13.4}$$

Physical sums require compatible dimensions and types. The bare-coordinate measure gives $[\int_X f\,d^nx]=[f]\prod_\mu[x^\mu]$; Jacobian, density and metric-volume factors must be retained when present. With a nonzero same-dimension reference, $\widehat q=q/q_0$ and $q=q_0\widehat q$ are inverse conversions. Absolute calibration needs the reference value and provenance. A field rescaling $\phi'=Z^{1/2}\phi$ needs a branch, domain and nonzero factor to invert. For the conventional real positive constant $Z$, substitution in a quadratic or Hermitian form rescales its coefficient inversely by $Z$; varying $Z$ additionally changes derivative terms. This does not infer an unsupplied native normalization. The phase $\exp(iS/\hbar)$ requires $[S]=[\hbar]$. Declaring $c=\hbar=1$ is a scoped unit choice, not retroactive removal of dimensions from sources. Dimensional agreement does not prove physical validity, provide missing absolute energy calibration or establish a native-mass correspondence.


<!-- ATLAS-BEGIN AERA-V13-0003 -->
<figure class="atlas-figure" id="figure-13-9" data-atlas-id="AERA-V13-0003">
<img src="../assets/derived/20809ad31f4aac6914b09f352eec166a9912ae6ea15dba334364d46425725bd0.svg" style="width:100%" alt="Dimensional bookkeeping and normalization keep different data" />
<figcaption><strong>Figure 13.9. Dimensional bookkeeping and normalization keep different data.</strong> The exponent table uses the ordered dimension basis (L,T,M). For energy E, the exponents are (2,−2,1); one spatial derivative subtracts the length basis vector and a bare one-dimensional integral adds it. This integral example assumes dr with no omitted Jacobian or metric-volume factor. The curve is the declared energy profile E(x)=4 J[1+0.3 sin x], where x is a dimensionless parameter. With chosen reference $E_{0}$=4 J, the right scale is E/$E_{0}$ and multiplication by $E_{0}$ reconstructs the left scale exactly. The chosen joule value is an example calibration, not a supplied native energy scale. Compatible dimensions remain only one requirement for a physical sum or law. <span class="figure-conditions">Conditions: Dimension vectors ordered as length, time and mass; Bare-coordinate derivative/integral example, with all measure factors specified; The reference $E_{0}$=4 J is explicitly chosen and nonzero.</span> <span class="figure-status">Declared mathematical example with source-scoped interpretation.</span> <a class="figure-section" href="#section-13-5">§13.5</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V13-0003 -->



<!-- ATLAS-BEGIN AERA-V13-0010 -->
<figure class="atlas-figure" id="figure-13-10" data-atlas-id="AERA-V13-0010">
<img src="../assets/derived/463ade289a520104fc8dff6d5a0f2768a6c0b5fef78cb2c35831c0284e482b47.svg" style="width:100%" alt="Field rescaling also changes coefficients and derivative terms" />
<figcaption><strong>Figure 13.10. Field rescaling also changes coefficients and derivative terms.</strong> For the declared real quadratic expression Q=φ²/2 and positive constant Z, let φ′=√Z φ. The same expression is Q=φ′²/(2Z); the selected point φ=1.2 has the same value Q=0.72 for Z=1 and Z=4. The second panel instead chooses dimensionless coordinate x, φ(x)=sin x and Z(x)=exp(0.8x). Then ∂<sub>x</sub>φ′=exp(0.4x)[cos x+0.4 sin x]; omitting the extra term gives a different derivative. The inverse requires nonzero Z and a declared square-root branch. These are explicit normalization examples, not a recovered native field normalization or absolute calibration. The derivative and integration dimensions continue to include all coordinate and measure factors. <span class="figure-conditions">Conditions: Real fields and the positive square-root branch; The quadratic example uses constant Z=1 or 4; The variable example uses x dimensionless and Z(x)=exp(0.8x)&gt;0.</span> <span class="figure-status">Declared mathematical example with source-scoped interpretation.</span> <a class="figure-section" href="#section-13-5">§13.5</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V13-0010 -->

