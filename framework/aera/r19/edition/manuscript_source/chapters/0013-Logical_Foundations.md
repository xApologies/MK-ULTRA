# Chapter 13 --- Definitions, inference and dimensional consistency {#chapter-13}

### 13.1 Definition elimination and semantic proof preservation {#section-13-1}

A definitional extension has a precise conservativity proof under the following hypotheses. Let $T$ be an old-language theory and introduce a fresh symbol $t$ solely as an abbreviation for a well-typed old-language expression $d$. For expressions with bound variables, substitution is capture-avoiding and $d$ has the declared free-variable interface. Define an elimination map $E$ recursively on expressions: replace $t$ by $d$ and commute with each old connective, quantifier and operation, renaming bound variables where required. Suppose the only new inference rules are admissible abbreviation expansion/contraction rules, and every old rule is preserved by $E$.

Induct on the length of a derivation in the extended theory. Old axioms eliminate to old axioms; the abbreviation axiom eliminates to a reflexive identity. If the eliminated premises are derivable and the next step uses an old rule, its preservation under $E$ yields the eliminated conclusion. If it uses an abbreviation rule, the two eliminated expressions coincide, so the already derived expression suffices. Thus each derived $\psi$ has $T\vdash E(\psi)$. For an old-language conclusion $\varphi$, $E(\varphi)=\varphi$, proving the claimed conservativity. This proof does not extend automatically to a fresh constant chosen from an unproved existence claim, a recursive equation, or a symbol with extra axioms. Those require existence, uniqueness or their own conservativity argument. In particular, $t=F(t)$ may have no solution (translation on $\mathbb R$) or many (the identity map).

Soundness is established by an induction on proof trees. Fix an interpretation class, suppose each admitted axiom is true in it, and suppose every inference rule preserves truth of its premises. At a leaf the assertion follows from the axiom or an assumed hypothesis. At an internal finite proof node, the induction hypotheses make every premise true, and the rule makes its conclusion true. Hence the root conclusion holds in every such model satisfying the hypotheses. This proves the metatheoretic implication under those assumptions; it neither proves that an arbitrary recovered rule is sound nor supplies an empirically realized model. Conversely, with an empty theory over an unconstrained propositional atom $p$, there are models making $p$ true and models making it false. No proof of $p$ is therefore a distinct condition from a proof or semantic entailment of $\neg p$.

Finite testing has the same logical boundary: if a finite tested subset $X_N$ is proper in $X$, choose $x_*\in X\setminus X_N$ and define a predicate true on $X_N$ but false at $x_*$. It passes all those tests without being universal. If $X_N=X$, exhaustive finite verification can instead prove the finite-domain claim, provided the test predicate and enumeration are correct. The distinction is between exhaustive verification of a finite domain and testing a proper subset of a larger domain.

### 13.2 Dependency orientation and explicit derivation sharing {#section-13-2}

A root-to-child organizational tree, a premise-to-conclusion inference graph and a node-to-dependency API graph can use different arrow conventions. A claim about indegree must specify which is intended. With the root-to-child convention, every nonroot node of a rooted tree has one incoming parent edge. More than one incoming edge violates that tree representation, but does not alone prove acyclicity or the existence of multiple valid proofs. In a premise-to-conclusion graph, one inference with several premises already has several incoming edges; that fact alone does not mean several alternative derivations. An acyclic shared representation therefore requires its own cycle check, rule labels and statement of whether incoming edges are simultaneous premises or alternatives. A finite unfolding can preserve separate occurrences of a shared assertion without counting it as independent new evidence. Indegree alone therefore does not imply that a graph is acyclic.

Current COMPLETE includes the native observable algebra and its actual product/involution assumptions, treated in the quantum-gravity treatment.

### 13.3 Definitions, axioms and inference roles {#section-13-3}

A symbol is interpreted on a declared type and domain. A scoped definition may reuse a letter without identifying its objects with those in another theory. In particular, an inherited-state operation and a boundary-reflection operation are not one operation merely because their lists assign them the same ordinal.

For axioms $\mathcal A$ and rules $R$,

$$\begin{equation}
 \operatorname{Cl}(\mathcal A,R)=\{\varphi:\mathcal A\vdash_R\varphi\},
 \quad \mathfrak M\models\mathcal A\ \Longleftrightarrow\
        \forall A\in\mathcal A,\ \mathfrak M\models A .
\end{equation} \tag{13.1}$$

A primitive is relative to a presentation, $t:=d$ is a scoped definition, and an axiom is an admitted premise. These roles do not assert empirical truth. Consistency excludes simultaneous derivability of a formula and its negation; independence needs both nonderivability obligations against the remaining axioms. Neither is proved by a title.

For a fresh well-typed noncircular abbreviation, replacing every occurrence of $t$ by $d$ translates an old-language conclusion into the old theory when the new rules are exactly abbreviation rules. This is a conditional conservativity argument, not a proof for arbitrary recursive definitions. In particular $t:=F(t)$ does not imply unique existence. Equivalent predicate definitions need a bidirectional derivation in the same scope; one version does not automatically bind another version's term. A proof preserves justified steps:

$$\begin{equation}
 \pi=(s_0\xrightarrow{r_1}s_1\longrightarrow\cdots
           \xrightarrow{r_n}s_n=C),\qquad H\vdash_{F,\pi}C.
\end{equation} \tag{13.2}$$

Applications discharge every hypothesis and typing condition. Dependency is not consequence. Soundness is required to pass from proof to validity in models. Missing proof evidence is not a counterexample; one admissible counterexample refutes a universal statement, whereas finite numerical agreement does not prove it. The transverse-traceless and represented-gravity derivations retain the hypotheses stated in their own arguments.

### 13.4 Graphs, categories and derivation structures {#section-13-4}

A directed multigraph $G=(V,E,s,t)$ has $s,t:E\to V$ and a declared loop/multiplicity policy. A path $(e_1,\ldots,e_n)$ requires $t(e_k)=s(e_{k+1})$; an induced graph on $W$ keeps exactly edges with both endpoints in $W$. A graph map obeys

$$\begin{equation}
 f_V\circ s=s'\circ f_E,\qquad f_V\circ t=t'\circ f_E.
\end{equation} \tag{13.3}$$

Preserving weights, labels and relation types is additional. Categories require associative composition and identities. Functors satisfy $F(g\circ f)=F(g)\circ F(f)$ and $F(1_A)=1_{F(A)}$. Naturality of $\eta:F\Rightarrow G$ requires $G(f)\circ\eta_A=\eta_B\circ F(f)$ for every admitted $f:A\to B$. A pair of related constructions does not satisfy these laws merely by being associated; the maps and equalities must be supplied.

A finite rooted tree has one path from $r$ to each node, parent map $\pi_{\rm parent}:N\setminus\{r\}\to N$ and depth $\max_n\operatorname{dist}(r,n)$. The local parent map is not a native projection. Reachability is $R_{\rm dep}^{+}=\bigcup_{k\ge1}R_{\rm dep}^{\,k}$. A finite DAG must have an indegree-zero vertex: following predecessors otherwise revisits a vertex and creates a cycle. Remove it and repeat to construct a topological order. This proves existence, not uniqueness or historical chronology. Cyclic graphs are not rooted trees, while DAG unfolding repeats occurrences without multiplying evidence. Inference further needs the admissible rule $\frac{P_1\ \cdots\ P_k}{C}\,R$ and its discharged premises. Every inference must identify its premises and discharged hypotheses.

### 13.5 Dimensions and reversible normalization {#section-13-5}

Value, dimension, unit, normalization and scale play distinct roles:

$$\begin{equation}
 [q]=\mathsf L^a\mathsf T^b\mathsf M^c\mathsf Q^d\cdots,\quad
 [xy]=[x][y],\quad[\partial_\mu q]=[q][x^\mu]^{-1}.
\end{equation} \tag{13.4}$$

Physical sums require compatible dimensions and types. The bare-coordinate measure gives $[\int_X f\,d^nx]=[f]\prod_\mu[x^\mu]$; Jacobian, density and metric-volume factors must be retained when present. With a nonzero same-dimension reference, $\widehat q=q/q_0$ and $q=q_0\widehat q$ are inverse conversions. Absolute calibration needs the reference value and provenance. A field rescaling $\phi'=Z^{1/2}\phi$ needs a branch, domain and nonzero factor to invert. For the conventional real positive constant $Z$, substitution in a quadratic or Hermitian form rescales its coefficient inversely by $Z$; varying $Z$ additionally changes derivative terms. This does not infer an unsupplied native normalization. The phase $\exp(iS/\hbar)$ requires $[S]=[\hbar]$. Declaring $c=\hbar=1$ is a scoped unit choice, not retroactive removal of dimensions from sources. Dimensional agreement does not prove physical validity, provide missing absolute energy calibration or establish a native-mass correspondence.
