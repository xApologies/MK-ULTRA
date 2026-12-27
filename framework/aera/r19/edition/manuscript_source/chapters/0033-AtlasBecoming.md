# Chapter 33 --- Atlas of Becoming {#chapter-33}

The Atlas of Becoming studies what a transformation preserves, what a record permits a later observer to recover, and what a proof actually establishes about either claim. Its central distinction is between a mathematical state, the map acting on that state, the particular history that occurred, and the evidence by which a claim about that history is justified. Equal endpoints need not imply uninterrupted preservation. Equal composite maps need not identify the same history. A correct proof need not authenticate the occurrence to which it has been attached.

These questions admit precise answers in several deliberately bounded models: functorial preservation, finite paths, partial transformations, finite causal orders, linear recovery, finite coding, and versioned proof calculi. The constructions do not redefine native graviton, chirality, mass, or metric objects. Their possible physical application requires an interpretation satisfying the stated hypotheses. Established categorical, order-theoretic, linear-algebraic, and proof-theoretic results are used as mathematics rather than presented as new physical laws.

The exposition develops the complete sequence from structural identity to the joint recovery example. Examples are finite where specified; proofs retain their stated domains. Reported computational experiments are historical supporting checks, distinct from the mathematical arguments and from validation of a physical implementation.

## 33.1 Structure, representation, and becoming {#section-33-1}

[]{#section-174-1}

The preliminary becoming object is a descriptive tuple

$$\mathcal B=(X,R,T,P). \tag{33.1}$$

Here $X$ collects states or objects, $R$ describes their structural relations, $T$ specifies admissible transformations, and $P$ records transformation occurrences and their supporting evidence. Admissibility and occurrence are separate: a law may permit an event without establishing that it happened. This tuple organizes a question; it is not itself an irredundant axiom system or a newly proved universal mathematical structure.

Three triangles illustrate the distinction between an object and a representation of its structure. They may share the incidence graph of a three-cycle while having different side lengths and angles. Their abstract graphs are then isomorphic, although the Euclidean triangles need not be congruent. Any two nondegenerate triangles in an affine plane are affinely equivalent. The assertion that a triangle is "the same" must therefore identify which structure and which equivalence are intended.

For an invariant $I$ and a finite sequence $X_0,\ldots,X_n$, the assumptions

$$I(X_{j-1})=I(X_j)\qquad(1\le j\le n) \tag{33.2}$$

give $I(X_0)=I(X_n)$ by repeated transitivity of equality. This elementary implication does not establish continuous transport of the underlying structure. Equal values may conceal a noninjective actual map, a missing intermediate feature, or a change of representation. The substantive questions concern which invariants express persistence, which actual transformations preserve them, whether histories remain distinguishable from current states, and what additional records permit recovery.

## 33.2 Structural identity and historical continuity {#section-33-2}

Let $I:\mathcal C\to\mathcal D$ be a functor between categories. Define structural equivalence by

$$X\sim_I Y\quad\Longleftrightarrow\quad I(X)\cong I(Y). \tag{33.3}$$

Subject to the usual set or class conventions, this is an equivalence relation: identity isomorphisms establish reflexivity, inverses establish symmetry, and composition establishes transitivity. It need not imply that $X$ and $Y$ are isomorphic in $\mathcal C$, nor that an actual transition between them has occurred.

In a directed history graph $H$, write $X\rightsquigarrow_H Y$ when a recorded directed path joins $X$ to $Y$, allowing an empty path. Empty paths and concatenation make this relation reflexive and transitive. Reverse paths need not exist, so historical reachability is generally a preorder rather than an equivalence relation.

Neither relation implies the other. Independently constructed triangles can have isomorphic incidence graphs without a documented common lineage. Conversely, subdividing one edge of a three-cycle produces a four-cycle with a documented ancestry but a nonisomorphic graph. Subdivision followed by contraction gives the sequence

$$C_3\longrightarrow C_4\longrightarrow C_3. \tag{33.4}$$

Its vertex and edge counts are $(3,3)$, $(4,4)$, and $(3,3)$. Every graph is connected and has cycle rank one; every geometric realization is homeomorphic to $S^1$. Graph isomorphism fails in the middle, while topological type survives. The mathematical conclusion depends on the selected structure.

An initial persistence criterion based only on isomorphic consecutive extracted objects is insufficient. It does not test the actual induced arrows. The required refinement is developed next: persistence of the selected structure is a property of those maps, not merely of the isomorphism classes of their endpoints.

## 33.3 Persistence and restoration {#section-33-3}

Suppose an invariant takes values $a,b,a$, with $a\ne b$, along a history $X_0\to X_1\to X_2$. The endpoint values agree, but the invariant was not constant throughout the history. Endpoint equivalence, stepwise persistence, and restoration therefore express different claims. In the functorial formulation, endpoint equivalence means $F(X_0)\cong F(X_2)$; stepwise persistence requires each actual induced map to be an isomorphism. Restoration denotes endpoint equivalence after an intermediate failure of that selected preservation property.

A schematic circle--interval--circle history has first Betti numbers

$$\beta_1(S^1)=1,\qquad\beta_1([0,1])=0,\qquad\beta_1(S^1)=1. \tag{33.5}$$

Connectedness survives, but the one-cycle does not. Cutting and rejoining are an illustrative history, not an already specified functorial diagram: a cut cannot simply be assumed to be a continuous map with the intended point identities.

For composable maps $f_j:X_{j-1}\to X_j$ and a functor $F:\mathcal C\to\mathcal D$, preservation is examined through $F(f_j)$. If all these maps are isomorphisms, then

$$F(f_n\circ\cdots\circ f_1)=F(f_n)\circ\cdots\circ F(f_1) \tag{33.6}$$

is an isomorphism, with inverse

$$F(f_1)^{-1}\circ\cdots\circ F(f_n)^{-1}. \tag{33.7}$$

The proof is functoriality followed by cancellation of adjacent inverse pairs. The converse fails in a general category. Over a field $k$, let $i:k\to k^2$ and $p:k^2\to k$ satisfy

$$i(t)=(t,0),\qquad p(x,y)=x. \tag{33.8}$$

Then $p\circ i=\mathrm{id}_k$, while neither $i$ nor $p$ is invertible. This explicit split inclusion and retraction supplies the distinction between composite preservation and preservation at every step. For a chain of endomorphisms of one finite-dimensional vector space, an invertible composite forces each factor invertible; that additional hypothesis must not be transferred to the general categorical claim.

When a feature disappears and returns, the remaining scientific question is what evidence distinguishes uninterrupted transmission, reconstruction from auxiliary information, and accidental endpoint agreement. The answer requires a declared path and a declared observation, rather than a word such as "identity" used without a domain.

## 33.4 Paths and the Genesis hypothesis {#section-33-4}

The Genesis path hypothesis asks whether two admissible histories with equivalent initial and final structures can nevertheless differ in what they transport. Consider

$$\begin{aligned}
\gamma:&\quad X_{i,0}\xrightarrow{f_1}X_{i,1}\xrightarrow{f_2}X_{i,2}\xrightarrow{f_3}X_{i,3}\xrightarrow{f_4}X_i,\\
\eta:&\quad X_{n,0}\xrightarrow{g_1}X_{n,1}\xrightarrow{g_2}X_{n,2}\xrightarrow{g_3}X_{n,3}\xrightarrow{g_4}X_n.
\end{aligned} \tag{33.9}$$

Assume the initial objects are structurally isomorphic and the final objects are structurally isomorphic. No intermediate equivalence is implied. The evaluated maps are

$$T_\gamma=f_4\circ f_3\circ f_2\circ f_1,\qquad T_\eta=g_4\circ g_3\circ g_2\circ g_1. \tag{33.10}$$

Comparing these as equal maps requires identified source and target objects, or explicitly specified comparison isomorphisms. Three questions remain separate: whether each history is admissible under its transformation laws; whether their final structures are equivalent; and whether their composite maps or information transport depend on the path. Equality on one input is weaker than equality of transformations, and equal transformations are weaker than equality of histories.

A path-qualified restoration record has the form

$$\mathcal R=(X_0,\gamma,X_f,\varphi),\qquad \varphi:F(X_0)\xrightarrow{\cong}F(X_f). \tag{33.11}$$

Here $\gamma$ is an admissible recorded path. The endpoint isomorphism $\varphi$ need not be the map induced by $\gamma$. Retaining both prevents an isomorphism chosen after the event from being mistaken for evidence about the intervening transformations.

Holonomy offers a useful established analogy: parallel transport around a closed loop can act nontrivially on a vector even when its base point returns. Rewriting theory and higher categories likewise compare distinct paths and comparisons between paths. These analogies motivate the question without supplying an Atlas curvature law or a universal higher-categorical model.

The hypothesis is thus a research direction with a precise negative lesson: restoration cannot generally be characterized by endpoint equivalence alone. Its native attribution is preserved, while the elementary categorical consequences are distinguished from a claim of a novel theorem.

## 33.5 Preservation evidence {#section-33-5}

A mathematical preservation property, a proof of that property, and the provenance of the proof have different logical roles. A true claim may be unproved; a recorded claim may be false. For $f:X\to Y$ in a category $\mathcal C$ and a selected functor $F:\mathcal C\to\mathcal D$, a witness record

$$w=(f,F,\pi,p) \tag{33.12}$$

contains the actual map, the selected structure, a certificate $\pi$, and its provenance $p$. The record is attached to a morphism; it is not automatically a new morphism with a defined composition law. A full preservation certificate establishes that $F(f)$ is an isomorphism. A weaker certificate may establish only a narrower stated property.

On $\mathbb R^2$, the matrices

$$A=\begin{pmatrix}1&0\\0&1\end{pmatrix},\qquad B=\begin{pmatrix}1&0\\0&0\end{pmatrix} \tag{33.13}$$

have the same source and target spaces, but $\det A=1$ and $\det B=0$. The first map is invertible; the second removes a coordinate. Matching endpoint spaces therefore do not establish preservation by the actual transformation.

For composable $f:X\to Y$ and $g:Y\to Z$, valid certificates of invertibility for $F(f)$ and $F(g)$ imply invertibility of $F(g\circ f)$. Its inverse is $F(f)^{-1}\circ F(g)^{-1}$. If certificates themselves are retained as proof objects, their composition must be defined in an explicit proof calculus. A chain with an uncertified step is not thereby a certified chain; conversely, missing certification is not evidence that the transformation failed to preserve the structure.

The three mathematical evidence dispositions are verified preservation, verified nonpreservation, and undetermined. Keeping the last category prevents absence of evidence from being converted into a false theorem. The next construction first identifies which arrows preserve the selected structure; subsequent constructions retain individual proofs and histories.

## 33.6 The preservation category {#section-33-6}

[]{#section-174-2}

For $F:\mathcal C\to\mathcal D$, let $\mathcal W_F$ have every object of $\mathcal C$ and precisely those arrows $f$ for which $F(f)$ is an isomorphism. This is a wide subcategory of $\mathcal C$.

Indeed, $F(\mathrm{id}_X)=\mathrm{id}_{F(X)}$ is invertible, so every identity belongs to $\mathcal W_F$. If $f$ and $g$ belong and are composable, functoriality gives $F(g\circ f)=F(g)\circ F(f)$, whose inverse is $F(f)^{-1}\circ F(g)^{-1}$. Closure follows, and associativity and the identity laws are inherited from $\mathcal C$.

Only the image under $F$ is required to be invertible. An arrow of $\mathcal W_F$ need not itself be invertible in $\mathcal C$, so $\mathcal W_F$ is not generally a groupoid. A forgetful functor can ignore a loss in structure that it does not retain. The conclusion is therefore relative to the selected functor.

This category is proof-irrelevant: it records that an arrow has the property, not which proof established it or which event occurred. One may retain several formal derivations of the same invertibility claim, but merely attaching an inverse does not supply that proof relevance. An inverse of an arrow is unique when it exists. To distinguish derivations, their syntax, composition, and possible equivalences must be specified independently. The free-path and certificate constructions that follow provide these additional layers without identifying proof records with events.

## 33.7 Certified paths and their evaluation {#section-33-7}

[]{#section-174-3}

### 33.8 From preserving arrows to recorded paths {#section-33-8}

The wide subcategory $\mathcal W_F$ contains arrows f for which $F(f)$ is an isomorphism, but identifies any two recorded histories whose composites are the same arrow f. We need to retain a history as data, not merely assert the existence of a preservation proof. Furthermore, a certificate that a map is invertible and the provenance of the certificate are distinct: the former supports a mathematical proposition; the latter documents how the support was produced.

### 33.9 Certified event graph {#section-33-9}

Fix categories C and D and a functor $F:\mathcal C\to\mathcal D$. Define a directed multigraph G with a set of vertices V and directed edges E. A vertex v has a label L(v) in $\operatorname{Ob}(\mathcal C)$. An edge $e:v\to w$ has (i) a label $f_e:L(v)\to L(w)$ in C; (ii) certificate data $c_e$ establishing that $F(f_e)$ is an isomorphism; (iii) a provenance record $p_e$ (source, version, derivation identifier, and/or recorded event identifier as applicable). We assume certificates are valid under an explicitly selected checking discipline. Distinct event edges remain distinct even when their $f_e$ labels coincide. The construction does not require each edge to be a real-world event; if the graph includes hypothetical steps, its provenance must mark them as hypothetical.

A minimal mathematical certificate can be a chosen inverse $u_e:F(L(w))\to F(L(v))$ with equations $u_e\circ F(f_e)=\mathrm{id}$ and $F(f_e)\circ u_e=\mathrm{id}$. This certifies invertibility but does NOT retain syntactically distinct proofs of those equations. For the present construction, edge identifiers and provenance distinguish records, not formal proof terms.

### 33.10 Free path category {#section-33-10}

Let $\operatorname{Path}(G)$ be the free category on G. Objects are vertices of G. A morphism $v\to w$ is a finite directed edge sequence $(e_1,\ldots,e_n)$ with matching sources/targets. The empty sequence at v is $\mathrm{id}_v$. Composition is concatenation, in traversal order: if $\gamma:v\to w$ and $\eta:w\to z$, then $\eta\circ\gamma$ is $\gamma$ followed by $\eta$. Literal finite sequences are strictly associative under concatenation, and empty sequences are strict units. Hence $\operatorname{Path}(G)$ is a category. Distinct edge sequences remain distinct arrows even when they share endpoints or evaluate to the same map in C.

### 33.11 Evaluation functor and theorem {#section-33-11}

Define $E:\operatorname{Path}(G)\to\mathcal W_F$ on objects by $E(v)=L(v)$, on edges by $E(e)=f_e$, and on paths $\gamma=(e_1,\ldots,e_n)$ by $E(\gamma)=f_{e_n}\circ\cdots\circ f_{e_1}$. On empty paths $E(\mathrm{id}_v)=\mathrm{id}_{L(v)}$. Every $f_e$ lies in $\mathcal W_F$ by the assumed valid certificate. $\mathcal W_F$ is closed under composition by the section "the preservation category". Thus E is well-defined, preserves identities, and preserves composition. Therefore E is a functor. QED.

This theorem does NOT claim that E is full, faithful, injective on objects, or essentially surjective. It is not generally faithful.

### 33.12 Explicit counterexample to faithfulness {#section-33-12}

Let $\mathcal C=\mathcal D$ be the one-object category with only its identity arrow (the terminal category), and F the identity functor. Let G have one vertex v and two distinct loop edges $a:v\to v$ and $b:v\to v$, each labeled with the unique identity arrow and each certified by the identity inverse. Then a and b are distinct arrows of $\operatorname{Path}(G)$, yet $E(a)=E(b)=\mathrm{id}$. Indeed, every path evaluates to id. Thus E is not faithful, even though all transformations are certified as structure-preserving. The path record distinguishes histories that the evaluated transformation cannot distinguish.

### 33.13 Composite certificates {#section-33-13}

For $\gamma=(e_1,\ldots,e_n)$, let $h_i=F(f_{e_i})$ and $u_i=h_i^{-1}$. Then $H_\gamma=h_n\circ\cdots\circ h_1$ and $U_\gamma=u_1\circ\cdots\circ u_n$. Direct cancellation yields $U_\gamma\circ H_\gamma=\mathrm{id}$ and $H_\gamma\circ U_\gamma=\mathrm{id}$. This gives a mechanically checkable inverse certificate for the composite, provided the edge certificates are accepted. The ordered provenance tuple $(p_{e_1},\ldots,p_{e_n})$ records the steps used; it is not itself a proof of the equations.

### 33.14 Boundaries of the result {#section-33-14}

(1) $\operatorname{Path}(G)$ is proof-relevant only in the limited sense that it retains distinct certified event/path records. It does not yet retain distinct formal derivations for a single edge certificate. (2) Different paths can denote the same arrow in C, but they need not denote the same physical or epistemic event. (3) A record's authenticity and a certificate's mathematical correctness require separate validation. (4) Because $E(v)$ and $E(w)$ can be equal or isomorphic without $v=w$, object identity must not be inferred from labels. (5) The term 'Witness Category' should refer precisely to the selected construction: $\mathcal W_F$ for proof-irrelevant preservation and $\operatorname{Path}(G)$ for recorded certified paths.

## 33.15 Derivation trees and certificate composition {#section-33-15}

### 33.16 Problem and distinctions {#section-33-16}

The section "certified paths and their evaluation" constructed the free path category $\operatorname{Path}(G)$ on a directed multigraph of certified transformation *events*. Its evaluation is $E:\operatorname{Path}(G)\to\mathcal W_F$. The path category retains distinct event sequences, even when their evaluated composites coincide. However, the edge label "certified" does not by itself retain the derivation of its certificate. We therefore distinguish (a) a mathematical arrow f, (b) a *proof term* certifying that $F(f)$ is invertible, (c) an event occurrence recording that f was used, and (d) a provenance record attributing a proof or event to an origin. A proof term is not itself a historical event.

### 33.17 Minimal typed certificate calculus {#section-33-17}

Fix categories C,D and a functor $F:\mathcal C\to\mathcal D$. For each $f:X\to Y$ in $C$, introduce a *judgment* $\operatorname{Cert}_F(f)$ interpreted as the proposition "$F(f)$ is an isomorphism in D." To avoid treating unsupported assertions as proofs, proof terms must be generated only by sound rules:

- **Identity:** $\operatorname{id}_X : \operatorname{Cert}_F(1_X)$ for each $X$, justified because $F(1_X)=1_{F(X)}$.
- **Composition:** from $p : \operatorname{Cert}_F(f)$ and $q : \operatorname{Cert}_F(g)$ for composable $f:X\to Y$ and $g:Y\to Z$, form $\operatorname{comp}(q,p) : \operatorname{Cert}_F(g\circ f)$.
- **Base certificate:** an externally checked witness $\operatorname{base}(f,u,v,\alpha ,\beta ) : \operatorname{Cert}_F(f)$, where $u:F(Y)\to F(X)$, $v:F(Y)\to F(X)$, $\alpha$ verifies $u\circ F(f)=1_{F(X)}$, and $\beta$ verifies $F(f)\circ v=1_{F(Y)}$. The two candidates u,v are equal by the inverse uniqueness argument, so this establishes invertibility. Here "verifies" means a valid equality in D or a sound proof of that equality; mere textual assertion is not a certificate.

The inverse data are not necessarily unique as *proof syntax*, even though an inverse arrow is unique. We keep proof terms distinct syntactically unless an explicit equivalence is introduced.

**Soundness proposition.** Every well-formed certificate term generated by these rules proves that its indicated $F(f)$ is an isomorphism.

**Proof.** Structural induction on proof terms. The identity case follows from functoriality. The base case follows from the two inverse equations: $u=u\circ(F(f)\circ v)=(u\circ F(f))\circ v=v$, hence $u=v$ is a two-sided inverse. In the composition case, the induction hypotheses give inverses to $F(f)$ and $F(g)$, and $F(g\circ f)=F(g)\circ F(f)$ has inverse $F(f)^{-1}\circ F(g)^{-1}$. QED.

This calculus is a minimal formal specification, not a claim that a proof assistant has checked these derivations. To implement it, one must define how morphism equality and equation proofs are represented and checked.

### 33.18 Proof trees and nonidentical derivations {#section-33-18}

For composable certified arrows $f:X\to Y$, $g:Y\to Z$, $h:Z\to W$, with proof terms $p,q,r$, two terms can certify the same composite arrow:

$$d_{\mathrm{left}} = \operatorname{comp}(r,\operatorname{comp}(q,p)) : \operatorname{Cert}_F(h\circ (g\circ f)) \tag{33.14}$$

$$d_{\mathrm{right}} = \operatorname{comp}(\operatorname{comp}(r,q),p) : \operatorname{Cert}_F((h\circ g)\circ f). \tag{33.15}$$

Associativity in C identifies the target arrows, but the two derivation trees are different pieces of syntax. We must choose whether to (i) retain both trees, (ii) identify them by a proof congruence, or (iii) keep both syntactically while declaring them equivalent for specified mathematical purposes. For provenance, the Atlas chooses (iii) at this stage: preserve raw derivations, with optional explicit equivalence metadata. This avoids pretending that proof equality is determined by equality of conclusions.

### 33.19 Two-level archive model {#section-33-19}

Define a *certificate archive* as data $A=(G,L,Q)$:

- G is the directed multigraph of event occurrences, as in the section "certified paths and their evaluation".
- L assigns each edge e of G a triple $(f_e,p_e,r_e)$ consisting of an admissible C-morphism, a checked proof term $p_e:\operatorname{Cert}_F(f_e)$, and a provenance reference $r_e$. Distinct events may refer to the same $f_e$ and/or $p_e$.
- Q is an append-only collection of proof derivation nodes and provenance assertions, with unique stable identifiers and explicit parent references. Provenance assertions are evidence records, not automatically verified mathematical claims.

For a path $\gamma=(e_1,\ldots,e_n)$, define its *evaluated morphism* $E(\gamma )=f_{e_n}\circ \ldots \circ f_{e_1}$ and its *derived certificate* $P(\gamma )=\operatorname{comp}(p_{e_n},\ldots \operatorname{comp}(p_{e_2},p_{e_1})\ldots )$, with a documented parenthesization. For the empty path use the identity arrow and identity certificate. Different parenthesizations may yield different proof trees but the same conclusion. The raw event sequence $\gamma$, the derived proof $P(\gamma)$, and its provenance DAG are all stored separately.

**Retention proposition.** For fixed G, distinct paths in $\operatorname{Path}(G)$ remain distinct in the archive, even if $E(\gamma)=E(\eta)$ and their proof conclusions coincide.

**Reason.** Morphisms of the free category are literal finite edge sequences; the archive retains those sequences and does not quotient them by evaluation. This is a property of the representation, not an information-theoretic guarantee against corrupt or incomplete external records.

### 33.20 A concrete counterexample to collapsing proof and event identity {#section-33-20}

Let $\mathcal C=\mathcal D$ be the one-object category associated with the group $\mathbb Z/2\mathbb Z$, and let F be the identity functor. Denote its nonidentity invertible arrow by a, with $a\circ a=1$. Record two distinct certified events $e_1$ and $e_2$, each labeled a, and a third event $e_3$ labeled 1. Then the path $(e_1,e_2)$ and the path $(e_3)$ have the same evaluated arrow 1, but different event histories and possibly different derivation trees. Equality of evaluated arrows does not establish equality of proof histories or event histories.

### 33.21 Boundary conditions and failure modes {#section-33-21}

1.  A purported certificate with unchecked inverse equations must be labeled *claimed*, not *verified*.
2.  A complete proof tree may still lack trustworthy provenance; proof validity and origin authenticity are separate questions.
3.  A provenance record can document a false claim without making the claim true.
4.  Distinct syntactic proofs may be mathematically equivalent under a chosen proof equivalence; the Atlas will not infer that equivalence automatically.
5.  Recording only a composite proof discards the underlying event sequence unless that sequence is stored independently.
6.  The current calculus addresses invertibility of $F(f)$, not partial preservation, stochastic transitions, or empirical uncertainty.

## 33.22 Proof congruence without erasing histories {#section-33-22}

### 33.23 The problem {#section-33-23}

A certificate term is a syntactic derivation of a judgment $\operatorname{Cert}_F(f)$; an event is an occurrence of a transformation; and an evaluated arrow is a morphism in $C$. These objects must not be identified. the section "derivation trees and certificate composition" exhibited $\operatorname{comp}(r,\operatorname{comp}(q,p))$ and $\operatorname{comp}(\operatorname{comp}(r,q),p)$ as two differently bracketed derivations with the same judgment. We want a mathematically defensible equivalence of proofs *without* deleting the underlying terms or their associated events.

The first target is modest: a **typed congruence** on proof syntax. It will not claim to identify all logically equivalent proofs, nor will it assert that the quotient is a novel category.

### 33.24 Typed proof syntax and strictness of underlying arrows {#section-33-24}

Fix categories $C,D$ and functor $F:C\to D$. For each arrow $f:X\to Y$ of $C$, let $P(f)$ be the set of well-formed certificate terms for $\operatorname{Cert}_F(f)$ generated by the section "derivation trees and certificate composition". A base term is admitted only after the inverse equations have been validated. For each object $X$, there is $\operatorname{id}_X \in  P(1_X)$. For composable arrows $f:X\to Y$, $g:Y\to Z$, the constructor

$$\operatorname{comp} : P(g) \times  P(f) \to  P(g\circ f) \tag{33.16}$$

is defined with the order $\operatorname{comp}(q,p)$.

As categories are strictly associative and unital at the level of arrow equality, both $\operatorname{comp}(r,\operatorname{comp}(q,p))$ and $\operatorname{comp}(\operatorname{comp}(r,q),p)$ lie in $P(h\circ g\circ f)$ (despite their distinct parse trees). This typing convention relies on the ordinary equality of arrows in $C$; in an implementation it requires a normalization or equality checker for arrow expressions, not an unexamined string comparison.

### 33.25 The minimal structural congruence {#section-33-25}

Define $\approx _{\mathrm{str}}$ to be the *least family of equivalence relations* on the sets $P(f)$ closed under the following rules, whenever the expressions are well-typed:

1.  **Associativity of certificate composition:** $\operatorname{comp}(r,\operatorname{comp}(q,p)) \approx _{\mathrm{str}} \operatorname{comp}(\operatorname{comp}(r,q),p)$.
2.  **Left and right unit:** $\operatorname{comp}(\operatorname{id}_Y,p) \approx _{\mathrm{str}} p$ for $p\in P(f:X\to Y)$, and $\operatorname{comp}(p,\operatorname{id}_X) \approx _{\mathrm{str}} p$.
3.  **Congruence:** if $p\approx _{\mathrm{str}} p'$ and $q\approx _{\mathrm{str}} q'$, then $\operatorname{comp}(q,p)\approx _{\mathrm{str}} \operatorname{comp}(q',p')$.
4.  **Equivalence closure:** reflexivity, symmetry, and transitivity.

No axiom identifies distinct base proofs, distinct event occurrences, or different underlying arrows. In particular, $p\in P(f)$ and $q\in P(g)$ cannot be compared by $\approx _{\mathrm{str}}$ when $f\ne g$, even if $F(f)=F(g)$.

**Existence:** Intersect all families of typed equivalence relations satisfying these rules; the universal typed relation (all pairs within each $P(f)$) is one such family, so the intersection exists. The intersection is the least congruence. This is a standard universal-algebra construction.

### 33.26 Proposition --- the quotient certificate category {#section-33-26}

Construct a category $\operatorname{CertCat}_F$ as follows:

- Objects are the objects of $C$.
- A morphism $X\to Y$ is a pair $(f,[p])$, where $f:X\to Y$ in $C$, $p\in P(f)$, and $[p]$ is its $\approx _{\mathrm{str}}$-equivalence class.
- Identities are $(1_X,[\operatorname{id}_X])$.
- Composition is $(g,[q])\circ (f,[p]) := (g\circ f,[\operatorname{comp}(q,p)])$.

**Proposition 009.A.** $\operatorname{CertCat}_F$ is a category, and the projection $U:\operatorname{CertCat}_F\to W_F$, $(f,[p])\mapsto f$, is a well-defined functor. Its image consists of arrows equipped with certificates from the chosen calculus; if every $F$-invertible arrow has an admitted base certificate, then $U$ is surjective on morphisms, but such completeness is not assumed.

**Proof.** The congruence rule ensures composition does not depend on representatives. The associativity axiom identifies the two parenthesizations of any triple composite. The unit axioms give left and right identity laws. Hence the category axioms hold. By soundness of the section "derivation trees and certificate composition", every $p\in P(f)$ establishes $F(f)$ invertible, so $f$ belongs to $W_F$. The projection preserves identities and composition by construction. QED.

**Important:** This quotient category is a *mathematical view*. It does not replace the raw proof-term archive. If proof terms are identified in the only stored representation, their distinct derivations are lost.

### 33.27 Counterexample --- same underlying arrow, inequivalent certificates {#section-33-27}

Let $C=D$ be the one-object category of the group $\mathbb Z/2\mathbb Z$, with identity functor $F$. Write the nonidentity group element as $a$, so $a\circ a=1$. Suppose two independently validated base proof tokens $p$ and $q$ both inhabit $P(a)$, with distinct stable proof IDs. Neither token is built using $\operatorname{comp}$ or $\operatorname{id}$.

The minimal structural congruence has no axiom that equates $p$ with $q$. Indeed, map certificate expressions to words in the alphabet of base-proof tokens, erase identities, and concatenate words under $\operatorname{comp}$. Every generating equation for $\approx _{\mathrm{str}}$ preserves the resulting word. The words for $p$ and $q$ differ, so $p \not\approx _{\mathrm{str}} q$.

Therefore $(a,[p])$ and $(a,[q])$ are distinct arrows in $\operatorname{CertCat}_F$ even though their images under $U$ are both $a$. The functor $U$ is not faithful in this example.

This is not a defect: the distinction is the desired proof relevance. However, it demonstrates that $\approx _{\mathrm{str}}$ captures only structural reassociation and unit insertion/removal, *not* general equality of mathematical arguments.

### 33.28 A nontrivial comparison of derivations {#section-33-28}

Let $p\in P(f)$, $q\in P(g)$, and $r\in P(h)$ for composable arrows. The raw terms

$$d_L = \operatorname{comp}(r,\operatorname{comp}(q,p)) \tag{33.17}$$

and

$$d_R = \operatorname{comp}(\operatorname{comp}(r,q),p) \tag{33.18}$$

have different parse trees, but $d_L\approx _{\mathrm{str}} d_R$ by rule 1. In the archive they retain separate proof-node IDs and their respective parent-child edges. In the quotient category they represent the same morphism $(h\circ g\circ f,[d_L])=(h\circ g\circ f,[d_R])$.

A **comparison record** may therefore contain *(comparison id, left proof id, right proof id, relation='structural', derivation of relation, checker status, provenance id)*. Its existence in a database is not a proof that the comparison is correct; the derivation must be validated against the rules above.

### 33.29 Why this does not yet justify a bicategory {#section-33-29}

It is tempting to call each comparison $p\Rightarrow q$ a 2-morphism. That would require specifying vertical and horizontal composition of comparisons and verifying interchange and coherence. A typed equivalence relation can be viewed as a *thin groupoid* on each $P(f)$ (one reversible comparison arrow for each related pair), but doing so loses distinctions between *different derivations of the comparison itself*. It also does not automatically produce the intended bicategory of historical events.

**Decision:** Do not claim that a bicategory or higher category has been constructed. First specify exactly which comparisons should be retained as proof objects, and whether equality of comparison proofs matters. A strict 2-categorical construction may become appropriate, but is not forced by the current problem.

### 33.30 Archive design --- raw records versus derived views {#section-33-30}

Maintain distinct immutable identifiers for:

- **Event:** occurrence of a transformation, including timestamp/order or partial order when known.
- **Arrow:** underlying $C$-morphism, with typed source and target.
- **Proof:** derivation tree, its judgment, and parent proof references.
- **Comparison:** explicit evidence for $p\approx _{\mathrm{str}} q$, with the rule applications and provenance.
- **View:** a computed equivalence class or evaluated arrow, never the only copy of the underlying data.

For an event path $\gamma$, keep both the literal event-edge sequence and the raw derived proof term. A comparison of two proof terms does **not** imply equality of event paths; conversely, a single event may be supported by more than one proof.

An archive integrity test should verify that every referenced parent ID exists, that every proof node type-checks, that every claimed base certificate has verified inverse equations, and that every comparison derivation uses permitted rules. Authenticity of origin remains a separate provenance question.

### 33.31 Relationship to the founding Persistence Problem {#section-33-31}

The Atlas can now separate four notions:

1.  **Endpoint equivalence:** $F(X)\cong F(Y)$.
2.  **Certified preservation:** a proof term for $\operatorname{Cert}_F(f)$.
3.  **Proof comparison:** a validated relation $p\approx _{\mathrm{str}} q$ between certificates of the same arrow.
4.  **Historical continuity:** an actual recorded event path in $\operatorname{Path}(G)$.

No one of these notions should silently substitute for another. In particular, proof equivalence is not historical equivalence. This maintains the original goal: to understand what survives transformation without erasing how we know it survived or how the transformation occurred.

### 33.32 Scope of the proof quotient {#section-33-32}

The construction assumes ordinary categories and exact, verified inverse certificates. It does not establish a calculus for incomplete proofs, empirical measurements, probabilistic transformations, or preservation only of selected subfeatures. The word-model counterexample separates base tokens under the least structural congruence; additional justified equations can identify them. Semantic proof equivalences beyond reassociation and units require their own specification, and comparison certificates require a chosen checker. The construction does not itself provide that implementation.

## 33.33 State recovery and missing information {#section-33-33}

[]{#section-174-5}

Given a linear information channel $A:V\to W$ and a retained record $S:V\to R$, under exactly which conditions can an original input be recovered from its output and record? Distinguish (i) recoverability from the output, (ii) recoverability from output plus record, and (iii) preservation of a selected feature. These are properties of specified maps and a specified input domain, not claims about physical information conservation.

### 33.34 Definitions {#section-33-34}

Fix finite-dimensional vector spaces over a field $k$. Let $A:V\to W$ be linear. The observed output is $y=A(x)$. Let $S:V\to R$ be a linear auxiliary record, with $s=S(x)$. The joint observation is the linear map

$J=(A,S):V\to W\oplus R$, $J(x)=(A(x),S(x))$.

**Exact recovery on V** means there exists a function $D:\operatorname{im}(J)\to V$ with $D(J(x))=x$ for every $x\in V$. A linear decoder exists if and only if the joint map is injective. No computational efficiency, noise robustness, or preservation of historical events follows from this definition.

For a feature $L:V\to U$, **feature recovery** means there exists $d:\operatorname{im}(J)\to U$ with $d(J(x))=L(x)$ for all $x$. In the linear setting, a linear such $d$ can be chosen exactly when $\operatorname{ker}(J)\subseteq \operatorname{ker}(L)$.

### 33.35 Proposition A10A --- Kernel criterion for exact recovery {#section-33-35}

For linear $A:V\to W$ and $S:V\to R$, the following are equivalent:

1.  Every input $x\in V$ is uniquely recoverable from $(A(x),S(x))$.
2.  $J=(A,S)$ is injective.
3.  $\operatorname{ker}(A)\cap \operatorname{ker}(S)=\{0\}$.
4.  There exists a linear left inverse $D:W\oplus R\to V$ of $J$ (a choice of extension from $\operatorname{im}(J)$ to $W\oplus R$).

**Proof.** (1)⇔(2): a decoder is well-defined on $\operatorname{im}(J)$ exactly when equal observations imply equal inputs. (2)⇔(3): $\operatorname{ker}(J)={v:A(v)=0\ \text\{and\}\ S(v)=0}=\operatorname{ker}(A)\cap \operatorname{ker}(S)$. (2)⇒(4): $J$ identifies $V$ with its image; invert there and extend linearly using a complementary subspace of $\operatorname{im}(J)$ in $W\oplus R$. (4)⇒(2) follows by applying $D$ to equal outputs. ∎

**Corollary A10A1 (minimal auxiliary rank).** If $\operatorname{dim}(V)=n$ and $\operatorname{rank}(A)=r$, any auxiliary $S$ enabling exact recovery satisfies $\operatorname{rank}(S)\ge n-r$. Conversely, there exists $S:V\to k^{n-r}$ of rank $n-r$ that enables exact recovery. **Proof.** Restrict $S$ to $\operatorname{ker}(A)$, of dimension $n-r$: it must be injective, forcing the lower bound. Choose a direct sum decomposition $V=\operatorname{ker}(A)\oplus U$ and let $S$ record coordinates of the kernel component; then the kernel intersection is zero. ∎

This is a dimension/rank result, not an entropy bound and not a guarantee of practical compressibility.

### 33.36 Proposition A10B --- Feature recoverability {#section-33-36}

Let $L:V\to U$ be linear. A function $d:\operatorname{im}(J)\to U$ with $L=d\circ J$ exists if and only if $\operatorname{ker}(J)\subseteq \operatorname{ker}(L)$. When it exists, $d$ can be chosen linear.

**Proof.** If $J(v)=0$, then $L(v)=d(J(v))-d(J(0))=0$, using $L(0)=0$ and the factorization. Conversely, if $\operatorname{ker}(J)\subseteq \operatorname{ker}(L)$, define $d(J(v))=L(v)$. If $J(v)=J(w)$, then $v-w\in \operatorname{ker}(J)\subseteq \operatorname{ker}(L)$, so this is well-defined. Linearity follows directly. ∎

Thus total-state loss and feature loss must not be conflated. A noninjective channel can preserve/recover a selected feature exactly.

### 33.37 Explicit example and counterexample {#section-33-37}

Take $V=k^{2}$, $W=k$, $A(x,y)=x$. Then $\operatorname{ker}(A)=\{(0,y)\}$ and output-only recovery of $(x,y)$ is impossible. Set $S(x,y)=y$. Then $J(x,y)=(x,y)$ is invertible and exact recovery succeeds. By contrast, $S'(x,y)=2x$ (over a field of characteristic not two) retains no information about the missing $y$, and $\operatorname{ker}(A)\cap \operatorname{ker}(S')=\operatorname{ker}(A)\ne \{0\}$. The same principle works in characteristic two with $S'(x,y)=x$.

For feature $L(x,y)=x$, output-only recovery succeeds even though full input recovery fails. For feature $L'(x,y)=y$, output-only recovery fails.

**Historical distinction:** Even exact reconstruction of an input vector does not reconstruct a unique event history producing that vector. Histories may evaluate to identical channels or identical observations. Event provenance must be supplied separately.

### 33.38 Relationship to earlier Atlas notes {#section-33-38}

- the developments from "structural identity and historical continuity" to "persistence and restoration": endpoint equivalence does not entail historical continuity. The kernel criterion concerns state recovery, not identity of histories.
- the developments from "preservation evidence" to "proof congruence without erasing histories": preservation certificates concern induced morphisms and their proofs. Auxiliary record $S$ may be evidence of state reconstruction but is not automatically a proof certificate for admissibility or for historical identity.
- the section "certified paths and their evaluation": two paths can evaluate to the same $A$ while remaining distinct in $\operatorname{Path}(G)$. Even $J$ injective on input states does not make path evaluation faithful.

### 33.39 A constructive complement for the lost coordinates {#section-33-39}

For finite-dimensional $A:V\to W$, choose a linear right inverse $C:\operatorname{im}A\to V$ of the restricted surjection and set $K=I-CA$. Then $AK=0$, $K$ fixes $\ker A$, and

$$K^2=I-2CA+CACA=I-CA=K, \tag{33.19}$$

because $AC$ is the identity on $\operatorname{im}A$. Hence $\operatorname{im}K=\ker A$. The maps

$$Jv=(Av,Kv),\qquad D(y,k)=Cy+k,\qquad (y,k)\in\operatorname{im}A\oplus\ker A \tag{33.20}$$

are inverse. Indeed $D(Jv)=CAv+Kv=v$, while $A(Cy+k)=y$ and $K(Cy+k)=k$. This exhibits the missing-information channel explicitly. The chosen complement need not be orthogonal, canonical, or stable against noise; exact invertibility of the combined record establishes none of those stronger properties.

### 33.40 Further recovery questions {#section-33-40}

For nonlinear and partial maps the natural replacement for a kernel test is a criterion on fibers restricted to the admissible domain. For path records one must determine both which equivalence of histories is targeted and whether sufficient records compose. In noisy settings, injectivity alone gives no robust reconstruction theorem: stability and error correction require additional norms, metrics, and error assumptions. A decorated occurrence from another framework is not automatically a morphism in this one; its types, composition, and preservation evidence must first be supplied.

## 33.41 Exact recovery of histories {#section-33-41}

[]{#section-174-4}

### 33.42 Observation and recovery target {#section-33-42}

Given a recorded sequence of admissible transformations, when do available observations and provenance determine the sequence, rather than only its endpoints or composite map?

Let $G$ be a directed multigraph. Let $P = \operatorname{Mor}(\operatorname{Path}(G))$ denote the set of finite directed paths, including empty paths, with source and target. A history domain $H \subseteq  P$ specifies which paths are admissible for the experiment. For reconstruction, either fix source/target or include them in the observation; otherwise paths with different types can be spuriously conflated.

Let $O:H\to Y$ be an observation map, such as $O(\gamma )=(s(\gamma ),t(\gamma ),E(\gamma ))$ for the evaluation functor $E:\operatorname{Path}(G)\to W_F$ of the section "certified paths and their evaluation". Let $S:H\to R$ be a retained provenance record. Define joint evidence $J=(O,S):H\to Y\times R$. Let $\sim$ be an equivalence relation on $H$, chosen **before** evaluating recovery. Examples: literal equality of edge sequences; equality up to specified path-rewriting rules; equality of evaluated morphisms. These express different recovery requirements.

A decoder for histories modulo $\sim$ is a function $D:J(H)\to H/\sim$ satisfying $D(J(\gamma ))=[\gamma ]$ for every $\gamma \in H$. The domain is the *attainable evidence* $J(H)$, not all of $Y\times R$.

### 33.43 The historical recoverability theorem {#section-33-43}

**Proposition A11A (exact recovery modulo an equivalence).** Such a decoder exists if and only if

$J(\gamma )=J(\eta ) \Rightarrow  \gamma \sim \eta$ for all $\gamma ,\eta \in H$.

**Proof (necessity).** If $J(\gamma )=J(\eta )$, applying $D$ gives $[\gamma ]=D(J(\gamma ))=D(J(\eta ))=[\eta ]$; hence $\gamma \sim \eta$.

**Proof (sufficiency).** For $z\in J(H)$, choose any $\gamma \in H$ with $J(\gamma )=z$ and define $D(z)=[\gamma ]$. The hypothesis ensures that any other choice $\eta$ with the same $z$ has $[\eta ]=[\gamma ]$. Thus $D$ is well-defined and satisfies the decoding equation. QED.

**Equivalent fiber formulation:** Every nonempty fiber $J^{-1}(z)$ lies inside one $\sim$-equivalence class. This is a set-theoretic criterion, not a claim of a practical decoding algorithm. If $\sim$ is equality, $J$ must be injective. If $\sim$ identifies paths by their composite, $O=E$ alone already suffices; this illustrates why the recovery target must be fixed first.

### 33.44 Explicit counterexample: endpoints and composites do not recover history {#section-33-44}

Take a one-object category whose endomorphisms are the additive monoid $(\mathbb{N} ,+)$; its identity is $0$. Form a directed multigraph with one vertex $*$ and two distinct loop edges $a$ and $b$, evaluated as $E(a)=1$ and $E(b)=2$. Let $\gamma =(a,a)$ and $\eta =(b)$. Both begin and end at $*$, and $E(\gamma )=1+1=2=E(\eta )$, but the edge sequences differ. Thus the endpoint/composite observation $O(\rho )=(s(\rho ),t(\rho ),E(\rho ))$ fails to recover literal histories. A provenance record recording the ordered edge sequence distinguishes them. This example demonstrates information loss in evaluation, not physical irreversibility.

A smaller distinction: a map may be injective on state values while the history evaluation is noninjective; recovering a state does not imply recovering its derivation.

### 33.45 Relation to the linear recoverability theorem {#section-33-45}

The section "state recovery and missing information" studies a *linear state channel* $A:V\to W$ with linear side record $S:V\to R$. Its condition $\operatorname{ker}(A)\cap \operatorname{ker}(S)=\{0\}$ means the joint linear map $(A,S)$ is injective, yielding exact state reconstruction. the section "exact recovery of histories" replaces the vector-space domain by the set of histories $H$, and permits recovery modulo $\sim$. There is no general kernel on arbitrary path sets. The common principle is that joint evidence must distinguish every pair of inequivalent targets; the linear kernel test is a special case when the target equivalence is equality and the joint map is linear.

### 33.46 Provenance capacity and composition cautions {#section-33-46}

For finite $H$, if there are $m$ equivalence classes that cannot already be distinguished by $O$, side records must distinguish the inequivalent histories within each observation fiber. In particular, if an observation fiber contains $k$ pairwise inequivalent histories, the record alphabet must offer at least $k$ distinct values on that fiber. This is a counting lower bound; it does not imply optimal coding or computational feasibility. For countably or uncountably infinite sets, cardinality and regularity constraints must be treated separately.

A certificate proving that a composite map preserves an invariant is not automatically a certificate of the exact path that occurred. Likewise, concatenating two locally sufficient records does not automatically yield a globally sufficient record if boundaries, ordering, edge identities, or the equivalence relation are omitted. One must specify a compositional encoding and prove that the resulting $J$ satisfies Proposition A11A.

### 33.47 Comparison to Vera's prior corpus {#section-33-47}

Vera Book 09's continuity-recovery discussions distinguish recovering output content from recovering the justification and provenance of that output. Proposition A11A gives a typed, explicit necessary-and-sufficient criterion for the latter task, *relative to a specified history space, evidence map, and equivalence relation*. It does not establish the correctness or completeness of the nine-book corpus, nor claim that Book 09 already proves this precise statement. The archived books remain separate primary sources.

### 33.48 Limitations and next experiment {#section-33-48}

- Exact distinguishability is weaker than **stable** reconstruction under noise.
- Existence of a set-theoretic decoder is weaker than **computable** reconstruction.
- A historical record can be false or forged; this theorem assumes its recorded values, not its authenticity. Certificate validity and evidence provenance require separate verification.
- The equivalence relation may collapse genuinely different histories if chosen too coarsely; the theorem does not select the appropriate identity criterion.
- Branching and partially ordered histories need event-structure or trace models; treating every history as a linear edge sequence may be inadequate.

**Question.** Determine compositional side-record conditions for path concatenation and for branching/merging histories.

**Question.** Derive stable/noisy recoverability criteria and quantitative record lower bounds under an explicit error model.

**Question.** Formalize authenticity of witness provenance independently of the truth of certified propositions.

## 33.49 Compositional history records {#section-33-49}

Determine when separately recorded transformation histories can be concatenated while retaining exact recoverability. Distinguish a lossless representation of *paths* from recovery of *causal event structures*. Results below concern finite directed paths in a directed multigraph; no result about branching histories is inferred from them.

### 33.50 Typed path records {#section-33-50}

Let $G=(V,E,s,t)$ be a directed multigraph, with source and target maps $s,t:E\to V$. A path $\gamma$ of length $n$ consists of a start vertex $v_{0}$ and an ordered word $(e_{1},\ldots ,e_{n})$ with $s(e_{1})=v_{0}$ and $t(e_{i})=s(e_{i+1})$. The empty path $\operatorname{id}_v$ is allowed at each vertex $v$. Parallel edges are distinct members of $E$, even if they share endpoints or evaluate to the same underlying transformation.

Assume an injective edge-token map $\tau :E\to \Sigma$ into an alphabet $\Sigma$. Define the **typed history record**

$$R(\gamma )=(v_{0}; \tau (e_{1}),\ldots ,\tau (e_{n})). \tag{33.21}$$

The record is valid only if the decoded edges form a path beginning at $v_{0}$. Its target is obtained by following the edges; alternatively it can be included as a checked redundant field. Tokens must be unambiguously delimited; concatenating arbitrary byte strings without framing is not sufficient. Empty paths at different vertices are distinguished by $v_{0}$.

For paths $\gamma :v\to w$ and $\eta :w\to z$, use chronological concatenation $\gamma \cdot \eta$ (first $\gamma$, then $\eta$). Then

$R(\gamma \cdot \eta )=(v; \operatorname{word}(R(\gamma )) \mathbin{\Vert} \operatorname{word}(R(\eta )))$,

provided the computed target of $\gamma$ equals the recorded start of $\eta$. This is a *partial*, typed composition; it is undefined when endpoints mismatch. In category notation, $\eta \circ \gamma =\gamma \cdot \eta$.

### 33.51 Proposition A12A --- Lossless compositional encoding {#section-33-51}

**Statement.** With injective edge tokens, explicit framing, and the initial vertex, $R$ is injective on the set of all finite paths of $G$. It preserves typed concatenation and empty paths, and therefore defines a faithful representation of the free path category into a category of typed token words.

**Proof.** Suppose $R(\gamma )=R(\eta )$. Equality of the first field gives the same initial vertex. Equality of the framed token sequences gives equal lengths and equal tokens position by position. Injectivity of $\tau$ gives the same edges at every position. Therefore $\gamma =\eta$. For composable paths, concatenating the edge lists yields exactly the edge list of their composite, with a matching intermediate vertex, so the stated composition identity holds. The empty word at $v$ represents $\operatorname{id}_v$ and is a two-sided identity for typed concatenation. Word concatenation is associative; hence the representation respects the free-category laws. QED.

**Classification.** Standard fact about free categories and lossless sequence encoding, applied here as an Atlas design baseline; not claimed as a new mathematical discovery.

### 33.52 Proposition A12B --- Recoverability after quotienting histories {#section-33-52}

Let $\sim$ be an equivalence relation on paths. A record $J$ permits exact recovery *up to* $\sim$ if and only if $J(\gamma )=J(\eta )$ implies $\gamma \sim \eta$ (Proposition A11A). If $\sim$ is also compatible with composition of composable paths, it is a **category congruence** and supports a quotient category. Without this compatibility, identifying paths may make composition ill-defined.

For example, quotienting by the same **composite transformation** is a congruence when the evaluation is a functor and paths are compared only with the same source and target: equality of evaluations is preserved under composition. This quotient intentionally forgets distinct histories, so it cannot replace the raw path archive.

### 33.53 Counterexamples and failure conditions {#section-33-53}

**Unordered event bag.** Take one vertex $v$ with two distinct self-loops $a,b$. Paths $ab$ and $ba$ are different, but their multisets of edge labels are identical. A bag-of-events record is not injective on paths.

**Endpoint-only record.** With the same graph, $a$, $b$, $ab$, and $ba$ all start and end at $v$. Endpoint observations do not recover the path.

**Ambiguous serialization.** If two distinct edge identifiers are encoded without unique framing, token strings such as $1|23$ and $12|3$ may both become $123$. Unique edge identities alone do not guarantee a uniquely decodable byte representation.

**Unverified boundary.** Records of $\gamma :v\to w$ and $\eta :u\to z$ cannot be concatenated into an admissible history unless $w=u$; silently dropping this check fabricates paths.

**False provenance.** Injective encoding proves recoverability *of the encoded claim*, not that the claimed events actually occurred. Authenticity, trustworthy timestamps, and certificate validation remain separate obligations.

### 33.54 Beyond linear histories: branching and concurrency {#section-33-54}

A branching history may be a directed acyclic event graph or a partially ordered set of events. A single total-order word can impose an order on independent events that the evidence does not justify. Two linear extensions of the same partial order can differ as words without differing as causal histories. Conversely, collapsing to an unordered set can erase genuine causal constraints.

Candidate next framework: a finite event structure $(E,\le ,\lambda )$ with causal partial order $\le$ and event labels $\lambda$, together with a declared equivalence under label-preserving order isomorphism. Investigate trace monoids for commuting independent events, but only after explicitly defining independence and conflict. An event identifier, dependency relation, and authenticity record should remain independently inspectable.

### 33.55 Relation between the mathematical layers {#section-33-55}

- the section "certified paths and their evaluation": The free path category retains distinct paths even if evaluation into $W_F$ identifies their composites.
- the developments from "derivation trees and certificate composition" to "proof congruence without erasing histories": Proof certificates and proof equivalences are not replaced by edge identifiers; edges may reference separately preserved proof objects.
- the section "state recovery and missing information": Linear recoverability concerns injectivity of $(A,S)$ on *states*; this construction concerns injectivity of a path record on *histories*.
- the section "exact recovery of histories": Proposition A11A supplies the general decoder criterion; Proposition A12A gives one concrete construction satisfying it for exact paths.
- Vera Books 01, 06, and 09: provenance, dependency, and continuity-recovery themes are relevant source context, but no theorem is attributed to them here without a corresponding source-level proof audit.
- Rainbow Road: corridor/portal distinctions are possible comparative material, not assumed to instantiate the graph $G$ or its proof obligations.

## 33.56 Causal histories and independent orderings {#section-33-56}

[]{#section-174-6}

The section "compositional history records" gives an injective encoding of a finite path by its initial vertex and ordered edge identifiers. This is sufficient for exact sequential path recovery, but it imposes a total sequence on events. A total recording order is not generally a causal order: independently occurring events may be serialized in several ways. the section "causal histories and independent orderings" therefore distinguishes (i) the recorded order of occurrence or ingestion, (ii) the modeled causal prerequisite relation, and (iii) the observed mathematical transformations or outputs. These must not be identified without evidence.

### 33.57 Finite causal histories {#section-33-57}

Let E be a finite set of **event occurrences**, each with a unique identifier; repeated invocations of the same operation count as distinct occurrences. Let $\le$ be a reflexive, antisymmetric, transitive relation on E. The pair $H=(E,\le)$ is a finite partially ordered causal history. Write $e<f$ for $e\le f$ and $e\ne f$. The order is interpreted as *recorded or justified causal precedence*, not necessarily a complete account of physical causation. Distinct events e,f are incomparable, written $e\parallel f$, if neither $e\le f$ nor $f\le e$. Incomparability does not imply stochastic independence or that the two transformations commute.

An **execution serialization** (linear extension) is a listing $(e_1,\ldots,e_n)$ of all events in which $e<f$ implies e appears before f. A finite poset always has a linear extension (successively choose a minimal remaining element). A chronology log may store a particular serialization; the poset records only enforced precedence. Different serializations are not automatically the same actual execution trace.

Example: $E=\{a,b,c\}$, with only $a<b$ as nontrivial strict constraint. Valid serializations include abc, acb, cab. The observation c is incomparable with a and b. A log recording abc is not the same byte record as one recording cab; both can represent the same abstract poset.

### 33.58 Proposition A13A --- Adjacent-swap connectivity of linear extensions {#section-33-58}

**Statement.** Any two linear extensions of a finite poset $(E,\le)$ are related by a finite sequence of swaps of adjacent incomparable elements; every intermediate ordering is also a linear extension.

**Proof.** Let $L=(e_1,\ldots,e_n)$ and $M=(m_1,\ldots,m_n)$ be linear extensions. Find $m_1$ in L and move it leftward by adjacent swaps until it occupies the first position. Every element passed lies before $m_1$ in L but after $m_1$ in M. If such an element x satisfied $x<m_1$, M would violate the partial order; if $m_1<x$, L would violate it. Thus $x\parallel m_1$, so each swap is permitted. Remove $m_1$ and repeat on the induced poset of remaining elements, using induction on n. This produces M. Swapping adjacent incomparable elements cannot reverse any required precedence relation, so all intermediate listings remain linear extensions. QED.

**Scope.** This is a standard finite-poset result, not a newly discovered theorem. It gives a precise equivalence on *serializations of a fixed event poset*, not an assertion that every possible concurrent execution has the same effects.

### 33.59 Trace theory and an important restriction {#section-33-59}

For an alphabet $\Sigma$ of operation labels and a symmetric, irreflexive independence relation $I\subseteq\Sigma\times\Sigma$, the associated trace congruence on words is generated by $ab\sim ba$ whenever $(a,b)\in I$. Its quotient is a partially commutative (trace) monoid. This formalism can model reorderings when the declared independence is sound. But **poset incomparability by itself does not certify that operation labels commute semantically**. Two incomparable events might write the same mutable state, or the causal record may be incomplete. Hence the Atlas must store separate evidence of independence/commutation before identifying executable transformations by trace equivalence. The adjacent-swap theorem concerns abstract poset linear extensions and does not assert semantic confluence.

Counterexample: two operations on an integer state, $a(x)=x+1$ and $b(x)=2x$, are incomparable in a poset with no edge. Yet $b(a(0))=2$ whereas $a(b(0))=1$. The serializations ab and ba share the same empty causal constraints but have different effects. The model must not equate their output behavior without additional assumptions.

### 33.60 A lossless causal record {#section-33-60}

Define a causal record C(H) consisting of (1) the finite set of unique event IDs, (2) a stable per-event label or payload reference, and (3) the directed covering relation (Hasse edges) of the finite poset. The reflexive transitive closure of the covering relation uniquely recovers $\le$. Thus, given unique IDs and an unambiguous encoding, C is injective on **ID-preserving labeled finite posets**.

**Proposition A13B.** Two such causal records with the same event IDs, matching event labels/payload references, and the same covering edges encode the same labeled poset. **Proof:** their reflexive transitive closures agree; with identical vertex sets and labels, the reconstructed structures agree. QED.

**Qualification:** For posets considered only up to relabeling/isomorphism, a canonical encoding or isomorphism test is additionally required. A causal record need not preserve the actual observed ingestion/serialization order unless that order is stored separately. Hashes alone do not prove event authenticity or causal truth.

### 33.61 Merge criterion for compatible causal constraints {#section-33-61}

Let $H_A=(E_A,\le_A)$ and $H_B=(E_B,\le_B)$ be finite posets with event identifiers in a common namespace. For shared IDs, require matching identity/payload semantics; otherwise the records have an identity conflict and must not be merged as though the occurrences were the same. Let $E=E_A\cup E_B$. Form a directed graph D on E containing every strict precedence pair from both histories (equivalently, it suffices to include their covering edges). Define the proposed merged order as the reflexive transitive closure of D.

**Proposition A13C --- Merge admissibility.** Assuming shared event IDs refer to the same occurrences with compatible metadata, the proposed closure is a partial order if and only if D has no directed cycle. **Proof:** The closure is reflexive and transitive by construction. If D has a directed cycle through distinct vertices, the closure contains $x\le y$ and $y\le x$ for some $x\ne y$, violating antisymmetry. Conversely, if the closure violates antisymmetry, there exist paths $x\to\cdots\to y$ and $y\to\cdots\to x$ with $x\ne y$, yielding a directed cycle in D. QED.

**Example (conflict):** $H_A$ requires $a<b$; $H_B$ requires $b<a$ for distinct a,b. The union is cyclic, so no partial-order merge respecting both constraints exists. **Example (compatible):** $H_A$ requires $a<b$; $H_B$ requires $a<c$. Their merge requires $a<b$ and $a<c$ but leaves b,c incomparable.

**Limits:** Acyclicity is only structural compatibility, not proof that the union is historically accurate. Additional checks are needed for source authentication, contradictory event contents, time intervals, missing events, and domain-specific feasibility. A merge can be a valid poset yet contain causal edges not justified by evidence.

### 33.62 Relation to Atlas identity and witnesses {#section-33-62}

Structural equivalence of final states, equality of evaluated transformations, equality of event occurrence sets, equivalence of causal posets, and equality of raw provenance logs are five distinct relations. None should be silently substituted for another. The Atlas may retain a specific recorded serialization L, a poset H, a transformation evaluation E(L) when defined, and supporting witnesses separately. If transformations are not semantically independent, the evaluation can depend on the selected linear extension; one must not define an unambiguous evaluation E(H) without demonstrating invariance across all permitted extensions or choosing a specific execution.

A causal witness should state the edge or dependency it supports and reference its evidence. The existence of a directed path in a recorded dependency graph is evidence of a *modeled* causal relation, not a standalone proof of real-world causation. This is a continuation of the developments from "preservation evidence" to "proof congruence without erasing histories"'s separation of mathematical truth, certificates, and provenance.

### 33.63 Open research questions and counterexample program {#section-33-63}

1.  Specify conditions (e.g. pairwise commutation of applicable independent operations, with compatible domains) under which all linear extensions of a poset have the same composite effect.
2.  Develop proof-relevant causal witnesses that certify precedence or independence without collapsing distinct records.
3.  Analyze partial histories with missing events and determine when causal reconstruction is unique up to isomorphism.
4.  Define a provenance-preserving merge of compatible histories that retains both source records, not just their union closure.
5.  Investigate branching and merging histories with conflicting payloads, cycles, uncertain edges, and replay attacks; distinguish mathematical admissibility from authenticity.

### 33.64 Further mathematical questions {#section-33-64}

**Question.** Determine necessary/sufficient hypotheses for execution-result independence of linear extension in the Atlas's typed transformation setting.

**Question.** Construct a proof-relevant causal witness calculus and composition law for branching diagrams.

**Question.** Develop lossless provenance-aware merge and recovery criteria for incomplete, conflicting, or adversarial causal records.

## 33.65 Path-independent evaluation {#section-33-65}

Determine sufficient conditions under which every permissible serialization of a finite causal history yields the same evaluated transformation, while keeping the raw serialized executions and their provenance distinct. Do not conflate (a) causal incomparability, (b) operator commutativity, (c) local confluence, (d) global confluence, (e) equal endpoints on one input, or (f) equality of operators on every input.

### 33.66 A common-space model {#section-33-66}

Let $P=(E,\le)$ be a finite event poset. Let S be a set. Each occurrence $e\in E$ is assigned a **total** map $T_e:S\to S$. For a linear extension $L=(e_1,\ldots,e_n)$, define

$$\operatorname{Eval}(L)=T_{e_n}\circ\cdots\circ T_{e_1}:S\to S. \tag{33.22}$$

The event occurrence identifiers, the selected linear extension, and the maps are distinct parts of the record. In particular, two serializations may have equal Eval values without being the same historical sequence.

**Definition (local swap coherence).** For each incomparable pair $e\parallel f$, require $T_e\circ T_f=T_f\circ T_e$ as functions $S\to S$. This is a sufficient condition, not a necessary condition for equality of all full serializations; surrounding operations can mask noncommutativity.

### 33.67 Proposition A14A --- Path-independent evaluation of a finite poset {#section-33-67}

**Statement.** If P is finite and every pair of incomparable events has commuting total maps on S, then $\operatorname{Eval}(L)=\operatorname{Eval}(L\prime)$ for any two linear extensions L,L' of P.

**Proof.** The adjacent-swap theorem for finite posets says that any two linear extensions can be connected by finitely many swaps of adjacent incomparable elements. A swap of adjacent $e,f$ replaces a factor $T_f\circ T_e$ by $T_e\circ T_f$ in the composite. The assumed equality of these factors leaves the full composite unchanged by associativity of function composition. Induction over the swaps proves $\operatorname{Eval}(L)=\operatorname{Eval}(L\prime)$. QED.

**Consequence.** Under these assumptions $\operatorname{Eval}(P)$ is well-defined independently of the selected linear extension. The provenance archive must nevertheless retain the actual L; the theorem does not identify the records as historical occurrences.

**Qualification.** Equality of transformations for all linear extensions is weaker than pairwise commutation in general. Example: let $S=\{0,1\}$; a,b be noncommuting endomorphisms and c the constant-zero map, with c required after both a,b. Then every complete execution has constant-zero composite regardless of the order of a,b, even though a,b need not commute. Choose $a(x)=1-x$, $b(x)=0$, $c(x)=0$; $a\circ b$ is constant $1$ while $b\circ a$ is constant $0$.

### 33.68 Proposition A14B --- Causal incomparability does not imply commutativity {#section-33-68}

Let $S=\{0,1\}$, let $a(x)=1-x$ and $b(x)=0$. Treat a,b as incomparable events. Then $(b\circ a)(x)=0$, whereas $(a\circ b)(x)=1$. Both serializations are permitted by the poset, but they give different outputs on every input. Therefore a causal poset alone does not determine an unambiguous execution result.

This example is a counterexample to treating 'no recorded causal precedence' as 'operations commute'.

### 33.69 Typed and partial transformations: a stronger obligation {#section-33-69}

The common-space/total-map hypothesis is intentionally restrictive. For partial transformations $a,b:S\rightharpoonup S$, a local swap is sound only where both orders are defined and agree. In particular, if the Atlas requires interchangeable execution on a reachable domain $D\subseteq S$, then for each $s\in D$ at the swap point it must establish:

1.  $a(s)$ and $b(s)$ are defined;
2.  $b(a(s))$ and $a(b(s))$ are defined;
3.  $b(a(s))=a(b(s))$;
4.  subsequent suffix operations remain defined (automatically ensured by identical post-swap states and deterministic suffix maps).

For typed morphisms between distinct objects, the required square is

$$X\xrightarrow{a}X_a\xrightarrow{b_a}Y,\qquad X\xrightarrow{b}X_b\xrightarrow{a_b}Y. \tag{33.23}$$

with $b_a\circ a=a_b\circ b$. The square must be well-typed, and the maps on opposite sides need not be the same arrow. Establishing a family of such squares, compatible with the relevant reachable states and event dependencies, is a candidate coherence discipline; it is not supplied by a bare event poset.

### 33.70 Confluence is not the same as commuting squares {#section-33-70}

For a rewriting relation $\to$ on states, **local confluence** means whenever $x\to y$ and $x\to z$, there is a state $w$ with $y\to^*w$ and $z\to^*w$. **Confluence** means whenever $x\to^*y$ and $x\to^*z$, such a $w$ exists. A commuting diamond of one-step functions gives an especially strong local agreement in a deterministic diagram; general confluence only requires eventual joinability, not equality of intermediate or terminal states at a fixed number of steps.

**Established theorem (Newman's lemma).** A terminating and locally confluent abstract rewriting system is confluent. Termination is essential to this implication in general. This theorem can guide future Atlas certificates but is not proven here as an original result.

**Example distinguishing equal results from equal histories.** Two event labels a,b may be different occurrences and yet satisfy $T_a=T_b=\mathrm{id}_S$. Their one-edge paths differ in the free path category but evaluate to the same identity function. The evaluation functor need not be faithful, as in the section "certified paths and their evaluation".

### 33.71 Proof and provenance requirements {#section-33-71}

A **coherence certificate** for a pair of incomparable event occurrences should identify (i) the two occurrences, (ii) their source/target typing and admissible execution domain, (iii) the square or equality being certified, (iv) the proof/certificate object, and (v) its provenance. An unverified claim of commutation is not a certificate. The Atlas must not silently replace the original linearization with an equivalence class; equivalence is an additional derived view.

For the common-space model, a global certificate can consist of $P$, the maps $T_e$, and valid pairwise commutation certificates for all incomparable pairs. Proposition A14A then yields a composite-equality certificate for any two linear extensions. Such a certificate proves operator equality, not that the two execution histories were the same occurrence.

### 33.72 Further mathematical questions {#section-33-72}

**Question.** Build a compositional, proof-relevant calculus for well-typed commuting squares with explicit domains of applicability.

**Question.** Determine conditions for coherence of certificates across distinct adjacent-swap derivations, without quotienting away raw proofs.

**Question.** Extend path-independent evaluation to partial, stochastic, or nondeterministic transformations while specifying the correct equality notion.

The common-space theorem concerns finite event sets and total deterministic maps. Stochastic operators, nondeterministic rewriting, unverified dependencies, infinite event sets, and partial execution under failure require additional models. Recoverability of a history does not imply path-independent evaluation, and path-independent evaluation does not imply recoverability of the history. These logically independent obligations motivate the typed comparison layer.

## 33.73 Typed comparisons and proof coherence {#section-33-73}

### 33.74 Question and type discipline {#section-33-74}

When two typed histories are connected by a certified comparison, and several composites of comparisons have the same boundary, which comparisons should count as equivalent? Retain raw evidence even if a quotient identifies their mathematical values.

Let $G$ be a directed multigraph. Its free category $P(G)$ has vertices as objects and finite directed paths as arrows; the empty path is an identity. A typed diamond has arrows $a:X\to Y$, $b:X\to Z$, $b':Y\to W$, $a':Z\to W$. The two paths $p=b'\circ a$ and $q=a'\circ b$ are parallel. A declared square certificate $\alpha :p\Rightarrow q$ is a *generator* for a comparison, not an automatic proof of equality of evaluated maps.

**Validity obligation.** Supply a semantic functor $E:P(G)\to C$ and an interpretation of certificates. If the target $C$ is an ordinary category and a certificate asserts equality, validation must check $E(p)=E(q)$. Alternatively, a target 2-category can interpret $\alpha$ as a genuine 2-morphism $E(p)\Rightarrow E(q)$; the two interpretations must not be conflated. Typedness alone does not establish commutation.

### 33.75 Free 2-categorical witness syntax {#section-33-75}

Construct a computadic presentation with 0-cells $V(G)$, generating 1-cells $E(G)$, and generating 2-cells $\alpha :p\Rightarrow q$ between parallel paths. Form formal 2-cell expressions using identity 2-cells, vertical composition, and whiskering/horizontal composition whenever boundaries match. Impose the strict 2-category identity, associativity, and interchange axioms. The resulting free strict 2-category $F_{2}(G,\Sigma )$ retains distinct formal derivations unless those axioms force identification. Existence of the free construction is established category theory. If reversibility of swaps is intended, explicitly adjoin inverse 2-cells and their inverse equations; do not assume every certificate is invertible.

A **raw derivation log** is a separate occurrence-indexed tree or DAG recording each application of a generating certificate, the precise boundaries, parent identifiers, and provenance. Evaluation into $F_{2}(G,\Sigma )$ may identify distinct raw derivations by the strict 2-category axioms. Therefore mathematical 2-cell equality and log identity are separate relations.

### 33.76 Three-event coherence test {#section-33-76}

For endomorphisms $a,b,c:S\to S$ (or a sufficiently typed cubical family), the word $abc$ can be transformed into $cba$ by two sequences of adjacent swaps:

$$abc \to  bac \to  bca \to  cba \tag{33.24}$$

$$abc \to  acb \to  cab \to  cba. \tag{33.25}$$

Each step must have a supplied swap 2-cell and matching source/target. These routes are generally **different composite 2-cells** in the free 2-category. Even if their interpreted 1-morphisms are equal, no equality between the two 2-cells follows without further equations. The familiar braid/Yang--Baxter-type coherence equation is a possible additional relation, but it is not automatic. The precise equation must be typed and chosen for the intended semantics; a 2-dimensional square does not alone certify a 3-dimensional cube.

**Counterexample by free syntax:** take generators for the six adjacent swaps in the displayed routes and impose only the strict 2-category axioms. The two three-step vertical composites use distinct generating cells in different orders and need not be equal. They nevertheless share the same source and target 1-paths. Thus endpoint agreement and 1-morphism agreement do not imply proof equivalence.

### 33.77 Soundness of certificate composition {#section-33-77}

**Proposition A15A (standard 2-functorial soundness).** Let $K$ be a strict 2-category and let a map from the generating computad to $K$ assign well-typed objects, 1-morphisms, and 2-morphisms respecting all declared generator boundaries. There exists a unique strict 2-functor $\Phi :F_{2}(G,\Sigma )\to K$ extending that assignment. Every well-formed formal certificate evaluates to a well-typed 2-morphism in $K$.

**Proof sketch.** Define $\Phi$ on generating cells, then recursively on identity, vertical composition, and horizontal composition. The strict 2-category axioms ensure the result is independent of the syntactic parenthesization and respects interchange. This is the universal property of the free strict 2-category. **Limitation:** soundness here means soundness relative to a chosen interpretation of the generators. If a generating certificate is semantically false or unvalidated, formal composition does not repair it.

### 33.78 A concrete commutation validation example {#section-33-78}

For a common state space $S=\mathbb R^{2}$, take $a(x,y)=(x+1,y)$ and $b(x,y)=(x,y+1)$. Then $b\circ a=a\circ b$, verified by direct substitution. The equality can justify a square certificate under equality semantics. By contrast, $u(x)=1-x$ and $v(x)=0$ on $\{0,1\}$ satisfy $v\circ u=0$ and $u\circ v=1$, so a proposed commuting-square certificate would be invalid. These are elementary examples, not new results.

### 33.79 Relation between the mathematical layers {#section-33-79}

- the section "exact recovery of histories": observations and auxiliary records determine which histories are recoverable.
- the section "compositional history records": ordered edge identifiers give lossless path serialization.
- the section "causal histories and independent orderings": causal posets permit multiple linear extensions without asserting commutation.
- the section "path-independent evaluation": commuting transformations yield path-independent *evaluation* under its stated assumptions.
- the section "typed comparisons and proof coherence": 2-cells preserve *comparisons of paths*; distinct proofs of the same comparison remain distinguishable in raw provenance. Coherence is additional structure, not a consequence of path independence.

### 33.80 Open problems {#section-33-80}

**Question.** Specify a minimal machine-checkable certificate format for typed squares and their semantics.

**Question.** Determine which coherence equations should be imposed for independent events, and under which independence/typing assumptions.

**Question.** Determine when quotienting proofs preserves all recovery-relevant provenance; construct a counterexample if it does not.

**Question.** Extend the construction to partial transformations and branching causal diagrams without assuming global endomorphisms.

## 33.81 The boundary of coherence {#section-33-81}

The Atlas retains three separate layers: (1) a typed history/path category, (2) a proof-relevant comparison layer of 2-cells, and (3) an immutable occurrence-level provenance archive. the developments from "causal histories and independent orderings" to "path-independent evaluation" show that causal incomparability alone does not establish commuting transformations. the section "typed comparisons and proof coherence" introduces generating 2-cells between *parallel* paths, with horizontal and vertical composition. the section "the boundary of coherence" asks whether certificates for adjacent swaps force all certificates for a larger reordering to coincide. They do not, absent explicit coherence relations or a semantic theorem proving them.

**Typing discipline:** Words $abc$ below abbreviate composable endomorphism paths at a common object, or appropriately typed paths with matching intermediate objects. In a general typed diagram, swap generators must be whiskered with identity 1-cells and must have matching sources and targets. The endomorphism case is used solely to make the braid boundary legible.

### 33.82 Two three-swap derivations {#section-33-82}

Take three distinguishable transformations a, b, c. From $abc$ to $cba$:

- Route L: $abc \to  bac \to  bca \to  cba$ (swap a/b, then a/c, then b/c).
- Route R: $abc \to  acb \to  cab \to  cba$ (swap b/c, then a/c, then a/b).

Assume certified invertible 2-cells for the displayed adjacent swaps. Their vertical composites (with any necessary whiskering) yield parallel 2-cells $\alpha , \beta  : abc \Rightarrow  cba$. The existence of each 2-cell does not imply $\alpha =\beta$ in a general strict 2-category. The strict 2-category axioms impose associativity, units, and interchange; they do not by themselves impose this three-strand braid relation.

### 33.83 Proposition A16A --- Pairwise certificates do not force braid coherence {#section-33-83}

**Statement.** In the freely presented strict 2-category generated by typed adjacent-swap 2-cells (and formal inverses, if requested), without an imposed braid relation, the existence of pairwise swap certificates does not entail equality of the two three-swap composites.

**Justification.** A free presentation identifies formal 2-cell expressions only by the axioms of strict 2-categories and relations explicitly imposed. The two composites correspond to distinct three-swap pastings. They are not related by a unit/associativity normalization or by interchange of disjoint adjacent swaps: with three strands the two swaps at adjacent positions overlap. The braid relation is therefore additional data, not a consequence of the pairwise generators. This is the familiar distinction between free braid-like presentations and symmetric/commutative evaluation, not a claim of novelty.

**Scope caution.** In particular semantic models, additional structure may *prove* equality of the two composites. For example, if every certificate is interpreted solely as the unique equality proof of two literally equal functions, proof irrelevance can collapse them. That does not establish equality of raw derivation records.

### 33.84 Proposed coherence certificate {#section-33-84}

For each well-typed triple of independently swappable events, introduce a named coherence obligation:

$$YB(a,b,c): \alpha  = \beta. \tag{33.26}$$

The obligation may be discharged by (i) a specified presentation relation, (ii) a proof in a chosen semantic 2-category, or (iii) a machine-checked higher certificate if the formalism supports it. A bare assertion that a,b,c are causally incomparable is insufficient. For non-invertible or partial transformations, the existence and typing of the required comparison cells must be established separately; the Yang--Baxter-shaped equation may not even be expressible.

A proof of the equality belongs to the **mathematical quotient**, while both $\alpha$ and $\beta$ and their individual event/certificate occurrences remain in the **provenance archive**. Quotienting does not authorize deleting the raw derivations.

### 33.85 Proposition A16B --- Soundness of a coherence quotient under a semantic interpretation {#section-33-85}

**Statement.** Let P be a presented strict 2-category, let Q be the quotient by a specified set of parallel 2-cell equations R, and let $M:P \to  D$ be a strict 2-functor into a semantic strict 2-category D. If $M(u)=M(v)$ for every $(u,v)$ in R, then M factors uniquely through the quotient $q:P \to  Q$ as a strict 2-functor $\overline M:Q \to  D$.

**Proof.** The quotient identifies the least congruence generated by R under vertical and horizontal composition and whiskering. Since M preserves these operations and equalizes the generators R, it equalizes their congruence closure. Define $\overline M([u])=M(u)$ on equivalence classes and likewise on unaffected objects and 1-cells. This is well-defined, preserves all strict 2-categorical structure, and satisfies $M=\overline M\circ q$. Uniqueness follows because q is surjective on the presented 2-cell classes. QED.

**Interpretation.** Coherence equations can be safely imposed relative to a chosen semantic interpretation *only after* verifying that interpretation satisfies them. The theorem does not certify the semantics itself or prove that a proposed equation is true.

### 33.86 Counterexample: equal outputs, distinguishable proofs {#section-33-86}

Let a,b,c be commuting endomorphisms of a set S. Then both three-swap histories evaluate to the same endomorphism of S. Nevertheless, in the raw proof syntax, the left route and right route are different lists of generating swaps. Even if a proof-irrelevant semantic interpretation identifies their results, their recorded derivation sequences remain distinct. Thus *same composite function* does not imply *same derivation occurrence*. This is a counterexample to collapsing provenance from extensional equality, not to the extensional equality itself.

### 33.87 A boundary between 2- and 3-dimensional evidence {#section-33-87}

A 2-cell is a comparison between paths (1-cells). An *explicit proof of equality of two 2-cells* may be recorded as a 3-dimensional certificate in a higher-categorical or rewriting presentation. Merely declaring an equation in a quotient instead imposes a relation without preserving a proof of that relation inside the quotient. The Atlas must keep those mechanisms distinct. The research does not yet choose a tricategory, strict 3-category, or type-theoretic identity framework.

### 33.88 Open problems {#section-33-88}

**Question.** Specify a minimal finite typed example with nontrivial semantic 2-cells and a verified braid-coherence failure or success, including full generators and relations.

**Question.** Determine a minimal sufficient coherence presentation for arbitrary finite independent-event posets; separate braid relations from distant-swap interchange and involutivity.

**Question.** Develop a machine-checkable schema for coherence obligations and certificates while retaining raw derivation occurrence IDs.

**Question.** Establish a conservative extension to partial/typed transformations, including domain-of-definition constraints and semantic equality of partial composites.

## 33.89 Three-event coherence {#section-33-89}

Test the separation of (i) evaluated transformation, (ii) syntactic proof derivation, and (iii) a quotient identifying coherent derivations, without erasing raw provenance. This construction instantiates the general architecture of the developments from "causal histories and independent orderings" to "the boundary of coherence" with three independent, typed events.

### 33.90 Event-order graph {#section-33-90}

Let $E=\{a,b,c\}$ with the discrete partial order (no distinct events comparable). Its six linear extensions are

$$abc, acb, bac, bca, cab, cba. \tag{33.27}$$

Let $s_1$ swap positions 1 and 2 and $s_2$ swap positions 2 and 3. Define the *undirected* adjacent-swap graph with these six vertices, connecting permutations that differ by one swap. It is a 6-cycle with six undirected edges (or twelve oriented edges if both directions are included). Each swap is permitted by the discrete event order. These edges are **proof steps comparing serialized histories**, not physical state transitions.

There are exactly two length-three adjacent-swap paths from $abc$ to $cba$:

- P: $abc --s1-\to  bac --s2-\to  bca --s1-\to  cba$ (word $s_1s_2s_1$).
- Q: $abc --s2-\to  acb --s1-\to  cab --s2-\to  cba$ (word $s_2s_1s_2$).

Their words are different. In the symmetric group $S_3$ they induce the same permutation, the reversal of positions. The equality $s_1s_2s_1=s_2s_1s_2$ is the Coxeter braid relation for $S_3$. Treating this equality as an equality of *proof certificates* requires an explicit coherence rule; the endpoint equality alone does not supply that rule.

### 33.91 Finite semantic model {#section-33-91}

Take $S=\{0,1\}^3$. Define $a(x,y,z)=(1-x,y,z)$, $b(x,y,z)=(x,1-y,z)$, $c(x,y,z)=(x,y,1-z)$. Each is a bijective involution, and all commute pairwise. Consequently, all six serializations evaluate to $T(x,y,z)=(1-x,1-y,1-z)$. This can be checked on all eight states and all six orders (48 evaluations).

**Important typing distinction:** The event transformations a,b,c act on S. The swaps $s_1$,$s_2$ act on *words of event labels*, not on S. They relate histories whose evaluations agree. Conflating these two kinds of map would invalidate the test.

### 33.92 Three layers of equality {#section-33-92}

**Layer A: evaluated semantics.** All six words give the same map $T:S\to S$. This is an equality of functions, not histories.

**Layer B: raw derivation provenance.** P and Q are different sequences of labeled adjacent swaps. Retain their full sequences, source/target words, step indices, and distinct identifiers. Their derivation records remain unequal.

**Layer C: coherence quotient.** Generate an equivalence relation on derivations by imposing the elementary braid relation P \~ Q (and compatibility with composition where defined), together with inverse-cancellation and identity laws if the chosen proof calculus permits reversible swaps. Then P and Q have the same quotient class while remaining distinct raw records. The quotient is a deliberate *presentation*, not a conclusion forced by their shared endpoints.

### 33.93 Proposition A17A --- Evaluation invariance under swap {#section-33-93}

Let a finite word of endomorphisms of S be changed by exchanging two adjacent commuting endomorphisms. Its composite map is unchanged.

**Proof.** Write the original composite as $L\circ g\circ f\circ R$ and the swapped composite as $L\circ f\circ g\circ R$, with L,R denoting composites of the surrounding factors (or identities). If $f\circ g=g\circ f$, the two composites agree. QED.

**Corollary.** Any two linear extensions of a finite poset of events with commuting maps on incomparable events have identical evaluation, by the adjacent-incomparable-swap theorem. This is the special case already proved in the section "path-independent evaluation".

### 33.94 Proposition A17B --- Coherence quotient need not erase provenance {#section-33-94}

Let D be a set of finite derivation records and let $q:D\to D/{\sim}$ be any quotient map. The augmented archive $A=\{(d,q(d)):d\in D\}$ admits a projection $A\to D$ recovering each original derivation exactly. Hence storing the raw record alongside its equivalence class does not destroy provenance, even when q is noninjective.

**Proof.** The first projection sends (d,q(d)) to d, so it is a left inverse to the embedding $d\mapsto(d,q(d))$. QED.

**Scope:** This is a set-theoretic data-retention result. It does not establish that the archive is durable, tamper-proof, or faithfully sourced; those are separate modelering and evidentiary obligations.

### 33.95 Negative controls and failure modes {#section-33-95}

1.  **Noncommuting semantics:** On $S=\{0,1\}$, set $a(x)=1-x$ and $b(x)=0$. Then $b\circ a$ is constantly 0, whereas $a\circ b$ is constantly 1. Event incomparability alone does not license semantic equivalence.
2.  **Unjustified proof quotient:** Declaring all parallel 2-cells equal collapses distinct proofs even without a braid/coherence justification. Such a quotient may exist formally but does not automatically respect a chosen proof-relevant semantics.
3.  **Lossy provenance:** Retaining only q(d) prevents recovery of d whenever two distinct derivations share the same class. A separate raw archive is essential.
4.  **Observed versus actual independence:** The discrete event order is an assumption of this toy model, not evidence that events in an external system are independent.
5.  **Finite coverage:** Exhaustive checking of this model establishes properties of this model only, not universal higher-categorical coherence.

### 33.96 The finite permutation example {#section-33-96}

The finite enumeration ranges over all permutations and all binary input states.

The graph contains six undirected adjacent-swap edges. The two length-three reversal derivations are distinct as sequences and equal only under the explicitly chosen braid relation.

### 33.97 Relation between the mathematical layers {#section-33-97}

- the section "exact recovery of histories": the raw proof record is an auxiliary observation sufficient to distinguish P and Q; the quotient class alone is not.
- the section "compositional history records": ordered sequences retain derivation identity; unordered sets of swap labels would be insufficient.
- the section "causal histories and independent orderings": all six orders are linear extensions of the same discrete poset.
- the section "path-independent evaluation": commutation guarantees equal evaluated maps.
- the section "typed comparisons and proof coherence": 2-cell certificates relate parallel paths; semantic equality does not imply proof equality.
- the section "the boundary of coherence": the braid relation is an explicit coherence constraint, not a consequence of pairwise 2-cells alone.

### 33.98 Open problems {#section-33-98}

**Question.** Give a typed presentation of the proof-relevant 2-category that accommodates multiple independent witnesses for the same swap.

**Question.** Determine the minimal coherence relations for larger finite event posets, including overlapping independent swaps and nontrivial critical pairs.

**Question.** Formalize event-identity reconciliation when two source archives merge, distinguishing genuine shared events from coincident labels.

**Question.** Develop machine-checkable certificates and immutable provenance identifiers without conflating cryptographic integrity with mathematical correctness.

## 33.99 Four-event critical pairs {#section-33-99}

Determine whether local interchange relations connect all minimal adjacent-swap derivations between two orders of four independent events, while retaining the distinct raw derivation records.

### 33.100 Typed setting and conventions {#section-33-100}

Let the events be four distinct symbols a,b,c,d, initially unconstrained by a causal order. A *serialization* is a permutation of these symbols. Let $s_i$ $(i=1,2,3)$ exchange entries in positions i and i+1 of a serialization. These swaps are involutions. The resulting undirected adjacent-swap graph has $4!=24$ vertices and $24\cdot3/2=36$ edges. The notation for a swap word is its successive *position indices*, applied from left to right. This is an abstract permutation model; no conclusion about commutation of arbitrary typed state transformations follows from causal incomparability alone.

The reversal $abcd\to dcba$ has inversion distance 6. A *reduced reversal word* is a six-swap word carrying abcd to dcba. There are **16** such words (enumerated by the finite test below). Different words represent different recorded derivations, even if they induce the same permutation.

### 33.101 Two kinds of local critical pair {#section-33-101}

**Disjoint-square relation.** For $|i-j|>1$, the swaps act on disjoint positions and satisfy $s_i s_j=s_j s_i$. In $S_4$ the only such pair is $s_1$ and $s_3$. This relation identifies two *evaluated permutation operators*, not their raw event records.

**Overlapping-braid relation.** For $i=1,2$, the Coxeter braid relation is $s_i s_{i+1}s_i=s_{i+1}s_i s_{i+1}$. These two three-step derivations have the same permutation effect but different intermediate serializations. This is the type-A braid/Coxeter relation, not an additional theorem about arbitrary proof certificates.

**Involution relation.** $s_i^2=1$. This is necessary for unrestricted (non-reduced) swap words, but a reduced reversal word cannot contain adjacent canceling swaps. We keep it explicit to prevent conflating the reduced-word test with the whole presentation of the symmetric group.

### 33.102 Proposition A18A --- Connectivity of reduced reversal derivations {#section-33-102}

**Statement.** Every two reduced six-swap words taking abcd to dcba are connected by a finite sequence of disjoint-square and overlapping-braid replacements.

**Proof basis.** This is the rank-four instance of Matsumoto's theorem for Coxeter groups: any two reduced expressions for the same Coxeter-group element are related by braid moves, including commutation of nonadjacent generators. The finite enumeration in the finite four-event example independently checks the particular 16-vertex case. This is an established theorem, not a novel Atlas result.

**Scope.** The theorem compares reduced expressions as words in the symmetric-group generators. It does not imply that arbitrary typed transformation certificates satisfy corresponding higher coherence equations. That requires an interpretation of the generators and explicit verification of the equations in the target mathematical structure.

### 33.103 Provenance-preserving quotient {#section-33-103}

Let D be the set of the 16 raw reduced reversal words. Let \~ be the equivalence relation generated by the square and braid replacements. The quotient D/\~ has one equivalence class by Proposition A18A, but D still has 16 members. The archive stores each original word, each chosen replacement step, and the equivalence-class reference separately. Quotienting a semantic view must not delete the source derivations.

This distinguishes (i) raw historical equality, (ii) equality of evaluated permutation operators, and (iii) equality in a quotient of derivations generated by declared local relations. These three equalities are not interchangeable.

### 33.104 The finite permutation example {#section-33-104}

The finite graph has 24 permutations and 36 undirected adjacent-swap edges. Reduced reversal words can be enumerated by increasing inversion number; the local square and braid replacements connect their sixteen vertices. This example instantiates the stated Coxeter result.

- Permutations: **24**.
- Undirected adjacent-swap edges: **36**.
- Reduced reversal words of length six: **16**.
- Undirected square-replacement edges among reduced words: **10**.
- Undirected braid-replacement edges among reduced words: **8**.
- Connected components of the reduced-word replacement graph: **1**.

The independent state-evaluation control uses $S=\{0,1\}^4$ and four coordinate-flip transformations A,B,C,D. They commute pairwise, so every one of the 24 orders maps each of the 16 inputs (384 input/order evaluations) to the bitwise complement. This checks *state evaluation* separately from the reduced-word coherence graph.

To verify connectedness, form edges between reduced words differing by one substring replacement $(1,3)\leftrightarrow(3,1)$, $(1,2,1)\leftrightarrow(2,1,2)$, or $(2,3,2)\leftrightarrow(3,2,3)$, and run graph search. These finite results are reported in the source experiment; the general statement rests on the proof given above.

### 33.105 A failure mode and a boundary {#section-33-105}

If an implementation asserts the square or braid equations without checking that the interpreted certificates satisfy them, the quotient may identify proofs with different semantics. For example, assigning noncommuting operators to nominally independent event labels invalidates the state-evaluation claim. Even when all operator equalities hold, proof-relevant 2-cells may still be distinct unless the target 2-category satisfies the specified coherence equations.

The finite example does not establish a general coherence theorem for all typed histories or for all higher-dimensional proof diagrams. It establishes a concrete consistency test and identifies the additional semantic obligations.

### 33.106 Open problems {#section-33-106}

- **Question.** Formulate a typed critical-pair criterion with partial transformations and state-dependent domains.
- **Question.** Determine what additional higher-dimensional coherence is required when two distinct sequences of square/braid *proofs* connect the same derivations.
- **Question.** Define an archival witness format supporting independently checkable equivalence certificates without erasing original paths.
- **Question.** Test branching and merge conflicts where causal incomparability does not imply commutation.

## 33.107 Partial transformations and their domains {#section-33-107}

[]{#section-174-7}

Distinguish causal incomparability, agreement of outputs where defined, and actual admissibility of exchanging two operations. Extend the developments from "causal histories and independent orderings" to "four-event critical pairs" without silently identifying histories.

### 33.108 Partial transformations and their domains {#section-33-108}

A partial map $f:S \rightharpoonup  S$ consists of a domain $D_f \subseteq  S$ and a function $f:D_f \to  S$. Equality of partial maps requires equality of domains **and** equality of outputs on that domain. The composite $g\circ f$ has domain

$$D_{g\circ f} = \{x\in D_f : f(x)\in D_g\}. \tag{33.28}$$

For typed maps $f:X \rightharpoonup  Y$, $g:Y \rightharpoonup  Z$, the same formula applies with types respected. For two alternative orderings $a;b$ and $b;a$ on a common state type, both composites must be well-typed before comparison.

### 33.109 Counterexample: common-domain agreement is not interchangeability {#section-33-109}

On $S=\mathbb{Z}$, let $a(x)=x+1$ with $D_a=\{x\ge 0\}$, and $b(x)=x-1$ with $D_b=\{x\ge 1\}$.

- $b\circ a$ is defined for $x\ge 0$, with $(b\circ a)(x)=x$.
- $a\circ b$ is defined for $x\ge 1$, with $(a\circ b)(x)=x$.

The composites agree for $x\ge 1$, but are **not equal partial maps** because their domains differ. At $x=0$, $a$ then $b$ is admissible and returns zero; $b$ then $a$ is inadmissible. Thus endpoint agreement on the intersection of domains is insufficient for an unrestricted adjacent-swap certificate.

### 33.110 Definition: domain-sensitive swap certificate {#section-33-110}

For partial endomaps $a,b:S \rightharpoonup  S$, a **global strict swap certificate** establishes:

1.  $D_{b\circ a}=D_{a\circ b}$;
2.  $(b\circ a)(x)=(a\circ b)(x)$ for every point of that common domain.

This is exactly equality of partial composites. It permits swapping the two operations at any input where one ordering is executable, without changing admissibility or the result. The certificate is mathematical; a separate provenance record identifies the actual execution and its proof.

A **local swap certificate at x** instead establishes both composites are defined at the specified state and their outputs agree. It licenses only that local exchange, not a global rewrite rule.

### 33.111 Proposition A19A --- Contextual soundness of strict swaps {#section-33-111}

Let $a,b:S \rightharpoonup  S$ satisfy $b\circ a=a\circ b$ as partial maps. For any compatible partial maps $u,v$,

$$v\circ b\circ a\circ u = v\circ a\circ b\circ u \tag{33.29}$$

as partial maps.

**Proof.** Partial maps form a category under composition, and composition is associative. Substituting equal morphisms inside a composable context preserves equality, including domains. QED.

**Corollary.** If two well-typed execution words differ by a finite chain of certified strict adjacent swaps, they define equal partial maps. Their *recorded* words and certificates remain distinct archive objects.

### 33.112 Proposition A19B --- Local swaps along an executed history {#section-33-112}

Let a history contain an adjacent pair $a,b$ reached after an executable prefix at state $s$. If both $b(a(s))$ and $a(b(s))$ are defined and equal, exchanging that pair yields an executable history with the same state immediately after the pair. If the unchanged suffix is executable after the original pair, it is executable after the exchanged pair and produces the same final state.

**Proof.** Both pairs reach the identical intermediate state, so the same suffix encounters the same inputs and produces the same outputs. QED.

**Limitation.** This is a pointwise result; it does not license swapping the operations for other starting states. A local witness must therefore record the relevant reached state and its dependency on the prefix.

### 33.113 Typed critical pairs {#section-33-113}

For two competing transitions $X --f-\to  Y$ and $X --g-\to  Z$, a critical pair is a branching configuration requiring comparison of continuations $Y \rightharpoonup  W$ and $Z \rightharpoonup  W$ (or a common later reduct). Existence of a join is **not** the same as a commuting square of specified maps; mere reachability of isomorphic endpoints is weaker still.

For a rewrite relation $\to$, local confluence means every one-step fork $x\to y$, $x\to z$ can be joined by $y\to *w$, $z\to *w$. Confluence requires the analogous property for arbitrary forks $x\to *y$, $x\to *z$. Newman's lemma gives local confluence ⇒ confluence **under termination**. No such conclusion is licensed without the termination hypothesis or an alternative proof.

### 33.114 Finite executable testbed {#section-33-114}

Take $S=\{0,1,2\}$ and partial maps $p(0)=1, p(1)=2$ (undefined at 2) and $q(1)=0, q(2)=1$ (undefined at 0). Then:

- $q\circ p$ has domain $\{0,1\}$ and is identity there.
- $p\circ q$ has domain $\{1,2\}$ and is identity there.
- The composites agree at the sole common input $1$, but they are unequal partial maps.

A second pair $r(0)=1, r(1)=0, r(2)=2$ and $t(0)=0, t(1)=1, t(2)=2$ consists of total commuting maps and provides a positive control. Exhaustively checking the finite domains and outputs confirms the negative and positive cases.

### 33.115 Distinct roles of order, map, and certificate {#section-33-115}

- The causal partial order records *prerequisites*, not algebraic interchangeability.
- The transformation layer records typed partial maps and domains.
- The certificate layer proves global or local interchangeability with explicitly stated scope.
- The provenance layer retains the executed path and the exact certificate derivation even if semantic evaluation identifies equivalent composites.
- Prior the developments from "path-independent evaluation" to "four-event critical pairs" remain valid in their stated total-transformation settings. Their conclusions must not be generalized to partial maps without the new domain conditions.

### 33.116 Open problems {#section-33-116}

**Question.** Develop compositional, state-indexed swap certificates for heterogeneous typed transformations with evolving state spaces. **Question.** Characterize when a family of local swaps admits a global domain-sensitive certificate. **Question.** Extend the finite testbed to branching rewrite systems with nontermination and competing critical-pair resolutions. **Question.** Construct a proof-relevant rewriting bicategory while preserving unquotiented provenance records.

## 33.117 Normal forms and historical recovery {#section-33-117}

### 33.118 Assumptions and scope {#section-33-118}

Does a unique normal form determine the actual rewrite history? No, generally. This construction distinguishes (i) existence of a normal form, (ii) uniqueness of the normal form, (iii) termination of all reductions, (iv) confluence, and (v) recoverability of an event-resolved history. Results are standard rewriting theory and elementary information-recovery criteria, specialized to the Atlas; no originality of these theorems is claimed.

### 33.119 Definitions {#section-33-119}

A rewrite system is a set S equipped with a binary relation →. A finite history is an ordered sequence of labeled rewrite occurrences x0 -e1→ x1 ... -en→ xn; edge labels distinguish parallel transitions. The empty path is retained. A normal form n has no outgoing rewrite step. A system is terminating (strongly normalizing) when no infinite rewrite sequence exists. It is confluent when x→*y and x→*z imply the existence of u with y→*u and z→*u. It is locally confluent if this holds whenever both branches are single steps. Termination plus local confluence implies confluence (Newman's lemma); local confluence alone does not suffice in general.

For a fixed x, let $H_x$ be the set of complete finite labeled histories from x ending in a normal form. When the system is terminating and confluent, each x has a unique normal form $\operatorname{nf}(x)$. The endpoint observation on complete histories is $O_x(\gamma)=\operatorname{nf}(x)$. A record $S_x(\gamma)$ may carry auxiliary provenance. We distinguish exact recovery of γ from recovery modulo an explicitly chosen equivalence relation ≈ on $H_x$.

### 33.120 Proposition A20A --- Normal-form uniqueness does not identify history {#section-33-120}

**Statement.** In a terminating confluent system, for any x, the endpoint observation $O_x:H_x\to\{\operatorname{nf}(x)\}$ is constant. Exact recovery of the history from x and $\operatorname{nf}(x)$ is possible if and only if $|H_x|=1$ (assuming $H_x$ is nonempty). For recovery up to ≈, it is possible if and only if all histories in $H_x$ lie in one ≈-class.

**Proof.** Termination guarantees a normal-form endpoint for each maximal reduction; confluence guarantees that all normal-form endpoints reachable from x coincide. Hence $O_x$ is constant. A decoder of exact histories exists precisely when $O_x$ is injective, which for a nonempty constant map holds precisely when its domain is a singleton. The quotient-valued version follows from the factorization criterion of the section "exact recovery of histories": equal observations must imply equivalent histories. □

**Example.** Let $S=\{X,A,B,N\}$ and let the only rewrite edges be $X\to A$, $X\to B$, $A\to N$, $B\to N$. The graph is acyclic, hence terminating; its only nontrivial fork is joinable at N, hence it is locally confluent and therefore confluent. The two complete paths $X\to A\to N$ and $X\to B\to N$ are distinct, although both have normal form N. This example has four states and four rewrite edges.

**Important qualification.** If a rewriting relation has parallel labeled events, even a unique sequence of states need not determine a unique event history. The chosen notion of history must be fixed before claiming injectivity.

### 33.121 Proposition A20B --- Provenance augmentation criterion {#section-33-121}

**Statement.** Let $S_x:H_x\to R$ be any auxiliary provenance record. The pair $J_x(\gamma)=(\operatorname{nf}(x),S_x(\gamma))$ recovers exact histories if and only if $S_x$ is injective on $H_x$. More generally, it recovers histories up to ≈ if and only if $S_x(\gamma)=S_x(\eta)$ implies $\gamma\approx\eta$.

**Proof.** The first component is constant on $H_x$, so equality of $J_x$ values is exactly equality of $S_x$ values. Apply the injectivity and quotient factorization criteria. □

This makes provenance a mathematical requirement rather than a narrative supplement: the retained record must separate exactly those histories the Atlas promises to distinguish. Recording an ordered list of unique edge-occurrence identifiers suffices for exact finite-path recovery when the initial vertex and graph interpretation are retained (the section "compositional history records"). A hash or summary without collision guarantees does not constitute an exact proof of injectivity.

### 33.122 Proposition A20C --- Nonterminating systems require a different observation domain {#section-33-122}

A system may be confluent without being terminating. For example, $S=\{p\}$ with the sole rewrite $p\to p$ is confluent, but has an infinite rewrite and no normal form. Therefore a global normal-form map cannot be assumed for arbitrary confluent systems. Conversely, a terminating system may fail to be confluent: $X\to A$ and $X\to B$ with distinct irreducible A,B. Hence termination and confluence are logically distinct.

For nonterminating systems, a candidate Atlas observation must instead be specified on finite prefixes, infinite traces, limits under a chosen topology, or another explicitly defined domain. No such universal observation is asserted here.

### 33.123 Finite testbed and controls {#section-33-123}

The diamond example was enumerated over the four-state relation and all complete paths from X. Exactly two complete labeled histories were found, both ending at N. Reachability checks found no directed cycle and confirmed that every pair of descendants of a common source has a common descendant. A second test with $X\to A$ and $X\to B$, both irreducible, was terminating but nonconfluent. A third test with $p\to p$ was confluent but nonterminating. These tests are small illustrative checks, not proofs for arbitrary rewrite systems; propositions above have independent arguments.

### 33.124 Relation between the mathematical layers {#section-33-124}

The section "exact recovery of histories" gave the general history-recovery factorization criterion. the section "compositional history records" provided an injective path record. the developments from "causal histories and independent orderings" to "four-event critical pairs" treated causal orders, commutation and coherence. the section "partial transformations and their domains" showed that typed partial transformations must preserve domains of admissibility. the section "normal forms and historical recovery" shows that even a perfectly convergent evaluation can discard the entire distinguishing content of histories. No quotient of histories is allowed to overwrite their unquotiented event records.

### 33.125 Limits and unresolved issues {#section-33-125}

1.  The word 'canonical' applies to the normal form under the specified rewriting system, not to a unique proof of reaching it.
2.  An effective decoder requires computability and a concrete record format; set-theoretic existence alone does not supply an algorithm.
3.  Finite history recovery is distinct from reconstructing causal dependency or evidence authority.
4.  A unique normal form may be expensive or undecidable to compute when the hypotheses of a suitable effective procedure are absent.
5.  Recovery modulo coherence must specify the equivalence relation and retain raw derivations separately.

### 33.126 Open problems {#section-33-126}

**Question.** Find minimal sufficient provenance records for restricted rewriting systems under an explicit history equivalence. **Question.** Construct an effective decoder with verifiable certificates of record sufficiency. **Question.** Extend history observations to infinite traces without silently assuming normal forms. **Question.** Integrate causal partial orders and typed partial-map admissibility into normal-form reconstruction.

## 33.127 Information bounds for recovery {#section-33-127}

[]{#section-174-10}

### 33.128 And motivation {#section-33-128}

Our previous twenty notes distinguish structural identity, induced transformation, exact path, certificate, causal history, and semantic equivalence. A final state can be recovered without its history. A history can be identified without proving its validity. The new question is: how much additional information is required to recover the history, and what must be preserved so another mathematician can verify it? This development distinguishes minimum-bit identification from independent mathematical certification. We do not treat a short history ID as a self-sufficient proof.

### 33.129 Definitions: relative historical recovery {#section-33-129}

Let H be a finite nonempty set of admissible complete histories, let \~ be an equivalence relation on H, and let $O:H\to Y$ be the observation available to the decoder. For y in $O(H)$, let $H_y=\{h\in H:O(h)=y\}$ and $K_y=|\{[h]:h\in H_y\}|$. A binary code $C:H\to\{0,1\}^L$ is *recovering relative to O and \~* if there exists a decoder D with $D(O(h),C(h))=[h]$ for every h. In particular, the target can be an exact raw history (\~ is equality), or a chosen semantic class. We must state which one.

### 33.130 Proposition A21A --- sharp fixed-length side-information bound {#section-33-130}

A recovering fixed-length binary code exists if and only if $2^L\ge\max_y K_y$. Consequently, the minimum length is $\lceil\log_2\max_y K_y\rceil$. When O is constant and \~ is equality, this reduces to $\lceil\log_2|H|\rceil$.

**Proof, necessity.** Fix y. If two histories in $H_y$ belong to different equivalence classes but share a codeword, $D(y,c)$ would have to output two distinct classes. Thus at least $K_y$ codewords are needed. There are only $2^L$ binary strings of length L. Therefore $2^L\ge K_y$ for every y.

**Proof, sufficiency.** For each y independently choose an injection from the $K_y$ represented equivalence classes to length-L binary words. Define C(h) by the injection associated with O(h). Define $D(y,c)$ as its inverse on attainable pairs. Reuse of codes across different y is harmless because the decoder knows y. QED.

**Important assumptions.** The decoder and encoder share the catalog of histories, equivalence relation, and observation fibers. The theorem does not count the cost of representing that catalog, or the computational difficulty of evaluating the decoder. For infinite H, no uniform finite L may exist. The result concerns worst-case fixed-length *identification*, not proof verification.

### 33.131 Worked case: sixteen reversal proofs {#section-33-131}

The four-event testbed in the section "four-event critical pairs" enumerated sixteen distinct minimal adjacent-swap derivations from abcd to dcba. If only the common endpoint is observed and the target is the exact derivation, four bits suffice and are necessary, provided an agreed indexed dictionary of those sixteen histories survives. If the target is instead the single equivalence class under the proven local square-and-braid connectivity, zero extra bits suffice for *class recovery*. That does not imply that the sixteen historical derivations have become identical or that their raw provenance may be discarded.

### 33.132 Distinguish identification from mathematical verification {#section-33-132}

A *witnessed record* may be represented as (O(h),C(h),pi,v), where pi is a proof or a stable proof reference and v fixes the versioned definitions, mathematical context, and verifier. The decoder returns a history/class; a separate verifier checks the transformation's admissibility and the asserted preservation property. These are independent obligations.

### 33.133 Proposition A21B --- exact identification does not imply valid certification {#section-33-133}

Take two linear maps $\mathbb R^2\to\mathbb R^2$: $I(x,y)=(x,y)$ and $P(x,y)=(x,0)$. A one-bit code uniquely identifies either map, but cannot prove that both maps are invertible: P is not. Indeed the assertion that P is invertible is false. Thus perfect identification does not establish a preservation claim. Conversely, a valid certificate that a composite is invertible does not identify the unique historical path realizing it. QED.

Do not allow a successful decoder test to become a claim of proof validity. Do not allow a valid mathematical proof to become a claim of historical uniqueness.

### 33.134 Variable-length information and entropy {#section-33-134}

If histories have probabilities $p(h)$, a prefix-free binary code with lengths $\ell(h)$ obeys Kraft's inequality $\sum_h2^{-\ell(h)}\le1$. Shannon's source coding bounds give $H_2(p)\le\mathbb E[\ell]<H_2(p)+1$ for an appropriate prefix code, where $H_2(p)=-\sum_h p(h)\log_2p(h)$. This is an expected-length statement under a specified probability distribution, not the worst-case bound above. Histories of probability zero still require codes if the archival requirement is to recover every admissible history.

**Example.** Four histories have probabilities (1/2,1/4,1/8,1/8). Prefix codes 0,10,110,111 have lengths 1,2,3,3. Their Kraft sum is 1; expected length is 1.75 bits, equal to entropy. A fixed-length code needs 2 bits. Neither includes the cost of the dictionary, verifier, or mathematical definitions.

**With side information.** If y is known to encoder and decoder, fiberwise codes can exploit the distribution conditional on y. If y is known only to the decoder, the coding problem changes; no Slepian-Wolf conclusion is asserted here without its probabilistic assumptions.

### 33.135 Compositional records and boundary preservation {#section-33-135}

A history is a typed finite path $\gamma=e_1\cdots e_n$. If the edge alphabet has m unique identifiers, a transparent fixed-width edge list requires $n\lceil\log_2m\rceil$ bits plus framing, initial vertex, and graph version. This is an upper bound, not generally optimal. The graph version is essential: the same ID can mean something else after a registry update.

### 33.136 Proposition A21C --- lossless framed concatenation {#section-33-136}

Assume a finite versioned graph with unique typed edge identifiers. Encode each path as a self-delimiting length, its initial vertex, and the ordered list of edge IDs. Store a composable pair as the two framed records in order. Then each path and its pair boundary are exactly recoverable.

**Proof.** The first frame specifies how many IDs belong to the first path; the second does the same for the second. The versioned dictionary determines each edge and the initial vertex determines the typed traversal, which can be checked for validity. Each constituent sequence and their split point are recovered uniquely. QED.

**Failure mode.** If we retain only the unframed concatenated list, the composite path may remain recoverable while the original split between $\gamma$ and $\eta$ is not. For example the same three-edge list can be split after the first or second edge. Thus exact path recovery is weaker than recovery of the *composition history* when the split itself is part of provenance.

### 33.137 Three different meanings of compression {#section-33-137}

**Lossless encoding:** each targeted history/class can be recovered using the code and the specified decoder/side information. **Semantic quotient:** intentionally identify histories under an explicitly justified equivalence; this can be lossless for quotient recovery but lossy for raw history recovery. **Lossy summary:** retain selected information without guaranteeing target recovery. These should never be conflated.

For the Atlas, raw event records and derivation certificates must remain distinct from computed semantic equivalence classes. An identifier is an acceptable compact representation only when its dictionary, mathematical context, and verifier are preserved or accessible under an explicitly documented dependency.

### 33.138 Finite coding examples {#section-33-138}

For $N=16$, $\lceil\log_2N\rceil=4$; for $N=24$ it is 5. The prefix code 0,10,110,111 is prefix-free, has Kraft sum 1, and expected length 1.75 under the example distribution. Two raw histories sharing a constant observation cannot be distinguished with zero additional bits, but if the requested output is their shared equivalence class, zero bits may suffice. These are direct finite checks of the coding statements, not a general proof-size bound.

### 33.139 Questions, limitations, and rejected approaches {#section-33-139}

**Question A:** Can causal trace equivalence reduce the record size while retaining an independently recoverable observed event order? Not without additional information: quotienting by independent swaps forgets the exact order. This suggests the section "trace classes and canonical representatives".

**Question B:** Can a proof certificate be compressed near the information bound for history identification? No general result is established; certificate size depends on proof system, mathematical statements, and verification assumptions.

**Question C:** Is a mathematical exposition compatible with a theoretically minimal encoding? These optimize different objectives. A compact formal representation can coexist with complete mathematical exposition.

**Rejected shortcut 1:** Estimate the number of possible histories from the entropy of the final state. Multiple histories can have the same final state.

**Rejected shortcut 2:** Treat a compressed proof reference as sufficient when the referenced object or its verifier may disappear.

**Rejected shortcut 3:** Equate byte growth with completeness. File size is a useful warning indicator, not a proof that all assumptions and derivations are present.

**A recoverable event record.** Preserve for each event a stable ID, source/target, transformation definition or content-addressed reference, preconditions, proof evidence, dependencies, versioned context, and actual occurrence status. This is an architectural proposal, not a new theorem.

## 33.140 Trace classes and canonical representatives {#section-33-140}

The section "information bounds for recovery" separated identification of a history from verification of its transformations. Here the question is whether independent event reorderings can be compressed without erasing the order that actually occurred. The mathematical account must distinguish (i) an observed raw sequence, (ii) its causal equivalence class, (iii) a canonical representative of that class, and (iv) its evaluated transformation. These are not interchangeable.

### 33.141 Definition --- independence alphabet and trace {#section-33-141}

Let $\Sigma$ be a finite set of event types, and $I\subseteq\Sigma\times\Sigma$ a symmetric, irreflexive independence relation. On the free monoid $\Sigma^*$, define the least monoid congruence $\equiv_I$ generated by $uabv\equiv_I ubav$ whenever $(a,b)\in I$. The quotient $M(\Sigma,I)=\Sigma^*/{\equiv_I}$ is the **trace monoid**. Its elements are equivalence classes of words, not execution records. Event *occurrences* remain distinguishable from event *types*, particularly when labels repeat. Independence is an assumption to certify, not an inference from missing dependency information.

### 33.142 Definition --- dependence poset {#section-33-142}

For $w=a_1\cdots a_n$, distinguish occurrences by their positions. Put $i\prec j$ for $i<j$ whenever the types $a_i$ and $a_j$ are dependent (not in I), and take transitive closure. This yields a labeled dependence poset $P_w$. Its linear extensions represent admissible serializations of the same trace, subject to correct occurrence matching.

**Proposition A22A (trace--poset correspondence).** Two finite words represent the same trace iff their labeled dependence posets are isomorphic with occurrence labels respected. **Proof:** An allowed adjacent swap preserves the relative order of all dependent occurrences, hence the poset. Conversely, two linear extensions of a finite poset are connected by adjacent swaps of incomparable occurrences; in a dependence poset such adjacent incomparable occurrences have independent types. The resulting swaps generate $\equiv_I$. This is established trace theory, not a novel theorem. A fixed total order on $\Sigma$ permits a lexicographically least word $\operatorname{can}([w])$ for each finite trace class. This canonical representative is a chosen serialization, **not evidence of the observed execution order**.

### 33.143 Information bounds {#section-33-143}

Let H be a finite set of raw histories, partitioned into K trace classes $C_1,\ldots,C_K$ with sizes $n_1,\ldots,n_K$. Assume all dictionaries, event identities, independence relations and decoding conventions are available to the decoder.

**Proposition A22B.** The minimum uniform fixed-length binary code for identifying the trace class (with no other side information) uses $\lceil\log_2K\rceil$ bits. **Proof:** $2^L$ codes must distinguish K classes; enumeration achieves the bound.

**Proposition A22C.** If the trace class is already known, the minimum uniform fixed-length additional code for recovering the raw history uses $\lceil\log_2\max_j n_j\rceil$ bits. **Proof:** The largest class forces this many codes; indexing each class separately attains the bound. This is a two-stage bound: $\lceil\log_2K\rceil+\lceil\log_2\max_j n_j\rceil$ can exceed the joint bound $\lceil\log_2|H|\rceil$. No universal optimal compression claim is made.

**Crucial qualification:** These are identification bounds, not proof-size bounds. The canonical trace alone loses actual execution order when a class contains multiple words. A decoder also requires the correct independence relation, event dictionary, and versioned occurrence identities.

### 33.144 Finite experiment: four distinct events {#section-33-144}

Let $\Sigma=\{a,b,c,d\}$, with independence pairs {a,b} and {c,d} only. Restrict to the 24 permutations of four distinct event occurrences. All cross-pairs are dependent. There are **14 trace classes**, with eight singleton classes, four classes of size two, and two classes of size four. Thus 4 bits identify the trace class, and a uniform 2-bit supplement identifies the raw order conditional on the class. The two-stage 6-bit code is larger than the optimal 5-bit single-stage raw identifier. This illustrates why separate worst-case bounds need not add optimally. The classes are enumerated by adjacent swaps of a,b or c,d only when those events actually become adjacent.

**Positive control:** If all pairs are independent, the 24 permutations form one trace class, requiring zero bits to identify the trace but 5 bits to recover a raw permutation. **Repeated-label control:** With only a and b independent, the word $aab$ has three distinct observable serializations: $aab$, $aba$, $baa$. Occurrence-level identity must be retained if the two a-events are themselves historically distinct.

### 33.145 Why this is not a universal causal model {#section-33-145}

A trace monoid assumes a fixed, type-level independence relation. In a typed or state-dependent partial-transformation system, one order may be defined while its swap is undefined (the section "partial transformations and their domains"). Such a pair cannot be treated as freely exchangeable. Nor does causal incomparability alone imply algebraic commutation (the section "path-independent evaluation"). The trace quotient, semantic-evaluation quotient, and proof-coherence quotient can all differ. A timestamp ordering does not automatically establish causation, and a lack of timestamp ordering does not establish independence.

### 33.146 Failure modes and further questions {#section-33-146}

**Rejected:** Replace raw provenance with the lexicographically smallest representative and call the encoding lossless. It is lossless only for the trace quotient, not for actual occurrence history.

**Rejected:** Infer independent transformations from missing dependency edges. A swap requires domain-sensitive semantic evidence.

**Rejected:** Count a compressed history identifier as a proof certificate. Identification and mathematical verification are separate obligations.

**Question Q022-1:** Can a compositional encoding of dependence posets preserve stable event identities near the conditional information bound?

**Question Q022-2:** What is the right state-indexed independence relation for partial maps, and which local squares certify it?

**Question Q022-3:** How should a proof-relevant trace system relate trace equivalence to coherence of different swap proofs?

**Question Q022-4:** How do we retain timestamp and observation evidence without inventing causal relations?

The raw event log or a proven lossless encoding remains authoritative. Derived traces, canonical words, posets, and semantic composites are secondary views. If independence assumptions change, old canonicalizations require re-evaluation. Preserve versions and certificates.

### 33.147 Finite trace classes {#section-33-147}

Enumerate all 24 permutations of $abcd$; generate adjacent swaps only for the unordered pairs $\{a,b\}$ and $\{c,d\}$; find connected components. Verify 14 components, with sizes 1 (eight classes), 2 (four classes), and 4 (two classes). Repeat with all six independent pairs and verify one component of size 24. For $aab$, verify three distinct word serializations. This is a finite check, not a proof of the general trace--poset correspondence.

## 33.148 State-dependent exchange {#section-33-148}

The section "trace classes and canonical representatives" used a fixed independence alphabet. Its advantage is that a single declaration $(a,b)\in I$ authorizes the corresponding adjacent exchange everywhere, irrespective of the history prefix. That is too strong for partial transformations. An operation may require a resource, a prior authorization, or a nonnegative balance; its admissibility can depend on the state produced by earlier events. The construction must avoid treating an exchange as valid merely because the two events are incomparable in a causal graph, or because their composites agree on *some* inputs.

The mathematical issue is why a particular swap was accepted. A mathematical equivalence class is useful only if the equivalence relation is supported by explicit conditions. The raw historical order is still authoritative; certified exchange generates a secondary *semantic* view.

The model below is intentionally modest: finite event words and partial endomaps of a fixed set. This construction does not claim it already solves arbitrary typed graph rewriting, higher coherence, or causal inference.

### 33.149 Definitions and type discipline {#section-33-149}

Fix a set of states $S$. A **partial transformation** $a:S \rightharpoonup  S$ is a function from a subset $\operatorname{dom}(a)\subseteq S$ to $S$. A word $w=a_{1}a_{2}\ldots a_{n}$ is read **left to right in execution order**. Thus its evaluation is

$$\llbracket w\rrbracket(x)=a_n(\cdots a_2(a_1(x))\cdots) \tag{33.30}$$

when every intermediate application is defined. Otherwise its evaluation is undefined, written $\bot$. The empty word evaluates to the identity. This convention is crucial: $ab$ denotes $b\circ a$, not $a\circ b$.

Let $A$ be an event alphabet, together with a versioned interpretation $\rho :A\to \operatorname{Par}(S)$. The same event **type** can occur more than once; an event **occurrence** has a distinct stable identifier. Words of occurrence IDs are the primary historical records; words of types are a derived simplification. The testbed uses type words because its example events are unambiguous.

For a state $x$, define a **certified local exchange** between event types $a,b$ by

$$\operatorname{SwapOK}(x;a,b)\iff
x\in\operatorname{dom}(b\circ a)\cap\operatorname{dom}(a\circ b)
\ \land\ (b\circ a)(x)=(a\circ b)(x). \tag{33.31}$$

The equality is equality of the *actual resulting states*. If the Atlas compares only a selected observation $F$, the weaker condition $F((b\circ a)(x))=F((a\circ b)(x))$ must be labeled **observational exchange**, not full-state exchange; it may not permit the same suffixes unless the observation is a congruence for all admissible future operations.

A **swap certificate** $\sigma =(x,a,b,y,\pi ,v)$ records the incoming state $x$, event identifiers $a,b$, common outgoing state $y$, evidence $\pi$ of both definedness and equality, and interpretation/version $v$. Its certificate must be checked against the relevant interpretation. A string claiming that a swap is valid is not itself a proof.

### 33.150 Contextual exchange {#section-33-150}

Write a complete history as $u a b v$, where $u$ is a prefix and $v$ a suffix. Assume $u$ is executable at initial state $s$ and reaches $x=\llbracket u\rrbracket (s)$.

**Definition A23A (contextual certified exchange).** The histories $uabv$ and $ubav$ are related by a single certified swap at $s$ when $\operatorname{SwapOK}(x;a,b)$ holds and the original complete history $uabv$ is executable at $s$.

Because both local two-event orders reach the same state $y$, every suffix $v$ executable after one order is executable after the other, with the same final state. We nevertheless record the actual occurrence order and the explicit local witness.

**Proposition A23A (contextual soundness).** Under the preceding assumptions, $uabv$ and $ubav$ are both executable at $s$ and have the same final state.

**Proof.** The prefix $u$ has a common evaluation $x$. The local certificate establishes that both $ab$ and $ba$ are defined at $x$ and reach a common state $y$. Since the original complete history is executable, $v$ is executable from $y$. It therefore executes identically after either local order, and both complete histories reach $\llbracket v\rrbracket (y)$. QED.

**Corollary A23A.** Any finite chain of certified contextual swaps preserves the final state at its fixed initial state $s$. Proof by induction on the number of swaps, applying Proposition A23A at each step. This is a state-relative equivalence on executable words when certificates for each swap are retained.

**Important:** This does not say that the same two histories are equivalent at every initial state. The certificate is indexed by the state and interpretation version.

### 33.151 Worked negative control: admissibility is state-dependent {#section-33-151}

Take $S=\{0,1,2\}$ and partial operations

$$a(x)=x+1\quad\text{if }x<2,\qquad
b(x)=x-1\quad\text{if }x>0. \tag{33.32}$$

The complete domain-sensitive table is:

**At $x=0$.** $ab$ = increment then decrement: 0; $ba$ = decrement then increment: undefined; SwapOK?: no.

**At $x=1$.** $ab$ = increment then decrement: 1; $ba$ = decrement then increment: 1; SwapOK?: yes.

**At $x=2$.** $ab$ = increment then decrement: undefined; $ba$ = decrement then increment: 2; SwapOK?: no.

At $x=0$, $ab$ is a legitimate return to the original state, but $ba$ cannot begin. At $x=2$, the opposite occurs. At $x=1$, both orders are defined and agree. Therefore the global partial functions $b\circ a$ and $a\circ b$ are **not equal**: they have different domains. Yet the state-indexed exchange is valid at $x=1$.

This example answers the question posed at the end of the section "trace classes and canonical representatives": a fixed trace-monoid independence declaration for $a,b$ would be unsound across all three states. A local certificate gives a finer, defensible equivalence.

### 33.152 Worked positive control: a valid exchange after a prefix {#section-33-152}

Consider initial state $0$ and the three-event history $aba$:

$$0\xrightarrow{a}1\xrightarrow{b}0\xrightarrow{a}1. \tag{33.33}$$

Its prefix $a$ reaches state $1$. At state $1$, $ab$ and $ba$ are both admissible and return to $1$. Therefore the last two events may be exchanged:

$$aba\quad\overset{\sigma_{x=1}}{\longleftrightarrow}\quad aab. \tag{33.34}$$

Indeed, $aab$ executes $0\to 1\to 2\to 1$. The two full histories reach the same endpoint, but their intermediate states differ and their raw records remain distinct.

**Observation:** The same event pair $ab$ could not have been exchanged at the beginning of the history, where the state was $0$. The prefix is not an incidental annotation; it changes the admissibility of the local rewrite.

**Caution:** The two histories agree at the endpoint, but the Atlas must not infer that all intermediate observables or resource costs agree. A full-state endpoint certificate is weaker than equality of the entire state trajectory, and historical provenance preserves the distinction.

### 33.153 The certified swap graph {#section-33-153}

For a fixed initial state $s$, let $W_s$ be a selected finite collection of executable occurrence words. Construct a graph $G_s$ whose vertices are those words and whose undirected edges connect words differing by one certified contextual adjacent exchange. Edge data retain the certificate, the event occurrence identifiers, the prefix state, and the interpretation version.

**Proposition A23B (connected-component soundness).** Every two words in the same connected component of $G_s$ have the same evaluated final state.

**Proof.** Each edge preserves final state by Proposition A23A. Along a finite graph path, equality is transitive. QED.

The converse is false. Two words can have the same final state without any certified-swap path connecting them: for example, a one-event identity transformation and a two-event inverse pair have equal outputs but different lengths. Adjacent swaps preserve word length and event multiplicities. Thus endpoint equivalence is coarser than certified-swap connectivity in general.

**Corollary A23B (canonical representative as a derived view).** If $W_s$ is finite and totally ordered, every connected component has a least word. Choosing it as a canonical representative gives a deterministic index of the certified-swap equivalence class. It does **not** recover which word actually occurred. To recover the raw history, one must retain additional information distinguishing words within the component, as shown in [Information bounds for recovery](#section-33-127).

### 33.154 Recovery, compositionality, and limits {#section-33-154}

There are at least four different structures to keep distinct:

1.  $\operatorname{Raw}$: the ordered occurrence-ID sequence, with versions and event evidence.
2.  $\operatorname{Exec}_s$: the result of evaluating that sequence at initial state $s$.
3.  $\operatorname{Trace}_s$: the component of the certified contextual-swap graph at $s$.
4.  $\operatorname{Proof}$: a specific sequence of local swap certificates establishing a comparison.

$\operatorname{Trace}_s$ is not the same as the fixed trace monoid $M(\Sigma ,I)$: its generators depend on intermediate states and may differ with the initial state. Nor is a path of swap certificates automatically coherent with another such path; the preceding typed-comparison and coherence arguments established why higher proof equivalence needs explicit relations.

**Proposition A23C (conditional identification bound).** Let a finite admissible history set $H_s$ be partitioned into $K_s$ certified-swap components of sizes $n_1,\ldots ,n_K$. If the component is known, identifying the actual raw history requires at least $\lceil\log_2(\max_j n_j)\rceil$ bits in a uniform fixed-length auxiliary code, with a known dictionary. Identifying the component alone requires $\lceil\log_2 K_s\rceil$ bits. These are the counting arguments of [Information bounds for recovery](#section-33-127) applied to the new equivalence classes; they do not bound proof size.

**Compositional caveat.** If a certified exchange preserves the entire resulting state, suffix extension is sound. If it preserves only a projection or invariant, suffix extension may fail unless all suffix transformations respect the observational equivalence. For typed systems $X\to Y$, the local diamond must be type-correct and both branches must meet at a common target or carry a specified comparison morphism. This construction does not yet construct that general typed bicategorical model.

### 33.155 Failed approaches and design alternatives {#section-33-155}

**Question.** Declare independence whenever a causal graph omits a dependency. Missing evidence is not a commutation certificate.

**Question.** Compare two partial composites only on their shared domain and treat them as globally equal. The integer boundary example refutes this.

**Question.** Replace the raw history with its canonical certified-swap representative. That retains the equivalence class but erases the actual execution.

**Question.** Treat agreement of final states as sufficient to exchange two operations inside every context. Without equality of the relevant intermediate states (or a proven congruence), later suffixes can distinguish the orders.

**Alternative:** In a system with large or infinite $S$, local certificates might be symbolic precondition proofs instead of exhaustive state enumeration. That demands a formal proof language and sound checking, which remain future work.

### 33.156 Questions about typed exchange and recovery {#section-33-156}

**Q023-1 --- Typed generalization.** Can certified local diamonds in a category of partial transformations be organized as a double category, with event histories horizontally and state-indexed witnesses vertically? Which interchange laws must be imposed rather than assumed?

**Q023-2 --- Certificate minimization.** What is the minimal independently checkable evidence for a local swap when the state space is infinite and transformations are symbolic? Can an SMT proof or proof assistant artifact provide a verifiable certificate without a trusted external solver?

**Q023-3 --- Coherence.** If two different chains of contextual swaps connect the same histories, when should their proof certificates be identified? Does a state-dependent braid relation require extra hypotheses?

**Q023-4 --- Incomplete observation.** If only a projection $F(s)$ is available, can we characterize the largest congruence on states that supports safe contextual swapping? Do not assume observational agreement suffices.

**Q023-5 --- Provenance cost.** How much space is required to retain actual event order, state snapshots or reconstructible checkpoints, and certificate references? Distinguish coding bounds from the physical size of proof objects.

This distinction is needed because the Atlas must be a mathematical account of *what really happened*, not only a catalog of equivalent final answers. A state-indexed certificate is a modest but useful bridge between the actual history and the mathematical reasons a different traversal would have been valid. It would be unjustified to call this a novel theorem; its value is in combining familiar partial-map semantics, rewriting, and explicit provenance in one disciplined research architecture.

Keep event occurrences distinct, write down the direction of composition, and preserve the raw history even when a certified equivalence class is computed. The graph is a derived mathematical view. An apparently minor change to an operation's domain can invalidate old swap certificates; every certificate must retain the version of the interpretation it checked.

## 33.157 Observational congruence and continuation {#section-33-157}

[]{#section-174-8}

The section "state-dependent exchange" required equality of the complete intermediate state before swapping adjacent partial transformations within an arbitrary continuation. This is safe but stronger than necessary. What if two histories agree on a selected observation but differ in hidden state? When is substituting one for the other safe for *every* subsequent admissible operation? The answer must account for enabledness as well as observable outputs. The analysis distinguishes actual history from equivalence certified by mathematics, and the argument cannot infer future equivalence from one successful observation.

### 33.158 Formal definitions {#section-33-158}

Let $S$ be a set of states, $A$ an alphabet of event types, and $\rho (a):S \rightharpoonup  S$ a partial transformation for each $a\in A$. A word $w=a_{1}\ldots a_{n}$ is executed left-to-right: $\llbracket w\rrbracket (x)=\rho (a_{n})(\ldots \rho (a_{1})(x)\ldots )$ when all intermediate applications are defined. Let $q:S\to Q$ be an observation and write $x\equiv_q  y$ when $q(x)=q(y)$.

**Definition A24A (strong observational congruence).** The relation \$`\equiv`{=tex}\_q \$ is a strong congruence for the declared partial operations when, for all $a\in A$ and $x\equiv_q  y$, (i) $\rho (a)(x)$ is defined iff $\rho (a)(y)$ is defined, and (ii) when defined, $\rho (a)(x)\equiv_q \rho (a)(y)$. Clause (i) is enabledness invariance; clause (ii) is preservation of observable equality. Both matter.

**Definition A24B (contextual observational equivalence).** Write $x\approx_A  y$ when every finite word $w$ has the same definedness from $x$ and $y$, and whenever defined the two results have equal $q$-observations. The empty word is included. This is a relation relative to the chosen alphabet, semantics, and observation, not a universal identity.

### 33.159 Proposition: suffix transport {#section-33-159}

**Proposition A24A.** If \$`\equiv`{=tex}\_q \$ is a strong congruence and $x\equiv_q  y$, then $x\approx_A  y$.

**Proof.** Induct on word length. For the empty word, both runs are defined and their observations agree. Suppose the claim holds for prefix $u$. If $u$ is undefined at one state, it is undefined at both. Otherwise the two prefix results are observationally equivalent. Clause (i) ensures the next operation $a$ is enabled at both or neither; clause (ii) ensures its outputs remain observationally equivalent. This establishes the claim for $ua$. QED.

**Corollary A24A (observational local diamond).** Suppose a common prefix $u$ reaches state $x$; both orders $ab$ and $ba$ execute at $x$ and yield $y,z$ with $q(y)=q(z)$. If \$`\equiv`{=tex}\_q \$ is a strong congruence, then for any suffix $v$, the full histories $uabv$ and $ubav$ have equal definedness and, if defined, equal final observations. Their raw histories and hidden states may still differ. **Proof:** apply Proposition A24A to $y,z$ and suffix $v$. QED.

### 33.160 Quotient descent criterion {#section-33-160}

**Proposition A24B.** Strong congruence holds iff each partial operation descends to a well-defined partial operation on $q(S)$, with domain a union of observation fibers and output $q(\rho (a)(x))$ independent of the chosen representative $x$.

**Proof.** Forward: enabledness invariance makes the quotient domain well-defined; preservation of observation equality makes its value well-defined. Reverse: a fiber-saturated domain gives enabledness invariance, and representative-independent outputs give successor-observation invariance. QED.

This result says exactly when the chosen observation contains sufficient information to predict admissibility and future observed behavior for the declared operations. Changing the operation alphabet may invalidate a previously certified quotient.

### 33.161 Negative controls {#section-33-161}

Let $S=\{0,1,2,3\}$ and $q(x)=x\bmod 2$. Then $0\equiv_q 2$. Define the total map $t$ by $t(0)=0,t(1)=1,t(2)=1,t(3)=3$. We have $q(t(0))=0$ but $q(t(2))=1$. Therefore current observational equality is not stable under arbitrary suffixes. Separately, define a partial map $r$ only at $0$, with $r(0)=0$. It is enabled at $0$ but not $2$, despite their identical observations. This independently demonstrates why enabledness invariance is required.

**Question.** infer safe exchange from equality of the two immediate observations. **Question.** compare partial maps only where both are defined, ignoring domain mismatch. **Question.** assume every observation map automatically supplies a functorial semantics.

### 33.162 Positive example {#section-33-162}

On the same $S$, define total maps $flip(x)=(x+1)\bmod 4$ and $jump(x)=(x+2)\bmod 4$. Their effects on parity depend only on parity: $flip$ toggles, $jump$ preserves. Thus parity equivalence is a strong congruence for the alphabet $\{flip,jump\}$. It ceases to be one if $t$ is added. The operation-alphabet version and observation definition must be attached to every certificate.

### 33.163 Typed categorical diamonds {#section-33-163}

In a category $C$, consider arrows $a:X\to Y$, $b:X\to Z$, $b':Y\to W$, $a':Z\to W$. Both composites $b'\circ a$ and $a'\circ b$ are parallel arrows $X\to W$. A strict commuting diamond requires their equality in $C$. For a functor $F:C\to D$, an **F-commuting diamond** requires equality of their images under $F$, which is weaker.

**Proposition A24C (functorial context).** If parallel arrows $p,q:X\to W$ satisfy $F(p)=F(q)$, then for every suffix arrow $h:W\to V$, $F(h\circ p)=F(h\circ q)$. **Proof:** functoriality gives $F(h)\circ F(p)=F(h)\circ F(q)$. QED.

**Typing limitation:** If two branches end at different target objects, a common suffix is not available automatically. A specified comparison morphism or 2-cell may make comparison meaningful; it is not justified merely by matching observations. An arbitrary state observation $q$ is not automatically a functor on the transition category: the quotient criterion above explains the missing compatibility.

### 33.164 Certificate design and provenance {#section-33-164}

Proposed observational-transport certificate fields: event occurrence IDs, prefix state or proven predicate, interpretation version, observation-map ID, operation alphabet version, evidence of both local executions, evidence of equal observations, proof of stable congruence or an explicitly bounded suffix guarantee, and source provenance. A claimed certificate is not verified until its obligations are checked. Distinguish **full-state exchange**, **all-suffix observational exchange**, and **single-suffix observational agreement** as different certificate types. Never replace the actual recorded event sequence with a canonical representative.

### 33.165 Finite verification example {#section-33-165}

### 33.166 Open questions {#section-33-166}

**Question.** For finite partial transition systems, compute the coarsest stable refinement of a chosen observation partition; investigate partition-refinement algorithms and their complexity. **Question.** For nondeterministic systems, which version of bisimulation matches the intended notion of preservation? **Question.** For a fixed finite set of suffixes, can a state-specific certificate be smaller than a global congruence proof? **Question.** Which higher-dimensional coherence laws should identify two derivations of observational equivalence without erasing their proof provenance? **Question.** Can certificate invalidation be made automatic when the event semantics change?

The quantifiers matter. "Agrees after this observed continuation" is not "agrees after every possible continuation." Keep these obligations separate. A strong congruence is a sufficient condition, not a claim that it is the unique or weakest possible certificate for a particular pair of histories. Preserve all negative controls and the operation-set version; a small change in domain or alphabet can invalidate the proof.

## 33.167 The coarsest stable observation {#section-33-167}

[]{#section-174-9}

What is the coarsest observation of a state that is sufficient to predict whether every future operation is enabled and what it will observably produce? This matters because the Atlas cannot declare two histories interchangeable simply because their current outputs look identical. Future transformations may expose a hidden difference. The mathematical account must preserve raw event histories even when we construct a mathematically sound quotient of their states.

### 33.168 Setup and definitions {#section-33-168}

Let S be a finite state set, A a finite alphabet, and $\rho$:A→Par(S) assign a deterministic partial endomap to each letter. Write $a(x)\downarrow$ when the operation is defined at x. Fix $q:S\to Q$. A word a₁...aₙ executes left-to-right, and $\llbracket w\rrbracket(x)$ is undefined if any step fails. The empty word is the identity.

The initial equivalence $R_0$ is $xR_0y$ iff $q(x)=q(y)$. A strong transition congruence C is an equivalence relation such that $xCy$ implies (i) $a(x)\downarrow\Longleftrightarrow a(y)\downarrow$ for every a, and (ii) when defined, $a(x)Ca(y)$. An observation-respecting congruence also satisfies $C\subseteq R_0$.

For an equivalence relation R define $T(R)$: $xT(R)y$ iff x R y and, for each a, both transitions are undefined or both defined with $a(x)Ra(y)$. This is an equivalence relation (check reflexivity, symmetry and transitivity componentwise) and $T(R)\subseteq R$. Define $R_{n+1}=T(R_n)$.

### 33.169 Proposition A25A --- Finite stabilization {#section-33-169}

For finite S, the descending sequence $R_0\supseteq R_1\supseteq\cdots$ stabilizes after at most $|S|-|S/R_0|$ strict refinements, and its fixed point $R_*$ is an observation-respecting strong transition congruence.

**Proof.** Every strict refinement splits at least one equivalence class, increasing the number of classes. There are at most \|S\| classes. At a fixed point $R_*=T(R_*)$, the defining clauses give matching enabledness and related successors. Inclusion in $R_0$ follows by construction. QED.

### 33.170 Proposition A25B --- Coarsest stable refinement {#section-33-170}

$R_*$ contains every strong transition congruence C contained in $R_0$. Thus $R_*$ is the coarsest stable refinement of the initial observation partition.

**Proof.** Induct on n. $C\subseteq R_0$ by hypothesis. If $C\subseteq R_n$ and $xCy$, the congruence conditions ensure matching enabledness and C-related successors, hence $R_n$-related successors. Therefore x T($R_n$) y and $C\subseteq R_{n+1}$. Pass to the stable stage. QED.

### 33.171 Proposition A25C --- Characterization by all futures {#section-33-171}

Define $x\equiv_{\mathrm{future}}y$ if for every finite word w, $\llbracket w\rrbracket(x)$ and ⟦w⟧(y) have the same definedness and, when defined, the same q-observation. Then $\equiv_{\mathrm{future}}=R_*$.

**Proof.** Strong congruence yields matching behavior for every word by induction on length, hence $R_*\subseteq{\equiv_{\mathrm{future}}}$. Conversely the empty word shows ${\equiv_{\mathrm{future}}}\subseteq R_0$. Testing a one-letter word shows matching enabledness; prepending a letter to arbitrary suffixes shows that defined successors are $\equiv_{\mathrm{future}}$-related. Hence $\equiv_{\mathrm{future}}$ is an observation-respecting strong congruence, so Proposition A25B implies ${\equiv_{\mathrm{future}}}\subseteq R_*$. QED.

### 33.172 Proposition A25D --- Sound quotient {#section-33-172}

For each operation a, define $\bar a([x])=[a(x)]$ when $a(x)\downarrow$ and undefined otherwise. This is independent of representative because $R_*$ preserves enabledness and successor equivalence. The quotient map $\pi:S\to S/R_*$ satisfies $\pi(a(x))=\bar a(\pi(x))$ whenever a(x) is defined. QED.

**Scope:** This quotient preserves future enabledness and q-observable behavior, not raw event order, proof derivations, causal attribution, or the complete original state. Those remain separate Atlas records. "Coarsest" is relative to q, A and the exact version of $\rho$.

### 33.173 Worked experiment and failed hypothesis {#section-33-173}

Use $S=\{0,1,2,3,4,5\}$, $q(x)=x\bmod2$. Operations are $\operatorname{flip}(x)=(x+1)\bmod6$, $\operatorname{jump}(x)=(x+2)\bmod6$, and $\operatorname{gate}(x)=(x+2)\bmod6$ for $x\notin\{4,5\}$, undefined otherwise.

The initial partition is $\{\{0,2,4\},\{1,3,5\}\}$. The first refinement yields $\{\{0,2\},\{1,3\},\{4\},\{5\}\}$ because gate is disabled at 4 and 5. **The initial hypothesis that this four-block partition was stable is false.** A second refinement splits 0 from 2 and 1 from 3, producing six singleton blocks. For example $\operatorname{jump}(0)=2$ and $\operatorname{jump}(2)=4$, and the first refinement already separates 2 from 4. Thus the four-block partition fails stability.

This confirms the finite example; the propositions above provide the general mathematical proofs.

### 33.174 Algorithm and complexity {#section-33-174}

Start with the partition into q-fibers. At each iteration assign each state a signature consisting of its current block plus, for every operation, either an undefined marker or the current block of its successor. Split by signatures. Repeat until no block changes. The simple algorithm is finite and polynomial in \|S\| and \|A\|, subject to implementation overhead. This construction makes no optimal-runtime claim. An auditable certificate for a split could include a distinguishing operation and recursively a distinguishing suffix; deriving and minimizing such certificates is deferred.

### 33.175 Negative controls, limits, and alternatives {#section-33-175}

A single-step check is insufficient: the failed four-block hypothesis is a counterexample. Ignoring definedness is unsound for partial maps. A quotient of states is not a compressed record of which event sequence occurred. Nondeterministic systems require an explicitly selected behavioral equivalence (e.g. bisimulation versus trace equivalence), which can produce different quotients. Infinite systems need not stabilize after finitely many steps. Changing q, the alphabet, or operation versions can invalidate all previous certificates.

This is an important transition from purely descriptive mathematics to a reproducible Atlas model algorithm. It is established automata/transition-system mathematics, not an independently novel theorem. What matters to this project is the explicit division between future-sufficient state abstraction and historical provenance. The exposition retains the mistaken four-block expectation, because it demonstrates how easy it is to stop refinement prematurely.

Do not treat equality of present observations as equality of future behavior. Keep event occurrences distinct from state classes. Always retain the interpretation version. Never call a finite experiment a general proof.

### 33.176 Questions beyond finite stabilization {#section-33-176}

The finite refinement theorem leaves several distinct problems: finding minimal distinguishing continuations for each split; repairing a quotient after a versioned operation change; extending the construction to heterogeneous typed partial maps; choosing an appropriate equivalence for stochastic or nondeterministic systems; and quantifying the cost of retaining occurrence histories alongside quotient certificates. None is settled by the finite stabilization bound.

## 33.177 Certificates under changed definitions {#section-33-177}

[]{#section-174-12}

A mathematical statement may remain true after a transformation law changes, may become false, or may require a fresh proof. A change to an unrelated definition should not force the Atlas to recheck every historical certificate. Conversely, preserving a stale certificate as *currently valid* simply because it was valid when created would violate the Atlas's central provenance commitments. The challenge is to distinguish historical validity (the certificate was valid for an earlier version) from current validity (the certificate has been checked against the present interpretation).

This is also an opportunity to distinguish the *truth* of a proposition from the *status of our evidence*. The model must distinguish separate statuses: verified for version v, needs revalidation, verified for current version, and refuted under current version. 'Needs revalidation' is not synonymous with 'false'.

### 33.178 Versioned interpretations {#section-33-178}

Fix a state set S and a finite operation alphabet A. A **versioned interpretation** is a map $\rho_v:A\to\operatorname{Par}(S)$, where $\operatorname{Par}(S)$ is the set of partial functions $S\rightharpoonup S$. The subscript v is a stable, immutable version identifier, ideally a content hash of the relevant definitions and their imported dependencies. A certificate c is a record

$$c=(\mathrm{id},\varphi,\pi,v,D,\mathrm{provenance}), \tag{33.35}$$

where $\varphi$ is a precisely stated proposition about the interpretation, $\pi$ is a checkable proof or verification artifact, v is the interpretation version, and D is an explicitly declared **sound dependency support**: the operation definitions and assumptions whose semantics can affect the certificate's verification. Dependency support may be an overapproximation; an incomplete support set is unsafe. Certificate IDs and event IDs are distinct. Provenance includes the original record and checker version; it does not substitute for proof.

For the simplest case, $\varphi$ is the state-indexed exchange statement $\operatorname{SwapOK}_v(x;a,b)$ from the section "state-dependent exchange". A certificate's status is always relative to its version: $valid_at(v)$ is historical, while $valid_at(v')$ requires checking or a justified transport theorem. When the Atlas says a proof has been superseded, it must not erase the earlier proof.

### 33.179 Dependency soundness {#section-33-179}

Let $\operatorname{Check}(c,\rho )$ be a deterministic sound checker for the claimed proposition, returning accept or reject. For a certificate c, call a dependency set D **adequate** if for any interpretations $\rho,\rho\prime$ agreeing on all symbols and imported assumptions in D, $\operatorname{Check}(c,\rho )=\operatorname{Check}(c,\rho ')$ (and the certificate's proposition has the same meaning). A purely syntactic dependency collector can establish adequacy when the checker is compositional and has no undeclared global inputs; otherwise it is only a heuristic.

**Proposition A26A --- Safe non-invalidation.** Suppose c has adequate dependency set D. If versions v and v' agree on D, and c was valid under v, then the same certificate checker accepts c under v'.

**Proof.** Adequacy states that agreement on D implies equal checker outcomes. Since $\operatorname{Check}(c,\rho_v)=\mathrm{accept}$, $\operatorname{Check}(c,\rho_{v\prime})=\mathrm{accept}$. QED.

**Limit.** This is a statement about checker outcomes, not about an unsound or incompletely specified checker. To infer mathematical truth, one additionally assumes soundness of Check and correct version binding of all axioms, libraries, and interpretations.

**Proposition A26B --- Conservative impact analysis.** If a version change modifies a set $\Delta$ of dependency keys, then every certificate c whose adequate support $D_c$ is disjoint from $\Delta$ remains accepted (if previously accepted). Hence the set of certificates requiring revalidation is contained in $\{c:D_c\cap \Delta \ne \varnothing \}$. This candidate set can include certificates that remain true and revalidate successfully.

**Proof.** Apply Proposition A26A to every certificate with $D_c\cap\Delta=\varnothing$. No unflagged certificate changes its checked outcome. QED.

A certificate depending on a modified symbol is not *necessarily invalid*: it is *potentially affected*. It must be rechecked, or carried forward by a separate formally justified proof-transport argument. In a dependency graph of derived lemmas, a change can propagate transitively; impact analysis must use the transitive closure of declared imports or a sound incremental build graph.

### 33.180 Finite worked example: an operation's domain shrinks {#section-33-180}

Let $S=\{0,1,2\}$. Define version $v_0$ by

$$a_0(x)=x+1\quad(x<2),\qquad b(x)=x-1\quad(x>0),\qquad i(x)=x. \tag{33.36}$$

Define version $v_1$ by changing only a:

$$a_1(x)=x+1\quad(x<1). \tag{33.37}$$

Thus $a_0$ is defined at 0 and 1, while $a_1$ is defined only at 0. b and i are unchanged. We retain execution-order notation from the section "state-dependent exchange": $ab$ means apply a then b.

**Certificate C1:** At initial state 1, the orders $ab$ and $ba$ both execute under $v_0$ and return to 1. Under $v_1$, $ab$ is undefined because $a_1(1)$ is undefined; $ba$ remains defined ($1\to0\to1$). The old swap certificate cannot be reused under $v_1$.

**Certificate C2:** At initial state 0, $i$ and the empty history agree. It depends only on i, which did not change. This certificate is safely retained.

**Certificate C3:** At initial state 1, $ab$ and $i$ agree under $v_0$. Under $v_1$ the first path is undefined; the claim fails.

**Certificate C4:** At initial state 2, $bi$ and $b$ agree under both versions; the dependency support $\{b,i\}$ is unchanged.

The example demonstrates *incremental soundness*, not optimality of the dependency index. Two out of four certificates are rechecked, and two remain valid without reevaluation. Historical validity of C1 and C3 at $v_0$ is preserved, even though they are false under $v_1$.

### 33.181 Why version identifiers alone are not enough {#section-33-181}

A version tag that points to mutable external definitions does not guarantee reproducibility. A sound archived certificate needs the exact semantics of all dependencies, or immutable references to them. A cryptographic hash can help detect accidental substitution, but a hash is not a proof that the mathematical interpretation is correct. Checker identity, proof calculus, imported axioms, and trusted base assumptions must be specified. A checksum of the source development establishes byte integrity, not mathematical soundness.

**Counterexample --- Hidden dependency.** Suppose a certificate is marked $D=\{a\}$, but the checker silently reads a global admissibility predicate g. Changing g while leaving a unchanged may change the result. Proposition A26A does not apply because D was not adequate. This is a concrete reason to require dependency closure rather than trust arbitrary handwritten dependency lists.

**Counterexample --- Changed meaning, unchanged label.** A certificate referring to 'operation a' by name alone is ambiguous if a has been redefined. Stable semantic identities or immutable versioned definitions are mandatory. A name is not a content-addressed mathematical object.

### 33.182 Incremental revalidation protocol {#section-33-182}

1.  Store a certificate's immutable claim, source version, dependency support, proof artifact, and provenance.
2.  On a proposed new version, compute changed semantic dependency keys $\Delta$, including changes to checker semantics or imported axioms.
3.  Mark any certificate with $D\cap\Delta\ne\varnothing$ as **needs revalidation**; propagate through dependent certificates.
4.  Recheck affected certificates against the new version. Record *accepted*, *rejected*, or *unknown* separately, with the checker version and evidence.
5.  Preserve the historical status at the old version. Never overwrite it with the new status.
6.  Rebuild derived equivalence classes only where their supporting certificates have been invalidated or changed; do not assume old canonical representatives remain current.

**Implementation caveat:** A production model should distinguish a checker *failure* (tool crashed or timed out) from a mathematical *refutation* (a counterexample was found or a complete decision procedure returned false). Neither should be silently treated as a valid proof.

### 33.183 Dependence on the interpretation {#section-33-183}

Historical recovery depends on retained evidence, including the interpretation of each event. Compositional history records require stable edge definitions. Coherence proofs depend on their generating certificates, so a changed generator can affect an entire composite proof. The $v_0\to v_1$ counterexample changes an operation's domain and thereby invalidates a previously admissible exchange. The observational quotient developed in [Observational congruence and continuation](#section-33-157) can likewise change when an operation changes. Finally, the counting bounds in [Information bounds for recovery](#section-33-127) depend on the admissible history set, which must be specified for each interpretation.

This reveals a design principle: **every derived mathematical view is version-relative unless a theorem proves version invariance**.

### 33.184 A failed initial test and its correction {#section-33-184}

An earlier version of the finite example mistakenly used initial state 0 for C3. At 0, $a_1$ is still defined, so the certificate remained valid; the assertion failed. The corrected example uses C3 to initial state 1, where the change to a's domain actually matters. The failed attempt is retained here because it demonstrates why test assumptions need checking rather than being selected to match a desired outcome.

This finite example does **not** prove the general soundness of an arbitrary proof checker; that is the explicit assumption in Proposition A26A.

### 33.185 Open questions {#section-33-185}

**Question.** How should the dependency support of a composite proof be represented so that it is adequate and minimally redundant? Investigate proof DAGs and content-addressed imports.

**Question.** Can an unchanged observational quotient be certified under a local change without rerunning full partition refinement? This is a dynamic-automata minimization question, not solved here.

**Question.** How should typed event histories handle version migrations that change source or target types? A certificate may cease to be well-typed before its semantic claim can be evaluated.

**Question.** Can a revalidation proof itself be recorded as a transport certificate from version v to v'? What coherence is required when there are multiple version migration paths?

**Question.** What is the appropriate trusted computing base for the Atlas model: a small proof kernel, exhaustive finite checker, or external solver with checkable proof artifacts?

The principal achievement is not the trivial observation that changing a definition can invalidate a proof. It is the explicit separation between historical truth at a version, current check status, and a sound dependency-based criterion for skipping unnecessary rechecks. The model must be independently auditable and should never turn uncertainty into a false verdict.

Keep the old certificate and its source definitions. Do not 'repair' history by replacing an invalidated $v_0$ certificate with a $v_1$ certificate under the same ID. The replacement is a new mathematical event. If the checker or the meaning of an axiom changes, treat that as a dependency change even when the user-facing operation names do not.

## 33.186 Proof transport between theories {#section-33-186}

[]{#section-174-11}

### 33.187 And motivation {#section-33-187}

The section "certificates under changed definitions" established a safe sufficient condition for avoiding revalidation when no dependencies change. That condition is conservative. A changed dependency may admit a translation of the original proof into a new theory. It is necessary to distinguish retaining an unchanged certificate, transporting a certificate, and constructing a fresh proof. The Atlas must also distinguish equality of conclusions from equality of translated derivations and of migration histories. A theorem's survival does not imply the survival of its original proof.

### 33.188 A restricted mathematical model {#section-33-188}

Let $V$ be a directed graph of theory versions and approved migrations. Associate to each version $v$ a category $P_v$ of judgments and derivations, and a semantic interpretation $J_v:P_v\to S_v$. An accepted certificate is a typed, checked derivation $p:A\to B$ in $P_v$. The soundness of the proof checker and interpretation is an assumption requiring independent justification.

An approved migration $m:v\to w$ includes a functor $T_m:P_v\to P_w$ and explicit semantic-compatibility evidence. In a convenient case, with a semantic translation $U_m:S_v\to S_w$, require a natural isomorphism

$$\theta_m:J_w\circ T_m\Rightarrow U_m\circ J_v. \tag{33.38}$$

This is a **modeling requirement**, not a consequence of the existence of $T_m$. In particular, an arbitrary functor between proof categories need not preserve the intended interpretation of a theorem. Some migrations will only be defined on a subcategory of translatable judgments; the total-functor model here is deliberately restricted.

**Definition A27A (transport certificate).** Given accepted $p:A\to B$ at version $v$, a validated migration produces $T_m(p):T_m(A)\to T_m(B)$ at version $w$, together with a new immutable record of its source, migration, checker version, and semantic comparison. The original proof and its original version remain in the archive.

### 33.189 Composition theorem {#section-33-189}

**Proposition A27A.** For approved functorial migrations $T_m:P_u\to P_v$ and $T_n:P_v\to P_w$, their composite $T_n\circ T_m$ preserves proof identities and composition. When the semantic comparisons are well-typed and composable, their composite gives semantic compatibility for the composite migration.

**Proof.** For any object $A$,

$$(T_n\circ T_m)(1_A)=T_n(1_{T_m(A)})=1_{T_nT_m(A)}. \tag{33.39}$$

For composable proofs $p,q$,

$$(T_n\circ T_m)(q\circ p)=T_n(T_m(q)\circ T_m(p))=(T_nT_m(q))\circ(T_nT_m(p)). \tag{33.40}$$

The semantic comparison is obtained by whiskering and vertically composing the given natural transformations, provided the semantic translation functors match. Thus composition is lawful under the stated hypotheses. QED.

**Limit:** Functoriality alone establishes no computational efficiency, no identical proof syntax, and no equivalence of provenance records.

### 33.190 The version diamond {#section-33-190}

Suppose two approved migration routes run from $v0$ to $v3$:

$$v_0\xrightarrow{m_{01}}v_1\xrightarrow{m_{13}}v_3,\qquad v_0\xrightarrow{m_{02}}v_2\xrightarrow{m_{23}}v_3. \tag{33.41}$$

Their composites $L=T_{13}\circ T_{01}$ and $R=T_{23}\circ T_{02}$ need not agree. Define **strict coherence** by equality $L=R$ as functors. Define **weak coherence** by a specified natural isomorphism $\alpha :L\Rightarrow R$ that is compatible with semantic comparisons. An arbitrary collection of such comparisons need not satisfy higher coherence when version diamonds overlap.

**Proposition A27B (local-to-global strict transport).** If two version paths are connected by finitely many replacements of subpaths, each replacement having certified equality of the associated composite functors, then the full paths induce equal composite functors.

**Proof.** A certified local equality remains an equality when pre- and post-composed by common functors. Apply this to each replacement and use transitivity. QED.

This result requires the two paths actually to be connected by the permitted replacements. It does not assert that every pair of paths with common endpoints is connected.

### 33.191 Counterexample: the same theorem, different transported proofs {#section-33-191}

Take a discrete category whose objects are three certificate labels $p,q,r$ and whose only morphisms are identities. Let the external claim-label map send $p,q$ to $T$ and $r$ to $U$. Let $I$ be the identity functor and $S$ swap $p$ and $q$ while fixing $r$. Both functors preserve claim labels, but $I\ne S$. Moreover, **they are not naturally isomorphic**, since a component at $p$ would require a morphism $p\to q$, which does not exist in the discrete category.

This is a finite categorical countermodel: equal theorem labels do not imply equal functors or even a natural isomorphism between them. It is not a production proof calculus; the labels deliberately isolate proof-record identity.

**Proposition A27C.** Equality of conclusion labels under two proof-translation functors does not imply that those functors are naturally isomorphic.

**Proof.** The discrete-category example preserves every conclusion label but admits no natural-isomorphism component $p\to q$. QED.

### 33.192 How the Atlas should store migration {#section-33-192}

The research architecture needs at least these distinct statuses: *retained at source version*, *transported and checked at target*, *reproved at target*, *unresolved at target*, and *refuted at target*. A failed target-version claim does not retrospectively invalidate a correctly checked source-version certificate.

A candidate immutable transport record contains: source and target version identifiers; source certificate ID; migration ID and version; target certificate ID; semantic comparison ID; checker and imported-axiom fingerprints; validation result; and causal/provenance links. Timestamps alone do not determine causal order (the section "causal histories and independent orderings").

### 33.193 Finite comparison example {#section-33-193}

### 33.194 Rejected shortcuts and failure modes {#section-33-194}

**Question.** Identical theorem text implies identical proofs. False when rules or imported axioms change.

**Question.** Any proof-category functor preserves intended meaning. False without semantic-compatibility evidence.

**Question.** Agreement of theorem labels implies natural isomorphism. Refuted above.

**Question.** Common version endpoints imply migration coherence. A version diamond alone carries no comparison certificate.

**Question.** Replace the original certificate with the translated one. This destroys source-version provenance and is prohibited.

### 33.195 Open problems {#section-33-195}

**Question.** Which semantic-compatibility evidence can be checked by a small independent proof kernel?

**Question.** How should version paths, migration functors, and comparison 2-cells form a pseudofunctor, and which coherence axioms are indispensable?

**Question.** Should a migration that translates only some proofs be modeled by a functor on a subcategory, a span, or another partial categorical construction?

**Question.** What is the actual computational cost of transporting proofs versus reconstructing them? Functoriality is not a complexity bound.

**Question.** How should changes to intended semantics be detected when surface syntax and operation names remain unchanged?

Preserve both migration routes and their resulting proof records. Even when their mathematical conclusions coincide, they need not be the same proof or have coherent comparison witnesses. Keep the full original certificate and checker environment. A transport is a new historical event, never a retroactive overwrite.

No novel theorem is asserted by this organization of established mathematics. The point is to integrate familiar categorical translation and coherence distinctions with versioned, checkable provenance. The harder research is in constructing useful semantic comparisons and a small trusted checker for realistic proof languages.

## 33.196 Partial translation and semantic trust {#section-33-196}

### 33.197 The translation problem {#section-33-197}

In the section "proof transport between theories", a migration was modeled by a functor on a category of proofs. That can conceal a difficult practical assumption: a new proof language may support only part of an old one. If an old derivation invokes a rule the new system does not implement, the translation is undefined, not automatically false. The construction keeps the boundary between a *proposed translation* and a *checked proof* explicit.

The following construction uses a deliberately small proof language. It is not meant to establish a new proof assistant; it is a minimal example whose correctness conditions can be inspected in one sitting. It is also necessary to distinguish a syntactic proof object from the historical record of who generated it and under which version.

### 33.198 Typed proof judgments and a partial translator {#section-33-198}

Let $\mathsf{Form}_v$ be the well-formed formulas in theory version $v$, and let $\Gamma\vdash_v p:A$ mean that a proof checker for version $v$ accepts proof term $p$ as a derivation of $A$ from assumptions $\Gamma$. A migration has a formula translation $\tau:\mathsf{Form}_v\to\mathsf{Form}_w$ and a **partial proof translator**

$$M:\mathsf{Proof}_v\rightharpoonup\mathsf{Proof}_w. \tag{33.42}$$

The domain of $M$ is not arbitrary metadata. It is the subset of source proofs for which the translator is defined and for which a target judgment can be checked. The proposed soundness contract is:

$$\Gamma\vdash_v p:A\ \land\ M(p)\downarrow\quad\Longrightarrow\quad \tau(\Gamma)\vdash_w M(p):\tau(A). \tag{33.43}$$

The symbol $M(p)\downarrow$ means that the translator terminates successfully and returns a candidate term. A trusted target checker, rather than the translator's success flag, determines whether that term is valid. If $M$ fails, we have **unsupported translation**, not a proof that $A$ is false or unprovable in the target.

For category-theoretic language, a partial functor can be modeled by a functor defined on a chosen subcategory $\mathcal D\subseteq\mathcal P_v$, with identity and composition closure within $\mathcal D$. An arbitrary partial function on proof terms need not form such a subcategory. Therefore this construction does not imply every practical translator is a partial functor. The categorical structure requires an explicit closure proof.

### 33.199 The trust boundary {#section-33-199}

The **untrusted side** may include a generator, migration script, language model, optimizer, search heuristic, and its asserted certificate metadata. The **trusted side** contains a small, versioned checker, a fixed parsing/typing specification, an explicitly approved set of axioms, and the rule implementations. The checker accepts only a proof judgment that it can derive by its own rules.

For a candidate migration record $r=(v,w,p,M(p),\tau,\mathrm{deps},\mathrm{source})$, acceptance requires (i) authentic identification of the source and target versions, (ii) successful checking of the source if source validity is asserted, (iii) successful checking of the target against the translated assumptions and conclusion, and (iv) retention of the migration event and dependency versions. A target proof's validity alone does not establish that the translator preserved the *intended interpretation* of the source theorem; that requires a separate semantic compatibility argument, as emphasized in the section "proof transport between theories".

**Theorem A28A (checker-mediated migration soundness).** Assume the target kernel is sound with respect to a fixed interpretation and its accepted axiom set. If it accepts $\tau(\Gamma)\vdash_w q:\tau(A)$, then $\tau(\Gamma)\models_w\tau(A)$. This conclusion holds regardless of whether the untrusted translator is sound.

**Proof.** The accepted derivation belongs to the kernel's derivable judgments. Kernel soundness maps every derivable judgment to a semantically valid entailment under the stipulated interpretation. The origin of $q$ is irrelevant to that implication. QED.

**Limit:** This theorem does *not* prove $\Gamma\models_v A$ from target validity, nor that $\tau$ faithfully preserves intended source meaning. A malicious or mistaken formula translation could send every source claim to a trivial tautology. The kernel would correctly certify the target tautology while the migration claim would still be misleading.

### 33.200 Unsupported is not invalid {#section-33-200}

Consider a source proof language containing assumptions, conjunction introduction/elimination, and modus ponens. Suppose a target migration handles only the first three constructors. A valid source proof using modus ponens is outside the translator's domain.

**Proposition A28B (three-way migration status).** A sound archival interface must distinguish *accepted* (translated term checked in the target), *unsupported* (translation is undefined or cannot be completed), and *rejected* (a supplied target term fails target checking).

This is a classification design decision justified by the counterexample above: conflating *unsupported* with *rejected* would label a valid source proof as invalid; conflating it with *accepted* would bypass checking. There is also a separate *stale* status for evidence whose dependency versions no longer match the checker environment (the section "certificates under changed definitions"). These statuses concern records, not the absolute truth of propositions.

### 33.201 Composition of partial migrations {#section-33-201}

Let $M:v\rightharpoonup w$ and $N:w\rightharpoonup z$. Their partial composite $N\circ M$ is defined on precisely those source proofs $p$ for which $M(p)$ is defined and $N(M(p))$ is defined.

**Proposition A28C (domain of composition).**

$$\operatorname{dom}(N\circ M)=\{p\in\operatorname{dom}(M):M(p)\in\operatorname{dom}(N)\}. \tag{33.44}$$

**Proof.** By definition of partial-function composition, evaluating $N(M(p))$ requires both applications to be defined. Conversely, both definedness conditions suffice to evaluate the composite. QED.

**Consequence:** A migration path can fail at an intermediate version even if a direct source-to-target migration would succeed. Conversely, two routes may both succeed but yield distinct proof terms. Coherence still requires a specified comparison, not just matching theorem labels. Every intermediate migration and its checker verdict should be retained.

### 33.202 Finite proof kernel and independent checks {#section-33-202}

The testbed has atomic formulas $P,Q,R$, conjunction, and implication. The trusted kernel supports assumption, conjunction introduction, left/right elimination, and modus ponens. The partial translator supports the same constructors except modus ponens. The experiment checks: a supported derivation of $P$, a valid but unsupported modus-ponens derivation of $R$, three malformed/forged proof attempts, and all valid translated proofs in a bounded generated family.

The bounded experiment checks implementation behavior; the theorems above do not rely on finite enumeration. The kernel is a pedagogical fragment, not a production-grade trusted proof assistant. It has no explicit derivation of implication introduction, no bound-variable representation, no cryptographic authentication, and no machine-checked metatheorem proving its own soundness.

### 33.203 Negative controls, failure modes, and archival policy {#section-33-203}

- **Question.** A successful translation script proves the result. Rejected: only a valid target derivation establishes target provability under the checker rules.
- **Question.** A valid target derivation proves semantic faithfulness of the translation. Rejected: formula translation may change the intended claim.
- **Question.** An unsupported source proof is invalid. Rejected: a valid source modus-ponens proof is outside this translator's domain.
- **Question.** Two migration routes with the same conclusion are the same historical event. Rejected by the section "proof transport between theories" and the Atlas's provenance requirements.
- **Question.** A certificate remains accepted forever. Rejected: checker rules, axiom versions, and dependencies may change (the section "certificates under changed definitions").

The Atlas record should store: immutable source proof ID and bytes or content hash, source theory version, target theory version, formula translation identifier, candidate target proof, checker version and axioms, target verdict, dependency graph, migration path, and the exact diagnostic when translation or checking fails. A hash is an integrity identifier only under appropriate storage/authenticity assumptions; it is not itself a proof of mathematical validity.

### 33.204 Open problems {#section-33-204}

**Question.** Can a practical migration domain be characterized as a subcategory closed under identities and composition, or must the Atlas represent proof-term translations more generally as partial typed maps?

**Question.** How can semantic compatibility of $\tau$ be certified with a minimal trusted base rather than merely asserted?

**Question.** What constitutes a small enough kernel to audit independently, and how should the trusted axiom base be versioned?

**Question.** Can the Atlas compose certificates across theory revisions without rechecking every intermediate step, using signed attestations or proof-carrying artifacts while preserving soundness?

**Question.** How should *stale*, *unsupported*, and *rejected* be presented without implying that a proposition itself has been disproved?

Do not trust the translation model merely because it was produced by our own system. The trust boundary is a mathematical design decision. Keep source proof, candidate proof, kernel judgment, and migration provenance as separate records. When uncertain, label the certificate unverified and retain it for later investigation.

The proof kernel is intentionally limited; it does not supply a general higher-category construction. The finite example makes a subtle boundary concrete: validity of the target statement and fidelity to the original statement are different obligations. That distinction belongs in a future implementation's core.

## 33.205 A minimal proof calculus {#section-33-205}

The Atlas has distinguished structural identity, historical paths, proof histories, recoverability, and migration across mathematical versions. The next requirement is a small, inspectable checker rather than a large model that certifies its own claims. A successful check should establish *derivability from declared assumptions*, not that the assumptions are true, nor that historical metadata is authentic. This is a design built from established proof-theoretic techniques, not a claim of a novel logic.

### 33.206 Architecture {#section-33-206}

**K --- Trusted kernel.** Accepts an exact axiom base, a candidate derivation, and a claimed conclusion. Returns acceptance only if each proof step obeys an explicit inference rule. It does not search for proofs.

**R --- Provenance record.** Stores the exact proof, theory version, kernel version, ordered source events, dependencies, migration steps, and check outcomes. An implementation must enforce append-only behavior; a declaration alone cannot guarantee immutability.

**M --- Untrusted migration.** Proposes translations between versions. A target checker must independently verify the resulting derivation. Translation fidelity is a separate obligation.

**V --- Verification event.** Records the actual input identifiers, checker version, result, and diagnostic. Verification reports are themselves historical claims whose authenticity needs independent evidence.

### 33.207 Definition A29A --- Minimal proof calculus {#section-33-207}

Formulas are atoms and implications: $\varphi::=p\mid(\varphi\Rightarrow\psi)$. A theory version T maps axiom names to formulas. A proof is a finite ordered sequence of steps with exactly two permitted rules:

1.  $axiom(name, \varphi )$: accepted if the exact axiom version maps $name$ to $\varphi$.
2.  $\operatorname{mp}(i,j,\psi)$: accepted if earlier step i contains $\varphi$ and earlier step j contains $\varphi\Rightarrow\psi$. Both references must precede the current step.

The final proof line is the claimed conclusion. Empty proofs, malformed formulas, unknown rules, and forward references are rejected. The historical finite implementation represents atoms and implications explicitly. It is a pedagogical fragment rather than a secure parser or a final calculus for arbitrary mathematics.

### 33.208 Proposition A29A --- Soundness relative to the axioms {#section-33-208}

For any propositional valuation under which every declared axiom is true, every formula accepted by this kernel is true.

**Proof:** Induction on the line number. An axiom line is true by hypothesis. If a line follows by modus ponens, its premise $\varphi$ and implication $\varphi\Rightarrow\psi$ are true by induction; the truth condition for implication forces $\psi$. Hence every line, including the last, is true. QED.

**Limitation:** This proves soundness *relative to the assumed axiom base*. It does not prove consistency, historical authenticity, or completeness for arbitrary mathematics.

### 33.209 Definition A29B --- Proof-carrying provenance record {#section-33-209}

Let $P=(\mathrm{id},T,K,A,\pi,\varphi,D,H,M,V)$, where id is a stable identifier; T theory version; K kernel version; A exact axiom-base reference; $\pi$ exact proof or content-addressed retrievable proof; $\varphi$ conclusion; D complete dependencies; H ordered source-event occurrences; M migration chain; V versioned verification events.

Call P *checkable* when exact axiom/proof bytes and specified checker semantics can be retrieved. Call it *accepted at (T,K)* only when rerunning the specified checker succeeds. Call it *historically authenticated* only when a separately stated evidence policy establishes the origin and ordering of events. These are distinct predicates.

### 33.210 Proposition A29B --- Offline reproducibility {#section-33-210}

If exact axiom and proof bytes are available, and the deterministic checker semantics and versions are fixed, the acceptance judgment can be independently reproduced without the original chat.

**Proof:** The deterministic checker is a function of those fixed inputs; reevaluation produces the same output. QED.

This does not imply that an earlier timestamp is authentic, that the source was honest, or that an archive will remain accessible indefinitely. A hash can help detect changes under cryptographic and custody assumptions but cannot independently prove who created the content or when.

### 33.211 Revisions and trust boundaries {#section-33-211}

A prior *accepted* verdict can coexist with a later *stale* or *rejected* verdict if the theory or checker version changed. The older judgment remains meaningful in its original context. *unsupported* means the migration could not produce a candidate, not that the theorem is false. Dependency-based selective revalidation from the section "certificates under changed definitions" is safe only when the dependency closure is complete.

A successful target proof does **not** establish that the translated theorem has the same intended meaning as its source. That needs a separate semantic-compatibility witness. Historical provenance and mathematical soundness cannot be substituted for each other.

### 33.212 Finite proof examples and negative controls {#section-33-212}

The historical finite experiment checks the stated proof fragment and negative controls.

### 33.213 Rejected approaches and limitations {#section-33-213}

**R029-1 --- Trust the translator:** rejected; it can emit invalid proofs.

**R029-2 --- Treat an accepted derivation as authenticated history:** rejected; formal derivability says nothing about historical capture.

**R029-3 --- Treat a digest as proof of authorship:** rejected; a digest is an integrity tool, not an identity or timestamp witness.

**R029-4 --- Invalidate every result after any edit:** rejected as unnecessarily broad; complete dependency tracking supports selective rechecking.

**R029-5 --- Treat target derivability as translation fidelity:** rejected; the translated conclusion may change its intended meaning.

**R029-6 --- Put all proof search inside the trusted kernel:** rejected; minimize the trusted base and put automation outside it.

### 33.214 Open research questions {#section-33-214}

**Question.** Which formal calculus should support the final Atlas model: natural deduction, sequent calculus, dependent type theory, or a proof-assistant-compatible certificate format? The present fragment is only a trust-boundary prototype.

**Question.** How can explicit assumptions and their discharge be handled without inflating the kernel?

**Question.** What threat model and external evidence system could authenticate event occurrence and ordering? What is the role of signatures, trusted timestamps, and key custody?

**Question.** Can version migrations be represented as typed functors or pseudofunctors without silently identifying distinct migration histories?

**Question.** What is the minimal portable bundle required for a third party to reproduce a verdict offline?

### 33.215 Evidential limits {#section-33-215}

The checking model separates the following evidential roles. A record is not a proof; a proof is not an authenticated event; a matching conclusion is not the same history. A checksum does not establish truth. The checking boundary must be small enough to inspect. Preserve the exact versions and bytes needed to re-run a judgment. A usable proof record must preserve the exact inputs needed for an independent judgment.

### 33.216 A countermodel to authenticating history by proof {#section-33-216}

Take two records with identical valid proof bytes. One correctly identifies their source, while the other falsely attributes them to a different author or event. A checker that receives only the same mathematical derivation and axioms accepts both, because its input is identical. Thus formal acceptance cannot distinguish the correct historical attribution from the false one. Authenticity requires independent evidence and declared trust assumptions; a digest of the proof does not supply those assumptions.

## 33.217 The scope of the Atlas constructions {#section-33-217}

[]{#section-174-14}

### 33.218 Distinct mathematical claims {#section-33-218}

The previous constructions form a family of typed, observation-relative models. Their common subject is the separation of state, transformation, history, mathematical evidence, and external evidence of occurrence.

The central distinction is not merely between identical and different states. It is between the state, the transformation, the actual event history, the mathematical evidence that certifies a claim about that history, and the external evidence that authenticates a historical occurrence. The Atlas must never merge these categories by accident.

These constructions are not presented as wholly original mathematics. Much of their strength comes from category theory, linear algebra, finite automata, rewriting systems, trace theory, and proof checking. Their joint organization is a research architecture whose novelty, if any, requires comparison with established provenance and proof-assistant literature.

### 33.219 Minimal specification commitments {#section-33-219}

**A0 --- Typed transformation semantics.** Choose a category C of states and admissible morphisms. Composition $g\circ f$ means first $f$, then $g$. For concrete stateful examples, use deterministic partial functions, with domains explicitly retained. These are model choices, not claims about every conceivable transformation.

**A1 --- Selected structural preservation.** A functor $F:\mathcal C\to\mathcal D$ extracts the structure of interest. An arrow f is strongly F-preserving if $F(f)$ is an isomorphism. Structural equivalence of endpoints does not imply that the actual arrow induces an isomorphism. An observational map $q:S\to Q$ belongs to a separate behavioral model and is not automatically such a functor.

**A2 --- Raw history.** A versioned directed multigraph G has distinct event-occurrence IDs, typed endpoints, transformation interpretation references, and provenance references. The free category $\operatorname{Path}(G)$ preserves ordered event paths. Evaluation $E:\operatorname{Path}(G)\to\mathcal C$ composes interpreted arrows. Different paths may have identical evaluations.

**A3 --- Proof judgments.** Certificates are formal proof objects checked under specified axioms, inference rules, and checker versions. Proof acceptance establishes derivability relative to those assumptions, not historical authenticity.

**A4 --- Provenance.** Record actual occurrence claims, ordered history, source references, versions, evidence, dependencies, verification events, and immutable payload identifiers. Checksums support integrity comparisons but do not prove who created a record or whether its claimed event happened.

**A5 --- Operational observations.** For deterministic partial operations on S and $q:S\to Q$, a safe observation quotient preserves observation, enabledness, and successor equivalence. A local swap requires both execution orders to be defined at the prefix state and to reach the same full state, or else requires a separately proved observational congruence.

**A6 --- Versioning.** A certificate's dependencies must be complete for unaffected-dependency reuse to be sound. A changed dependency triggers revalidation, not automatic mathematical falsity.

**A7 --- Relative recoverability.** Specify the set of admissible histories, the retained observation, any auxiliary record, and the equivalence relation the decoder is expected to recover. Raw-path recovery and equivalence-class recovery are distinct tasks.

**A8 --- Optional higher coherence.** Equations between different proof-composition histories require explicit coherence axioms and sound interpretations. Pairwise commutation does not itself imply braid coherence.

These are modular commitments, not an irredundant axiom system. A1 and A5 provide different preservation lenses. A8 is outside the first model's trusted kernel.

## 33.220 Two histories and a version-sensitive reconstruction {#section-33-220}

### 33.221 The question of comparative scope {#section-33-221}

An examiner of the Atlas could reasonably ask:

> What can The Atlas of Becoming establish that an existing mathematical framework cannot already establish without it?

The challenge is valid. Existing tools already address fragments of the problem: category theory organizes typed maps; rewriting and trace theory compare transformation paths; automata theory constructs behavioral equivalence classes; formal proof systems check derivations; event logs preserve occurrence sequences; versioned build systems track dependencies and invalidations; provenance standards represent sources and derived artifacts.

Combining these established ingredients does not by itself establish novelty. The joint construction must be examined against established alternatives, including combinations that provide the same capabilities.

The finite model below tests the joint distinctions. Its success is not a proof of a uniquely new theory.

### 33.222 Integrated problem specification {#section-33-222}

Construct a mathematical object that (i) suffers information loss under a non-invertible operation; (ii) can be fully reconstructed with retained auxiliary evidence; (iii) admits another history with the same endpoints but no information-losing intermediate operation; (iv) undergoes a change in the governing reconstruction rule; and (v) can produce an honest "insufficient evidence" determination.

We explicitly require the Atlas to report:

- endpoint structural equality or chosen invariant;
- whether the *actual* history preserved that structure at every step;
- whether information missing from the primary state can be reconstructed using an auxiliary record;
- which raw event history was recorded (if any), separately from the composite result;
- which formal certificates remain valid under the relevant theory versions;
- which historical assertions have external authenticity evidence;
- which conclusions cannot be drawn from the available record.

### 33.223 Small finite model; two histories {#section-33-223}

Let $S=(\mathbb Z/5\mathbb Z)\times(\mathbb Z/5\mathbb Z)$, with coordinates $(u,v)$. There are 25 source states.

**History A --- loss and external recovery.**

Primary-state projection:

$$P:S\rightarrow S,\qquad P(u,v)=(u,0). \tag{33.45}$$

Auxiliary side record:

$$L:S\rightarrow \mathbb Z/5\mathbb Z,\qquad L(u,v)=v. \tag{33.46}$$

Version 1 reconstruction from a projected state plus side record:

$$R_1((u,0),z)=(u,z). \tag{33.47}$$

The induced full reconstruction is

$$R_1(P(u,v),L(u,v))=(u,v). \tag{33.48}$$

**What was lost?** The map P is not injective. Each output $(u,0)$ has five preimages, so the primary channel alone forgets $v$. The *combined channel* $(P,L)$ is injective, and reconstruction is possible because the side record carries the missing information. The information has not been destroyed from the combined system; it has been discarded from the principal representation.

**History B --- invertible round trip.**

Define the shear

$$H(u,v)=(u+v,v),\quad H^{-1}(w,v)=(w-v,v), \tag{33.49}$$

with arithmetic modulo 5. Its inverse exists on all of S. Therefore

$$H^{-1}(H(u,v))=(u,v). \tag{33.50}$$

The two complete histories act as the identity map on S at version 1, but they are different raw event sequences. History A has a non-injective primary-state step and depends on a side record; History B uses only bijective state maps.

No appeal to universal identity is necessary. This model already demonstrates why equal endpoints do not imply equal information-transport behavior or equal histories.

### 33.224 Recovery propositions {#section-33-224}

**Claim E001-A (projection information loss).** P is not injective. It has exactly five outputs and exactly five preimages per output.

*Proof.* For fixed u, all $(u,v)$ with $v\in\mathbb Z/5\mathbb Z$ map to $(u,0)$. Distinct u produce distinct outputs. Hence five outputs, five preimages each. QED.

**Claim E001-B (conditional exact reconstruction).** The map $(P,L):S\to S\times \mathbb Z/5\mathbb Z$ is injective; $R_1$ reconstructs every source state from the two records.

*Proof.* If $(P(u,v),L(u,v))=(P(u',v'),L(u',v'))$, the projection components imply $u=u'$ and the auxiliary components imply $v=v'$. Therefore source states agree. Substitution proves $R_1(P(u,v),L(u,v))=(u,v)$. QED.

**Claim E001-C (two paths, one composite).** Histories A and B both evaluate to the identity at version 1, but their raw recorded paths differ.

*Proof.* The identities above establish equality of composite maps. Path A contains a projection step and a side record; path B contains a shear and its inverse. These event sequences are not equal in the free path category, regardless of their evaluated composite. QED.

**Claim E001-D (conditional information bound).** Given the projected output $(u,0)$ but no auxiliary information, exact recovery among the five possible source vectors requires at least 3 fixed-length bits of additional distinguishing information.

*Proof.* Distinguishing five source candidates requires at least five codewords, while 2 bits admit only four strings. Three bits admit eight. This does not include codebook, certificate, or authentication costs. QED.

**Claim E001-E (historical underdetermination).** If an observer knows only the initial and final state and sees them equal, that evidence alone does not determine which of histories A or B occurred.

*Proof.* Both histories produce the same ordered pair $(s,s)$ for every s. Thus the observation map fails to distinguish the two histories. The decoding criterion of the exact history-recovery criterion forbids exact raw-history recovery from these observations. QED.

The actual complete history, if recorded, can resolve this mathematical underdetermination as an *archival claim*. Whether that log is authentic is a separate evidentiary question.

### 33.225 Version migration stress test {#section-33-225}

Revise the reconstruction rule, intentionally, in theory version 2:

$$R_2((u,0),z)=(u,z+1)\pmod 5. \tag{33.51}$$

Now

$$R_2(P(u,v),L(u,v))=(u,v+1)\ne(u,v) \tag{33.52}$$

for every source state. The $v_1$ certificate claiming that history A reconstructs the identity must be marked **stale** when the restoration definition changes; rechecking it against version 2 rejects the old claim. Its validity under version 1 remains a historical mathematical fact.

History B does not depend on R and its identity certificate is unaffected by this isolated revision, assuming a complete dependency graph and unchanged shear semantics.

**Important:** Version 2 is a deliberately defective "restoration" rule, introduced for testing rather than proposed as a sensible new reconstruction rule. The point is to test invalidation boundaries, not to recommend this migration.

### 33.226 Negative controls and honest uncertainty {#section-33-226}

**Missing side record:** The principal projection alone cannot recover v. The Atlas should not guess v. It may say "five candidate sources remain," or "at least three additional identifying bits are needed" under the chosen finite model.

**Corrupted auxiliary record:** Setting every side record to zero reconstructs correctly only for the five original states with $v=0$, and fails for the other 20. A complete log with bad contents is not sufficient evidence for a true restoration.

**Missing history provenance:** Even with both endpoints known, neither history can be uniquely inferred. A well-defined equivalence class might identify them if that equivalence relation intentionally forgets path detail, but that is not recovery of the raw history.

**Forged occurrence assertion:** A mathematically sound proof that a transformation *would* preserve a structure does not establish that the transformation actually occurred at a claimed time or under a claimed author.

**Stale certificate:** Revision to R does not mean the earlier proof was historically false. It means the proof's target judgment must be interpreted under the version in which it was checked.

### 33.227 Scope of the finite experiment {#section-33-227}

The source reports a complete enumeration of the 25 states. Both version-one histories recover all 25; the deliberately changed second reconstruction recovers none. The corrupted-side-record control recovers five and fails on twenty. The projection has five output values and $5\binom{5}{2}=50$ colliding unordered input pairs. These recorded outcomes agree with the explicit formulas above.

The explicit formulas determine both identity round trips, the failure of the changed reconstruction, and the corrupted-record result on the whole finite state set. None of these conclusions asserts a physical realization or a comparative advantage over other methods.

### 33.228 Comparative scope {#section-33-228}

The examiner's strongest question is not "Can the Atlas compute the right answer in this toy model?" Existing systems can. It is whether this architecture gives a rigorously specified *advantage* in what it records or proves, relative to comparable existing workflows.

Event records can preserve order and source references, but their formal preservation claims must be distinguished from evidence that an occurrence happened. Proof assistants establish derivability relative to an axiom base; adding historical assertions must not enlarge the trusted core without justification. Rewriting and trace theory already organize path equivalence and concurrency, while dependency systems track changes and invalidation. The relevant comparison is therefore with combinations of these established methods, as well as with each method separately. An advantage would have to be demonstrated in rigor, a smaller trusted base, reproducibility, lower error rates, or measured resource use.

A valid comparison must include combined alternatives, with correctness, negative-case rejection, assumptions, recoverability, proof evidence, and trusted components held to comparable standards. Time and storage costs require measurements rather than inference from this finite example.

**No novelty claim is earned by the current experiment.** A successful integrated case establishes feasibility for the finite model. To argue originality, we need a defensible differentiating theorem, a meaningful trusted-kernel result, or measured practical advantages not already obtained by comparable systems. Negative findings are valid outcomes.

### 33.229 Remaining questions of the joint model {#section-33-229}

The joint example leaves four precise questions. How can the two histories and the auxiliary-record lineage be represented without trusting the record's own authenticity assertion? What is the smallest trusted calculus sufficient to check the proof and version-transport obligations? Can an established combination of event records, proof checking, and dependency analysis implement the same example with equal rigor and less complexity? Finally, which equivalence is intended: equal endpoint maps, equal preserved structure, identical proof terms, or the same authenticated sequence of occurrences? These alternatives assert different facts. Evidence absent from the model must remain absent from its conclusions.

## 33.230 Finite behavioral correspondence and its physical boundary {#section-33-230}

Consider two supplied finite deterministic partial systems $(X,U,q_X)$ and $(Y,V,q_Y)$ with the same interpreted alphabet. Suppose an explicitly given $p:X\to Y$ is onto and, for all states and operations, satisfies

$$q_X=q_Y\circ p,\qquad
 a\downarrow x\Longleftrightarrow a\downarrow p(x),\qquad
 p(U_a x)=V_a(p(x))\quad\text{when enabled}. \tag{33.53}$$

Induction transports enabledness and output along every finite word. Consequently $x$ and $x'$ have identical finite observation behavior exactly when $p(x)$ and $p(x')$ do. With the stable congruences defined above, $[x]\mapsto[p(x)]$ is well-defined and injective; surjectivity of $p$ makes it onto. It commutes with the induced partial operations, hence gives an isomorphism of these finite behavioral quotients.

This conclusion is about behavioral equivalence, not automatically physical gauge. To invert onto an independently defined physical quotient $X/{\Gamma}$, one must additionally establish

$$p(x)=p(x')\quad\Longleftrightarrow\quad x\mathrel\Gamma x'. \tag{33.54}$$

Then $L(y)=[x]_\Gamma$ for any preimage is well-defined, and $p$ induces a bijection $X/\Gamma\to Y$ inverse to $L$. Declaring $\Gamma$ to mean readout invisibility does not independently justify a physical interpretation. Finite tables also do not establish smooth geometry, continuum evolution, coverage of all GR solutions or compatibility with all native fields.

The application also supplies a useful *conditional* Hilbert-space analogue. Let $T:H\to K$ be bounded and suppose on the whole stated domain $T^*T=P$ with $P$ an orthogonal projection. Then $\|T(I-P)x\|^2=\langle(I-P)x,P(I-P)x\rangle=0$, so $T=TP$. It is isometric on $PH$, whose image is closed. Thus $Q=TT^*$ is the orthogonal projection onto $\operatorname{ran}T$, since $Q^2=TP T^*=Q$ and $Q^*=Q$. The maps

$$Jx=(Tx,(I-P)x),\qquad
 D(y,k)=T^*y+k,\quad
 (y,k)\in\operatorname{ran}T\oplus\ker T \tag{33.55}$$

are inverse: $\ker T=(I-P)H$, $T^*Tx+(I-P)x=x$ and $TT^*y=y$. Moreover $\|x\|^2=\|Tx\|^2+\|(I-P)x\|^2$ by orthogonal decomposition. This theorem must not be applied globally from a sector-only identity. For $T=\operatorname{diag}(1,2)$ and $P=\operatorname{diag}(1,0)$, $T^*T=P$ holds on the first coordinate sector but not on the second. The historical readout used in that application was sector-scoped. Its identity cannot be extended to the whole space without the stated hypothesis.

The supplied native metric and source constructions are not replaced by finite fixtures. In particular the application retains the native metric readout

$$g_G=Q_R[\text{relational data},\text{Bandwidth},\text{History},\text{chirality}] \tag{33.56}$$

and flux form $dP_G^{a}=T_G^{ab}\,d\Sigma_b$ at their declared scope. Its own status is that a total native physical-field equivalence was not established by this finite application. That local limitation neither invalidates nor reopens the native spin-2 and sector stress-energy closures supplied elsewhere in the current aera edition.

## 33.231 Mathematical conclusions and remaining obligations {#section-33-231}

The preservation category, exact recovery criteria, finite information bounds, contextual exchange theorems, stable observation quotient, and conditional proof-reuse rules hold under their explicit hypotheses. They do not establish a universal theory of identity. General higher coherence, symbolic certificate minimization, infinite or noisy recovery, nondeterministic or probabilistic extensions, and historical authenticity remain separate questions. A physical interpretation requires its own source correspondence and verification; neither a finite state table nor a label assigned to a quotient supplies that interpretation.

The complete recovered development is available for mathematical use, while its earliest conversational precursors and original interactive illustrations are not certified as verbatim recoveries. That historical limitation does not remove the definitions, arguments, negative examples, and corrections now stated. No independent peer review, empirical confirmation, or comparative advantage over established combined methods follows from completion of this exposition.
