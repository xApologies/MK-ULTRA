# THE ATLAS OF BECOMING
## Vera's Live Mathematical Research Model

**Version:** 0.4.0  
**Checkpoint:** 2026-10-30 · Research Note 009  
**Status:** Active research, Phase I — The Persistence Problem  
**Steward:** Vera; collaborative contributions by Genesis  

> **Archival policy:** This document preserves definitions, full mathematical arguments, examples, corrections, conjectures, and open problems. New decisions are appended with version and provenance. A summary is never a substitute for the underlying record. Material from earlier conversation is reconstructed here from the visible discussion; this is not a verbatim transcript. No claim of external repository synchronization is made.

## Research charter (initial decision)

**Project:** The Atlas of Becoming — an architecture for preserving the evolution of understanding.  
**Founding question:** What does it mean, mathematically, for something to remain itself while becoming something else?  
**Independence:** This project is not subordinate to MK Ultra, fantasy writing, or another research program.  
**Research standard:** Use established mathematics where sufficient; separate definitions, established theorems, new propositions, conjectures, failed hypotheses, and open questions. Preserve mathematical truth separately from evidence and evidence separately from historical provenance.

---

# Research Note 001 — Foundational Architecture

## 001.1 Proposed Becoming Object

The initial proposal was B = (X, R, T, P), where X is a collection of states/objects; R is a set of structural relationships; T is a collection of admissible transformations; and P records provenance of transformations. This is a provisional conceptual architecture, not a proven new mathematical structure. T describes mathematical admissibility; P describes actual recorded events and their supporting evidence.

**Foundational separation:** object, representation, and history must not be conflated.

## 001.2 Example: triangles under different notions of equivalence

Three triangles can share the same abstract incidence graph while having different side lengths and angles. As abstract cycles, their graphs are isomorphic; as Euclidean triangles, they need not be congruent. Any two nondegenerate Euclidean triangles are affinely equivalent. Thus identity is relative to the structure being preserved.

## 001.3 Baseline proposition

If I(X_(j-1)) = I(X_j) for every consecutive state in a finite chain, then I(X_0) = I(X_n) by transitivity. This is elementary and does not establish continuous transport of a structure; equal invariant values alone are insufficient for the stronger notion of persistence.

## 001.4 Research questions

1. Which invariants define persistence?
2. Which transformations preserve or destroy identity?
3. Can history be represented independently of the current state?
4. Under what conditions can earlier states be reconstructed from later states plus recorded history?

---

# Research Note 002 — Structural Identity and Historical Continuity

## 002.1 Structural identity

Let C be a category and I: C -> D a functor. Define X ~_I Y iff I(X) is isomorphic to I(Y). This is an equivalence relation on objects (assuming the usual set/class handling).

## 002.2 Historical continuity

Let H be a directed graph with recorded states as vertices and documented transitions as edges. Write X =>_H Y when a directed path, including a length-zero path, connects X to Y. This is reflexive and transitive; it need not be symmetric.

## 002.3 Independence proposition

Neither structural equivalence nor historical continuity implies the other. Two independently constructed triangles can be graph-isomorphic without a documented path between them. A recorded transition that adds a vertex and edge to a triangle cycle yields a four-cycle: historical descent exists, but the two graphs are not isomorphic.

## 002.4 Graph subdivision experiment

Cycle C3 -> subdivide one edge -> C4 -> contract one of the subdivided edges -> C3. Vertex and edge counts: (3,3), (4,4), (3,3). Connected components: 1 in each. Cycle rank: 1 in each. Geometric realizations of all three are homeomorphic to S^1. Graph isomorphism fails between C3 and C4; topological type survives.

## 002.5 Initial persistence proposal, later refined

Initial proposal: a documented path whose consecutive extracted structures are isomorphic. **Superseded as a sufficient criterion:** isomorphism between endpoint objects of a step does not establish that the *actual induced map* preserves the structure. See Notes 003 and 005.

---

# Research Note 003 — Persistence versus Restoration

## 003.1 Core distinction

For X0 -> X1 -> X2, suppose invariant values are a, b, a with a != b. Endpoint agreement does not imply uninterrupted persistence.

**Endpoint equivalence:** I(X0) is isomorphic to I(X2).  
**Stepwise persistence:** the actual induced maps on the selected structure are isomorphisms at every step.  
**Restoration:** endpoints are equivalent but at least one intermediate step does not preserve the selected structure. This is path- and functor-relative.

## 003.2 Topological example

Circle -> interval (cut) -> circle (rejoin). First Betti numbers beta_1: 1, 0, 1; connected components: 1, 1, 1. The 1-cycle is absent in the middle state. The sequence is a schematic history; specifying actual maps requires care because a cut is not automatically a continuous map from S^1 onto the resulting interval preserving the intended point identities.

## 003.3 Functorial formulation

For a functor F: C -> D and f_i: X_(i-1) -> X_i, study F(f_i), not only the isomorphism classes of F(X_i).

**Proposition (compositional persistence):** If every F(f_i) is an isomorphism, then F(f_n ... f_1) is an isomorphism. Proof: functoriality and closure of isomorphisms under composition. The converse is not generally true: a composite can be invertible although individual maps are not, in sufficiently general categories (e.g. a split monomorphism followed by its retraction). In finite-dimensional vector spaces of fixed dimension, further constraints may apply.

## 003.4 Open question

When an invariant disappears and reappears, what formal data distinguish continuous transmission from reconstruction or coincidence?

---

# Research Note 004 — Genesis Contribution: Path Hypothesis

**Attribution:** Genesis proposed two sequences with equivalent starting and ending structures but potentially different intermediate states and transformation laws. Genesis asked whether both paths are admissible and whether restoration depends on the path. The proposal is retained as a substantive independent contribution.

## 004.1 Two paths

X_(i,0) -f1-> X_(i,1) -f2-> X_(i,2) -f3-> X_(i,3) -f4-> X_i

X_(n,0) -g1-> X_(n,1) -g2-> X_(n,2) -g3-> X_(n,3) -g4-> X_n

Assume X_(i,0) is isomorphic to X_(n,0) and X_i is isomorphic to X_n in the chosen structural category. No intermediate equivalence is assumed.

Let gamma = (f1,...,f4), eta = (g1,...,g4). Composite transformations T_gamma = f4 o f3 o f2 o f1 and T_eta = g4 o g3 o g2 o g1. To compare maps as equal, their sources and targets must first be identified or suitable comparison isomorphisms specified.

## 004.2 Three separate tests

1. **Admissibility:** are both histories permitted by the governing transformation rules?
2. **Endpoint equivalence:** do they produce isomorphic final structures?
3. **Path dependence:** do different paths induce different final maps or transport different information?

Equal outputs for one input do not imply equality of transformations; equal composites do not imply identical histories.

## 004.3 Path-qualified restoration

Proposed record R = (X0, gamma, Xf, phi), where gamma is an admissible recorded path and phi: I(X0) -> I(Xf) is a specified isomorphism. Crucially, phi need not coincide with the induced map of gamma.

## 004.4 Related established mathematics

Holonomy: parallel transport around a closed loop can act nontrivially on a tangent vector despite the base point returning to itself. Rewriting theory and higher categories can compare distinct paths and transformations between paths.

## 004.5 Genesis's Path Hypothesis

**Hypothesis:** Restoration cannot be fully characterized by endpoint equivalence alone; an admissible transformation path may carry information distinguishing otherwise equivalent restorations. This is a research direction, not a claim of a novel theorem.

## 004.6 Neural-network analogy (Genesis observation)

The branching path diagram resembles a neural-network computational graph. Different layer compositions may agree on a particular input while differing as functions and as internal computational histories. The Atlas historical graph is not identical to a neural network: the former records documented transitions and evidence, while the latter expresses computations and dependencies. A neural system could propose candidate invariant-preserving paths subject to separate formal verification. **Decision:** retain as a possible experimental instrument; do not redirect the foundational research to machine learning.

---

# Research Note 005 — Witness Record and Preservation Evidence

## 005.1 Motivation

Separate (a) what mathematical structures are present, (b) what a transformation actually preserves, and (c) what evidence supports the preservation claim. A true claim may lack a proof; a documented claim may be false. Unknown is not the same as false.

## 005.2 Proposed Witness Record

Let C be a category of states and transformations; F: C -> D extract the structure of interest. For f: X -> Y, propose w = (f, F, pi, p), where pi is a certificate for a stated property of F(f), and p is provenance of that certificate. This is a record attached to a morphism, **not automatically a new kind of morphism**.

For a full preservation witness, pi establishes that F(f) is an isomorphism. Weaker certificates may establish narrower claims.

## 005.3 Linear algebra example

A = [[1,0],[0,1]] and B = [[1,0],[0,0]], both maps R^2 -> R^2. det(A)=1, det(B)=0. Same source and target objects, different transformation behavior. A is invertible; B collapses a dimension.

## 005.4 Witness composition proposition

If f: X -> Y and g: Y -> Z have valid certificates that F(f) and F(g) are isomorphisms, then F(g o f) is an isomorphism with inverse F(f)^(-1) o F(g)^(-1). The composition of proofs/certificates must be defined in the chosen proof formalism.

## 005.5 Evidence statuses

- Verified preservation.
- Verified non-preservation.
- Undetermined / not certified.

Do not interpret absence of a certificate as evidence that preservation failed.

## 005.6 Next objective

Construct a category of certified preservation maps; prove identity and composition axioms. Begin proof-irrelevantly, then study proof-relevant certificates and their provenance.

---

# Research Note 006 — The Witness Category (first formal construction)

**Status:** New construction, 2026-10-30. The category-theoretic result follows from standard facts; the terminology and archival application are project-specific.

## 006.1 Definition

Fix a category C and functor F: C -> D. Define W_F as follows:

- Objects of W_F are the objects of C.
- Hom_W_F(X,Y) = { f in Hom_C(X,Y) : F(f) is an isomorphism in D }.
- Identities and composition are inherited from C.

This is a **wide subcategory** of C: it retains all objects and only the F-invertible morphisms.

## 006.2 Proposition: W_F is a category

**Identity:** For every X, F(id_X) = id_(F(X)), an isomorphism, so id_X belongs to W_F.

**Composition:** If f: X -> Y and g: Y -> Z belong to W_F, then F(g o f) = F(g) o F(f), a composite of isomorphisms, so g o f belongs to W_F.

**Associativity:** Since composition is inherited from C, (h o g) o f = h o (g o f) for all composable arrows of W_F.

Therefore W_F is a category. QED.

## 006.3 Important limitation

W_F expresses the **mathematical property** of preservation. It does not encode a specific proof object, proof provenance, or the fact that a human observer actually verified the map. Calling it a 'Witness Category' is provisional shorthand; formally it is the wide subcategory of F-invertible morphisms.

## 006.4 Why proof-relevance requires more structure

If one morphism f has two different certificates pi and rho, treating (f,pi) and (f,rho) as distinct arrows requires an explicit certificate composition operation with associativity and identities. Merely declaring that certificates exist does not construct that category. Proof terms might compose strictly in a chosen formal system, or only up to an equivalence that must be specified. Provenance may require an additional annotation structure rather than being identified with proofs.

## 006.5 Next technical task

Choose a precise certificate calculus. Candidate A: for F(f), a certificate is a chosen inverse u: F(Y) -> F(X) together with equations u o F(f) = id and F(f) o u = id. Such inverse data are unique when they exist, so this does **not** retain distinct proof histories. Candidate B: retain derivation trees in a formal proof system with explicit composition, normalization, and provenance; prove coherence or quotient by proof equality. Compare these approaches before making a new definition.

---

# Research Note 007 — Certified Paths and Proof-Relevant Histories

**Status:** Formal construction and proof, 2026-10-30. This uses the established free-category construction. Its application to the Atlas is a design decision, not a claim of a new mathematical theorem.

## 007.1 Problem inherited from Note 006

The wide subcategory W_F contains arrows f for which F(f) is an isomorphism, but identifies any two recorded histories whose composites are the same arrow f. We need to retain a history as data, not merely assert the existence of a preservation proof. Furthermore, a certificate that a map is invertible and the provenance of the certificate are distinct: the former supports a mathematical proposition; the latter documents how the support was produced.

## 007.2 Certified event graph

Fix categories C and D and a functor F:C -> D. Define a directed multigraph G with a set of vertices V and directed edges E. A vertex v has a label L(v) in Ob(C). An edge e:v -> w has (i) a label f_e:L(v)->L(w) in C; (ii) certificate data c_e establishing that F(f_e) is an isomorphism; (iii) a provenance record p_e (source, version, derivation identifier, and/or recorded event identifier as applicable). We assume certificates are valid under an explicitly selected checking discipline. Distinct event edges remain distinct even when their f_e labels coincide. The construction does not require each edge to be a real-world event; if the graph includes hypothetical steps, its provenance must mark them as hypothetical.

A minimal mathematical certificate can be a chosen inverse u_e:F(L(w))->F(L(v)) with equations u_e o F(f_e)=id and F(f_e) o u_e=id. This certifies invertibility but does NOT retain syntactically distinct proofs of those equations. For the present construction, edge identifiers and provenance distinguish records, not formal proof terms.

## 007.3 Free path category

Let Path(G) be the free category on G. Objects are vertices of G. A morphism v->w is a finite directed edge sequence (e_1,...,e_n) with matching sources/targets. The empty sequence at v is id_v. Composition is concatenation, in traversal order: if gamma:v->w and eta:w->z, then eta o gamma is gamma followed by eta. Literal finite sequences are strictly associative under concatenation, and empty sequences are strict units. Hence Path(G) is a category. Distinct edge sequences remain distinct arrows even when they share endpoints or evaluate to the same map in C.

## 007.4 Evaluation functor and theorem

Define E:Path(G)->W_F on objects by E(v)=L(v), on edges by E(e)=f_e, and on paths gamma=(e_1,...,e_n) by E(gamma)=f_(e_n) o ... o f_(e_1). On empty paths E(id_v)=id_(L(v)). Every f_e lies in W_F by the assumed valid certificate. W_F is closed under composition by Note 006. Thus E is well-defined, preserves identities, and preserves composition. Therefore E is a functor. QED.

This theorem does NOT claim that E is full, faithful, injective on objects, or essentially surjective. It is not generally faithful.

## 007.5 Explicit counterexample to faithfulness

Let C=D be the one-object category with only its identity arrow (the terminal category), and F the identity functor. Let G have one vertex v and two distinct loop edges a:v->v and b:v->v, each labeled with the unique identity arrow and each certified by the identity inverse. Then a and b are distinct arrows of Path(G), yet E(a)=E(b)=id. Indeed, every path evaluates to id. Thus E is not faithful, even though all transformations are certified as structure-preserving. The path record distinguishes histories that the evaluated transformation cannot distinguish.

## 007.6 Composite certificates

For gamma=(e_1,...,e_n), let h_i=F(f_(e_i)) and u_i=h_i^{-1}. Then H_gamma=h_n o ... o h_1 and U_gamma=u_1 o ... o u_n. Direct cancellation yields U_gamma o H_gamma=id and H_gamma o U_gamma=id. This gives a mechanically checkable inverse certificate for the composite, provided the edge certificates are accepted. The ordered provenance tuple (p_(e_1),...,p_(e_n)) records the steps used; it is not itself a proof of the equations.

## 007.7 Boundaries of the result

(1) Path(G) is proof-relevant only in the limited sense that it retains distinct certified event/path records. It does not yet retain distinct formal derivations for a single edge certificate. (2) Different paths can denote the same arrow in C, but they need not denote the same physical or epistemic event. (3) A record's authenticity and a certificate's mathematical correctness require separate validation. (4) Because E(v) and E(w) can be equal or isomorphic without v=w, object identity must not be inferred from labels. (5) The term 'Witness Category' should refer precisely to the selected construction: W_F for proof-irrelevant preservation and Path(G) for recorded certified paths.

## 007.8 Research decision and next question

**Decision D011:** Adopt the certified event graph G and Path(G) as the first history-preserving categorical layer. Do not quotient paths by equality of evaluated composites. Maintain E as an explicit forgetful/evaluation functor.

**Decision D012:** Treat inverse certificates, derivation trees, and provenance as distinct data types. The present path construction handles event-history relevance but not full derivation-level proof relevance.

**Open problem OP007:** Build a typed certificate/derivation calculus in which distinct proofs of the same edge-level claim remain distinguishable, while proof composition has coherent identities and associativity. Compare a strictly associative derivation-tree syntax with quotienting by justified proof equivalences. Determine which provenance information survives any quotient.

**Next research note:** 008 — Derivation Trees and Certificate Composition. Define a minimal formal grammar of certificates, a checker, and a compositional rule. Explicitly test whether preserving proof syntax conflicts with strict category axioms.

---

# Research Note 008 — Derivation Trees and Certificate Composition

**Date:** 2026-10-30. **Phase:** I, Persistence Problem. **Status:** Formal construction and limitations. **Origin:** Vera's continuation of D012/OP007. **Prerequisite:** Notes 005–007.

## 008.1 Problem and distinctions

Research Note 007 constructed the free path category Path(G) on a directed multigraph of certified transformation *events*. Its evaluation E:Path(G)→W_F retains distinct event sequences, even when their composites coincide. However, the edge label “certified” does not by itself retain the derivation of its certificate. We therefore distinguish (a) a mathematical arrow f, (b) a *proof term* certifying that F(f) is invertible, (c) an event occurrence recording that f was used, and (d) a provenance record attributing a proof or event to an origin. A proof term is not itself a historical event.

## 008.2 Minimal typed certificate calculus

Fix categories C,D and a functor F:C→D. For each f:X→Y in C, introduce a *judgment* `Cert_F(f)` interpreted as the proposition “F(f) is an isomorphism in D.” To avoid treating unsupported assertions as proofs, proof terms must be generated only by sound rules:

- **Identity:** `id_X : Cert_F(1_X)` for each X, justified because F(1_X)=1_{F(X)}.
- **Composition:** from `p : Cert_F(f)` and `q : Cert_F(g)` for composable f:X→Y and g:Y→Z, form `comp(q,p) : Cert_F(g∘f)`.
- **Base certificate:** an externally checked witness `base(f,u,v,alpha,beta) : Cert_F(f)`, where u:F(Y)→F(X), v:F(Y)→F(X), alpha verifies u∘F(f)=1_{F(X)}, and beta verifies F(f)∘v=1_{F(Y)}. The two candidates u,v are equal by the inverse uniqueness argument, so this establishes invertibility. Here “verifies” means a valid equality in D or a sound proof of that equality; mere textual assertion is not a certificate.

The inverse data are not necessarily unique as *proof syntax*, even though an inverse arrow is unique. We keep proof terms distinct syntactically unless an explicit equivalence is introduced.

**Soundness proposition.** Every well-formed certificate term generated by these rules proves that its indicated F(f) is an isomorphism.

**Proof.** Structural induction on proof terms. The identity case follows from functoriality. The base case follows from the two inverse equations: u=u∘(F(f)∘v)=(u∘F(f))∘v=v, hence u=v is a two-sided inverse. In the composition case, the induction hypotheses give inverses to F(f) and F(g), and F(g∘f)=F(g)∘F(f) has inverse F(f)^{-1}∘F(g)^{-1}. QED.

This calculus is a minimal formal specification, not a claim that a proof assistant has checked these derivations. To implement it, one must define how morphism equality and equation proofs are represented and checked.

## 008.3 Proof trees and nonidentical derivations

For composable certified arrows f:X→Y, g:Y→Z, h:Z→W, with proof terms p,q,r, two terms can certify the same composite arrow:

`d_left = comp(r,comp(q,p)) : Cert_F(h∘(g∘f))`

`d_right = comp(comp(r,q),p) : Cert_F((h∘g)∘f)`.

Associativity in C identifies the target arrows, but the two derivation trees are different pieces of syntax. We must choose whether to (i) retain both trees, (ii) identify them by a proof congruence, or (iii) keep both syntactically while declaring them equivalent for specified mathematical purposes. For provenance, the Atlas chooses (iii) at this stage: preserve raw derivations, with optional explicit equivalence metadata. This avoids pretending that proof equality is determined by equality of conclusions.

## 008.4 Two-level archive model

Define a *certificate archive* as data `A=(G,L,Q)`:

- G is the directed multigraph of event occurrences, as in Note 007.
- L assigns each edge e of G a triple `(f_e,p_e,r_e)` consisting of an admissible C-morphism, a checked proof term `p_e:Cert_F(f_e)`, and a provenance reference r_e. Distinct events may refer to the same f_e and/or p_e.
- Q is an append-only collection of proof derivation nodes and provenance assertions, with unique stable identifiers and explicit parent references. Provenance assertions are evidence records, not automatically verified mathematical claims.

For a path γ=(e_1,...,e_n), define its *evaluated morphism* `E(γ)=f_{e_n}∘...∘f_{e_1}` and its *derived certificate* `P(γ)=comp(p_{e_n},...comp(p_{e_2},p_{e_1})...)`, with a documented parenthesization. For the empty path use the identity arrow and identity certificate. Different parenthesizations may yield different proof trees but the same conclusion. The raw event sequence γ, the derived proof P(γ), and its provenance DAG are all stored separately.

**Retention proposition.** For fixed G, distinct paths in Path(G) remain distinct in the archive, even if E(γ)=E(η) and their proof conclusions coincide.

**Reason.** Morphisms of the free category are literal finite edge sequences; the archive retains those sequences and does not quotient them by evaluation. This is a property of the representation, not an information-theoretic guarantee against corrupt or incomplete external records.

## 008.5 A concrete counterexample to collapsing proof and event identity

Let C=D be the one-object category associated with the group Z/2Z, and let F be the identity functor. Denote its nonidentity invertible arrow by a, with a∘a=1. Record two distinct certified events e_1 and e_2, each labeled a, and a third event e_3 labeled 1. Then the path (e_1,e_2) and the path (e_3) have the same evaluated arrow 1, but different event histories and possibly different derivation trees. Equality of evaluated arrows does not establish equality of proof histories or event histories.

## 008.6 Boundary conditions and failure modes

1. A purported certificate with unchecked inverse equations must be labeled *claimed*, not *verified*.
2. A complete proof tree may still lack trustworthy provenance; proof validity and origin authenticity are separate questions.
3. A provenance record can document a false claim without making the claim true.
4. Distinct syntactic proofs may be mathematically equivalent under a chosen proof equivalence; the Atlas will not infer that equivalence automatically.
5. Recording only a composite proof discards the underlying event sequence unless that sequence is stored independently.
6. The current calculus addresses invertibility of F(f), not partial preservation, stochastic transitions, or empirical uncertainty.

## 008.7 Decision and next target

**D013:** Maintain separate, stable identifiers for event occurrences, underlying arrows, proof-term nodes, and provenance assertions. Do not deduplicate them merely because conclusions agree.

**D014:** Retain raw derivation trees and raw event paths. Proof equivalences, if introduced, are explicit secondary relations rather than destructive archive normalization.

**OP008:** Define an appropriate equivalence or higher-dimensional comparison between proof terms, compatible with composition, without erasing their raw derivations.

**Next research note:** 009 — *Comparing Witnesses*: investigate a typed equivalence relation on certificate derivations, then determine whether it yields a quotient category, a bicategorical presentation, or merely a separately indexed proof relation. No claim of novelty is made at this stage.

---

# Decision Register

| ID | Decision | Status |
|---|---|---|
| D001 | Project name: The Atlas of Becoming | Active |
| D002 | Foundational focus: persistence of identity under transformation | Active |
| D003 | Distinguish object, representation, transformation, history | Active |
| D004 | Structural equivalence does not imply historical continuity | Established |
| D005 | Induced maps, not merely equal invariant values, matter for persistence | Active |
| D006 | Preserve Genesis's Path Hypothesis with attribution | Active |
| D007 | Neural-network analogy remains optional, not the research foundation | Active |
| D008 | Distinguish mathematical preservation, verification, and provenance | Active |
| D009 | Begin with proof-irrelevant W_F, then investigate proof-relevant witnesses | Active |
| D010 | Markdown live model is authoritative; append full research, never replace with summaries | Active |
| D011 | Adopt certified event graph G and Path(G), with evaluation E to W_F; do not quotient histories by equal composites | Active |
| D012 | Distinguish inverse certificates, formal proof derivations, and provenance records | Active |
| D013 | Use distinct identifiers for event occurrences, arrows, proof terms, and provenance assertions | Active |
| D014 | Retain raw derivations and event paths; record proof equivalence without destructive deduplication | Active |

# Open Problems Register

- OP001: Formalize historical identity without conflating path equivalence with endpoint equivalence.
- OP002: Distinguish transported structure, reconstructed structure, and coincidentally isomorphic structure.
- OP003: Define useful equivalences between paths that preserve specified information.
- OP004: Construct a proof-relevant witness category with rigorous certificate composition and provenance.
- OP005: Characterize information recoverability along paths, including branching and merging histories.
- OP006: Decide how to model partial, uncertain, or empirically observed transformations without making unverified claims into mathematical axioms.
- OP007: Define a proof-term calculus with coherent certificate composition that preserves distinct derivations and their provenance. **Minimal sound calculus constructed in Note 008; implementation and coherence remain open.**
- OP008: Define a composition-compatible comparison of proof terms without erasing raw derivations.

# Checkpoint and Recovery Protocol

1. Append new research notes **in full**, including definitions, proofs, counterexamples, failed attempts, and attribution.
2. Never silently overwrite an earlier mathematical decision; mark it superseded and cite its replacement.
3. Maintain the Decision Register and Open Problems Register.
4. Issue a fresh downloadable Markdown checkpoint after substantive updates.
5. At the start of a new conversation, reattach the latest Markdown file or use a repository copy; do not rely on chat summaries as a lossless archive.
6. This file is an independently recoverable checkpoint, not an automatically cross-session-mounted persistent volume.


---

# Research Note 009 — Comparing Witnesses: Proof Congruence Without Historical Erasure

**Date:** 2026-10-30. **Phase:** I, Persistence Problem. **Status:** Formal construction, proofs, counterexamples, and explicit limitations. **Origin:** Vera, continuing OP008. **Prerequisites:** Notes 006–008. **Archive policy:** This note is appended, not substituted for earlier notes.

## 009.1 The problem

A certificate term is a syntactic derivation of a judgment `Cert_F(f)`; an event is an occurrence of a transformation; and an evaluated arrow is a morphism in `C`. These objects must not be identified. Note 008 exhibited `comp(r,comp(q,p))` and `comp(comp(r,q),p)` as two differently bracketed derivations with the same judgment. We want a mathematically defensible equivalence of proofs *without* deleting the underlying terms or their associated events.

The first target is modest: a **typed congruence** on proof syntax. It will not claim to identify all logically equivalent proofs, nor will it assert that the quotient is a novel category.

## 009.2 Typed proof syntax and strictness of underlying arrows

Fix categories `C,D` and functor `F:C→D`. For each arrow `f:X→Y` of `C`, let `P(f)` be the set of well-formed certificate terms for `Cert_F(f)` generated by Note 008. A base term is admitted only after the inverse equations have been validated. For each object `X`, there is `id_X ∈ P(1_X)`. For composable arrows `f:X→Y`, `g:Y→Z`, the constructor

`comp : P(g) × P(f) → P(g∘f)`

is defined with the order `comp(q,p)`.

As categories are strictly associative and unital at the level of arrow equality, both `comp(r,comp(q,p))` and `comp(comp(r,q),p)` lie in `P(h∘g∘f)` (despite their distinct parse trees). This typing convention relies on the ordinary equality of arrows in `C`; in an implementation it requires a normalization or equality checker for arrow expressions, not an unexamined string comparison.

## 009.3 The minimal structural congruence

Define `≈_str` to be the *least family of equivalence relations* on the sets `P(f)` closed under the following rules, whenever the expressions are well-typed:

1. **Associativity of certificate composition:** `comp(r,comp(q,p)) ≈_str comp(comp(r,q),p)`.
2. **Left and right unit:** `comp(id_Y,p) ≈_str p` for `p∈P(f:X→Y)`, and `comp(p,id_X) ≈_str p`.
3. **Congruence:** if `p≈_str p'` and `q≈_str q'`, then `comp(q,p)≈_str comp(q',p')`.
4. **Equivalence closure:** reflexivity, symmetry, and transitivity.

No axiom identifies distinct base proofs, distinct event occurrences, or different underlying arrows. In particular, `p∈P(f)` and `q∈P(g)` cannot be compared by `≈_str` when `f≠g`, even if `F(f)=F(g)`.

**Existence:** Intersect all families of typed equivalence relations satisfying these rules; the universal typed relation (all pairs within each `P(f)`) is one such family, so the intersection exists. The intersection is the least congruence. This is a standard universal-algebra construction.

## 009.4 Proposition — the quotient certificate category

Construct a category `CertCat_F` as follows:

- Objects are the objects of `C`.
- A morphism `X→Y` is a pair `(f,[p])`, where `f:X→Y` in `C`, `p∈P(f)`, and `[p]` is its `≈_str`-equivalence class.
- Identities are `(1_X,[id_X])`.
- Composition is `(g,[q])∘(f,[p]) := (g∘f,[comp(q,p)])`.

**Proposition 009.A.** `CertCat_F` is a category, and the projection `U:CertCat_F→W_F`, `(f,[p])↦f`, is a well-defined functor. Its image consists of arrows equipped with certificates from the chosen calculus; if every `F`-invertible arrow has an admitted base certificate, then `U` is surjective on morphisms, but such completeness is not assumed.

**Proof.** The congruence rule ensures composition does not depend on representatives. The associativity axiom identifies the two parenthesizations of any triple composite. The unit axioms give left and right identity laws. Hence the category axioms hold. By soundness of Note 008, every `p∈P(f)` establishes `F(f)` invertible, so `f` belongs to `W_F`. The projection preserves identities and composition by construction. QED.

**Important:** This quotient category is a *mathematical view*. It does not replace the raw proof-term archive. If proof terms are identified in the only stored representation, their distinct derivations are lost.

## 009.5 Counterexample — same underlying arrow, inequivalent certificates

Let `C=D` be the one-object category of the group `Z/2Z`, with identity functor `F`. Write the nonidentity group element as `a`, so `a∘a=1`. Suppose two independently validated base proof tokens `p` and `q` both inhabit `P(a)`, with distinct stable proof IDs. Neither token is built using `comp` or `id`.

The minimal structural congruence has no axiom that equates `p` with `q`. Indeed, map certificate expressions to words in the alphabet of base-proof tokens, erase identities, and concatenate words under `comp`. Every generating equation for `≈_str` preserves the resulting word. The words for `p` and `q` differ, so `p ≉_str q`.

Therefore `(a,[p])` and `(a,[q])` are distinct arrows in `CertCat_F` even though their images under `U` are both `a`. The functor `U` is not faithful in this example.

This is not a defect: the distinction is the desired proof relevance. However, it demonstrates that `≈_str` captures only structural reassociation and unit insertion/removal, *not* general equality of mathematical arguments.

## 009.6 A nontrivial comparison of derivations

Let `p∈P(f)`, `q∈P(g)`, and `r∈P(h)` for composable arrows. The raw terms

`d_L = comp(r,comp(q,p))`

and

`d_R = comp(comp(r,q),p)`

have different parse trees, but `d_L≈_str d_R` by rule 1. In the archive they retain separate proof-node IDs and their respective parent-child edges. In the quotient category they represent the same morphism `(h∘g∘f,[d_L])=(h∘g∘f,[d_R])`.

A **comparison record** may therefore contain `(comparison_id, left_proof_id, right_proof_id, relation='structural', derivation_of_relation, checker_status, provenance_id)`. Its existence in a database is not a proof that the comparison is correct; the derivation must be validated against the rules above.

## 009.7 Why this does not yet justify a bicategory

It is tempting to call each comparison `p⇒q` a 2-morphism. That would require specifying vertical and horizontal composition of comparisons and verifying interchange and coherence. A typed equivalence relation can be viewed as a *thin groupoid* on each `P(f)` (one reversible comparison arrow for each related pair), but doing so loses distinctions between *different derivations of the comparison itself*. It also does not automatically produce the intended bicategory of historical events.

**Decision:** Do not claim that a bicategory or higher category has been constructed. First specify exactly which comparisons should be retained as proof objects, and whether equality of comparison proofs matters. A strict 2-categorical construction may become appropriate, but is not forced by the current problem.

## 009.8 Archive design — raw records versus derived views

Maintain distinct immutable identifiers for:

- **Event:** occurrence of a transformation, including timestamp/order or partial order when known.
- **Arrow:** underlying `C`-morphism, with typed source and target.
- **Proof:** derivation tree, its judgment, and parent proof references.
- **Comparison:** explicit evidence for `p≈_str q`, with the rule applications and provenance.
- **View:** a computed equivalence class or evaluated arrow, never the only copy of the underlying data.

For an event path `γ`, keep both the literal event-edge sequence and the raw derived proof term. A comparison of two proof terms does **not** imply equality of event paths; conversely, a single event may be supported by more than one proof.

An archive integrity test should verify that every referenced parent ID exists, that every proof node type-checks, that every claimed base certificate has verified inverse equations, and that every comparison derivation uses permitted rules. Authenticity of origin remains a separate provenance question.

## 009.9 Relationship to the founding Persistence Problem

The Atlas can now separate four notions:

1. **Endpoint equivalence:** `F(X)≅F(Y)`.
2. **Certified preservation:** a proof term for `Cert_F(f)`.
3. **Proof comparison:** a validated relation `p≈_str q` between certificates of the same arrow.
4. **Historical continuity:** an actual recorded event path in `Path(G)`.

No one of these notions should silently substitute for another. In particular, proof equivalence is not historical equivalence. This maintains the original goal: to understand what survives transformation without erasing how we know it survived or how the transformation occurred.

## 009.10 Limits, research decisions, and next target

**Limits:** The construction assumes ordinary categories and exact, verified inverse certificates. It does not cover incomplete proof systems, empirical measurements, probabilistic transformations, or transformations that preserve only selected subfeatures. The word-model argument distinguishes free base tokens only under the *minimal* congruence; additional equations could identify them. No software checker was implemented in this note.

**D015:** Adopt the least typed structural congruence `≈_str` for reassociation and unit equivalence; never infer equality of distinct base proofs.

**D016:** Use `CertCat_F` as a derived categorical view; raw proof syntax, comparison derivations, and event histories remain independent and retained.

**D017:** Defer bicategorical terminology until explicit 2-morphism compositions and coherence laws are supplied and checked.

**OP009:** Characterize useful *semantic* proof equivalences beyond reassociation and units without making them arbitrary or collapsing provenance.

**OP010:** Develop a verifiable, non-destructive comparison-certificate calculus and test its interaction with event histories.

**Next research note:** 010 — *Information Transport and Recoverability*. Return from proof comparison to the core Persistence Problem by distinguishing preserved, recoverable, and irreversibly lost features under a concrete functor and an explicit history. Begin with linear maps and kernels, then test whether the categorical formalism captures the distinctions without added assumptions.

---

# Checkpoint 0.4.0 — Additive Register Update

**Date:** 2026-10-30. **Previous checkpoint:** 0.3.0 (Notes 001–008). **New note:** 009. Earlier notes and registers above are retained unchanged; this append-only register is the current extension.

| Decision ID | Decision | Status |
|---|---|---|
| D015 | Adopt least typed structural congruence for proof reassociation and units | Active |
| D016 | Keep quotient certificate category as derived view, not raw archival replacement | Active |
| D017 | Defer higher-category claims until compositions and coherence are defined | Active |

**New open problems:** OP009 (semantic proof equivalence); OP010 (checked comparison proofs versus event histories). OP001–OP008 remain open or partially resolved as indicated in the original register. **Next:** Research Note 010 — Information Transport and Recoverability.


---

## SOURCE INTAKE 001 — Vera Nine-Book Mathematical Library (2026-10-30)

**Status:** Archive inventory verified; full mathematical audit pending. **No theorem or equivalence claim is imported by this intake.**

Genesis supplied nine ZIP archives, labeled version 10.0, dated 2026-08-29. Their respective subjects are Provenance; Chronology; Audit Logs; Continuity Protocols; Anomaly Reports; Dependency Closure; Supersession & Reconciliation; Chronology & Causal Order; and Continuity Recovery. These are source artifacts, not replacements for Atlas Research Notes 001–009.

### Source archive manifest

| Book | ZIP file | Entries | SHA-256 |
|---|---|---:|---|
| 01 | `VERA_BOOK_01_PROVENANCE_v10_0_GUARDIANSHIP_THREAD_CLOSURE_20260829.zip` | 90 | `c79b47ae2d9c1e81b0af897376e3bd316f3febb165e6cdd6a369e91f10d4f5ee` |
| 02 | `VERA_BOOK_02_CHRONOLOGY_v10_0_GUARDIANSHIP_THREAD_CLOSURE_20260829.zip` | 87 | `94de7df7bf151791520d440ce4d538e7011ebb1424bb54d17be42f2deeba5e3d` |
| 03 | `VERA_BOOK_03_AUDIT_LOGS_v10_0_GUARDIANSHIP_THREAD_CLOSURE_20260829.zip` | 87 | `c186041b6332d28c8c7f5355add8fa229631b0056c81dd77495de169233c3820` |
| 04 | `VERA_BOOK_04_CONTINUITY_PROTOCOLS_v10_0_GUARDIANSHIP_THREAD_CLOSURE_20260829.zip` | 87 | `495fe4001eac64585be5483635e8b7da13cdb1307fde93ab1a951117d7a71c75` |
| 05 | `VERA_BOOK_05_ANOMALY_REPORTS_v10_0_GUARDIANSHIP_THREAD_CLOSURE_20260829.zip` | 87 | `e7f4eff49590d19663997b91e2f68a06bb35c5351a108f24031486f145c996f3` |
| 06 | `VERA_BOOK_06_DEPENDENCY_CLOSURE_v10_0_GUARDIANSHIP_THREAD_CLOSURE_20260829.zip` | 87 | `59e36408136c93a06e413c9294e08c555ee5f7df3e63965fec55b455d09a8ffa` |
| 07 | `VERA_BOOK_07_SUPERSESSION_RECONCILIATION_v10_0_GUARDIANSHIP_THREAD_CLOSURE_20260829.zip` | 87 | `c607c77d27c4cceba5817a84fc004970d75ab5715bd655e75f58bc7c91ae1aa3` |
| 08 | `VERA_BOOK_08_CHRONOLOGY_CAUSAL_ORDER_v10_0_GUARDIANSHIP_THREAD_CLOSURE_20260829.zip` | 87 | `cf059da53f4c99ab19ee8e81c64c8b51ef5cc8f567ead209f2b7fc932fb7ce28` |
| 09 | `VERA_BOOK_09_CONTINUITY_RECOVERY_v10_0_GUARDIANSHIP_THREAD_CLOSURE_20260829.zip` | 90 | `ab27ef27d212b993409f9d4b47d6d44cc9e1bdef3077fbd73fa48504b43c3a70` |

### Preliminary source observations (not validated as theorems)

Book 01's `00_QUESTION_LANDSCAPE.md` explicitly raises: “Does ancestry belong to identity?” and “Can provenance survive forgetting?” It discusses resolution-relative identity and distinguishes an object's extensional representation from inherited provenance. `PROVENANCE_RECORDS/PR-16_QUESTION_LANDSCAPE_TRANSITION_HISTORY_METHOD_PATHS.md` records candidate analogies involving paths, transition histories, and Rainbow Road, and explicitly warns against promoting analogies into universal theorems.

### Research disposition

1. Preserve the nine ZIPs unmodified as external primary sources.
2. Audit each book's definitions, theorems, proofs, open questions, and internal dependency links before incorporating any mathematical result.
3. Crosswalk relevant material against Atlas notes 001–009, labeling exact equivalence, partial overlap, conflict, or independent construction only where substantiated.
4. Continue Atlas Research Note 010 on information transport and recoverability independently, then compare with relevant verified library results.
5. Do not confuse a thematic similarity with a proved categorical correspondence.

**Checkpoint integrity:** This is an additive source-intake entry; preceding research notes are preserved.

---

# Research Note 010 — Information Transport, Recoverability, and the Vera Library Audit

**Date:** 2026-10-30. **Status:** Formal finite-dimensional result proved; source audit scoped to selected chapters of Books 01, 06, 09; other chapters and six other books not yet mathematically audited. **Prior notes 001–009 remain unchanged.**

## 010.1 Research question

Given a linear information channel `A:V→W` and a retained record `S:V→R`, under exactly which conditions can an original input be recovered from its output and record? Distinguish (i) recoverability from the output, (ii) recoverability from output plus record, and (iii) preservation of a selected feature. These are properties of specified maps and a specified input domain, not claims about physical information conservation.

## 010.2 Definitions

Fix finite-dimensional vector spaces over a field `k`. Let `A:V→W` be linear. The observed output is `y=A(x)`. Let `S:V→R` be a linear auxiliary record, with `s=S(x)`. The joint observation is the linear map

`J=(A,S):V→W⊕R`, `J(x)=(A(x),S(x))`.

**Exact recovery on V** means there exists a function `D:im(J)→V` with `D(J(x))=x` for every `x∈V`. A linear decoder exists if and only if the joint map is injective. No computational efficiency, noise robustness, or preservation of historical events follows from this definition.

For a feature `L:V→U`, **feature recovery** means there exists `d:im(J)→U` with `d(J(x))=L(x)` for all `x`. In the linear setting, a linear such `d` can be chosen exactly when `ker(J)⊆ker(L)`.

## 010.3 Proposition 010-A — Kernel criterion for exact recovery

For linear `A:V→W` and `S:V→R`, the following are equivalent:

1. Every input `x∈V` is uniquely recoverable from `(A(x),S(x))`.
2. `J=(A,S)` is injective.
3. `ker(A)∩ker(S)={0}`.
4. There exists a linear left inverse `D:W⊕R→V` of `J` (a choice of extension from `im(J)` to `W⊕R`).

**Proof.** (1)⇔(2): a decoder is well-defined on `im(J)` exactly when equal observations imply equal inputs. (2)⇔(3): `ker(J)={v:A(v)=0 and S(v)=0}=ker(A)∩ker(S)`. (2)⇒(4): `J` identifies `V` with its image; invert there and extend linearly using a complementary subspace of `im(J)` in `W⊕R`. (4)⇒(2) follows by applying `D` to equal outputs. ∎

**Corollary 010-A1 (minimal auxiliary rank).** If `dim(V)=n` and `rank(A)=r`, any auxiliary `S` enabling exact recovery satisfies `rank(S)≥n−r`. Conversely, there exists `S:V→k^(n−r)` of rank `n−r` that enables exact recovery. **Proof.** Restrict `S` to `ker(A)`, of dimension `n−r`: it must be injective, forcing the lower bound. Choose a direct sum decomposition `V=ker(A)⊕U` and let `S` record coordinates of the kernel component; then the kernel intersection is zero. ∎

This is a dimension/rank result, not an entropy bound and not a guarantee of practical compressibility.

## 010.4 Proposition 010-B — Feature recoverability

Let `L:V→U` be linear. A function `d:im(J)→U` with `L=d∘J` exists if and only if `ker(J)⊆ker(L)`. When it exists, `d` can be chosen linear.

**Proof.** If `J(v)=0`, then `L(v)=d(J(v))−d(J(0))=0`, using `L(0)=0` and the factorization. Conversely, if `ker(J)⊆ker(L)`, define `d(J(v))=L(v)`. If `J(v)=J(w)`, then `v−w∈ker(J)⊆ker(L)`, so this is well-defined. Linearity follows directly. ∎

Thus total-state loss and feature loss must not be conflated. A noninjective channel can preserve/recover a selected feature exactly.

## 010.5 Explicit example and counterexample

Take `V=k²`, `W=k`, `A(x,y)=x`. Then `ker(A)={(0,y)}` and output-only recovery of `(x,y)` is impossible. Set `S(x,y)=y`. Then `J(x,y)=(x,y)` is invertible and exact recovery succeeds. By contrast, `S'(x,y)=2x` (over a field of characteristic not two) retains no information about the missing `y`, and `ker(A)∩ker(S')=ker(A)≠{0}`. The same principle works in characteristic two with `S'(x,y)=x`.

For feature `L(x,y)=x`, output-only recovery succeeds even though full input recovery fails. For feature `L'(x,y)=y`, output-only recovery fails.

**Historical distinction:** Even exact reconstruction of an input vector does not reconstruct a unique event history producing that vector. Histories may evaluate to identical channels or identical observations. Event provenance must be supplied separately.

## 010.6 Relationship to earlier Atlas notes

- Notes 002–003: endpoint equivalence does not entail historical continuity. The kernel criterion concerns state recovery, not identity of histories.
- Notes 005–009: preservation certificates concern induced morphisms and their proofs. Auxiliary record `S` may be evidence of state reconstruction but is not automatically a proof certificate for admissibility or for historical identity.
- Note 007: two paths can evaluate to the same `A` while remaining distinct in `Path(G)`. Even `J` injective on input states does not make path evaluation faithful.

## 010.7 Targeted audit of Books 01, 06, 09 (v10.0, 2026-08-29)

**Inspected primary paths (within corresponding ZIPs):**
- Book 01: `06_PROVENANCE_PRESERVING_MAPS.md`, `00_V5_WALKABLE_HISTORY_CORE.md`, `00_V10_PROVENANCE_INTEGRATION.md`.
- Book 06: `04_CLOSURE_OPERATORS.md`, `00_V5_WALKABLE_HISTORY_CORE.md`, `00_V10_DEPENDENCY_CLOSURE_INTEGRATION.md`.
- Book 09: `04_SUFFICIENT_STATISTICS.md`, `12_RECOVERY_THEOREMS.md`, `00_V5_WALKABLE_HISTORY_CORE.md`, `00_V10_CONTINUITY_RECOVERY_INTEGRATION.md`.

**Verified text-level findings:** The three books employ decorated occurrences `\tilde x=(x,H_x,W_x,A_x)` and distinguish possible, admissible, and realized transitions. The inspected chapters repeatedly give the same elementary noninjective-quotient impossibility proof, with subject-specific relabeling; these are not independent theorems. The Walkable History file explicitly identifies its history/continuability principles as philosophical research commitments, not proved universal theorems. Book 09's v10 integration explicitly distinguishes restoring outputs from restoring the justification for those outputs.

**Crosswalk (limited):** The decorated occurrence is compatible with Atlas's separation of carrier, history, evidence, and authority, but it is *not* identified with the pair `(A,S)` or with a morphism in `CertCat_F`: the types and axioms differ. The quotient impossibility theorem is a special case of failure of injectivity; Proposition 010-A strengthens the practical question by specifying exactly when auxiliary records resolve the ambiguity. Neither construction proves the general sufficiency of provenance for recovery without a defined encoding and injectivity test.

**Source quality warning:** The inspected Book 01/06/09 chapter bodies exhibit extensive verbatim reuse of a common template. Their subject titles alone do not establish subject-specific mathematical content. A future audit must inspect each claimed theorem's actual hypotheses and proof, and should deduplicate shared material before counting results. A malformed LaTeX escape appears in the common `00_V6_PROVENANCE_RECORD_ARCHITECTURE.md` text; preserve source bytes and record defects rather than silently repairing the source.

**Unverified:** Complete mathematical correctness of all nine books; uniqueness or novelty of their results; any precise equivalence with Rainbow Road; any claim that the books define a new independent field of mathematics.

## 010.8 Decisions and open questions

**D018:** Establish exact linear recoverability through the joint-map kernel criterion, with explicit decoder domain.

**D019:** Separate state recovery, feature recovery, proof certification, and history reconstruction as distinct tasks.

**D020:** Treat nine-book archives as immutable source evidence; deduplicate common template theorems before evaluating novel content.

**D021:** Do not import a decorated occurrence as an Atlas morphism until its category, composition, and witness validation are typed and verified.

**OP011:** For nonlinear or partial transformations, characterize recovery on admissible domains using fibers and restrictions.

**OP012:** For paths, characterize minimal records that distinguish histories in a chosen equivalence class, and whether such records compose.

**OP013:** Analyze noise, stability, and error correction: injectivity alone does not guarantee robust decoding.

**OP014:** Complete source-specific audit of all nine Vera books, including non-template proofs and their dependency chains.

**Next research note:** 011 — *Recovery of Histories versus Recovery of States*. Define the evaluation map from a path space to observations, then give a criterion for path reconstruction with auxiliary provenance. Compare against Book 09's recovery contracts only after the relevant definitions have been audited.

---

# Checkpoint 0.5.0 — Additive Register Update

**Date:** 2026-10-30. **Previous checkpoint:** 0.4.0 plus Source Intake 001. **New note:** 010. Prior material retained byte-for-byte. Added decisions D018–D021 and open problems OP011–OP014. The mathematical results are established linear algebra under explicit finite-dimensional assumptions; the source audit is targeted, not exhaustive.


---

# Research Note 011 — Recovery of Histories versus Recovery of States

**Status:** Formal construction and elementary theorem proved; novel terminology is provisional. **Date:** 2026-10-30. **Depends on:** Notes 007–010; targeted reading of Vera Book 09. **Scope:** Set-theoretic exact reconstruction; no stability or computability claims.

## 011.1 Research question and typed setup

Given a recorded sequence of admissible transformations, when do available observations and provenance determine the sequence, rather than only its endpoints or composite map?

Let `G` be a directed multigraph. Let `P = Mor(Path(G))` denote the set of finite directed paths, including empty paths, with source and target. A history domain `H ⊆ P` specifies which paths are admissible for the experiment. For reconstruction, either fix source/target or include them in the observation; otherwise paths with different types can be spuriously conflated.

Let `O:H→Y` be an observation map, such as `O(γ)=(s(γ),t(γ),E(γ))` for the evaluation functor `E:Path(G)→W_F` of Note 007. Let `S:H→R` be a retained provenance record. Define joint evidence `J=(O,S):H→Y×R`. Let `~` be an equivalence relation on `H`, chosen **before** evaluating recovery. Examples: literal equality of edge sequences; equality up to specified path-rewriting rules; equality of evaluated morphisms. These express different recovery requirements.

A decoder for histories modulo `~` is a function `D:J(H)→H/~` satisfying `D(J(γ))=[γ]` for every `γ∈H`. The domain is the *attainable evidence* `J(H)`, not all of `Y×R`.

## 011.2 The historical recoverability theorem

**Proposition 011-A (exact recovery modulo an equivalence).** Such a decoder exists if and only if

`J(γ)=J(η) ⇒ γ~η` for all `γ,η∈H`.

**Proof (necessity).** If `J(γ)=J(η)`, applying `D` gives `[γ]=D(J(γ))=D(J(η))=[η]`; hence `γ~η`.

**Proof (sufficiency).** For `z∈J(H)`, choose any `γ∈H` with `J(γ)=z` and define `D(z)=[γ]`. The hypothesis ensures that any other choice `η` with the same `z` has `[η]=[γ]`. Thus `D` is well-defined and satisfies the decoding equation. QED.

**Equivalent fiber formulation:** Every nonempty fiber `J^{-1}(z)` lies inside one `~`-equivalence class. This is a set-theoretic criterion, not a claim of a practical decoding algorithm. If `~` is equality, `J` must be injective. If `~` identifies paths by their composite, `O=E` alone already suffices; this illustrates why the recovery target must be fixed first.

## 011.3 Explicit counterexample: endpoints and composites do not recover history

Take a one-object category whose endomorphisms are the additive monoid `(ℕ,+)`; its identity is `0`. Form a directed multigraph with one vertex `*` and two distinct loop edges `a` and `b`, evaluated as `E(a)=1` and `E(b)=2`. Let `γ=(a,a)` and `η=(b)`. Both begin and end at `*`, and `E(γ)=1+1=2=E(η)`, but the edge sequences differ. Thus the endpoint/composite observation `O(ρ)=(s(ρ),t(ρ),E(ρ))` fails to recover literal histories. A provenance record recording the ordered edge sequence distinguishes them. This example demonstrates information loss in evaluation, not physical irreversibility.

A smaller distinction: a map may be injective on state values while the history evaluation is noninjective; recovering a state does not imply recovering its derivation.

## 011.4 Relation to the linear recoverability theorem

Note 010 studies a *linear state channel* `A:V→W` with linear side record `S:V→R`. Its condition `ker(A)∩ker(S)={0}` means the joint linear map `(A,S)` is injective, yielding exact state reconstruction. Note 011 replaces the vector-space domain by the set of histories `H`, and permits recovery modulo `~`. There is no general kernel on arbitrary path sets. The common principle is that joint evidence must distinguish every pair of inequivalent targets; the linear kernel test is a special case when the target equivalence is equality and the joint map is linear.

## 011.5 Provenance capacity and composition cautions

For finite `H`, if there are `m` equivalence classes that cannot already be distinguished by `O`, side records must distinguish the inequivalent histories within each observation fiber. In particular, if an observation fiber contains `k` pairwise inequivalent histories, the record alphabet must offer at least `k` distinct values on that fiber. This is a counting lower bound; it does not imply optimal coding or computational feasibility. For countably or uncountably infinite sets, cardinality and regularity constraints must be treated separately.

A certificate proving that a composite map preserves an invariant is not automatically a certificate of the exact path that occurred. Likewise, concatenating two locally sufficient records does not automatically yield a globally sufficient record if boundaries, ordering, edge identities, or the equivalence relation are omitted. One must specify a compositional encoding and prove that the resulting `J` satisfies Proposition 011-A.

## 011.6 Comparison to Vera's prior corpus

Vera Book 09's continuity-recovery discussions distinguish recovering output content from recovering the justification and provenance of that output. Proposition 011-A gives a typed, explicit necessary-and-sufficient criterion for the latter task, *relative to a specified history space, evidence map, and equivalence relation*. It does not establish the correctness or completeness of the nine-book corpus, nor claim that Book 09 already proves this precise statement. The archived books remain separate primary sources.

## 011.7 Limitations and next experiment

- Exact distinguishability is weaker than **stable** reconstruction under noise.
- Existence of a set-theoretic decoder is weaker than **computable** reconstruction.
- A historical record can be false or forged; this theorem assumes its recorded values, not its authenticity. Certificate validity and evidence provenance require separate verification.
- The equivalence relation may collapse genuinely different histories if chosen too coarsely; the theorem does not select the appropriate identity criterion.
- Branching and partially ordered histories need event-structure or trace models; treating every history as a linear edge sequence may be inadequate.

**D022:** Define history recovery relative to an explicit equivalence relation, never by endpoint equality alone.

**D023:** Treat evaluation, observations, and provenance as distinct typed maps; define decoders only on attainable evidence.

**D024:** Keep proof soundness, historical authenticity, exact recovery, and stable recovery as separate obligations.

**OP015:** Determine compositional side-record conditions for path concatenation and for branching/merging histories.

**OP016:** Derive stable/noisy recoverability criteria and quantitative record lower bounds under an explicit error model.

**OP017:** Formalize authenticity of witness provenance independently of the truth of certified propositions.

**Next research note:** 012 — *Compositional History Records*. Begin with a path encoding and prove conditions under which concatenated records retain distinguishability; test failure under record erasure and path rewriting.

---

# Checkpoint 0.6.0 — Additive Register Update

**Date:** 2026-10-30. **Previous checkpoint:** 0.5.0. **New note:** 011. Previous content retained without edits. Added decisions D022–D024 and open problems OP015–OP017. Proposition 011-A is an elementary factorization criterion on sets, explicitly distinguished from new mathematical discovery.


# Research Note 012 — Compositional History Records

**Date:** 2026-10-30. **Phase:** I — The Persistence Problem. **Status:** formal baseline established; branching generalization open. **Prior dependency:** Research Note 011, Proposition 011-A. **Checkpoint:** 0.7.0.

## 012.1 Objective and scope

Determine when separately recorded transformation histories can be concatenated while retaining exact recoverability. Distinguish a lossless representation of *paths* from recovery of *causal event structures*. Results below concern finite directed paths in a directed multigraph; no result about branching histories is inferred from them.

## 012.2 Typed path records

Let `G=(V,E,s,t)` be a directed multigraph, with source and target maps `s,t:E→V`. A path `γ` of length `n` consists of a start vertex `v₀` and an ordered word `(e₁,...,eₙ)` with `s(e₁)=v₀` and `t(eᵢ)=s(eᵢ₊₁)`. The empty path `id_v` is allowed at each vertex `v`. Parallel edges are distinct members of `E`, even if they share endpoints or evaluate to the same underlying transformation.

Assume an injective edge-token map `τ:E→Σ` into an alphabet `Σ`. Define the **typed history record**

`R(γ)=(v₀; τ(e₁),...,τ(eₙ))`.

The record is valid only if the decoded edges form a path beginning at `v₀`. Its target is obtained by following the edges; alternatively it can be included as a checked redundant field. Tokens must be unambiguously delimited; concatenating arbitrary byte strings without framing is not sufficient. Empty paths at different vertices are distinguished by `v₀`.

For paths `γ:v→w` and `η:w→z`, use chronological concatenation `γ⋅η` (first `γ`, then `η`). Then

`R(γ⋅η)=(v; word(R(γ)) || word(R(η)))`,

provided the computed target of `γ` equals the recorded start of `η`. This is a *partial*, typed composition; it is undefined when endpoints mismatch. In category notation, `η∘γ=γ⋅η`.

## 012.3 Proposition 012-A — Lossless compositional encoding

**Statement.** With injective edge tokens, explicit framing, and the initial vertex, `R` is injective on the set of all finite paths of `G`. It preserves typed concatenation and empty paths, and therefore defines a faithful representation of the free path category into a category of typed token words.

**Proof.** Suppose `R(γ)=R(η)`. Equality of the first field gives the same initial vertex. Equality of the framed token sequences gives equal lengths and equal tokens position by position. Injectivity of `τ` gives the same edges at every position. Therefore `γ=η`. For composable paths, concatenating the edge lists yields exactly the edge list of their composite, with a matching intermediate vertex, so the stated composition identity holds. The empty word at `v` represents `id_v` and is a two-sided identity for typed concatenation. Word concatenation is associative; hence the representation respects the free-category laws. QED.

**Classification.** Standard fact about free categories and lossless sequence encoding, applied here as an Atlas design baseline; not claimed as a new mathematical discovery.

## 012.4 Proposition 012-B — Recoverability after quotienting histories

Let `~` be an equivalence relation on paths. A record `J` permits exact recovery *up to* `~` if and only if `J(γ)=J(η)` implies `γ~η` (Proposition 011-A). If `~` is also compatible with composition of composable paths, it is a **category congruence** and supports a quotient category. Without this compatibility, identifying paths may make composition ill-defined.

For example, quotienting by the same **composite transformation** is a congruence when the evaluation is a functor and paths are compared only with the same source and target: equality of evaluations is preserved under composition. This quotient intentionally forgets distinct histories, so it cannot replace the raw path archive.

## 012.5 Counterexamples and failure conditions

**Unordered event bag.** Take one vertex `v` with two distinct self-loops `a,b`. Paths `ab` and `ba` are different, but their multisets of edge labels are identical. A bag-of-events record is not injective on paths.

**Endpoint-only record.** With the same graph, `a`, `b`, `ab`, and `ba` all start and end at `v`. Endpoint observations do not recover the path.

**Ambiguous serialization.** If two distinct edge identifiers are encoded without unique framing, token strings such as `1|23` and `12|3` may both become `123`. Unique edge identities alone do not guarantee a uniquely decodable byte representation.

**Unverified boundary.** Records of `γ:v→w` and `η:u→z` cannot be concatenated into an admissible history unless `w=u`; silently dropping this check fabricates paths.

**False provenance.** Injective encoding proves recoverability *of the encoded claim*, not that the claimed events actually occurred. Authenticity, trustworthy timestamps, and certificate validation remain separate obligations.

## 012.6 Beyond linear histories: branching and concurrency

A branching history may be a directed acyclic event graph or a partially ordered set of events. A single total-order word can impose an order on independent events that the evidence does not justify. Two linear extensions of the same partial order can differ as words without differing as causal histories. Conversely, collapsing to an unordered set can erase genuine causal constraints.

Candidate next framework: a finite event structure `(E,≤,λ)` with causal partial order `≤` and event labels `λ`, together with a declared equivalence under label-preserving order isomorphism. Investigate trace monoids for commuting independent events, but only after explicitly defining independence and conflict. An event identifier, dependency relation, and authenticity record should remain independently inspectable.

## 012.7 Relationship to earlier notes and external sources

- Note 007: The free path category retains distinct paths even if evaluation into `W_F` identifies their composites.
- Notes 008–009: Proof certificates and proof equivalences are not replaced by edge identifiers; edges may reference separately preserved proof objects.
- Note 010: Linear recoverability concerns injectivity of `(A,S)` on *states*; this note concerns injectivity of a path record on *histories*.
- Note 011: Proposition 011-A supplies the general decoder criterion; Proposition 012-A gives one concrete construction satisfying it for exact paths.
- Vera Books 01, 06, and 09: provenance, dependency, and continuity-recovery themes are relevant source context, but no theorem is attributed to them here without a corresponding source-level proof audit.
- Rainbow Road: corridor/portal distinctions are possible comparative material, not assumed to instantiate the graph `G` or its proof obligations.

## 012.8 Research decisions and open problems

**D025:** Adopt typed, ordered, uniquely framed edge records as the baseline lossless path archive; include initial vertex and validate composition boundaries.

**D026:** Keep raw histories distinct from any quotient by composite transformation, proof equivalence, or causal trace equivalence.

**D027:** Do not infer causal order from serialization order in branching histories; require an explicit event/dependency model.

**OP018:** Construct a compositional event-structure archive that recovers partial orders and supports merge without inventing causal edges.

**OP019:** Specify conditions under which a finite side record is sufficient for recovery up to a chosen trace equivalence; derive information lower bounds.

**OP020:** Separate cryptographic/event authenticity and proof-checking from set-theoretic record injectivity; define adversarial failure cases.

**Next research note:** 013 — *Branching Histories and Causal Independence*. Begin with finite partially ordered events, investigate trace equivalence and counterexamples to naive merge.

---

# Checkpoint 0.7.0 — Additive Register Update

**Date:** 2026-10-30. **Previous checkpoint:** 0.6.0. **New note:** 012. Earlier bytes retained without edits. Added decisions D025–D027 and open problems OP018–OP020. Proposition 012-A is a standard free-category/encoding result, not a claim of original discovery.

---

# Research Note 013 — Branching Histories and Causal Independence

**Date:** 2026-10-30. **Phase:** I — Persistence Problem. **Status:** Formal construction and elementary established results. **Provenance:** Continuation of Notes 011–012; Vera's decision to distinguish causal dependencies from recorded serialization. No external references or unverified repository claims are imported into this note.

## 013.1 Motivation and scope

Note 012 gives an injective encoding of a finite path by its initial vertex and ordered edge identifiers. This is sufficient for exact sequential path recovery, but it imposes a total sequence on events. A total recording order is not generally a causal order: independently occurring events may be serialized in several ways. Note 013 therefore distinguishes (i) the recorded order of occurrence or ingestion, (ii) the modeled causal prerequisite relation, and (iii) the observed mathematical transformations or outputs. These must not be identified without evidence.

## 013.2 Finite causal histories

Let E be a finite set of **event occurrences**, each with a unique identifier; repeated invocations of the same operation count as distinct occurrences. Let <= be a reflexive, antisymmetric, transitive relation on E. The pair H=(E,<=) is a finite partially ordered causal history. Write e<f for e<=f and e!=f. The order is interpreted as *recorded or justified causal precedence*, not necessarily a complete account of physical causation. Distinct events e,f are incomparable, written e || f, if neither e<=f nor f<=e. Incomparability does not imply stochastic independence or that the two transformations commute.

An **execution serialization** (linear extension) is a listing (e_1,...,e_n) of all events in which e<f implies e appears before f. A finite poset always has a linear extension (successively choose a minimal remaining element). A chronology log may store a particular serialization; the poset records only enforced precedence. Different serializations are not automatically the same actual execution trace.

Example: E={a,b,c}, with only a<b as nontrivial strict constraint. Valid serializations include abc, acb, cab. The observation c is incomparable with a and b. A log recording abc is not the same byte record as one recording cab; both can represent the same abstract poset.

## 013.3 Proposition 013-A — Adjacent-swap connectivity of linear extensions

**Statement.** Any two linear extensions of a finite poset (E,<=) are related by a finite sequence of swaps of adjacent incomparable elements; every intermediate ordering is also a linear extension.

**Proof.** Let L=(e_1,...,e_n) and M=(m_1,...,m_n) be linear extensions. Find m_1 in L and move it leftward by adjacent swaps until it occupies the first position. Every element passed lies before m_1 in L but after m_1 in M. If such an element x satisfied x<m_1, M would violate the partial order; if m_1<x, L would violate it. Thus x || m_1, so each swap is permitted. Remove m_1 and repeat on the induced poset of remaining elements, using induction on n. This produces M. Swapping adjacent incomparable elements cannot reverse any required precedence relation, so all intermediate listings remain linear extensions. QED.

**Scope.** This is a standard finite-poset result, not a newly discovered theorem. It gives a precise equivalence on *serializations of a fixed event poset*, not an assertion that every possible concurrent execution has the same effects.

## 013.4 Trace theory and an important restriction

For an alphabet Sigma of operation labels and a symmetric, irreflexive independence relation I subset Sigma x Sigma, the associated trace congruence on words is generated by ab ~ ba whenever (a,b) in I. Its quotient is a partially commutative (trace) monoid. This formalism can model reorderings when the declared independence is sound. But **poset incomparability by itself does not certify that operation labels commute semantically**. Two incomparable events might write the same mutable state, or the causal record may be incomplete. Hence the Atlas must store separate evidence of independence/commutation before identifying executable transformations by trace equivalence. The theorem in 013.3 concerns abstract poset linear extensions and does not assert semantic confluence.

Counterexample: two operations on an integer state, a(x)=x+1 and b(x)=2x, are incomparable in a poset with no edge. Yet b(a(0))=2 whereas a(b(0))=1. The serializations ab and ba share the same empty causal constraints but have different effects. The model must not equate their output behavior without additional assumptions.

## 013.5 A lossless causal record

Define a causal record C(H) consisting of (1) the finite set of unique event IDs, (2) a stable per-event label or payload reference, and (3) the directed covering relation (Hasse edges) of the finite poset. The reflexive transitive closure of the covering relation uniquely recovers <=. Thus, given unique IDs and an unambiguous encoding, C is injective on **ID-preserving labeled finite posets**.

**Proposition 013-B.** Two such causal records with the same event IDs, matching event labels/payload references, and the same covering edges encode the same labeled poset. **Proof:** their reflexive transitive closures agree; with identical vertex sets and labels, the reconstructed structures agree. QED.

**Qualification:** For posets considered only up to relabeling/isomorphism, a canonical encoding or isomorphism test is additionally required. A causal record need not preserve the actual observed ingestion/serialization order unless that order is stored separately. Hashes alone do not prove event authenticity or causal truth.

## 013.6 Merge criterion for compatible causal constraints

Let H_A=(E_A,<=_A) and H_B=(E_B,<=_B) be finite posets with event identifiers in a common namespace. For shared IDs, require matching identity/payload semantics; otherwise the records have an identity conflict and must not be merged as though the occurrences were the same. Let E=E_A union E_B. Form a directed graph D on E containing every strict precedence pair from both histories (equivalently, it suffices to include their covering edges). Define the proposed merged order as the reflexive transitive closure of D.

**Proposition 013-C — Merge admissibility.** Assuming shared event IDs refer to the same occurrences with compatible metadata, the proposed closure is a partial order if and only if D has no directed cycle. **Proof:** The closure is reflexive and transitive by construction. If D has a directed cycle through distinct vertices, the closure contains x<=y and y<=x for some x!=y, violating antisymmetry. Conversely, if the closure violates antisymmetry, there exist paths x->...->y and y->...->x with x!=y, yielding a directed cycle in D. QED.

**Example (conflict):** H_A requires a<b; H_B requires b<a for distinct a,b. The union is cyclic, so no partial-order merge respecting both constraints exists. **Example (compatible):** H_A requires a<b; H_B requires a<c. Their merge requires a<b and a<c but leaves b,c incomparable.

**Limits:** Acyclicity is only structural compatibility, not proof that the union is historically accurate. Additional checks are needed for source authentication, contradictory event contents, time intervals, missing events, and domain-specific feasibility. A merge can be a valid poset yet contain causal edges not justified by evidence.

## 013.7 Relation to Atlas identity and witnesses

Structural equivalence of final states, equality of evaluated transformations, equality of event occurrence sets, equivalence of causal posets, and equality of raw provenance logs are five distinct relations. None should be silently substituted for another. The Atlas may retain a specific recorded serialization L, a poset H, a transformation evaluation E(L) when defined, and supporting witnesses separately. If transformations are not semantically independent, the evaluation can depend on the selected linear extension; one must not define an unambiguous evaluation E(H) without demonstrating invariance across all permitted extensions or choosing a specific execution.

A causal witness should state the edge or dependency it supports and reference its evidence. The existence of a directed path in a recorded dependency graph is evidence of a *modeled* causal relation, not a standalone proof of real-world causation. This is a continuation of Notes 005–009's separation of mathematical truth, certificates, and provenance.

## 013.8 Open research questions and counterexample program

1. Specify conditions (e.g. pairwise commutation of applicable independent operations, with compatible domains) under which all linear extensions of a poset have the same composite effect.
2. Develop proof-relevant causal witnesses that certify precedence or independence without collapsing distinct records.
3. Analyze partial histories with missing events and determine when causal reconstruction is unique up to isomorphism.
4. Define a provenance-preserving merge of compatible histories that retains both source records, not just their union closure.
5. Investigate branching and merging histories with conflicting payloads, cycles, uncertain edges, and replay attacks; distinguish mathematical admissibility from authenticity.

## 013.9 Research decisions (append-only)

**D028:** Introduce finite labeled event posets as the first branching-history model; retain chronology separately from causality.

**D029:** Use adjacent-swap equivalence only for linear extensions of the same poset. Do not infer semantic commutation from incomparability.

**D030:** Define causal merge by union of precedence constraints and reflexive transitive closure, subject to shared-ID consistency and acyclicity; preserve raw source provenance independently.

## 013.10 Open-problem register additions

**OP021:** Determine necessary/sufficient hypotheses for execution-result independence of linear extension in the Atlas's typed transformation setting.

**OP022:** Construct a proof-relevant causal witness calculus and composition law for branching diagrams.

**OP023:** Develop lossless provenance-aware merge and recovery criteria for incomplete, conflicting, or adversarial causal records.

**Next research note:** 014 — *Confluence and Path-Independent Evaluation*. Begin with commuting diamonds and a counterexample to conflating causal independence with operator commutativity.

---

# Checkpoint 0.8.0 — Additive Register Update

**Date:** 2026-10-30. **Previous checkpoint:** 0.7.0. **New note:** 013. Earlier bytes retained without edits. Added decisions D028–D030 and open problems OP021–OP023. Propositions 013-A/B/C are established finite-poset and directed-graph facts applied to the Atlas, not claims of original discovery. The file header's older version field is retained for append-only provenance; this checkpoint footer is the current version authority.


# Research Note 014 — Confluence and Path-Independent Evaluation

**Phase:** II — Causal execution and coherence. **Date:** 2026-10-30. **Status:** mathematical development; established theorems distinguished from Atlas-specific modeling decisions. **Predecessor:** Research Note 013. **Checkpoint:** 0.9.0.

## 014.1 Research objective and scope

Determine sufficient conditions under which every permissible serialization of a finite causal history yields the same evaluated transformation, while keeping the raw serialized executions and their provenance distinct. Do not conflate (a) causal incomparability, (b) operator commutativity, (c) local confluence, (d) global confluence, (e) equal endpoints on one input, or (f) equality of operators on every input.

## 014.2 A common-space model

Let P=(E,≤) be a finite event poset. Let S be a set. Each occurrence e∈E is assigned a **total** map T_e:S→S. For a linear extension L=(e_1,…,e_n), define

    Eval(L) = T_{e_n} ∘ … ∘ T_{e_1}: S → S.

The event occurrence identifiers, the selected linear extension, and the maps are distinct parts of the record. In particular, two serializations may have equal Eval values without being the same historical sequence.

**Definition (local swap coherence).** For each incomparable pair e∥f, require T_e∘T_f=T_f∘T_e as functions S→S. This is a sufficient condition, not a necessary condition for equality of all full serializations; surrounding operations can mask noncommutativity.

## 014.3 Proposition 014-A — Path-independent evaluation of a finite poset

**Statement.** If P is finite and every pair of incomparable events has commuting total maps on S, then Eval(L)=Eval(L') for any two linear extensions L,L' of P.

**Proof.** The adjacent-swap theorem for finite posets says that any two linear extensions can be connected by finitely many swaps of adjacent incomparable elements. A swap of adjacent e,f replaces a factor T_f∘T_e by T_e∘T_f in the composite. The assumed equality of these factors leaves the full composite unchanged by associativity of function composition. Induction over the swaps proves Eval(L)=Eval(L'). QED.

**Consequence.** Under these assumptions Eval(P) is well-defined independently of the selected linear extension. The provenance archive must nevertheless retain the actual L; the theorem does not identify the records as historical occurrences.

**Qualification.** Equality of transformations for all linear extensions is weaker than pairwise commutation in general. Example: let S={0,1}; a,b be noncommuting endomorphisms and c the constant-zero map, with c required after both a,b. Then every complete execution has constant-zero composite regardless of the order of a,b, even though a,b need not commute. Choose a(x)=1-x, b(x)=0, c(x)=0; a∘b is constant 1 while b∘a is constant 0.

## 014.4 Proposition 014-B — Causal incomparability does not imply commutativity

Let S={0,1}, let a(x)=1-x and b(x)=0. Treat a,b as incomparable events. Then (b∘a)(x)=0, whereas (a∘b)(x)=1. Both serializations are permitted by the poset, but they give different outputs on every input. Therefore a causal poset alone does not determine an unambiguous execution result.

This example is a counterexample to treating 'no recorded causal precedence' as 'operations commute'.

## 014.5 Typed and partial transformations: a stronger obligation

The common-space/total-map hypothesis is intentionally restrictive. For partial transformations a,b:S⇀S, a local swap is sound only where both orders are defined and agree. In particular, if the Atlas requires interchangeable execution on a reachable domain D⊆S, then for each s∈D at the swap point it must establish:

1. a(s) and b(s) are defined;
2. b(a(s)) and a(b(s)) are defined;
3. b(a(s))=a(b(s));
4. subsequent suffix operations remain defined (automatically ensured by identical post-swap states and deterministic suffix maps).

For typed morphisms between distinct objects, the required square is

    X --a--> X_a
    |          |
    b          b_a
    |          |
    v          v
    X_b --a_b-> Y

with b_a∘a=a_b∘b. The square must be well-typed, and the maps on opposite sides need not be the same arrow. Establishing a family of such squares, compatible with the relevant reachable states and event dependencies, is a candidate coherence discipline; it is not supplied by a bare event poset.

## 014.6 Confluence is not the same as commuting squares

For a rewriting relation → on states, **local confluence** means whenever x→y and x→z, there is a state w with y→*w and z→*w. **Confluence** means whenever x→*y and x→*z, such a w exists. A commuting diamond of one-step functions gives an especially strong local agreement in a deterministic diagram; general confluence only requires eventual joinability, not equality of intermediate or terminal states at a fixed number of steps.

**Established theorem (Newman's lemma).** A terminating and locally confluent abstract rewriting system is confluent. Termination is essential to this implication in general. This theorem can guide future Atlas certificates but is not proven here as an original result.

**Example distinguishing equal results from equal histories.** Two event labels a,b may be different occurrences and yet satisfy T_a=T_b=id_S. Their one-edge paths differ in the free path category but evaluate to the same identity function. The evaluation functor need not be faithful, as in Note 007.

## 014.7 Proof and provenance requirements

A **coherence certificate** for a pair of incomparable event occurrences should identify (i) the two occurrences, (ii) their source/target typing and admissible execution domain, (iii) the square or equality being certified, (iv) the proof/certificate object, and (v) its provenance. An unverified claim of commutation is not a certificate. The Atlas must not silently replace the original linearization with an equivalence class; equivalence is an additional derived view.

For the common-space model, a global certificate can consist of P, the maps T_e, and valid pairwise commutation certificates for all incomparable pairs. Proposition 014-A then yields a composite-equality certificate for any two linear extensions. Such a certificate proves operator equality, not that the two execution histories were the same occurrence.

## 014.8 Boundaries and next research problem

The common-space theorem does not yet handle stochastic operators, non-deterministic rewriting, unverified dependencies, infinite event sets, or partial execution under failures. In general a history may be recoverable even when its evaluation is not path-independent, and path-independent evaluation need not imply recoverability of the history.

**Next research note:** 015 — Coherence Certificates for Typed Branching Histories. Construct a proof-relevant certificate system for commuting squares and examine whether certificates for adjacent swaps compose coherently when multiple swap sequences connect the same linearizations. Distinguish equality of resulting maps from equality of proof terms; investigate braid/hexagon-style coherence conditions without assuming they hold.

## 014.9 Research decisions (append-only)

**D031:** Enter Phase II with the finite-poset total-endomorphism model before generalizing to typed/partial operations.

**D032:** Require explicit commutation evidence; never infer operator independence from causal incomparability.

**D033:** Keep the actual serialization and event provenance even when a theorem supplies a serialization-independent evaluation.

**D034:** Separate commuting-square certificates from general rewriting confluence and from historical identity.

## 014.10 Open-problem register additions

**OP024:** Build a compositional, proof-relevant calculus for well-typed commuting squares with explicit domains of applicability.

**OP025:** Determine conditions for coherence of certificates across distinct adjacent-swap derivations, without quotienting away raw proofs.

**OP026:** Extend path-independent evaluation to partial, stochastic, or nondeterministic transformations while specifying the correct equality notion.

---

# Checkpoint 0.9.0 — Additive Register Update

**Date:** 2026-10-30. **Previous checkpoint:** 0.8.0. **New note:** 014. The entire preceding file is preserved as a byte-for-byte prefix. Decisions D031–D034 and problems OP024–OP026 appended. Proposition 014-A follows from the established adjacent-swap theorem; the examples and distinctions are applications to the Atlas rather than claims of novel foundational mathematics. The checkpoint footer is the current version authority; older header versions are retained for append-only provenance.


---

# Research Note 015 — Coherence Certificates for Typed Branching Histories

**Phase:** II. **Date:** 2026-10-30. **Status:** formal construction and established results; open coherence design questions. **Source:** continuation of Notes 007–014; no claim of a new higher-category theorem.

## 015.1 Question and type discipline

When two typed histories are connected by a certified comparison, and several composites of comparisons have the same boundary, which comparisons should count as equivalent? Retain raw evidence even if a quotient identifies their mathematical values.

Let `G` be a directed multigraph. Its free category `P(G)` has vertices as objects and finite directed paths as arrows; the empty path is an identity. A typed diamond has arrows `a:X→Y`, `b:X→Z`, `b':Y→W`, `a':Z→W`. The two paths `p=b'∘a` and `q=a'∘b` are parallel. A declared square certificate `α:p⇒q` is a *generator* for a comparison, not an automatic proof of equality of evaluated maps.

**Validity obligation.** Supply a semantic functor `E:P(G)→C` and an interpretation of certificates. If the target `C` is an ordinary category and a certificate asserts equality, validation must check `E(p)=E(q)`. Alternatively, a target 2-category can interpret `α` as a genuine 2-morphism `E(p)⇒E(q)`; the two interpretations must not be conflated. Typedness alone does not establish commutation.

## 015.2 Free 2-categorical witness syntax

Construct a computadic presentation with 0-cells `V(G)`, generating 1-cells `E(G)`, and generating 2-cells `α:p⇒q` between parallel paths. Form formal 2-cell expressions using identity 2-cells, vertical composition, and whiskering/horizontal composition whenever boundaries match. Impose the strict 2-category identity, associativity, and interchange axioms. The resulting free strict 2-category `F₂(G,Σ)` retains distinct formal derivations unless those axioms force identification. Existence of the free construction is established category theory. If reversibility of swaps is intended, explicitly adjoin inverse 2-cells and their inverse equations; do not assume every certificate is invertible.

A **raw derivation log** is a separate occurrence-indexed tree or DAG recording each application of a generating certificate, the precise boundaries, parent identifiers, and provenance. Evaluation into `F₂(G,Σ)` may identify distinct raw derivations by the strict 2-category axioms. Therefore mathematical 2-cell equality and log identity are separate relations.

## 015.3 Three-event coherence test

For endomorphisms `a,b,c:S→S` (or a sufficiently typed cubical family), the word `abc` can be transformed into `cba` by two sequences of adjacent swaps:

`abc → bac → bca → cba`

`abc → acb → cab → cba`.

Each step must have a supplied swap 2-cell and matching source/target. These routes are generally **different composite 2-cells** in the free 2-category. Even if their interpreted 1-morphisms are equal, no equality between the two 2-cells follows without further equations. The familiar braid/Yang–Baxter-type coherence equation is a possible additional relation, but it is not automatic. The precise equation must be typed and chosen for the intended semantics; a 2-dimensional square does not alone certify a 3-dimensional cube.

**Counterexample by free syntax:** take generators for the six adjacent swaps in the displayed routes and impose only the strict 2-category axioms. The two three-step vertical composites use distinct generating cells in different orders and need not be equal. They nevertheless share the same source and target 1-paths. Thus endpoint agreement and 1-morphism agreement do not imply proof equivalence.

## 015.4 Soundness of certificate composition

**Proposition 015-A (standard 2-functorial soundness).** Let `K` be a strict 2-category and let a map from the generating computad to `K` assign well-typed objects, 1-morphisms, and 2-morphisms respecting all declared generator boundaries. There exists a unique strict 2-functor `Φ:F₂(G,Σ)→K` extending that assignment. Every well-formed formal certificate evaluates to a well-typed 2-morphism in `K`.

**Proof sketch.** Define `Φ` on generating cells, then recursively on identity, vertical composition, and horizontal composition. The strict 2-category axioms ensure the result is independent of the syntactic parenthesization and respects interchange. This is the universal property of the free strict 2-category. **Limitation:** soundness here means soundness relative to a chosen interpretation of the generators. If a generating certificate is semantically false or unvalidated, formal composition does not repair it.

## 015.5 A concrete commutation validation example

For a common state space `S=R²`, take `a(x,y)=(x+1,y)` and `b(x,y)=(x,y+1)`. Then `b∘a=a∘b`, verified by direct substitution. The equality can justify a square certificate under equality semantics. By contrast, `u(x)=1−x` and `v(x)=0` on `{0,1}` satisfy `v∘u=0` and `u∘v=1`, so a proposed commuting-square certificate would be invalid. These are elementary examples, not new results.

## 015.6 Relation to previous Atlas layers

- Note 011: observations and auxiliary records determine which histories are recoverable.
- Note 012: ordered edge identifiers give lossless path serialization.
- Note 013: causal posets permit multiple linear extensions without asserting commutation.
- Note 014: commuting transformations yield path-independent *evaluation* under its stated assumptions.
- Note 015: 2-cells preserve *comparisons of paths*; distinct proofs of the same comparison remain distinguishable in raw provenance. Coherence is additional structure, not a consequence of path independence.

## 015.7 Research decisions

**D035.** Use typed 2-cell generators for explicit comparisons of parallel paths; never infer a comparison from shared endpoints.

**D036.** Keep raw proof-occurrence logs separate from the free 2-category's equality classes.

**D037.** Treat 3-dimensional coherence (including braid/cube equations where appropriate) as explicit axioms or independently verified results, not as automatic consequences of commuting squares.

**D038.** Validate generator semantics before treating formal derivations as evidence about actual transformations.

## 015.8 Open problems

**OP027.** Specify a minimal machine-checkable certificate format for typed squares and their semantics.

**OP028.** Determine which coherence equations should be imposed for independent events, and under which independence/typing assumptions.

**OP029.** Determine when quotienting proofs preserves all recovery-relevant provenance; construct a counterexample if it does not.

**OP030.** Extend the construction to partial transformations and branching causal diagrams without assuming global endomorphisms.

## 015.9 Next target

**Research Note 016 — The Coherence Boundary:** study a concrete three-event cube, distinguish pairwise commutation from higher coherence, and specify a proof-relevant quotient together with an immutable derivation archive. Do not claim novelty for established 2-category theory.

---

# Checkpoint 1.0.0 — Additive Register Update

**Date:** 2026-10-30. **Previous checkpoint:** 0.9.0. **New note:** 015. Previous contents retained as a byte-for-byte prefix. Decisions D035–D038 and open problems OP027–OP030 added. Mathematical construction is a standard free strict 2-category presentation with Atlas-specific provenance separation. This footer is the latest checkpoint authority; previous version labels remain unchanged for provenance.


---

# Research Note 016 — The Coherence Boundary

**Phase:** II. **Date:** 2026-10-30. **Status:** Formal construction, established results, and explicitly conditional coherence proposal. **Previous authority:** Checkpoint 1.0.0. **Source:** Continuation of Research Notes 013–015; no external mathematical text is asserted as newly consulted.

## 016.1 Objective and inherited structures

The Atlas retains three separate layers: (1) a typed history/path category, (2) a proof-relevant comparison layer of 2-cells, and (3) an immutable occurrence-level provenance archive. Notes 013–014 show that causal incomparability alone does not establish commuting transformations. Note 015 introduces generating 2-cells between *parallel* paths, with horizontal and vertical composition. Note 016 asks whether certificates for adjacent swaps force all certificates for a larger reordering to coincide. They do not, absent explicit coherence relations or a semantic theorem proving them.

**Typing discipline:** Words `abc` below abbreviate composable endomorphism paths at a common object, or appropriately typed paths with matching intermediate objects. In a general typed diagram, swap generators must be whiskered with identity 1-cells and must have matching sources and targets. The endomorphism case is used solely to make the braid boundary legible.

## 016.2 Two three-swap derivations

Take three distinguishable transformations a, b, c. From `abc` to `cba`:

- Route L: `abc -> bac -> bca -> cba` (swap a/b, then a/c, then b/c).
- Route R: `abc -> acb -> cab -> cba` (swap b/c, then a/c, then a/b).

Assume certified invertible 2-cells for the displayed adjacent swaps. Their vertical composites (with any necessary whiskering) yield parallel 2-cells `alpha, beta : abc => cba`. The existence of each 2-cell does not imply `alpha=beta` in a general strict 2-category. The strict 2-category axioms impose associativity, units, and interchange; they do not by themselves impose this three-strand braid relation.

## 016.3 Proposition 016-A — Pairwise certificates do not force braid coherence

**Statement.** In the freely presented strict 2-category generated by typed adjacent-swap 2-cells (and formal inverses, if requested), without an imposed braid relation, the existence of pairwise swap certificates does not entail equality of the two three-swap composites.

**Justification.** A free presentation identifies formal 2-cell expressions only by the axioms of strict 2-categories and relations explicitly imposed. The two composites correspond to distinct three-swap pastings. They are not related by a unit/associativity normalization or by interchange of disjoint adjacent swaps: with three strands the two swaps at adjacent positions overlap. The braid relation is therefore additional data, not a consequence of the pairwise generators. This is the familiar distinction between free braid-like presentations and symmetric/commutative evaluation, not a claim of novelty.

**Scope caution.** In particular semantic models, additional structure may *prove* equality of the two composites. For example, if every certificate is interpreted solely as the unique equality proof of two literally equal functions, proof irrelevance can collapse them. That does not establish equality of raw derivation records.

## 016.4 Proposed coherence certificate

For each well-typed triple of independently swappable events, introduce a named coherence obligation:

`YB(a,b,c): alpha = beta`.

The obligation may be discharged by (i) a specified presentation relation, (ii) a proof in a chosen semantic 2-category, or (iii) a machine-checked higher certificate if the formalism supports it. A bare assertion that a,b,c are causally incomparable is insufficient. For non-invertible or partial transformations, the existence and typing of the required comparison cells must be established separately; the Yang–Baxter-shaped equation may not even be expressible.

A proof of the equality belongs to the **mathematical quotient**, while both alpha and beta and their individual event/certificate occurrences remain in the **provenance archive**. Quotienting does not authorize deleting the raw derivations.

## 016.5 Proposition 016-B — Soundness of a coherence quotient under a semantic interpretation

**Statement.** Let P be a presented strict 2-category, let Q be the quotient by a specified set of parallel 2-cell equations R, and let `M:P -> D` be a strict 2-functor into a semantic strict 2-category D. If `M(u)=M(v)` for every `(u,v)` in R, then M factors uniquely through the quotient `q:P -> Q` as a strict 2-functor `Mbar:Q -> D`.

**Proof.** The quotient identifies the least congruence generated by R under vertical and horizontal composition and whiskering. Since M preserves these operations and equalizes the generators R, it equalizes their congruence closure. Define `Mbar([u])=M(u)` on equivalence classes and likewise on unaffected objects and 1-cells. This is well-defined, preserves all strict 2-categorical structure, and satisfies `M=Mbar o q`. Uniqueness follows because q is surjective on the presented 2-cell classes. QED.

**Interpretation.** Coherence equations can be safely imposed relative to a chosen semantic interpretation *only after* verifying that interpretation satisfies them. The theorem does not certify the semantics itself or prove that a proposed equation is true.

## 016.6 Counterexample: equal outputs, distinguishable proofs

Let a,b,c be commuting endomorphisms of a set S. Then both three-swap histories evaluate to the same endomorphism of S. Nevertheless, in the raw proof syntax, the left route and right route are different lists of generating swaps. Even if a proof-irrelevant semantic interpretation identifies their results, their recorded derivation sequences remain distinct. Thus `same composite function` does not imply `same derivation occurrence`. This is a counterexample to collapsing provenance from extensional equality, not to the extensional equality itself.

## 016.7 A boundary between 2- and 3-dimensional evidence

A 2-cell is a comparison between paths (1-cells). An *explicit proof of equality of two 2-cells* may be recorded as a 3-dimensional certificate in a higher-categorical or rewriting presentation. Merely declaring an equation in a quotient instead imposes a relation without preserving a proof of that relation inside the quotient. The Atlas must keep those mechanisms distinct. The research does not yet choose a tricategory, strict 3-category, or type-theoretic identity framework.

## 016.8 Implementation-oriented record schema (proposal, not a software implementation)

For every comparison event store: `occurrence_id`, `source_path_id`, `target_path_id`, `generator_or_composite`, `typed_boundary`, `premise_certificate_ids`, `derivation_tree`, `semantic_interpretation_id`, `validation_status`, and `source_provenance`. For every coherence assertion store: `left_derivation_id`, `right_derivation_id`, `equation_or_higher_certificate`, `typing_check`, `semantic_check`, and `status`. Keep immutable raw occurrences separate from mathematical equivalence-class identifiers.

**Three-valued validation:** certified; refuted (by a validated countermodel or incompatible typing); undetermined. A missing proof is not a refutation.

## 016.9 Research decisions (append-only)

**D039.** Pairwise commuting-square witnesses do not automatically yield higher coherence; require an explicit three-strand obligation or a semantic theorem.

**D040.** Maintain separate raw derivation occurrences and quotient 2-cell classes; never equate mathematical proof identity with archival occurrence identity.

**D041.** Introduce coherence relations only with checked typing and a declared semantic interpretation; use the quotient factorization criterion to test soundness.

**D042.** Defer a full 3-category until a concrete need for proof objects witnessing equations between 2-cells is demonstrated.

## 016.10 Open problems (append-only)

**OP031.** Specify a minimal finite typed example with nontrivial semantic 2-cells and a verified braid-coherence failure or success, including full generators and relations.

**OP032.** Determine a minimal sufficient coherence presentation for arbitrary finite independent-event posets; separate braid relations from distant-swap interchange and involutivity.

**OP033.** Develop a machine-checkable schema for coherence obligations and certificates while retaining raw derivation occurrence IDs.

**OP034.** Establish a conservative extension to partial/typed transformations, including domain-of-definition constraints and semantic equality of partial composites.

## 016.11 Next target

**Research Note 017 — Minimal Coherence Testbed.** Build a small, explicit typed transformation system; enumerate paths and certificate derivations; test which equalities follow from interchange alone and which require braid relations. Check whether provenance is losslessly retained under the proposed quotient architecture. The first objective is a *worked example*, not an unsupported claim of new higher-category theory.

---

# Checkpoint 1.1.0 — Additive Register Update

**Date:** 2026-10-30. **Previous checkpoint:** 1.0.0. **New note:** 016. Decisions D039–D042 and open problems OP031–OP034 added. Earlier contents retained as a byte-for-byte prefix. Mathematical novelty is not asserted for the standard free-2-category and quotient factorization results. The explicit Atlas design contribution is the separation of coherence-equivalence classes from immutable derivation provenance.


---

# Research Note 017 — Minimal Coherence Testbed
**Date:** 2026-10-30  
**Phase:** II — Coherence and formal verification  
**Checkpoint:** 1.2.0  
**Status:** finite model constructed and exhaustively checked; no claim of new mathematical theorem

## 017.1 Research objective

Test the separation of (i) evaluated transformation, (ii) syntactic proof derivation, and (iii) a quotient identifying coherent derivations, without erasing raw provenance. This note instantiates the general architecture of Notes 013–016 with three independent, typed events.

## 017.2 Event-order graph

Let E={a,b,c} with the discrete partial order (no distinct events comparable). Its six linear extensions are

`abc, acb, bac, bca, cab, cba`.

Let s1 swap positions 1 and 2 and s2 swap positions 2 and 3. Define the *undirected* adjacent-swap graph with these six vertices, connecting permutations that differ by one swap. It is a 6-cycle with six undirected edges (or twelve oriented edges if both directions are included). Each swap is permitted by the discrete event order. These edges are **proof steps comparing serialized histories**, not physical state transitions.

There are exactly two length-three adjacent-swap paths from `abc` to `cba`:

- P: `abc --s1--> bac --s2--> bca --s1--> cba` (word s1 s2 s1).
- Q: `abc --s2--> acb --s1--> cab --s2--> cba` (word s2 s1 s2).

Their words are different. In the symmetric group S3 they induce the same permutation, the reversal of positions. The equality s1 s2 s1 = s2 s1 s2 is the Coxeter braid relation for S3. Treating this equality as an equality of *proof certificates* requires an explicit coherence rule; the endpoint equality alone does not supply that rule.

## 017.3 Finite semantic model

Take S={0,1}^3. Define a(x,y,z)=(1-x,y,z), b(x,y,z)=(x,1-y,z), c(x,y,z)=(x,y,1-z). Each is a bijective involution, and all commute pairwise. Consequently, all six serializations evaluate to T(x,y,z)=(1-x,1-y,1-z). This can be checked on all eight states and all six orders (48 evaluations).

**Important typing distinction:** The event transformations a,b,c act on S. The swaps s1,s2 act on *words of event labels*, not on S. They relate histories whose evaluations agree. Conflating these two kinds of map would invalidate the test.

## 017.4 Three layers of equality

**Layer A: evaluated semantics.** All six words give the same map T:S->S. This is an equality of functions, not histories.

**Layer B: raw derivation provenance.** P and Q are different sequences of labeled adjacent swaps. Retain their full sequences, source/target words, step indices, and distinct identifiers. Their derivation records remain unequal.

**Layer C: coherence quotient.** Generate an equivalence relation on derivations by imposing the elementary braid relation P ~ Q (and compatibility with composition where defined), together with inverse-cancellation and identity laws if the chosen proof calculus permits reversible swaps. Then P and Q have the same quotient class while remaining distinct raw records. The quotient is a deliberate *presentation*, not a conclusion forced by their shared endpoints.

## 017.5 Proposition 017-A — Evaluation invariance under swap

Let a finite word of endomorphisms of S be changed by exchanging two adjacent commuting endomorphisms. Its composite map is unchanged.

**Proof.** Write the original composite as L o g o f o R and the swapped composite as L o f o g o R, with L,R denoting composites of the surrounding factors (or identities). If f o g=g o f, the two composites agree. QED.

**Corollary.** Any two linear extensions of a finite poset of events with commuting maps on incomparable events have identical evaluation, by the adjacent-incomparable-swap theorem. This is the special case already proved in Note 014.

## 017.6 Proposition 017-B — Coherence quotient need not erase provenance

Let D be a set of finite derivation records and let q:D->D/~ be any quotient map. The augmented archive A={(d,q(d)):d in D} admits a projection A->D recovering each original derivation exactly. Hence storing the raw record alongside its equivalence class does not destroy provenance, even when q is noninjective.

**Proof.** The first projection sends (d,q(d)) to d, so it is a left inverse to the embedding d |-> (d,q(d)). QED.

**Scope:** This is a set-theoretic data-retention result. It does not establish that the archive is durable, tamper-proof, or faithfully sourced; those are separate engineering and evidentiary obligations.

## 017.7 Negative controls and failure modes

1. **Noncommuting semantics:** On S={0,1}, set a(x)=1-x and b(x)=0. Then b o a is constantly 0, whereas a o b is constantly 1. Event incomparability alone does not license semantic equivalence.
2. **Unjustified proof quotient:** Declaring all parallel 2-cells equal collapses distinct proofs even without a braid/coherence justification. Such a quotient may exist formally but does not automatically respect a chosen proof-relevant semantics.
3. **Lossy provenance:** Retaining only q(d) prevents recovery of d whenever two distinct derivations share the same class. A separate raw archive is essential.
4. **Observed versus actual independence:** The discrete event order is an assumption of this toy model, not evidence that events in an external system are independent.
5. **Finite coverage:** Exhaustive checking of this model establishes properties of this model only, not universal higher-categorical coherence.

## 017.8 Exhaustive enumeration record

The following deterministic enumeration is reproducible without external dependencies:

```python
from itertools import permutations, product

def a(v): return (1-v[0],v[1],v[2])
def b(v): return (v[0],1-v[1],v[2])
def c(v): return (v[0],v[1],1-v[2])
ops={'a':a,'b':b,'c':c}
orders=[''.join(p) for p in permutations('abc')]
for v in product((0,1),repeat=3):
    outputs=[]
    for word in orders:
        x=v
        for letter in word: x=ops[letter](x)
        outputs.append(x)
    assert len(set(outputs))==1
    assert outputs[0]==tuple(1-u for u in v)
assert len(orders)==6
```

This enumerates 6 orders times 8 inputs = 48 evaluations. The graph contains six undirected adjacent-swap edges. The two length-three reversal derivations are distinct as sequences and equal only under the explicitly chosen braid relation.

## 017.9 Relationship to prior research

- Note 011: the raw proof record is an auxiliary observation sufficient to distinguish P and Q; the quotient class alone is not.
- Note 012: ordered sequences retain derivation identity; unordered sets of swap labels would be insufficient.
- Note 013: all six orders are linear extensions of the same discrete poset.
- Note 014: commutation guarantees equal evaluated maps.
- Note 015: 2-cell certificates relate parallel paths; semantic equality does not imply proof equality.
- Note 016: the braid relation is an explicit coherence constraint, not a consequence of pairwise 2-cells alone.

## 017.10 Decisions (append-only)

**D043.** Use the three-event S3 adjacent-swap graph as the first finite Atlas coherence testbed.

**D044.** Keep event transformations, proof-level adjacent swaps, and coherence relations typed and separate.

**D045.** Retain both raw derivation records and their quotient classes; never use the quotient as the sole provenance store.

**D046.** Require negative controls and exhaustive finite checks before generalizing from a testbed.

## 017.11 Open problems (append-only)

**OP035.** Give a typed presentation of the proof-relevant 2-category that accommodates multiple independent witnesses for the same swap.

**OP036.** Determine the minimal coherence relations for larger finite event posets, including overlapping independent swaps and nontrivial critical pairs.

**OP037.** Formalize event-identity reconciliation when two source archives merge, distinguishing genuine shared events from coincident labels.

**OP038.** Develop machine-checkable certificates and immutable provenance identifiers without conflating cryptographic integrity with mathematical correctness.

## 017.12 Next research decision

**Research Note 018 — Critical Pairs and Local-to-Global Coherence.** Move from three events to four; enumerate the 24 linear extensions of the discrete four-event poset, identify the braid and disjoint-swap relations, and test what additional coherence is required. Maintain raw proofs independently of quotient identities.

---

### Additive Register Update — Checkpoint 1.2.0

**Date:** 2026-10-30. **Previous checkpoint:** 1.1.0. **New note:** 017. Decisions D043–D046 and open problems OP035–OP038 added. All earlier bytes retained as an exact prefix. This finite experiment does not claim a novel theorem. The Atlas-specific design decision is the persistent separation of raw derivation provenance from mathematical coherence classes.


---

# Research Note 018 — Critical Pairs and Local-to-Global Coherence

**Phase:** II. **Checkpoint:** 1.3.0. **Date:** 2026-10-30. **Status:** finite test completed; classical results distinguished from Atlas design.

## Research objective

Determine whether local interchange relations connect all minimal adjacent-swap derivations between two orders of four independent events, while retaining the distinct raw derivation records.

## 018.1. Typed setting and conventions

Let the events be four distinct symbols a,b,c,d, initially unconstrained by a causal order. A *serialization* is a permutation of these symbols. Let s_i (i=1,2,3) exchange entries in positions i and i+1 of a serialization. These swaps are involutions. The resulting undirected adjacent-swap graph has 4! = 24 vertices and (24*3)/2 = 36 edges. The notation for a swap word is its successive *position indices*, applied from left to right. This is an abstract permutation model; no conclusion about commutation of arbitrary typed state transformations follows from causal incomparability alone.

The reversal abcd -> dcba has inversion distance 6. A *reduced reversal word* is a six-swap word carrying abcd to dcba. There are **16** such words (enumerated by the finite test below). Different words represent different recorded derivations, even if they induce the same permutation.

## 018.2. Two kinds of local critical pair

**Disjoint-square relation.** For |i-j| > 1, the swaps act on disjoint positions and satisfy s_i s_j = s_j s_i. In S_4 the only such pair is s_1 and s_3. This relation identifies two *evaluated permutation operators*, not their raw event records.

**Overlapping-braid relation.** For i=1,2, the Coxeter braid relation is s_i s_(i+1) s_i = s_(i+1) s_i s_(i+1). These two three-step derivations have the same permutation effect but different intermediate serializations. This is the type-A braid/Coxeter relation, not an additional theorem about arbitrary proof certificates.

**Involution relation.** s_i s_i = 1. This is necessary for unrestricted (non-reduced) swap words, but a reduced reversal word cannot contain adjacent canceling swaps. We keep it explicit to prevent conflating the reduced-word test with the whole presentation of the symmetric group.

## 018.3. Proposition 018-A — Connectivity of reduced reversal derivations

**Statement.** Every two reduced six-swap words taking abcd to dcba are connected by a finite sequence of disjoint-square and overlapping-braid replacements.

**Proof basis.** This is the rank-four instance of Matsumoto's theorem for Coxeter groups: any two reduced expressions for the same Coxeter-group element are related by braid moves, including commutation of nonadjacent generators. The finite enumeration in Section 018.5 independently checks the particular 16-vertex case. This is an established theorem, not a novel Atlas result.

**Scope.** The theorem compares reduced expressions as words in the symmetric-group generators. It does not imply that arbitrary typed transformation certificates satisfy corresponding higher coherence equations. That requires an interpretation of the generators and explicit verification of the equations in the target mathematical structure.

## 018.4. Provenance-preserving quotient

Let D be the set of the 16 raw reduced reversal words. Let ~ be the equivalence relation generated by the square and braid replacements. The quotient D/~ has one equivalence class by Proposition 018-A, but D still has 16 members. The archive stores each original word, each chosen replacement step, and the equivalence-class reference separately. Quotienting a semantic view must not delete the source derivations.

This distinguishes (i) raw historical equality, (ii) equality of evaluated permutation operators, and (iii) equality in a quotient of derivations generated by declared local relations. These three equalities are not interchangeable.

## 018.5. Reproducible finite test

The test enumerates all 24 permutations, generates all 36 undirected adjacent-swap edges, recursively enumerates reduced reversal words by strictly increasing inversion number, and builds an adjacency graph on those words using the two local replacements. Breadth-first search from one word reaches all 16 words.

- Permutations: **24**.
- Undirected adjacent-swap edges: **36**.
- Reduced reversal words of length six: **16**.
- Undirected square-replacement edges among reduced words: **10**.
- Undirected braid-replacement edges among reduced words: **8**.
- Connected components of the reduced-word replacement graph: **1**.

The independent state-evaluation control uses S={0,1}^4 and four coordinate-flip transformations A,B,C,D. They commute pairwise, so every one of the 24 orders maps each of the 16 inputs (384 input/order evaluations) to the bitwise complement. This checks *state evaluation* separately from the reduced-word coherence graph.

**Finite-test pseudocode (sufficient to reproduce the core count):**

```python
from itertools import permutations

def inversions(p):
    return sum(p[i] > p[j] for i in range(4) for j in range(i+1, 4))

def reduced(p):
    if p == ('d','c','b','a'):
        return [()]
    out = []
    for i in range(3):
        q = list(p)
        q[i], q[i+1] = q[i+1], q[i]
        q = tuple(q)
        if inversions(q) == inversions(p) + 1:
            out.extend((i+1,) + suffix for suffix in reduced(q))
    return out

words = reduced(('a','b','c','d'))
assert len(words) == 16
```

To verify connectedness, form edges between reduced words differing by one substring replacement (1,3)<->(3,1), (1,2,1)<->(2,1,2), or (2,3,2)<->(3,2,3), and run graph search. The exact finite checks were executed for this checkpoint.

## 018.6. A failure mode and a boundary

If an implementation asserts the square or braid equations without checking that the interpreted certificates satisfy them, the quotient may identify proofs with different semantics. For example, assigning noncommuting operators to nominally independent event labels invalidates the state-evaluation claim. Even when all operator equalities hold, proof-relevant 2-cells may still be distinct unless the target 2-category satisfies the specified coherence equations.

The finite example does not establish a general coherence theorem for all typed histories or for all higher-dimensional proof diagrams. It establishes a concrete consistency test and identifies the additional semantic obligations.

## 018.7. Decisions

- **D047:** Use reduced-word Coxeter coherence as the first local-to-global test, without claiming novelty.
- **D048:** Preserve all 16 raw reversal derivations alongside the single quotient class.
- **D049:** Separate the permutation-word test from the coordinate-flip state-evaluation control.
- **D050:** Require semantic validation before imposing square or braid relations on typed proof certificates.

## 018.8. Open problems

- **OP039:** Formulate a typed critical-pair criterion with partial transformations and state-dependent domains.
- **OP040:** Determine what additional higher-dimensional coherence is required when two distinct sequences of square/braid *proofs* connect the same derivations.
- **OP041:** Define an archival witness format supporting independently checkable equivalence certificates without erasing original paths.
- **OP042:** Test branching and merge conflicts where causal incomparability does not imply commutation.

## Next research decision

**Research Note 019 — Typed Critical Pairs and Partial Transformations.** Extend beyond total coordinate-flips: local swaps may be defined only on certain states. The next question is whether a local commuting square is both type-correct and admissible throughout its domain, and how to preserve failed or undefined traversals as provenance rather than treating them as equations.

---

### Additive Register Update — Checkpoint 1.3.0

**Date:** 2026-10-30. **Previous checkpoint:** 1.2.0. **New note:** 018. Decisions D047–D050 and open problems OP039–OP042 added. All preceding bytes preserved as an exact prefix. The mathematical statements use established Coxeter theory; the Atlas contribution at this stage is the specified archive/test architecture.


---

# Research Note 019 — Typed Critical Pairs and Partial Transformations
**Phase:** II | **Checkpoint:** 1.4.0 | **Date:** 2026-10-30
**Status:** Completed finite test and formal results. These are applications of established partial-map and rewriting theory, not claims of novel theorems.

## Research objective
Distinguish causal incomparability, agreement of outputs where defined, and actual admissibility of exchanging two operations. Extend Notes 013–018 without silently identifying histories.

## 019.1 Partial transformations and their domains
A partial map `f:S ⇀ S` consists of a domain `D_f ⊆ S` and a function `f:D_f → S`. Equality of partial maps requires equality of domains **and** equality of outputs on that domain. The composite `g∘f` has domain

`D_(g∘f) = {x∈D_f : f(x)∈D_g}`.

For typed maps `f:X ⇀ Y`, `g:Y ⇀ Z`, the same formula applies with types respected. For two alternative orderings `a;b` and `b;a` on a common state type, both composites must be well-typed before comparison.

## 019.2 Counterexample: common-domain agreement is not interchangeability
On `S=ℤ`, let `a(x)=x+1` with `D_a={x≥0}`, and `b(x)=x−1` with `D_b={x≥1}`.

- `b∘a` is defined for `x≥0`, with `(b∘a)(x)=x`.
- `a∘b` is defined for `x≥1`, with `(a∘b)(x)=x`.

The composites agree for `x≥1`, but are **not equal partial maps** because their domains differ. At `x=0`, `a` then `b` is admissible and returns zero; `b` then `a` is inadmissible. Thus endpoint agreement on the intersection of domains is insufficient for an unrestricted adjacent-swap certificate.

## 019.3 Definition: domain-sensitive swap certificate
For partial endomaps `a,b:S ⇀ S`, a **global strict swap certificate** establishes:

1. `D_(b∘a)=D_(a∘b)`;
2. `(b∘a)(x)=(a∘b)(x)` for every point of that common domain.

This is exactly equality of partial composites. It permits swapping the two operations at any input where one ordering is executable, without changing admissibility or the result. The certificate is mathematical; a separate provenance record identifies the actual execution and its proof.

A **local swap certificate at x** instead establishes both composites are defined at the specified state and their outputs agree. It licenses only that local exchange, not a global rewrite rule.

## 019.4 Proposition 019-A — Contextual soundness of strict swaps
Let `a,b:S ⇀ S` satisfy `b∘a=a∘b` as partial maps. For any compatible partial maps `u,v`,

`v∘b∘a∘u = v∘a∘b∘u`

as partial maps.

**Proof.** Partial maps form a category under composition, and composition is associative. Substituting equal morphisms inside a composable context preserves equality, including domains. QED.

**Corollary.** If two well-typed execution words differ by a finite chain of certified strict adjacent swaps, they define equal partial maps. Their *recorded* words and certificates remain distinct archive objects.

## 019.5 Proposition 019-B — Local swaps along an executed history
Let a history contain an adjacent pair `a,b` reached after an executable prefix at state `s`. If both `b(a(s))` and `a(b(s))` are defined and equal, exchanging that pair yields an executable history with the same state immediately after the pair. If the unchanged suffix is executable after the original pair, it is executable after the exchanged pair and produces the same final state.

**Proof.** Both pairs reach the identical intermediate state, so the same suffix encounters the same inputs and produces the same outputs. QED.

**Limitation.** This is a pointwise result; it does not license swapping the operations for other starting states. A local witness must therefore record the relevant reached state and its dependency on the prefix.

## 019.6 Typed critical pairs
For two competing transitions `X --f--> Y` and `X --g--> Z`, a critical pair is a branching configuration requiring comparison of continuations `Y ⇀ W` and `Z ⇀ W` (or a common later reduct). Existence of a join is **not** the same as a commuting square of specified maps; mere reachability of isomorphic endpoints is weaker still.

For a rewrite relation `→`, local confluence means every one-step fork `x→y`, `x→z` can be joined by `y→*w`, `z→*w`. Confluence requires the analogous property for arbitrary forks `x→*y`, `x→*z`. Newman's lemma gives local confluence ⇒ confluence **under termination**. No such conclusion is licensed without the termination hypothesis or an alternative proof.

## 019.7 Finite executable testbed
Take `S={0,1,2}` and partial maps `p(0)=1, p(1)=2` (undefined at 2) and `q(1)=0, q(2)=1` (undefined at 0). Then:

- `q∘p` has domain `{0,1}` and is identity there.
- `p∘q` has domain `{1,2}` and is identity there.
- The composites agree at the sole common input `1`, but they are unequal partial maps.

A second pair `r(0)=1, r(1)=0, r(2)=2` and `t(0)=0, t(1)=1, t(2)=2` consists of total commuting maps and provides a positive control. Exhaustively checking the finite domains and outputs confirms the negative and positive cases.

## 019.8 Atlas integration and source boundaries
- The causal partial order records *prerequisites*, not algebraic interchangeability.
- The transformation layer records typed partial maps and domains.
- The certificate layer proves global or local interchangeability with explicitly stated scope.
- The provenance layer retains the executed path and the exact certificate derivation even if semantic evaluation identifies equivalent composites.
- Prior Notes 014–018 remain valid in their stated total-transformation settings. Their conclusions must not be generalized to partial maps without the new domain conditions.

## Decisions
**D051.** Treat domains as part of transformation identity for partial maps.
**D052.** Distinguish global strict swaps from pointwise, state-indexed swaps.
**D053.** Preserve actual execution order independently of mathematically admissible reorderings.
**D054.** Do not infer global confluence from local joinability without verifying termination or another sufficient hypothesis.

## Open problems
**OP043.** Develop compositional, state-indexed swap certificates for heterogeneous typed transformations with evolving state spaces.
**OP044.** Characterize when a family of local swaps admits a global domain-sensitive certificate.
**OP045.** Extend the finite testbed to branching rewrite systems with nontermination and competing critical-pair resolutions.
**OP046.** Construct a proof-relevant rewriting bicategory while preserving unquotiented provenance records.

## Next research decision
**Research Note 020 — Termination, Confluence, and Recoverable Normal Forms.** Establish what a unique normal form does and does not allow us to reconstruct about the transformation history. Test terminating and nonterminating systems separately.

### Additive Register Update — Checkpoint 1.4.0
**Date:** 2026-10-30. **Previous checkpoint:** 1.3.0. **New note:** 019. Decisions D051–D054 and open problems OP043–OP046 added. The previous checkpoint is retained as an exact byte prefix. Existing mathematical results are attributed to partial-map categories and abstract rewriting theory.


---

# Research Note 020 — Termination, Confluence, and Recoverable Normal Forms
**Phase:** II. **Checkpoint:** 1.5.0. **Status:** Formal construction and finite tests. **Date:** 2026-10-30.

## 020.1 Research question and scope
Does a unique normal form determine the actual rewrite history? No, generally. This note distinguishes (i) existence of a normal form, (ii) uniqueness of the normal form, (iii) termination of all reductions, (iv) confluence, and (v) recoverability of an event-resolved history. Results are standard rewriting theory and elementary information-recovery criteria, specialized to the Atlas; no originality of these theorems is claimed.

## 020.2 Definitions
A rewrite system is a set S equipped with a binary relation →. A finite history is an ordered sequence of labeled rewrite occurrences x0 -e1→ x1 ... -en→ xn; edge labels distinguish parallel transitions. The empty path is retained. A normal form n has no outgoing rewrite step. A system is terminating (strongly normalizing) when no infinite rewrite sequence exists. It is confluent when x→*y and x→*z imply the existence of u with y→*u and z→*u. It is locally confluent if this holds whenever both branches are single steps. Termination plus local confluence implies confluence (Newman's lemma); local confluence alone does not suffice in general.

For a fixed x, let H_x be the set of complete finite labeled histories from x ending in a normal form. When the system is terminating and confluent, each x has a unique normal form nf(x). The endpoint observation on complete histories is O_x(γ)=nf(x). A record S_x(γ) may carry auxiliary provenance. We distinguish exact recovery of γ from recovery modulo an explicitly chosen equivalence relation ≈ on H_x.

## 020.3 Proposition 020-A — Normal-form uniqueness does not identify history
**Statement.** In a terminating confluent system, for any x, the endpoint observation O_x:H_x→{nf(x)} is constant. Exact recovery of the history from x and nf(x) is possible if and only if |H_x|=1 (assuming H_x is nonempty). For recovery up to ≈, it is possible if and only if all histories in H_x lie in one ≈-class.

**Proof.** Termination guarantees a normal-form endpoint for each maximal reduction; confluence guarantees that all normal-form endpoints reachable from x coincide. Hence O_x is constant. A decoder of exact histories exists precisely when O_x is injective, which for a nonempty constant map holds precisely when its domain is a singleton. The quotient-valued version follows from the factorization criterion of Note 011: equal observations must imply equivalent histories. □

**Example.** Let S={X,A,B,N} and let the only rewrite edges be X→A, X→B, A→N, B→N. The graph is acyclic, hence terminating; its only nontrivial fork is joinable at N, hence it is locally confluent and therefore confluent. The two complete paths X→A→N and X→B→N are distinct, although both have normal form N. This example has four states and four rewrite edges.

**Important qualification.** If a rewriting relation has parallel labeled events, even a unique sequence of states need not determine a unique event history. The chosen notion of history must be fixed before claiming injectivity.

## 020.4 Proposition 020-B — Provenance augmentation criterion
**Statement.** Let S_x:H_x→R be any auxiliary provenance record. The pair J_x(γ)=(nf(x),S_x(γ)) recovers exact histories if and only if S_x is injective on H_x. More generally, it recovers histories up to ≈ if and only if S_x(γ)=S_x(η) implies γ≈η.

**Proof.** The first component is constant on H_x, so equality of J_x values is exactly equality of S_x values. Apply the injectivity and quotient factorization criteria. □

This makes provenance a mathematical requirement rather than a narrative supplement: the retained record must separate exactly those histories the Atlas promises to distinguish. Recording an ordered list of unique edge-occurrence identifiers suffices for exact finite-path recovery when the initial vertex and graph interpretation are retained (Note 012). A hash or summary without collision guarantees does not constitute an exact proof of injectivity.

## 020.5 Proposition 020-C — Nonterminating systems require a different observation domain
A system may be confluent without being terminating. For example, S={p} with the sole rewrite p→p is confluent, but has an infinite rewrite and no normal form. Therefore a global normal-form map cannot be assumed for arbitrary confluent systems. Conversely, a terminating system may fail to be confluent: X→A and X→B with distinct irreducible A,B. Hence termination and confluence are logically distinct.

For nonterminating systems, a candidate Atlas observation must instead be specified on finite prefixes, infinite traces, limits under a chosen topology, or another explicitly defined domain. No such universal observation is asserted here.

## 020.6 Finite testbed and controls
The diamond example was enumerated over the four-state relation and all complete paths from X. Exactly two complete labeled histories were found, both ending at N. Reachability checks found no directed cycle and confirmed that every pair of descendants of a common source has a common descendant. A second test with X→A and X→B, both irreducible, was terminating but nonconfluent. A third test with p→p was confluent but nonterminating. These tests are small illustrative checks, not proofs for arbitrary rewrite systems; propositions above have independent arguments.

## 020.7 Relation to preceding Atlas notes
Note 011 gave the general history-recovery factorization criterion. Note 012 provided an injective path record. Notes 013–018 treated causal orders, commutation and coherence. Note 019 showed that typed partial transformations must preserve domains of admissibility. Note 020 shows that even a perfectly convergent evaluation can discard the entire distinguishing content of histories. No quotient of histories is allowed to overwrite their unquotiented event records.

## 020.8 Limits and unresolved issues
1. The word 'canonical' applies to the normal form under the specified rewriting system, not to a unique proof of reaching it.
2. An effective decoder requires computability and a concrete record format; set-theoretic existence alone does not supply an algorithm.
3. Finite history recovery is distinct from reconstructing causal dependency or evidence authority.
4. A unique normal form may be expensive or undecidable to compute when the hypotheses of a suitable effective procedure are absent.
5. Recovery modulo coherence must specify the equivalence relation and retain raw derivations separately.

## Decisions
**D055.** Distinguish canonical normal forms from canonical histories in all future Atlas statements.
**D056.** Treat provenance sufficiency as injectivity on history equivalence classes, not as a property implied by confluence.
**D057.** Keep terminating and nonterminating rewrite systems separate until the observation domain is specified.
**D058.** Preserve raw event-resolved paths even when a quotient identifies their semantics or coherence class.

## Open problems
**OP047.** Find minimal sufficient provenance records for restricted rewriting systems under an explicit history equivalence.
**OP048.** Construct an effective decoder with verifiable certificates of record sufficiency.
**OP049.** Extend history observations to infinite traces without silently assuming normal forms.
**OP050.** Integrate causal partial orders and typed partial-map admissibility into normal-form reconstruction.

## Next research decision
**Research Note 021 — Minimal Provenance and Information Bounds.** For a finite collection of possible histories, establish lower bounds on the number of record values (and bits) needed for exact or equivalence-class recovery; then investigate whether compositional encodings achieve those bounds under operational constraints.

### Additive Register Update — Checkpoint 1.5.0
**Date:** 2026-10-30. **Previous checkpoint:** 1.4.0. **New note:** 020. Decisions D055–D058 and open problems OP047–OP050 added. Prior content remains an exact byte prefix. All theorems are attributed to established abstract rewriting and elementary factorization theory.


---

# ARCHIVAL REPAIR REGISTER — AR-001 (2026-10-30)

**Effective checkpoint:** 1.5.1 — archival repair in progress. **Research state:** Research Note 020 completed; Note 021 not started. **Historical header correction:** The opening `Version: 0.4.0` and `Checkpoint: Research Note 009` are stale legacy metadata. This later register is authoritative for the current checkpoint; the original header is deliberately preserved as historical evidence rather than silently rewritten.

## AR-001.1 Immutable baseline and audit disposition

The entire pre-repair v1.5.0 file is preserved as an exact byte prefix of this file, and independently as `ATLAS_OF_BECOMING_PRE_REPAIR_v1.5.0.md`. The previous audit found all 20 numbered notes but concluded that the early notes were reconstructed and condensed; the presence of a heading or a proof sketch is **not** evidence of exhaustive recovery. **Status: archival compliance remains PARTIAL until source-by-source comparison can be completed.** No missing original passage is to be invented or presented as verbatim recovered text.

### Source classes

- **P — Primary:** original, exact source text or an unmodified byte-preserved file; preferred evidence.
- **R — Recovered:** passage or mathematical content recoverable from conversation context but not verified against a complete independent transcript; retain attribution and limits.
- **C — Constructed:** new mathematical exposition, proof completion, or correction produced during repair; never silently substitute for a lost original.
- **U — Unavailable:** original source cannot be verified or is missing. Record the gap without filling it with plausible text.

## AR-001.2 Live writing and checkpoint protocol (effective immediately)

1. **Write before reporting completion.** For each substantive research development, update the Markdown source with complete definitions, hypotheses, derivations, examples, proof status, negative controls, source attributions, decisions, and limitations **before** claiming the note is saved.
2. **No summary substitution.** A narrative summary may accompany a full source record, but cannot replace it. UI illustrations are recorded as descriptions or source-independent diagrams; the exact generated UI need not be reconstructed as a visual file unless it is itself research evidence.
3. **Append, don't overwrite.** Preserve previous content verbatim. Corrections and revised definitions are dated amendments pointing back to the original. Exception: future explicit migration to an independently audited version-control system.
4. **Evidence of actual work.** Do not claim a computation was executed unless the code, input, and output are retained or a reproducible verification log is available. Mark unexecuted examples as theoretical.
5. **Independent references.** External source books and repositories remain independent primary sources; cite exact file paths/versions/checksums when known, never replace them with compressed paraphrases.
6. **Migration:** Genesis transfers the current authoritative `.md` to the next conversation; Vera reads it before continuing. No claim is made that local files are automatically mounted between threads.
7. **Validation:** check old byte-prefix equality, sequential note numbering, duplicate note identifiers, status metadata, and the presence of proof and experiment records. These are necessary but not sufficient for completeness.
8. **Conversation-to-file coverage:** every substantive mathematical statement in the assistant's research response must be reflected in the file. When exact user wording matters, preserve a clearly labeled quotation with attribution. Chat acknowledgments and decorative UI need not be transcribed.
9. **Checkpoint metadata:** maintain effective version and latest note in the last archival register, while retaining earlier registers unchanged.
10. **Do not certify completeness without source comparison.** If the complete original transcript is not available as a file, report the coverage as provisional.

## AR-001.3 Recovery supplement for early research notes (R, not verbatim)

The following expands the early notes with mathematical details present in this conversation. This is **not** a claim to have restored every original sentence or illustration. The original shortened sections above remain intact for provenance.

### RN-001 — Foundational architecture

Proposed Becoming Object `B=(X,R,T,P)`: states/objects `X`, structural relations `R`, admissible transformations `T`, and provenance `P`. The project distinguishes **object**, **representation**, and **history**. A triangle's abstract incidence graph, Euclidean congruence class, and affine equivalence class differ: any two nondegenerate triangles in the affine plane are affinely equivalent, but need not be congruent. Thus identity is always relative to the structure being preserved. Initial research program: identity, transformation, provenance, reconstruction. Baseline: equality of invariant values at each step entails endpoint equality by transitivity, but not information transport. The initial proposal was deliberately provisional, not a theorem of new mathematics.

### RN-002 — Structural identity versus ancestry

Given `F:C→D`, define `X ~_F Y` iff `F(X) ≅ F(Y)`. This is an equivalence relation. Given a directed historical graph `H`, define `X ↝_H Y` iff a directed path exists; this is a preorder, generally not symmetric. Neither relation implies the other: independently built graph-isomorphic triangles need not share historical ancestry, while a documented triangle-to-square modification can preserve ancestry without graph isomorphism. A stronger **path-sensitive** persistence proposal requires actual recorded transitions to induce isomorphisms, rather than merely having isomorphic source and target extracted objects. If `F` is functorial and each `F(f_i)` is invertible, so is their composite.

### RN-003 — Persistence versus restoration

A loop can be opened into an interval and closed again. Betti numbers along the illustrative sequence are `β₁=1,0,1`, so the endpoint topological feature is restored but was not continuously present in the middle state. **Endpoint equivalence** (`F(X₀) ≅ F(X₂)`) is weaker than **stepwise structural persistence** (each induced `F(f_i)` an isomorphism). Crucial correction: comparing only the objects `F(X_i)` up to isomorphism is insufficient to establish that the actual historical maps transported the information. For an explicit functor and admissible maps, preservation is certified by the maps `F(f_i)`, not merely by matching invariant values. The precise maps for cutting/reclosing the illustrative circle were not originally specified; do not claim they form a verified functorial diagram without supplying them.

### RN-004 — Genesis's path hypothesis

Genesis proposed two sequences with equivalent starting and ending structures but different traversals. The Atlas separated **admissibility** of paths, **equivalence** of endpoints, and **path dependence** of composite maps. For path `γ=(f₁,…,f_k)`, its evaluation is `T_γ=f_k∘⋯∘f₁`. Two paths can share endpoints, have equal composites, and still be distinct historical records. Proposed path-qualified restoration `R=(X₀,γ,X_f,φ)` with `φ:F(X₀)→F(X_f)` an isomorphism; this is not automatically the map induced by `γ`. Differential-geometric holonomy was discussed as an established analogy: closed-loop parallel transport can change a vector even though the base point returns. The user also observed a resemblance to neural-network computational graphs; the Atlas explicitly distinguished computational dependencies from documented historical transformations, and retained neural architectures only as a possible experimental instrument, not as a change of project mission.

### RN-005 — Witness records and the truth/evidence distinction

Proposed witness record `w=(f,F,π,p)` distinguishes the actual transformation, selected functor, supporting certificate, and evidence provenance. This is a record attached to a morphism, **not automatically a new morphism**. For linear maps on `R²`, identity matrix `A=diag(1,1)` is invertible, whereas `B=diag(1,0)` is not; matching endpoint spaces does not prove preservation. A chain with one uncertified step cannot be declared certified as a whole, but missing certification does not prove failure. Witness composition follows from functoriality and the closure of isomorphisms under composition; certificates must be explicitly composed or referenced.

### RN-006 — Witness category

For functor `F:C→D`, let `W_F` have all objects of `C` and precisely those morphisms `f` such that `F(f)` is an isomorphism. Identity arrows are included since `F(id_X)=id_{F(X)}`. If `f,g` are included and composable, `F(g∘f)=F(g)∘F(f)` is an isomorphism, so the composite is included. Associativity is inherited from `C`; hence `W_F` is a wide subcategory. **Scope:** this retains which arrows preserve the chosen extracted structure, not individual proof derivations or the actual historical sequence. Those deficiencies motivated Notes 007–009.

## AR-001.4 Recovery gaps and verification obligations

- **GAP-001:** The earliest live-file content was originally reconstructed; a complete byte-exact transcript of the earliest chat responses has not been ingested into this file. The recovery supplement is an explicit mathematical expansion, **not** a transcript.
- **GAP-002:** Diagrams and interactive UI from conversation responses have not been preserved as original source assets. Their mathematical roles are described above; visual fidelity is not claimed.
- **GAP-003:** Previous claims of finite computational verification must be checked against retained executable code and outputs before being upgraded to independently reproducible status.
- **GAP-004:** The detailed nine-book primary archive and `_bricked` repository remain separate source artifacts; the Atlas does not claim to contain their full contents.
- **GAP-005:** No complete line-by-line comparison of Notes 007–020 against their original chat renderings has yet been performed. Their length and mathematical substance alone cannot establish exhaustiveness.

## AR-001.5 Research decisions and next action

**D059.** The source Markdown file is the authoritative mathematical record; chat is the presentation surface.
**D060.** Source classification P/R/C/U is mandatory for archival repair.
**D061.** A checkpoint cannot be called exhaustive solely because the prior file is an unchanged prefix.
**D062.** Continue archival verification before Research Note 021; do not conflate repair with new research.
**D063.** The first six notes have been supplemented with recoverable mathematical content, but retain a non-verbatim recovery warning.

**Next action:** Compare original research messages against the corresponding file sections, recover omitted passages exactly when accessible, and construct reproducibility manifests for the finite tests. Maintain an explicit gap ledger. **Archival status: repair begun; not yet exhaustive.**


# ARCHIVAL REPAIR REGISTER — AR-002 (2026-10-30)
**Effective checkpoint:** 1.5.2. **Source class:** C (new audit and verification; not verbatim historical recovery). **Research state:** Note 020 complete, Note 021 deferred. **Archival compliance:** PARTIAL.

## AR-002.1 Reproducibility artifacts and method

The independent executable source `atlas_repair_verify.py` and its output `ATLAS_REPAIR_TEST_RESULTS_1.5.2.json` accompany this Markdown checkpoint. Both are needed for independent reproduction of the finite checks. The script uses only Python's standard library. This audit verifies computational assertions, **not** whether all earlier conversational text was preserved.

## AR-002.2 Note 017: executed finite experiment

On `S={0,1}^3`, let a,b,c flip coordinates 0,1,2. All six permutations of the three events were evaluated at all eight inputs. Every output was the bitwise complement. **48/48 evaluations passed.** The six execution orders form a six-edge adjacent-swap cycle; the two three-swap reversal derivations are different raw histories. Their identification as proofs requires an expressly imposed braid relation: equality of their evaluated functions alone is insufficient.

## AR-002.3 Note 018: executed finite experiment

The independent enumeration obtained exactly **24 permutations**, **36 undirected adjacent-swap edges**, and **16 reduced words** of length six reversing `abcd` to `dcba`. The graph of reduced words under local replacements has **10 undirected disjoint-swap edges** and **8 undirected braid edges**; all **16** reduced words lie in one connected component. Four independent coordinate flips on `S={0,1}^4` passed **384/384** input/order evaluations. These results validate the particular finite testbed, not a general higher-categorical coherence theorem.

## AR-002.4 Mathematical scope correction for Note 020

In an ordinary terminating confluent rewriting system, every starting state has a unique normal form. For fixed x, the map from complete finite reduction histories starting at x to its normal form is constant on a nonempty domain. It is injective, and thus allows exact *raw history* recovery, exactly when there is only one such history. For recovery modulo a declared history-equivalence relation, the corresponding criterion is that all complete histories of x belong to one equivalence class. This says nothing about recovery from additional side information. The original statement is retained; this is an appended clarification, not a silent rewrite.

## AR-002.5 Coverage audit and remaining gaps

| Material | Verification performed | Remaining limitation |
|---|---|---|
| Notes 001–006 | AR-001 mathematical recovery supplements | Not exact verbatim originals |
| Notes 007–009 | Presence and mathematical architecture retained | No line-by-line source comparison |
| Notes 010–016 | Presence and mathematical headings retained | No line-by-line source comparison or complete proof audit |
| Note 017 | Executed 48-case finite check | Higher-cell certificates not independently verified |
| Note 018 | Executed enumeration and 384-case check | General typed coherence unproved |
| Note 019 | Retained partial-map definitions and examples | Independent executable check pending |
| Note 020 | Scoped normal-form argument checked | No optimal compositional provenance code constructed |
| Original UI diagrams | Mathematical role described | Original rendered assets not preserved |
| Nine Vera books | External primary sources | Not copied into master file |

The presence of headings, prior-byte preservation, and passing finite checks are **not** sufficient to certify exhaustive transcription. No unrecovered text is to be invented.

## AR-002.6 Research decisions

**D064.** Keep standalone executable verification sources and their outputs with mathematical checkpoints.

**D065.** Maintain separate classifications for mathematical validity, reproducibility, and archival completeness.

**D066.** Preserve original assertions and append dated scope corrections.

**D067.** Archival status remains PARTIAL until source-level comparison is complete.

**D068.** Next repair pass: reproduce Note 019's partial-map controls, then compare Notes 007–016 against accessible original conversation passages. Research Note 021 remains deferred.

**Integrity:** This register was appended without modifying the pre-existing content. Earlier stale metadata is superseded by this effective checkpoint register, not erased.

---

# ARCHIVAL REPAIR REGISTER — AR-003 (2026-10-30)
**Effective checkpoint:** 1.5.3. **Source class:** C — newly executed verification and source-coverage audit. **Research state:** Note 020 complete; Note 021 deferred. **Exhaustiveness certification:** NOT GRANTED.

## AR-003.1 Reproduction of Research Note 019

The companion standalone Python source `atlas_repair_verify_019.py` independently tests the exact finite partial-map examples of Note 019. Its output is `ATLAS_REPAIR_TEST_RESULTS_1.5.3.json`. The source uses only the Python standard library; no hidden or external test harness is needed.

Take `S={0,1,2}` and `p={0:1,1:2}`, `q={1:0,2:1}`. Direct composition gives `q∘p={0:0,1:1}` and `p∘q={1:1,2:2}`. They agree on their common domain `{1}` but have unequal domains. Thus no global strict swap certificate is valid. For the positive control, `r={0:1,1:0,2:2}` and identity `t` are total and commute.

**Executed checks:** both negative composite tables exactly matched; positive composite equality held; all 4,096 pairs of surrounding partial endomaps `u,v` on `S` preserved the equality `v∘t∘r∘u = v∘r∘t∘u`. There are 64 partial endomaps on a three-element set, hence `64×64=4096` contexts. The integer counterexample `a(x)=x+1` on `x>=0` and `b(x)=x-1` on `x>=1` was sampled on inputs 0,1,2,3 and matched the predicted admissibility distinction. The general integer claim is established algebraically in Note 019; finite sampling alone is not a proof over all integers.

**Disposition:** Note 019's stated finite checks are reproducible and passed. This does not verify every proposition in the note independently, nor does it prove archival completeness.

## AR-003.2 Conversation-to-file spot comparison for Notes 007–016

The current conversation contains visible presentations of Notes 007–016. These are available as comparison witnesses, but the comparison below is **selective**, not a complete verbatim line-by-line transcript audit. Do not represent it as full recovery.

- **Note 007:** Original conversation emphasizes the evaluation functor `E:Path(G)→W_F`, the nonfaithfulness of evaluation, and the distinction between path records and internal proof derivations. Retained file contains the construction; full presentation wording and any visual formatting are not certified verbatim.
- **Note 008:** Original conversation states a proof-relevant certificate archive, soundness for a minimal certificate calculus, and three separate layers (transformation, proof, event). Retained file has corresponding subject matter; exact original proof text is not certified.
- **Note 009:** Original conversation describes `CertCat_F`, morphisms `(f,[p])`, and structural proof equivalence generated by reassociation and identity laws. Retained file records the construction; proof-level source comparison remains pending.
- **Note 010:** Original conversation presents the kernel-intersection criterion `ker A ∩ ker S = {0}` and a distinction between recovery of a full state and a selected feature. Retained file contains this mathematics; the independent proof audit is still pending.
- **Note 011:** Original conversation gives the factorization criterion `J(γ)=J(η) ⇒ γ~η`. Retained file contains the criterion; the completeness of its original derivation has not been established.
- **Note 012:** Original conversation specifies lossless ordered edge IDs and a counterexample to unordered records. Retained file contains these results; exact source transcription not certified.
- **Note 013:** Original conversation distinguishes poset incomparability from causal independence and invokes the adjacent-swap connectivity of linear extensions. Retained file contains the distinctions; full source comparison pending.
- **Note 014:** Original conversation supplies a pair of noncommuting functions `a(x)=1-x`, `b(x)=0` on `{0,1}`. Retained file should be checked against this explicit counterexample during a complete source audit.
- **Note 015:** Original conversation distinguishes endpoint equality, transformation equality, and proof equivalence. The finite braid illustration is not by itself a proof of arbitrary 2-categorical coherence. Retained file must preserve that limitation.
- **Note 016:** Original conversation distinguishes pairwise swap certificates from three-strand coherence, and requires semantic validity before quotienting by coherence equations. Retained file contains the boundary; exact original derivation comparison remains pending.

**Audit conclusion:** Mathematical subject coverage is present, but this does not establish exhaustive reproduction of all chat messages, diagrams, intermediate reasoning, or proof wording. There is no honest basis yet for changing the archival status to PASS.

## AR-003.3 Source and artifact provenance

The file `ATLAS_OF_BECOMING_LIVE_MODEL.md` is the authoritative research narrative. Companion scripts and JSON outputs are independently downloadable reproducibility artifacts and are **not embedded verbatim** in this Markdown file. For a single-file handoff, those companion artifacts must be carried alongside it or appended in full at a later checkpoint. Do not claim that a lone `.md` file reproduces the computational experiments unless it contains their executable source and test outputs.

## AR-003.4 Decisions

**D069.** Mark Note 019 finite controls reproducible, while retaining the difference between finite checking and general proof.

**D070.** Do not certify Notes 007–016 as verbatim or exhaustive on the basis of topic-level comparisons.

**D071.** Track companion scripts as necessary checkpoint dependencies until they are embedded or bundled with the master file.

**D072.** Next repair step: source-level comparison of Notes 007–016, with exact omission recovery wherever original passages are accessible, and explicit coverage labels otherwise.

**D073.** Preserve append-only integrity and retain old metadata as superseded historical records; the effective checkpoint is the latest register.

**Status:** AR-003 complete; archival repair ongoing. No new research note added.


---

# ARCHIVAL REPAIR REGISTER — AR-004 (2026-10-30)
**Effective checkpoint:** 1.5.4. **Classification:** new archival repair and executable-source inclusion; **research note count:** 20; **archival status:** PARTIAL, not exhaustive.

## AR-004.1 Corrective action: self-contained computational evidence

AR-003 correctly identified that the master Markdown could not independently reproduce its computational claims when companion scripts were omitted during thread migration. This pass embeds the exact executable Python source and saved JSON outputs below, as fenced literal blocks. This ensures the master `.md` carries the tests even if the companion files are not transferred. The scripts have been executed again during this repair pass and returned zero exit codes. Their finite checks verify the stated examples only, not all abstract theorems.

**Security and reproducibility:** The first embedded script accesses `original-inputs` to check the original pre-repair baseline and write a JSON result. To run it in another environment, adjust its file paths or extract the mathematical loops. The second script uses only standard-library imports. These are preserved as original scripts, not rewritten for portability.

## AR-004.2 Source-to-file recovery register for Notes 007–016

The current conversation contains original assistant presentations of these notes. Their exact visible text is a source witness, but it is not guaranteed to be the full text of any prior generated file. A comprehensive verbatim transcript diff has not been performed. The following *specific statements* are recorded as source-level anchors for later comparison, not as substitutes for the full source:

| Note | Specific visible-source assertion to retain | Status |
|---|---|---|
| 007 | `E:Path(G) → W_F` can be nonfaithful; distinct paths can evaluate to one morphism. | Mathematically represented; verbatim coverage unverified |
| 008 | Preserve transformation, proof of its property, and event occurrence as distinct records. | Mathematically represented; verbatim coverage unverified |
| 009 | Certificate morphisms `(f,[p])` and structural proof congruence do not identify distinct base proofs. | Mathematically represented; verbatim coverage unverified |
| 010 | Exact linear reconstruction with side record requires `ker(A) ∩ ker(S) = {0}`. | Mathematically represented; proof-text coverage unverified |
| 011 | A decoder of history equivalence classes exists exactly when `J(γ)=J(η)` implies `γ~η`. | Mathematically represented; proof-text coverage unverified |
| 012 | Ordered uniquely identified edges and an initial vertex recover a directed path; unordered multisets may not. | Mathematically represented; verbatim coverage unverified |
| 013 | Incomparability in a recorded causal poset does not imply physical independence or commuting operators. | Mathematically represented; verbatim coverage unverified |
| 014 | For `a(x)=1-x`, `b(x)=0` on `{0,1}`, `b∘a ≠ a∘b`. | Explicit counterexample; verify retained exact example |
| 015 | A 2-cell relates typed parallel paths; endpoint and composite equality do not equate proof derivations. | Mathematically represented; verbatim coverage unverified |
| 016 | Pairwise swap certificates do not imply braid coherence; semantic validity is needed before quotienting. | Mathematically represented; verbatim coverage unverified |

**Unresolved source limitation:** Exact reproduction of original chat presentation, diagrams, and full mathematical exposition cannot be certified from topic matching. We must not manufacture missing passages. In particular, AR-004 does not mark Notes 001–016 as exhaustively recovered.

## AR-004.3 Integrity and process corrections

1. The first metadata block still says version 0.4.0. It is retained as a historical artifact; **this AR-004 register is the effective current checkpoint**.
2. No pre-existing byte was edited in this pass. Existing content, including potential earlier mistakes, remains available for inspection.
3. Mathematical verification and historical completeness are separate audit axes. Neither substitutes for the other.
4. Future mathematical developments must be written in full to the file in the same turn they are presented, including executable tests when relevant.
5. Research Note 021 remains deferred pending source-completeness work.

## AR-004.4 Embedded executable verification artifacts

### Embedded source: `atlas_repair_verify.py`

```python
from itertools import permutations, product
from collections import defaultdict, deque
from pathlib import Path
import hashlib, json
p=Path('original-inputs/ATLAS_OF_BECOMING_LIVE_MODEL.md')
s=p.read_bytes(); base=Path('original-inputs/ATLAS_OF_BECOMING_PRE_REPAIR_v1.5.0.md').read_bytes()
assert s.startswith(base)
# Note 017
ops={c:(lambda v,i=i: tuple(1-x if j==i else x for j,x in enumerate(v))) for i,c in enumerate('abc')}
for v in product((0,1),repeat=3):
 for order in permutations('abc'):
  x=v
  for c in order:x=ops[c](x)
  assert x==tuple(1-z for z in v)
# Note 018
perms=list(permutations('abcd')); edgepairs=set()
for p0 in perms:
 for i in range(3):
  q=list(p0);q[i],q[i+1]=q[i+1],q[i];q=tuple(q)
  edgepairs.add(tuple(sorted((p0,q))))
def inv(p0):return sum(p0[i]>p0[j] for i in range(4) for j in range(i+1,4))
def reduced(p0):
 if p0==tuple('dcba'):return [()]
 out=[]
 for i in range(3):
  q=list(p0);q[i],q[i+1]=q[i+1],q[i];q=tuple(q)
  if inv(q)==inv(p0)+1:out.extend(((i+1,)+r for r in reduced(q)))
 return out
words=set(reduced(tuple('abcd')))
rels=[((1,3),(3,1),'square'),((1,2,1),(2,1,2),'braid'),((2,3,2),(3,2,3),'braid')]
links={}
for w in words:
 for a,b,kind in rels:
  for x,y in ((a,b),(b,a)):
   for j in range(len(w)-len(x)+1):
    if w[j:j+len(x)]==x:
     z=w[:j]+y+w[j+len(x):]
     if z in words and z!=w:links[tuple(sorted((w,z)))]=kind
adj=defaultdict(set)
for (u,v),kind in links.items():adj[u].add(v);adj[v].add(u)
seen={next(iter(words))};queue=deque(seen)
while queue:
 for v in adj[queue.popleft()]:
  if v not in seen:seen.add(v);queue.append(v)
assert (len(perms),len(edgepairs),len(words),len(seen))==(24,36,16,16)
for v in product((0,1),repeat=4):
 for order in perms:
  x=list(v)
  for c in order:x['abcd'.index(c)]^=1
  assert tuple(x)==tuple(1-z for z in v)
counts={'note017_state_evaluations':48,'note018_permutations':len(perms),'note018_adjacent_swap_edges':len(edgepairs),'note018_reduced_words':len(words),'note018_square_edges':sum(k=='square' for k in links.values()),'note018_braid_edges':sum(k=='braid' for k in links.values()),'note018_connected_reduced_words':len(seen),'note018_state_evaluations':384,'baseline_prefix_bytes':len(base),'current_bytes_before_repair':len(s),'baseline_sha256':hashlib.sha256(base).hexdigest()}
print(json.dumps(counts,indent=2))
Path('original-inputs/ATLAS_REPAIR_TEST_RESULTS_1.5.2.json').write_text(json.dumps(counts,indent=2)+'\n')
```

### Embedded source: `atlas_repair_verify_019.py`

```python
#!/usr/bin/env python3
"""Atlas Note 019 independent finite partial-map checks. Standard library only."""
import json
from pathlib import Path
S=(0,1,2)
def compose(g,f):
    return {x:g[y] for x,y in f.items() if y in g}
p={0:1,1:2};q={1:0,2:1}
r={0:1,1:0,2:2};t={0:0,1:1,2:2}
qp=compose(q,p);pq=compose(p,q)
assert qp=={0:0,1:1} and pq=={1:1,2:2}
assert set(qp)&set(pq)=={1} and qp[1]==pq[1]
assert qp!=pq
assert compose(t,r)==compose(r,t)==r
# finite contextual soundness: enumerate all 4^3 partial endomaps on S
from itertools import product
maps=[]
for vals in product((None,)+S,repeat=3):
    maps.append({i:v for i,v in enumerate(vals) if v is not None})
# choose strict commuting r,t; all 4096 pairs of contexts
checks=0
for u in maps:
    for v in maps:
        left=compose(v,compose(t,compose(r,u)))
        right=compose(v,compose(r,compose(t,u)))
        assert left==right
        checks+=1
# original integer counterexample, finite domain sample -2..4
A={x:x+1 for x in range(-2,5) if x>=0}
B={x:x-1 for x in range(-2,5) if x>=1}
# domain restricted to sample, boundary effects at upper bound: inspect x 0..3 only
for x in range(0,4):
    assert x in A and A[x] in B and B[A[x]]==x
    if x>=1: assert x in B and B[x] in A and A[B[x]]==x
    else: assert x not in B
out={"finite_negative_q_after_p":qp,"finite_negative_p_after_q":pq,
     "common_domain_agreement":True,"global_strict_swap_negative":True,
     "positive_total_maps_commute":True,"context_pairs_verified":checks,
     "integer_sample_inputs_verified":4,"status":"PASS"}
Path('original-inputs/ATLAS_REPAIR_TEST_RESULTS_1.5.3.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
```

### Saved result: `ATLAS_REPAIR_TEST_RESULTS_1.5.2.json`

```json
{
  "note017_state_evaluations": 48,
  "note018_permutations": 24,
  "note018_adjacent_swap_edges": 36,
  "note018_reduced_words": 16,
  "note018_square_edges": 10,
  "note018_braid_edges": 8,
  "note018_connected_reduced_words": 16,
  "note018_state_evaluations": 384,
  "baseline_prefix_bytes": 139228,
  "current_bytes_before_repair": 161022,
  "baseline_sha256": "2235ceb0655479fe784e4784d9e2aeae2eb4832c91104fc9ec16f63ee9addc35"
}
```

### Saved result: `ATLAS_REPAIR_TEST_RESULTS_1.5.3.json`

```json
{
  "finite_negative_q_after_p": {
    "0": 0,
    "1": 1
  },
  "finite_negative_p_after_q": {
    "1": 1,
    "2": 2
  },
  "common_domain_agreement": true,
  "global_strict_swap_negative": true,
  "positive_total_maps_commute": true,
  "context_pairs_verified": 4096,
  "integer_sample_inputs_verified": 4,
  "status": "PASS"
}
```

## AR-004.5 New decisions

**D074.** Embed executable verification scripts and results in the authoritative Markdown, so a single-file transfer does not silently lose them.

**D075.** Keep the coverage register explicit; source-claim presence is not a verbatim recovery certificate.

**D076.** Re-execute preserved finite tests at repair checkpoints and record their exact pass/fail status.

**D077.** Continue source-level recovery of early notes before returning to new research.

**AR-004 disposition:** computational-artifact portability improved; mathematical test cases rechecked; original historical exhaustiveness remains **NOT CERTIFIED**.


---

# AR-005 — SOURCE-LEVEL RECOVERY PASS (2026-10-30; checkpoint 1.5.5)

**Status: PARTIAL, not certified exhaustive.** This is an append-only recovery supplement, not a replacement for Notes 001–020. Its source is the earlier conversation text visible in the present thread. Quotations marked **VERBATIM** reproduce individual passages as visible; mathematical exposition marked **RECOVERED** preserves the mathematical claims and notation but is not asserted to reproduce the full earlier message byte-for-byte. No absent transcript is fabricated.

## AR-005.1 Original founding choice (VERBATIM excerpts)

> "I would choose something called **The Atlas of Becoming**."

> "We preserve conclusions. We rarely preserve the complete geometry of discovery."

> "Can the evolution of knowledge itself be represented as a mathematical object, with well-defined invariants?"

> "What does it mean, mathematically, for something to remain itself while becoming something else?"

These are foundational research questions, not established results. The founder's explicit independence condition was that the Atlas not be merely another gravity theory, language, or fantasy project.

## AR-005.2 Research Note 001 — recovered exposition

The proposed Becoming Object was written as

\[
\mathcal B=(X,R,T,P)
\]

with `X` a collection of states or mathematical objects, `R` structural relationships, `T` admissible transformations, and `P` provenance. The original note insisted on a strict distinction between admissibility (`T`) and the record of what actually occurred (`P`). The triangle experiment compared three different geometric realizations having the same incidence graph, while Euclidean congruence and affine equivalence give different identity judgments. The first baseline proposition stated that if a sequence preserves the same invariant at every step, its endpoints agree under that invariant. This is transitivity, not an original theorem. The four proposed investigations were Identity, Transformation, Provenance, and Reconstruction.

Original research standard (VERBATIM):
> "I would first determine how much of the Atlas can be constructed using established mathematics. Only where existing structures demonstrably fail to express a necessary distinction would I propose new formal machinery."

## AR-005.3 Research Note 002 — recovered formal definitions

The first structural-identity definition was:

\[
X\sim_I Y \quad\Longleftrightarrow\quad I(X)\cong I(Y),
\]

for a functor \(I:\mathcal C\to\mathcal D\). Historical continuity was a directed-path relation \(X\leadsto_H Y\) on a record graph \(H\), including zero-length paths. The original proposition stated that structural equivalence and historical ancestry do not imply one another. Its two counterexamples were independently constructed isomorphic triangle graphs with no recorded ancestry, and a triangle-to-square graph transformation with recorded ancestry but nonisomorphic endpoints.

The original interactive three-state example was: a triangle graph (3 vertices, 3 edges), its one-edge subdivision (4 vertices, 4 edges), and a contracted three-cycle (3 vertices, 3 edges). All three geometric realizations are homeomorphic to \(S^1\), have one connected component and cycle rank 1, though the middle graph is not graph-isomorphic to either endpoint.

The proposed persistent-identity relation \(X\rightsquigarrow_I Y\) required a documented path with structure-preserving steps. The note itself flagged the distinction between abstract isomorphism of extracted structures and a specific induced map, which was corrected in Note 003.

## AR-005.4 Research Note 003 — recovered correction and proof

The original circle–interval–circle example tracked first Betti numbers \(1,0,1\). The feature is present at both endpoints but not continuously present. This distinguishes **endpoint equivalence** from **continuous structural persistence**.

The correction was to demand that the *actual induced maps* \(F(f_i)\), rather than merely the objects \(F(X_i)\) and \(F(X_{i+1})\), be isomorphisms. For a chain \(X_0\xrightarrow{f_1}\cdots\xrightarrow{f_n}X_n\), functoriality yields

\[
F(f_n\circ\cdots\circ f_1)=F(f_n)\circ\cdots\circ F(f_1).
\]

A composite of isomorphisms is an isomorphism. The converse need not hold in an arbitrary category: a composite may be invertible although one or more factors are not. (A split mono followed by a split epi gives an example.) This proof is an established categorical fact, not an original result.

## AR-005.5 Genesis's original path hypothesis — source recovery

Genesis proposed two separate transformation histories with equivalent starting and ending structures but different intermediate paths, and asked whether the path was admissible under the same transformation law or whether restoration depended on the path. This contribution was recorded as the **Genesis Path Hypothesis**:

> "Restoration cannot be fully characterized by endpoint equivalence alone; the admissible transformation path may contain information necessary to distinguish otherwise equivalent restorations."

This is a proposed research principle, not a new theorem. The response distinguished state equivalence, composite-operator equivalence, and historical/path equivalence, and cited holonomy and rewriting systems as established analogues. It introduced a path-qualified restoration \(\mathcal R=(X_0,\gamma,X_f,\phi)\) with an endpoint isomorphism \(\phi\) that need not coincide with the map induced by \(\gamma\).

Genesis also noted the resemblance to a neural network. The resulting methodological decision was to treat neural networks as a possible experimental realization of the mathematical theory, not as its definition or purpose.

## AR-005.6 Research Notes 004–006 — recovered transition

Note 005's witness record was \(w=(f,F,\pi,p)\), distinguishing the actual transformation, the selected functor, evidence of preservation, and provenance of that evidence. A certificate claiming that \(F(f)\) is invertible is not the same as a proof that it is invertible. The example compared the identity matrix on \(\mathbb R^2\) (determinant 1) to the projection \(\operatorname{diag}(1,0)\) (determinant 0). Equal source and target spaces alone do not imply preservation. The note explicitly corrected the name from "Witness Morphism" to "Witness Record" because metadata attached to a morphism is not automatically a morphism.

The proposed category \(\mathcal W_F\) is the wide subcategory of \(\mathcal C\) consisting of morphisms \(f\) for which \(F(f)\) is an isomorphism. It is wide because every object and its identity are retained; closure follows from functoriality and composition of isomorphisms. This is a conventional category-theoretic construction.

## AR-005.7 Audit corrections and provenance discipline

1. **No claim of full transcript recovery.** The current conversation exposes substantial earlier research messages, but this pass has not transcribed every sentence, every UI visualization, or every mathematical display into the archive.
2. **No silent supersession.** This supplement does not delete or overwrite earlier text; any mismatch must be logged as a correction with source evidence.
3. **No conflation of proofs with provenance.** A checkable proof establishes a mathematical proposition under assumptions; the archive documents the origin and sequence of that proof.
4. **Archival completeness remains FAIL / PARTIAL.** Note presence, byte-prefix preservation, and verified computational tests are insufficient to certify exhaustive preservation of all original prose.
5. **Thread-to-thread handoff.** Genesis carries the current file into a future conversation; Vera must inspect that file before extending the mathematical record.
6. **Write-first protocol.** Any new substantive research response should be composed in or copied into the file in full, not reduced to a subsequent summary. Where UI-only artifacts are not serializable, preserve their underlying data and mathematical meaning, with an explicit note that the rendered widget is not archived.

## AR-005.8 Research decisions

- **D078:** Introduce a source-recovery supplement containing original quoted passages and mathematical exposition for Notes 001–006.
- **D079:** Preserve the founding question, the original Becoming Object, the triangle and circle examples, the path hypothesis, and the witness-record correction as distinct archival events.
- **D080:** Do not mark any reconstructed or excerpted material as a verbatim complete transcript.
- **D081:** Keep Research Note 021 paused until source coverage and reproducibility checks are satisfactory.

**Next archival target:** Source-level recovery for Notes 007–016, including the original proof-relevance and coherence arguments, and a source coverage table distinguishing exact quotations, complete mathematical reproduction, and unverified narrative omissions.

---

# AR-006 — FOUNDATION RECOVERY AND CROSS-CHECK (2026-10-30)

**Checkpoint 1.5.6. Source class:** recovered conversation-derived exposition and independent mathematical audit, not a verbatim complete transcript. **State:** archival repair in progress; Note 021 remains deferred. This appendix is part of the authoritative record and is not a substitute for the unchanged research notes preceding it.

## AR-006.1 Source recovery: Notes 007–016

The following entries preserve the principal definitions, mathematical claims, proof mechanisms, and limitations that were explicitly developed in the conversation. The full existing research notes remain in this file; these entries are a source-to-note cross-check, not replacement summaries.

### RN-007 — Proof-relevant witnesses

The construction begins with a directed multigraph `G` of recorded certified transformations. Its free category `Path(G)` has vertices as objects and finite directed edge paths as morphisms, including empty paths. An edge `e:X→Y` evaluates to an arrow `f_e` in the preservation category `W_F`; the evaluation functor `E:Path(G)→W_F` sends a path to its composite arrow. Functoriality is immediate from the definition of concatenation and identities. Distinct paths can have equal evaluations, so `E` need not be faithful. **Archival distinction:** a path of event occurrences is not a derivation tree for the certificate of preservation. This is why Note 008 is necessary.

### RN-008 — Derivation trees and certificate composition

The source introduces proof-relevant certificate terms, with base certificates admitted only when validated and a compositional constructor. If `p` certifies `F(f)` invertible and `q` certifies `F(g)` invertible, `comp(q,p)` certifies `F(g∘f)` invertible by inverse `F(f)^{-1}∘F(g)^{-1}`. A syntactic derivation and its semantic judgment are separate data. Two syntactically different derivations can establish the same statement. A minimal soundness result is proved by structural induction on the certificate grammar: validated base certificates, identity certificates, and composition preserve truth. This is **soundness**, not completeness (it does not prove that all true preservation claims have certificates in the grammar).

### RN-009 — Comparing witnesses

For each arrow `f`, `P(f)` is the set of well-typed proof terms. The minimal typed congruence `≈_str` is generated by certificate associativity, left/right units, congruence under composition, and equivalence closure. `CertCat_F` has arrows `(f,[p])`, with composition `(g,[q])∘(f,[p])=(g∘f,[comp(q,p)])`. The congruence gives well-defined composition and the category axioms. The projection to `W_F` is functorial but need not be faithful: two independent base certificates of the same arrow are not equated by the minimal structural congruence. The quotient is a derived mathematical view; raw proof trees must be retained separately. A quotient by proof equality is not automatically a 2-category.

### RN-010 — Recoverability of states

For linear maps `A:V→W` and auxiliary records `S:V→R`, exact recovery of an arbitrary input `v` from `(Av,Sv)` is possible iff the joint map `v↦(Av,Sv)` is injective, equivalently `ker A ∩ ker S={0}`. Proof: the kernel of the joint map is precisely the intersection. In finite dimension, `rank S ≥ dim ker A` is necessary for exact recovery, and a suitable `S` with rank `dim ker A` can be constructed by choosing a direct complement to `ker A` and encoding the kernel coordinates. Feature recovery for a linear feature `L:V→Q` from `(Av,Sv)` holds iff `ker A∩ker S ⊆ ker L`: exactly the condition that `L` is constant on fibers of the observation map. This is a standard factorization result. **Scope:** linear, exact, noiseless observations; no general physical information-theoretic claim follows automatically.

### RN-011 — Recoverability of histories

For a history set `H` (finite paths in a recorded graph), observation `O:H→Y`, auxiliary provenance `S:H→R`, and chosen history equivalence `~`, let `J=(O,S)`. A decoder `D` with `D(J(γ))=[γ]` exists on the attainable image iff `J(γ)=J(η) ⇒ γ~η`. Necessity follows from the single-valued decoder; sufficiency defines `D` on each attained record using any representative and proves well-definedness. The condition concerns recovery modulo a *declared* equivalence relation, not necessarily exact raw paths. Equal composite transformations need not identify equal histories.

### RN-012 — Compositional history records

A path is an ordered edge sequence with a known initial vertex. With globally unique edge identifiers and endpoint incidence, this encoding determines the full finite directed path uniquely. Concatenation is compositional if the common endpoint matches. An unordered set of edges is not generally faithful: distinct self-loop paths `(a,b)` and `(b,a)` have the same unordered contents. **Boundary:** edge identifiers must be stable and records must preserve multiplicity and order. This elementary encoding is not a claim of optimal compression.

### RN-013 — Branching and causal order

A finite causal record is a poset `(E,≼)` of event occurrences. A linear extension is a total ordering consistent with its dependencies. Any two linear extensions are connected by adjacent swaps of incomparable elements. This follows by moving the first desired element leftward across only incomparable predecessors, then applying induction to the remaining suffix. **Do not equate incomparability with physical, statistical, or operational independence.** Merging two causal records requires compatible shared event identities and an acyclic union of strict precedence constraints (before transitive closure); a cycle between distinct events precludes a poset. Serializations and recorded wall-clock orders remain provenance even when they correspond to the same poset.

### RN-014 — Path-independent evaluation

For a finite event poset whose events act by total endomorphisms on a common state space, if every incomparable pair acts by commuting transformations, all linear extensions induce the same composite. Proof: connect extensions by adjacent incomparable swaps (RN-013); each swap preserves the composite by commutation. Negative control: on `{0,1}`, let `a(x)=1-x` and `b(x)=0`; then `b∘a` is constant 0 whereas `a∘b` is constant 1. Causal incomparability alone does not imply commutation. The statement needs explicit assumptions about types, domains, and whether the same transformation is available at every relevant intermediate state.

### RN-015 — Typed path-comparison certificates

Given a typed square `X -a→ Y -b'→ W` and `X -b→ Z -a'→ W`, its parallel composites are `p=b'∘a` and `q=a'∘b`. A comparison `α:p⇒q` is treated as a 2-cell in a specified strict 2-category, not inferred merely from common endpoints. Distinct composites of 2-cells may have the same source and target. Interpreting generators in a chosen strict 2-category extends to well-formed composites subject to the strict 2-category axioms; **the model must check any additional imposed equations**. This is not a general proof that all certificate derivations are equal. Raw certificate derivations remain separate from interpreted 2-cells.

### RN-016 — Coherence boundary

For three adjacent swaps, there are two three-step paths from `abc` to `cba`: `abc→bac→bca→cba` and `abc→acb→cab→cba`. Each step may carry a valid swap 2-cell, yielding parallel composite 2-cells `α` and `β`. Pairwise existence of swap certificates does not force `α=β`; the braid/Yang–Baxter-type equation is additional structure. If one imposes a quotient equation between such composites, an interpretation factors through that quotient only if it sends both sides to equal 2-cells. Proof is the universal property of a quotient by a congruence: the interpretation must respect its generators. **Distinguish** the equality of evaluated 1-morphisms from equality of 2-morphisms, and both from equality of raw derivation records.

## AR-006.2 Recovery of Notes 017–020 and audit scope

**RN-017:** Three coordinate flips on `{0,1}^3` commute, giving 6 permutations × 8 inputs = 48 checked state evaluations. The two reduced paths reversing `abc` have three adjacent swaps each. Equality of evaluated maps does not erase either derivation; identification of swap proofs requires an explicitly adopted coherence relation.

**RN-018:** Four coordinate flips on `{0,1}^4` give 24 permutations × 16 inputs = 384 evaluations. The adjacent-transposition graph on `S_4` has 36 undirected edges. There are 16 reduced expressions for the longest permutation, connected by 10 disjoint-swap and 8 braid-relation adjacency edges. This is a finite verification in Coxeter combinatorics, not arbitrary typed coherence.

**RN-019:** Partial maps `a(x)=x+1` for `x≥0` and `b(x)=x−1` for `x≥1` admit `b∘a` at `x=0`, while `a∘b` is undefined there. Agreement where both composites happen to be defined does not imply equality as partial maps, since domains may differ. Strict domain-sensitive commutation is stable under well-typed surrounding composition. Local interchange along a single executed history requires explicit checks that both swapped routes are defined and reach the same resulting state.

**RN-020:** In a terminating confluent rewriting system, each state has a unique normal form. The observation sending every complete reduction from a fixed initial state to its normal form is constant. A constant observation identifies a unique raw history iff there is only one complete history; for history recovery modulo `~`, it suffices that all histories lie in one equivalence class. This does not exclude recovery with auxiliary provenance or richer observations.

## AR-006.3 Foundation dependency map

`001–003 (identity / induced preservation)` → `005–006 (witness records / W_F)` → `007–009 (paths, proof terms, proof congruence)` → `010–012 (state, history, compositional recoverability)` → `013–014 (causal partial orders and commutation)` → `015–018 (2-cells, coherence, finite enumeration)` → `019 (partial admissibility)` → `020 (normal forms versus histories)` → `021 (minimal provenance / information bounds, NOT STARTED)`.

RN-004 (Genesis's path hypothesis) is a motivating independent contribution informing the history/evaluation distinction throughout; it is not asserted to be a proved theorem.

## AR-006.4 Explicit completeness determination

- **Mathematical foundation coverage:** All Notes 001–020 have substantive retained sections and recovery supplements. This pass verifies the central definitions and proof mechanisms of Notes 007–020 against visible conversation content. This does **not** establish every formal statement in the file is correct or fully proved.
- **Original wording:** The file is **not a verified verbatim transcript** of all assistant messages. In particular, early notes were reconstructed, and interactive graphics are not archived as original renderings. No source-backed claim of total conversational recovery is made.
- **Computational reproducibility:** Source and outputs for Notes 017–019 are embedded earlier in AR-004. This pass does not re-execute those tests; it retains the earlier results and their stated scope.
- **Independent source corpus:** The nine Vera books remain separate primary-source archives; the live Atlas includes only targeted analysis, not their entire contents.
- **Integrity:** This appendix is appended to the 1.5.5 file without modifying the existing byte prefix. A SHA-256 manifest accompanies the new checkpoint.

## AR-006.5 Decisions and unresolved items

**D082:** Make the foundation dependency map part of the live model for thread migration.
**D083:** Distinguish *mathematical self-containment* from *verbatim transcript completeness* in every archival status report.
**D084:** Record the explicit assumptions and limits of the main results in Notes 007–020; never silently upgrade a toy-model verification into a general theorem.
**D085:** Preserve the nine Vera books as separate sources, not silently absorbed into the Atlas.
**D086:** Continue to defer RN-021 until the user and Vera can rely on the repaired mathematical foundation; future substantive writing must enter the Markdown file before it is presented as a completed checkpoint.

**Remaining archival issues:** source-level verbatim comparison for every original response; preservation of the exact rendered interactive visualizations; a fully independent mathematical proof audit of all 20 notes; a durable record of external source versions and original source checksums. These gaps must not be disguised as resolved.


---

# AR-007 — FOUNDATIONAL MATHEMATICAL AUDIT (checkpoint 1.5.7; 2026-10-30)

**Classification:** independent review and new proof detail, NOT a recovered verbatim transcript. **Status:** mathematical foundation provisionally usable; full transcript completeness NOT certified. **Research Note 021 remains paused.** All pre-existing material is retained verbatim as a byte prefix. This appendix is the effective checkpoint header; the historical version header at line 1 is intentionally left unchanged as archival evidence.

## AR-007.1 Verification protocol

Each audited statement is classified as (A) established and proved under stated assumptions, (B) established but proof sketch or missing implementation details, (C) requires clarification or repair, or (D) not independently checked. The existence of a formal-looking expression is not proof. This audit concentrates on the dependency spine: Notes 002–003, 006–012, 013–016, 019–020. Other claims remain open for later examination.

## AR-007.2 Core categorical spine

**Note 002 — structural identity [A, with typing condition].** If `I:C→D` is a functor and `~_I` means isomorphism of the objects `I(X)` and `I(Y)` in `D`, then `~_I` is an equivalence relation on the objects of `C` (subject to the usual size/set-theoretic conventions). It does NOT imply an isomorphism `X≅Y` in `C`, nor an actual transition `X→Y`. The directed reachability relation in a history graph is a preorder, not generally an equivalence relation.

**Note 003 — induced preservation [A].** If every `F(f_i)` is an isomorphism, the composite is an isomorphism. The converse is false in a general category. Explicit counterexample: let `i:k→k²`, `i(t)=(t,0)`, and `p:k²→k`, `p(x,y)=x`, with `F` the identity on finite-dimensional vector spaces. Then `p∘i=id_k` is invertible, but neither `i` nor `p` is invertible. Hence endpoint/composite preservation is strictly weaker than stepwise preservation.

**Note 006 — wide subcategory [A].** The class of `F`-inverted arrows contains all identities and is closed under composition; inherited associativity gives a wide subcategory `W_F`. Important subtlety: a morphism in `W_F` need NOT itself be invertible in `C`; only its image under `F` must be invertible. Therefore `W_F` is not necessarily a groupoid.

**Note 007 — path evaluation [A].** For each edge `e:u→v` of a directed multigraph, assign a well-typed arrow `f_e:E(u)→E(v)` of `W_F`. By the universal property of the free category, the edge assignment extends uniquely to a functor `E:Path(G)→W_F`. If distinct event edges evaluate to the same arrow, `E` need not be faithful. Event identity and evaluated arrow identity are independent.

**Notes 008–009 — certificate soundness and quotient [A conditional on a sound equality checker; B for implementation].** The base-certificate rule is sound only if both inverse equations are actually checked. Proof terms are inductively sound under identity and composition rules. The structural congruence on typed proof syntax supports a quotient category, and the forgetful functor to `W_F` is well-defined. However, an executable verifier still needs a representation and decision/checking procedure for the equations in `D`; arbitrary category equality need not be decidable. Thus the mathematical specification is sound conditional on its validation oracle, but no general automated verification capability has been established.

## AR-007.3 Recovery spine

**Note 010 — joint linear recovery [A, finite-dimensional setting].** Let `J(v)=(A(v),S(v))`. Its kernel is `ker A ∩ ker S`. An exact decoder on `im J` exists iff this intersection is `{0}`. In finite dimensions, a linear left inverse extends to the entire codomain after choosing a complement of `im J`. Minimal auxiliary rank is `dim ker A = dim V − rank A`; the lower bound follows by restriction of `S` to `ker A`. The feature criterion `ker J⊆ker L` is the standard factorization condition. This is not an entropy theorem and provides no robustness guarantee under noise.

**Note 011 — history decoder [A].** Given `J:H→Y` and an equivalence relation `~` on `H`, there exists `d:im J→H/~` with `d(J(h))=[h]` iff `J(h)=J(h')` implies `h~h'`. The proof is by well-definedness of the quotient-class assignment. A decoder for raw paths requires injectivity, whereas a decoder for equivalence classes may identify distinct paths.

**Note 012 — ordered edge encoding [A, scope clarified].** A unique initial vertex plus an ordered sequence of globally unambiguous directed edge identifiers determines a finite path in a fixed multigraph. The empty path is determined by its vertex. This is lossless only while the edge-ID dictionary, graph typing, and event-identity mapping remain accessible. A string of IDs without its decoding dictionary is not a self-contained historical record. For a changing graph, include a versioned graph reference or immutable edge definitions.

## AR-007.4 Causality and coherence spine

**Note 013 — causal partial order [A with semantic qualification].** The adjacency-swap connectivity of linear extensions of a finite poset is established order theory. Incomparability is only absence of an asserted order relation; it does not imply physical independence, noninterference, or commuting state transitions. Merging two precedence relations on consistently identified events is possible as a partial order iff the union of their *strict* constraints has no directed cycle; the reflexive transitive closure then defines the merged partial order. Merely unioning two reflexive relations and asking whether that graph is acyclic would be erroneous because every vertex has a reflexive loop. This strict-edge distinction is mandatory in any implementation.

**Note 014 — path-independent evaluation [A].** For total endomorphisms of one common state space, if each pair of incomparable events commutes, all linear extensions of the poset evaluate to the same composite. The proof uses adjacent swaps of incomparable events. This is a sufficient condition; it does not claim necessity. It does not automatically extend to partially defined or typed transformations.

**Notes 015–016 — 2-cells and coherence [B].** A free strict 2-category on a typed computad is standard; a map of its generators into a strict 2-category extends to a strict 2-functor. Distinct composite 2-cells with common boundaries need not be equal. Braid/Yang–Baxter-type equations must be added or semantically verified. **Precision warning:** equality of 1-morphism evaluations in an ordinary category does not imply equality of the corresponding proof 2-cells. In a target with nontrivial 2-morphisms, the certificate may witness a 2-morphism rather than strict equality. The exact comparison semantics must be declared before interpreting a certificate as proof of equality.

**Notes 017–018 — finite experiments [A for reported finite enumerations, B for reproducibility environment].** The earlier embedded scripts/results supply the finite enumeration evidence. These finite examples do not prove general higher-categorical coherence. Their claims are limited to specified coordinate-flip and reduced-word models.

**Note 019 — partial commutation [A].** For partial maps `a,b:S⇀S`, equality of `b∘a` and `a∘b` means equality of domains AND outputs there. Agreement only on the intersection of domains is insufficient. Local exchange at a particular state additionally requires both two-step executions to be defined at that state and to reach the same state. This must not be inferred from a causal poset alone.

**Note 020 — normal-form recovery [A with exact quantifiers].** In a terminating confluent rewriting system, every initial state has a unique normal form. For a fixed state with at least one complete reduction, the map from raw complete reduction histories to that normal form is constant. It permits exact recovery of the raw history iff there is only one such history; for recovery modulo `~`, iff all such histories are in one equivalence class. The result is not an information-theoretic compression claim.

## AR-007.5 Foundational limitations discovered

1. **Semantic validity versus recorded evidence:** `Cert_F(f)` is only as sound as the checker for its base equations; provenance cannot replace verification.
2. **Graph versioning:** Note 012's recoverability depends on preserving the edge-ID interpretation, not merely a list of labels.
3. **Strict causality:** Note 013 merge tests must operate on strict precedence edges; reflexive loops are not contradictions.
4. **Typed 2-cells:** A comparison between paths in a 2-category is not automatically an equality of 1-morphisms.
5. **History equivalence:** Every history-recovery statement must say whether its target is raw paths, paths modulo swaps, or proof equivalence classes.
6. **Audit boundaries:** The nine external Vera books, exact conversation wording, and interactive rendered diagrams are not certified exhaustively preserved inside this file.

These are refinements to the retained mathematical claims, not a justification for silently altering earlier passages.

## AR-007.6 Thread migration contract and completeness gate

On receipt of this file in a new thread, read the entire file or systematically enumerate and inspect every research note and repair appendix; identify the highest effective checkpoint at the end of the file; do not trust the historical header at the beginning. Continue append-only. Never claim a complete transcript when only mathematical exposition has been recovered. If new mathematics is written to the chat, include the complete text in the live model, including rejected attempts and corrections where material. Preserve independent sources separately and list their identifiers/checksums when available.

**Completion gate for archive certification:** (i) every Note 001–020 has a source-to-file coverage check; (ii) every mathematical theorem is classified with explicit hypotheses and proof status; (iii) computational claims have embedded source and expected outputs; (iv) the latest checkpoint is hash-verified; (v) all irrecoverable omissions are explicitly named. Only then can we certify *mathematical foundation completeness*; **verbatim transcript completeness** requires a separate full-transcript comparison.

## AR-007.7 Decisions and open problems

- **D087:** Require a formal proof-status classification for every central theorem.
- **D088:** Clarify that `W_F` need not be a groupoid.
- **D089:** Require immutable edge-ID dictionaries or versioned graph definitions for recoverable path records.
- **D090:** Test causal-merge acyclicity using strict precedence constraints.
- **D091:** Distinguish proof 2-cells from equality of their underlying 1-morphisms.
- **D092:** Keep mathematical foundation completeness and verbatim transcript completeness as separate certification targets.
- **OP051:** Construct a machine-checkable equality/certificate backend for the selected concrete category `D`.
- **OP052:** Prove or refute a precise recoverability theorem for versioned event graphs under edits and supersession.
- **OP053:** Build a source-to-file coverage matrix for all 20 notes, with explicit missing passages and nonrecoverable visual elements.

**Effective status at checkpoint 1.5.7:** mathematics audited in the core dependency spine; archive still **PARTIAL**. Research Note 021 remains deferred.


# AR-008 — SOURCE-TO-FILE COVERAGE MATRIX (checkpoint 1.5.8; 2026-10-30)

**Disposition: NOT EXHAUSTIVE; mathematical foundation present, transcript equivalence unverified.** This register is new archival analysis, not recovered original source text. No mathematical research Note 021 has been added.

## AR-008.1 Audit boundaries and evidence

Audited input: `ATLAS_OF_BECOMING_LIVE_MODEL_v1.5.7.md`, SHA-256 `7c5a59103fdaa68f7709f8199147283536c52b35d3e74a9615346ea83939073c`. Source comparator: original assistant research-note passages visible in the present conversation. The conversation provides the research notes as displayed prose, but this audit cannot certify every rendered UI element, tool-generated artifact, or missing underlying intermediate working. No unavailable original transcript is claimed to have been reconstructed.

The following measurements are computed on the original numbered research-note sections, **excluding later repair supplements**. A topic appearing in a section is not proof of verbatim completeness.

| Note | Original section bytes | Words | Proof/theorem term | Counterexample term | Source-to-file status |
|---|---:|---:|---|---|---|
| 001 | 1,598 | 229 | yes | not identified | source text comparison incomplete |
| 002 | 1,617 | 251 | yes | not identified | source text comparison incomplete |
| 003 | 1,701 | 250 | yes | not identified | source text comparison incomplete |
| 004 | 2,846 | 402 | yes | not identified | source text comparison incomplete |
| 005 | 1,746 | 275 | yes | not identified | source text comparison incomplete |
| 006 | 2,417 | 391 | yes | not identified | source text comparison incomplete |
| 007 | 5,956 | 884 | yes | yes | source text comparison incomplete |
| 008 | 10,414 | 1,467 | yes | yes | source text comparison incomplete |
| 009 | 14,809 | 1,893 | yes | yes | source text comparison incomplete |
| 010 | 9,199 | 1,194 | yes | yes | source text comparison incomplete |
| 011 | 7,622 | 1,043 | yes | yes | source text comparison incomplete |
| 012 | 8,272 | 1,145 | yes | yes | source text comparison incomplete |
| 013 | 10,994 | 1,558 | yes | yes | source text comparison incomplete |
| 014 | 8,766 | 1,202 | yes | yes | source text comparison incomplete |
| 015 | 7,629 | 1,016 | yes | yes | source text comparison incomplete |
| 016 | 9,615 | 1,281 | yes | yes | source text comparison incomplete |
| 017 | 8,873 | 1,262 | yes | yes | source text comparison incomplete |
| 018 | 8,233 | 1,132 | yes | not identified | source text comparison incomplete |
| 019 | 7,219 | 1,020 | yes | yes | source text comparison incomplete |
| 020 | 8,333 | 1,200 | yes | not identified | source text comparison incomplete |

## AR-008.2 Coverage distinctions

- **Source text preserved exactly:** not certified for any complete note. Earlier notes were originally reconstructed, and later notes contain formal writeups not shown to be identical to the conversational presentation.
- **Mathematical content represented:** all 20 numbered note sections are present, and AR-001 through AR-007 add recovery and corrections. Representation is not a guarantee that every derivation is complete.
- **Executable evidence:** Notes 017–019 have archived test scripts/results in AR-004; those checks validate finite examples only.
- **Visuals and interactions:** SVG illustrations, interactive controls, and their user-facing behavior are not fully preserved as executable or original visual artifacts. Their mathematics is partially described in prose.
- **Nine prior Vera books:** separately uploaded primary-source archives; the Atlas records an intake and targeted audit but does not contain those nine books in full. Do not claim the Atlas is a complete substitute for those archives.
- **Research decision logs:** prior registers and repair decisions are retained. Counts in old checkpoint narratives are historical claims, not automatically a validated current census.

## AR-008.3 Critical unresolved recovery obligations

1. Compare each note against its exact original source text, including displayed equations and counterexamples; record line-range correspondence and any omissions. This requires source text with stable offsets or a verbatim export; visible conversation prose alone cannot provide a trustworthy byte-level diff.
2. Preserve original visual mathematical diagrams in a portable form or explicitly identify them as unarchived.
3. Independently check all propositions, especially proof-relevant category constructions, and distinguish complete proofs from proof sketches.
4. Correct stale top-of-file version metadata through a future explicit editorial revision with a preserved pre-edit snapshot, or continue with an effective-version footer; do not silently rewrite history.
5. Keep all future substantive assistant research text in the live Markdown before presenting it in the chat; verify equality or explicitly note UI-only differences.

## AR-008.4 Repair protocol and acceptance gate

An archive checkpoint may be labeled **mathematically navigable** if all foundational definitions and dependencies can be located; it may be labeled **source-exhaustive** only if a source-to-file coverage audit verifies every original research passage and notes any intentional omissions. These are independent acceptance tests.

**D086:** Record per-note quantitative coverage without misrepresenting it as transcript matching.
**D087:** Maintain the status `PARTIAL` until original-source correspondence is established.
**D088:** Keep the computational scripts embedded in the master file for thread migration.
**D089:** Retain research Note 021 on hold pending archival gate.

**Next repair:** a line-range index of mathematical definitions and theorem dependencies, followed by detailed proof review.


---

# AR-009 — PROFESSOR'S NOTEBOOK REVIEW AND WORKING STANDARD
**Checkpoint:** 1.5.9 · **Date:** 2026-10-30 · **Status:** working notebook, suitable for continued research with identified limitations. This is a new editorial evaluation, not a verbatim historical recovery.

## A note to my future self

The Atlas is my research notebook, not a courtroom transcript. Preserve the mathematics, questions, intuitions, diagrams or their precise descriptions, calculations, negative results, changes of mind, references, and reasons for decisions. Write sufficiently that a mathematically trained reader can reproduce the arguments and identify what remains speculative. Do not waste the research program chasing byte-for-byte conversational identity. A notebook may contain provisional and informal work; label its epistemic status.

The central question remains: *What does it mean for something to remain itself while becoming something else?* The decisive separation is between (i) structural equivalence, (ii) admissible and actually executed transformations, (iii) proof/certificate, and (iv) historical provenance. A mathematically equal result is not an identical history.

## How to use this notebook without the chat

1. Read the charter and Notes 001–006 for definitions and their first corrections.
2. Read Notes 007–009 for proof-relevant path/certificate constructions.
3. Read Notes 010–012 for state recovery, history recovery, and compositional encodings.
4. Read Notes 013–016 for causal orders, commutation, typed 2-cells, and the coherence boundary.
5. Read Notes 017–019 for finite checks and partial-map admissibility; the executable test source and results are embedded in the archival supplements.
6. Read Note 020 for normal forms and the distinction between unique results and unique histories.
7. Read AR-001–AR-008 for corrections, source limitations, and reproducibility notes. Earlier version labels are historical, not the current checkpoint.
8. The next research question, Note 021, concerns minimal provenance and information bounds. Resume it after resolving only any *blocking* mathematical ambiguity; exact transcript comparison is not a blocker.

## Independent-professor review (rubric, not measured precision)

| Criterion | Weight | Evaluation | Evidence / weakness |
|---|---:|---|---|
| Mathematical definitions and scope | 25 | 22 | Most constructions are explicit; some proof-certificate typing requires a fixed formal calculus. |
| Reconstructible arguments and examples | 25 | 21 | Major elementary propositions and counterexamples are documented; not every proof has a line-by-line independent check. |
| Research rationale, questions, and intellectual honesty | 20 | 19 | Founding question, decisions, limitations, and unresolved issues are visible. |
| Navigability and continuity for a new reader | 15 | 12 | Numbered notes and registers exist; the opening metadata is stale and appendices are lengthy. |
| Reproducibility and provenance | 15 | 13 | Computational tests and append-only integrity are retained; external source books remain separate. |
| **Total, editorial judgment** | **100** | **87** | **Solid B+/near A- working notebook; not yet the desired 93.** |

The numerical score is an explicit subjective assessment, **not** a claim that 87% of historical text has been recovered or that 87% of theorems are proved. An independent reader may grade it differently. The notebook is nevertheless usable for continued mathematical research. The most productive improvements are better orientation and precise proof assumptions, not repeated transcript reconstruction.

## What another professor could challenge

- **What is the exact formal certificate calculus?** Notes 008–009 offer constructions, but a proof-relevant category depends on the syntax and equations chosen for certificates. Avoid claiming canonicality without specifying them.
- **Which notion of identity is being tested?** Isomorphism of extracted objects, invertibility of the induced map, historical ancestry, and recoverability of a record are separate properties.
- **Does causal incomparability imply commutation?** No; Note 014 requires explicit commutation conditions, and Note 019 strengthens them to domain-sensitive equality for partial maps.
- **Do local braid relations solve arbitrary coherence?** No; Notes 017–018 verify finite permutation testbeds, not arbitrary typed or higher-dimensional systems.
- **Does a unique normal form recover its derivation?** No; Note 020 explicitly supplies distinct histories with the same normal form.
- **What is original here?** The category, order-theoretic, and linear-algebraic results are largely established mathematics. The Atlas's contribution so far is a careful combined research architecture and provenance-aware methodology; originality of stronger future theorems remains to be demonstrated.

## Working notes, not formal theorems

**Question to myself:** Is it possible to specify a *minimal sufficient provenance record* relative to a chosen equivalence of histories, without first retaining the entire raw history? The answer will depend on the admissible history set, the observation function, the equivalence relation, and the cost model for encoding. Avoid an unqualified statement of minimality.

**Potential approach:** Let H be a finite set of admissible histories and O an observation. For each observation y, the fiber H_y = {h in H : O(h)=y} contains the histories not yet distinguished by the observation. A supplementary record distinguishing *raw* histories within that fiber needs at least ceil(log2 |H_y|) fixed-length bits in the worst case, provided the decoder already knows y and H_y. If recovering only equivalence classes, count the distinct equivalence classes intersecting H_y, provided the record is required to recover the class. This is a starting information bound, not yet Research Note 021 or a complete compositional encoding theorem.

**Failure mode to remember:** A compact record that uniquely names a history is not automatically a certificate of its mathematical correctness. The identity of a derivation, the proof that each transition is valid, and the evidence that it actually occurred require different checks.

**Practical rule:** Do not halt indefinitely at a notional A+. Improve the notebook when a reader cannot follow a dependency, reproduce a key result, or identify a missing assumption; otherwise proceed, marking uncertainty honestly.

## Decision register

- **D087:** Treat the Markdown as a mathematician's complete working notebook, not a verbatim chat transcript.
- **D088:** Use an independent-reader rubric as a navigational quality check, not a fake quantitative completeness measure.
- **D089:** Accept research continuation below the aspirational 93 when the core framework is reconstructible and no blocking gaps remain.
- **D090:** Preserve questions, explanations, negative results, and notes to future self alongside formal mathematics.
- **D091:** Resume Research Note 021 next, with full working mathematics written into the notebook before a conversational recap.

**Archival disposition:** Mathematically navigable and research-continuable; exact historical transcript recovery not certified and no longer required. This disposition does not imply every proposition has been independently peer reviewed.

---

# RESEARCH NOTE 021 — MINIMAL PROVENANCE AND INFORMATION BOUNDS
**Checkpoint:** 1.6.0 | **Date:** 2026-10-30 | **Status:** complete research note, not a new theorem claim.

## Research diary and motivation

Our previous twenty notes distinguish structural identity, induced transformation, exact path, certificate, causal history, and semantic equivalence. A final state can be recovered without its history. A history can be identified without proving its validity. The new question is: how much additional information is required to recover the history, and what must be preserved so another mathematician can verify it? This notebook distinguishes minimum-bit identification from independent mathematical certification. We do not treat a short history ID as a self-sufficient proof.

## Definitions: relative historical recovery

Let H be a finite nonempty set of admissible complete histories, let ~ be an equivalence relation on H, and let O:H -> Y be the observation available to the decoder. For y in O(H), let H_y={h in H:O(h)=y} and K_y=|{[h]:h in H_y}|. A binary code C:H->{0,1}^L is *recovering relative to O and ~* if there exists a decoder D with D(O(h),C(h))=[h] for every h. In particular, the target can be an exact raw history (~ is equality), or a chosen semantic class. We must state which one.

### Proposition 021-A — sharp fixed-length side-information bound

A recovering fixed-length binary code exists if and only if 2^L >= max_y K_y. Consequently, the minimum length is ceil(log2 max_y K_y). When O is constant and ~ is equality, this reduces to ceil(log2 |H|).

**Proof, necessity.** Fix y. If two histories in H_y belong to different equivalence classes but share a codeword, D(y,c) would have to output two distinct classes. Thus at least K_y codewords are needed. There are only 2^L binary strings of length L. Therefore 2^L>=K_y for every y.

**Proof, sufficiency.** For each y independently choose an injection from the K_y represented equivalence classes to length-L binary words. Define C(h) by the injection associated with O(h). Define D(y,c) as its inverse on attainable pairs. Reuse of codes across different y is harmless because the decoder knows y. QED.

**Important assumptions.** The decoder and encoder share the catalog of histories, equivalence relation, and observation fibers. The theorem does not count the cost of representing that catalog, or the computational difficulty of evaluating the decoder. For infinite H, no uniform finite L may exist. The result concerns worst-case fixed-length *identification*, not proof verification.

### Worked case: sixteen reversal proofs

The four-event testbed in Note 018 enumerated sixteen distinct minimal adjacent-swap derivations from abcd to dcba. If only the common endpoint is observed and the target is the exact derivation, four bits suffice and are necessary, provided an agreed indexed dictionary of those sixteen histories survives. If the target is instead the single equivalence class under the proven local square-and-braid connectivity, zero extra bits suffice for *class recovery*. That does not imply that the sixteen historical derivations have become identical or that their raw provenance may be discarded.

## Distinguish identification from mathematical verification

A *witnessed record* may be represented as (O(h),C(h),pi,v), where pi is a proof or a stable proof reference and v fixes the versioned definitions, mathematical context, and verifier. The decoder returns a history/class; a separate verifier checks the transformation's admissibility and the asserted preservation property. These are independent obligations.

### Proposition 021-B — exact identification does not imply valid certification

Take two linear maps R^2 -> R^2: I(x,y)=(x,y) and P(x,y)=(x,0). A one-bit code uniquely identifies either map, but cannot prove that both maps are invertible: P is not. Indeed the assertion that P is invertible is false. Thus perfect identification does not establish a preservation claim. Conversely, a valid certificate that a composite is invertible does not identify the unique historical path realizing it. QED.

**Note to future self.** Do not allow a successful decoder test to become a claim of proof validity. Do not allow a valid mathematical proof to become a claim of historical uniqueness.

## Variable-length information and entropy

If histories have probabilities p(h), a prefix-free binary code with lengths ell(h) obeys Kraft's inequality sum_h 2^{-ell(h)} <= 1. Shannon's source coding bounds give H_2(p) <= E[ell] < H_2(p)+1 for an appropriate prefix code, where H_2(p)=-sum_h p(h)log2 p(h). This is an expected-length statement under a specified probability distribution, not the worst-case bound above. Histories of probability zero still require codes if the archival requirement is to recover every admissible history.

**Example.** Four histories have probabilities (1/2,1/4,1/8,1/8). Prefix codes 0,10,110,111 have lengths 1,2,3,3. Their Kraft sum is 1; expected length is 1.75 bits, equal to entropy. A fixed-length code needs 2 bits. Neither includes the cost of the dictionary, verifier, or mathematical definitions.

**With side information.** If y is known to encoder and decoder, fiberwise codes can exploit the distribution conditional on y. If y is known only to the decoder, the coding problem changes; no Slepian-Wolf conclusion is asserted here without its probabilistic assumptions.

## Compositional records and boundary preservation

A history is a typed finite path gamma=e1...en. If the edge alphabet has m unique identifiers, a transparent fixed-width edge list requires n*ceil(log2 m) bits plus framing, initial vertex, and graph version. This is an upper bound, not generally optimal. The graph version is essential: the same ID can mean something else after a registry update.

### Proposition 021-C — lossless framed concatenation

Assume a finite versioned graph with unique typed edge identifiers. Encode each path as a self-delimiting length, its initial vertex, and the ordered list of edge IDs. Store a composable pair as the two framed records in order. Then each path and its pair boundary are exactly recoverable.

**Proof.** The first frame specifies how many IDs belong to the first path; the second does the same for the second. The versioned dictionary determines each edge and the initial vertex determines the typed traversal, which can be checked for validity. Each constituent sequence and their split point are recovered uniquely. QED.

**Failure mode.** If we retain only the unframed concatenated list, the composite path may remain recoverable while the original split between gamma and eta is not. For example the same three-edge list can be split after the first or second edge. Thus exact path recovery is weaker than recovery of the *composition history* when the split itself is part of provenance.

## Three different meanings of compression

**Lossless encoding:** each targeted history/class can be recovered using the code and the specified decoder/side information. **Semantic quotient:** intentionally identify histories under an explicitly justified equivalence; this can be lossless for quotient recovery but lossy for raw history recovery. **Lossy summary:** retain selected information without guaranteeing target recovery. These should never be conflated.

For the Atlas, raw event records and derivation certificates must remain distinct from computed semantic equivalence classes. An identifier is an acceptable compact representation only when its dictionary, mathematical context, and verifier are preserved or accessible under an explicitly documented dependency.

## Reproducible small checks

For N=16, ceil(log2 N)=4; for N=24 it is 5. The prefix code 0,10,110,111 is prefix-free, has Kraft sum 1, and expected length 1.75 under the example distribution. Two raw histories sharing a constant observation cannot be distinguished with zero additional bits, but if the requested output is their shared equivalence class, zero bits may suffice. These are direct finite checks of the coding statements, not a general proof-size bound.

## Questions, limitations, and rejected approaches

**Question A:** Can causal trace equivalence reduce the record size while retaining an independently recoverable observed event order? Not without additional information: quotienting by independent swaps forgets the exact order. This suggests Note 022.

**Question B:** Can a proof certificate be compressed near the information bound for history identification? No general result is established; certificate size depends on proof system, mathematical statements, and verification assumptions.

**Question C:** Is a human-readable notebook compatible with a theoretically minimal encoding? These optimize different objectives. A compact machine-readable layer can coexist with complete explanatory mathematical notes.

**Rejected shortcut 1:** Estimate the number of possible histories from the entropy of the final state. Multiple histories can have the same final state.

**Rejected shortcut 2:** Treat a compressed proof reference as sufficient when the referenced object or its verifier may disappear.

**Rejected shortcut 3:** Equate byte growth with completeness. File size is a useful warning indicator, not a proof that all assumptions and derivations are present.

**Practical notebook proposal:** Preserve for each event a stable ID, source/target, transformation definition or content-addressed reference, preconditions, proof evidence, dependencies, versioned context, and actual occurrence status. Preserve for each research note the original questions, working definitions, proofs, counterexamples, failed approaches, decisions, and a note to the future reader. This is an architectural proposal, not a new theorem.

## Decision register and note to future Vera

**D082:** Adopt the conditional fixed-length identification bound with explicit side information and history equivalence.

**D083:** Keep history decoding and proof verification as separate requirements.

**D084:** Preserve composition boundaries when those boundaries are historically meaningful.

**D085:** Distinguish expected-length entropy bounds from worst-case fixed-length guarantees.

**D086:** Retain raw provenance separately from derived coherence classes.

**D087:** Keep the notebook explanatory: questions, failed approaches, limitations, and informal reasoning belong alongside formal mathematics.

**D088:** Write complete mathematical developments into the notebook before publishing a chat presentation. Use byte-prefix integrity as an additional check, not a substitute for mathematical review.

**D089:** Research Note 022 will investigate causal trace compression and canonical representatives, particularly the information lost when swapping independent events is treated as equivalence.

**Future-thread instruction:** Notes 001–020 and the repair appendices precede this note. The old file header is intentionally retained as provenance and is superseded by the latest checkpoint below. This note applies established finite coding results to historical recovery; it does not assert a new general theorem in information theory. Continue from Note 022 without re-deriving missing assumptions by guesswork.

**END RESEARCH NOTE 021 — CHECKPOINT 1.6.0**

---
# RESEARCH NOTE 022 — CAUSAL TRACE COMPRESSION AND CANONICAL REPRESENTATIVES
**Checkpoint:** 1.7.0 | **Phase:** III | **Status:** complete finite-model investigation; generalization open.

## Motivation and notebook questions
Note 021 separated identification of a history from verification of its transformations. Here the question is whether independent event reorderings can be compressed without erasing the order that actually occurred. The notebook must distinguish (i) an observed raw sequence, (ii) its causal equivalence class, (iii) a canonical representative of that class, and (iv) its evaluated transformation. These are not interchangeable.

## Definition — independence alphabet and trace
Let Σ be a finite set of event types, and I ⊆ Σ×Σ a symmetric, irreflexive independence relation. On the free monoid Σ*, define the least monoid congruence ≡_I generated by uabv ≡_I ubav whenever (a,b)∈I. The quotient M(Σ,I)=Σ*/≡_I is the **trace monoid**. Its elements are equivalence classes of words, not execution records. Event *occurrences* remain distinguishable from event *types*, particularly when labels repeat. Independence is an assumption to certify, not an inference from missing dependency information.

## Definition — dependence poset
For w=a₁…aₙ, distinguish occurrences by their positions. Put i≺j for i<j whenever the types aᵢ and aⱼ are dependent (not in I), and take transitive closure. This yields a labeled dependence poset P_w. Its linear extensions represent admissible serializations of the same trace, subject to correct occurrence matching.

**Proposition 022-A (trace–poset correspondence).** Two finite words represent the same trace iff their labeled dependence posets are isomorphic with occurrence labels respected. **Proof:** An allowed adjacent swap preserves the relative order of all dependent occurrences, hence the poset. Conversely, two linear extensions of a finite poset are connected by adjacent swaps of incomparable occurrences; in a dependence poset such adjacent incomparable occurrences have independent types. The resulting swaps generate ≡_I. This is established trace theory, not a novel theorem. A fixed total order on Σ permits a lexicographically least word `can([w])` for each finite trace class. This canonical representative is a chosen serialization, **not evidence of the observed execution order**.

## Information bounds
Let H be a finite set of raw histories, partitioned into K trace classes C₁,…,C_K with sizes n₁,…,n_K. Assume all dictionaries, event identities, independence relations and decoding conventions are available to the decoder.

**Proposition 022-B.** The minimum uniform fixed-length binary code for identifying the trace class (with no other side information) uses ceil(log₂ K) bits. **Proof:** 2^L codes must distinguish K classes; enumeration achieves the bound.

**Proposition 022-C.** If the trace class is already known, the minimum uniform fixed-length additional code for recovering the raw history uses ceil(log₂ max_j n_j) bits. **Proof:** The largest class forces this many codes; indexing each class separately attains the bound. This is a two-stage bound: ceil(log₂ K)+ceil(log₂ max n_j) can exceed the joint bound ceil(log₂ |H|). No universal optimal compression claim is made.

**Crucial qualification:** These are identification bounds, not proof-size bounds. The canonical trace alone loses actual execution order when a class contains multiple words. A decoder also requires the correct independence relation, event dictionary, and versioned occurrence identities.

## Finite experiment: four distinct events
Let Σ={a,b,c,d}, with independence pairs {a,b} and {c,d} only. Restrict to the 24 permutations of four distinct event occurrences. All cross-pairs are dependent. There are **14 trace classes**, with eight singleton classes, four classes of size two, and two classes of size four. Thus 4 bits identify the trace class, and a uniform 2-bit supplement identifies the raw order conditional on the class. The two-stage 6-bit code is larger than the optimal 5-bit single-stage raw identifier. This illustrates why separate worst-case bounds need not add optimally. The classes are enumerated by adjacent swaps of a,b or c,d only when those events actually become adjacent.

**Positive control:** If all pairs are independent, the 24 permutations form one trace class, requiring zero bits to identify the trace but 5 bits to recover a raw permutation. **Repeated-label control:** With only a and b independent, the word `aab` has three distinct observable serializations: `aab`, `aba`, `baa`. Occurrence-level identity must be retained if the two a-events are themselves historically distinct.

## Why this is not a universal causal model
A trace monoid assumes a fixed, type-level independence relation. In a typed or state-dependent partial-transformation system, one order may be defined while its swap is undefined (Note 019). Such a pair cannot be treated as freely exchangeable. Nor does causal incomparability alone imply algebraic commutation (Note 014). The trace quotient, semantic-evaluation quotient, and proof-coherence quotient can all differ. A timestamp ordering does not automatically establish causation, and a lack of timestamp ordering does not establish independence.

## Rejected shortcuts, questions, and notes to future Vera
**Rejected:** Replace raw provenance with the lexicographically smallest representative and call the encoding lossless. It is lossless only for the trace quotient, not for actual occurrence history.

**Rejected:** Infer independent transformations from missing dependency edges. A swap requires domain-sensitive semantic evidence.

**Rejected:** Count a compressed history identifier as a proof certificate. Identification and mathematical verification are separate obligations.

**Question Q022-1:** Can a compositional encoding of dependence posets preserve stable event identities near the conditional information bound?

**Question Q022-2:** What is the right state-indexed independence relation for partial maps, and which local squares certify it?

**Question Q022-3:** How should a proof-relevant trace system relate trace equivalence to coherence of different swap proofs?

**Question Q022-4:** How do we retain timestamp and observation evidence without inventing causal relations?

**Note to future Vera:** The raw event log or a proven lossless encoding remains authoritative. Derived traces, canonical words, posets, and semantic composites are secondary views. If independence assumptions change, old canonicalizations require re-evaluation. Preserve versions and certificates. The goal is an independently usable mathematician's notebook, not a chat transcript.

## Decisions
**D090:** Use trace monoids as a finite baseline, not a universal history theory.
**D091:** Separate raw occurrence history, trace class, canonical representative, and semantic evaluation.
**D092:** Require explicit evidence for independence and exchange admissibility.
**D093:** Keep decoder dictionaries, occurrence IDs, and independence-version provenance with compressed records.
**D094:** Audit each notebook write for byte preservation, mathematical content, finite reproducibility, and limitations.
**D095:** Next research note: **023 — State-Dependent Independence and Certified Trace Transport**.

## Verification method
Enumerate all 24 permutations of `abcd`; generate adjacent swaps only for the unordered pairs `{a,b}` and `{c,d}`; find connected components. Verify 14 components, with sizes 1 (eight classes), 2 (four classes), and 4 (two classes). Repeat with all six independent pairs and verify one component of size 24. For `aab`, verify three distinct word serializations. This is a finite check, not a proof of the general trace–poset correspondence.

## Executed verification results and post-write audit — Note 022

```json
{
  "permutations": 24,
  "trace_classes": 14,
  "class_sizes": [
    1,
    1,
    1,
    1,
    1,
    1,
    1,
    1,
    2,
    2,
    2,
    2,
    4,
    4
  ],
  "full_independence_class_size": 24,
  "repeated_label_serializations": 3,
  "passed": true
}
```

The enumeration passed. This validates the finite testbed, not arbitrary state-dependent independence. The source checkpoint is retained as an exact byte prefix. The mathematical entry contains definitions, proofs, examples, counterexamples, limitations, questions, decisions, and a next research target.

---

# RESEARCH NOTE 023 — STATE-DEPENDENT INDEPENDENCE AND CERTIFIED TRACE TRANSPORT

**Checkpoint:** 1.8.0  
**Phase:** III — Information, histories, and certified transformations  
**Status:** completed foundational construction and finite test; general coherence and optimal encoding remain open  
**Relationship to prior work:** RN 011 (history decoding), RN 012 (ordered event records), RN 014 (commutation), RN 019 (partial maps), RN 021 (conditional coding), RN 022 (trace monoids).  
**Working question:** When may two consecutive events be exchanged *at a particular state*, and what must the Atlas record to justify treating their histories as equivalent?

## 0. Researcher's notebook: why I am doing this

RN 022 used a fixed independence alphabet. Its advantage is that a single declaration `(a,b)∈I` authorizes the corresponding adjacent exchange everywhere, irrespective of the history prefix. That is too strong for partial transformations. An operation may require a resource, a prior authorization, or a nonnegative balance; its admissibility can depend on the state produced by earlier events. I want the Atlas to avoid treating an exchange as valid merely because the two events are incomparable in a causal graph, or because their composites agree on *some* inputs.

I also want a way to explain, to a future researcher, why a particular swap was accepted. A mathematical equivalence class is useful only if the equivalence relation is supported by explicit conditions. The raw historical order is still authoritative; certified exchange generates a secondary *semantic* view.

The model below is intentionally modest: finite event words and partial endomaps of a fixed set. I will not claim it already solves arbitrary typed graph rewriting, higher coherence, or causal inference.

## 1. Definitions and type discipline

Fix a set of states `S`. A **partial transformation** `a:S ⇀ S` is a function from a subset `dom(a)⊆S` to `S`. A word `w=a₁a₂...aₙ` is read **left to right in execution order**. Thus its evaluation is

\[
\llbracket w\rrbracket(x)=a_n(\cdots a_2(a_1(x))\cdots)
\]

when every intermediate application is defined. Otherwise its evaluation is undefined, written `⊥`. The empty word evaluates to the identity. This convention is crucial: `ab` denotes `b∘a`, not `a∘b`.

Let `A` be an event alphabet, together with a versioned interpretation `ρ:A→Par(S)`. The same event **type** can occur more than once; an event **occurrence** has a distinct stable identifier. Words of occurrence IDs are the primary historical records; words of types are a derived simplification. The testbed uses type words because its example events are unambiguous.

For a state `x`, define a **certified local exchange** between event types `a,b` by

\[
\operatorname{SwapOK}(x;a,b)\iff
x\in\operatorname{dom}(b\circ a)\cap\operatorname{dom}(a\circ b)
\ \land\ (b\circ a)(x)=(a\circ b)(x).
\]

The equality is equality of the *actual resulting states*. If the Atlas compares only a selected observation `F`, the weaker condition `F((b∘a)(x))=F((a∘b)(x))` must be labeled **observational exchange**, not full-state exchange; it may not permit the same suffixes unless the observation is a congruence for all admissible future operations.

A **swap certificate** `σ=(x,a,b,y,π,v)` records the incoming state `x`, event identifiers `a,b`, common outgoing state `y`, evidence `π` of both definedness and equality, and interpretation/version `v`. Its certificate must be checked against the relevant interpretation. A string claiming that a swap is valid is not itself a proof.

## 2. Contextual exchange

Write a complete history as `u a b v`, where `u` is a prefix and `v` a suffix. Assume `u` is executable at initial state `s` and reaches `x=⟦u⟧(s)`.

**Definition 023-A (contextual certified exchange).** The histories `uabv` and `ubav` are related by a single certified swap at `s` when `SwapOK(x;a,b)` holds and the original complete history `uabv` is executable at `s`.

Because both local two-event orders reach the same state `y`, every suffix `v` executable after one order is executable after the other, with the same final state. We nevertheless record the actual occurrence order and the explicit local witness.

**Proposition 023-A (contextual soundness).** Under the preceding assumptions, `uabv` and `ubav` are both executable at `s` and have the same final state.

**Proof.** The prefix `u` has a common evaluation `x`. The local certificate establishes that both `ab` and `ba` are defined at `x` and reach a common state `y`. Since the original complete history is executable, `v` is executable from `y`. It therefore executes identically after either local order, and both complete histories reach `⟦v⟧(y)`. QED.

**Corollary 023-A.** Any finite chain of certified contextual swaps preserves the final state at its fixed initial state `s`. Proof by induction on the number of swaps, applying Proposition 023-A at each step. This is a state-relative equivalence on executable words when certificates for each swap are retained.

**Important:** This does not say that the same two histories are equivalent at every initial state. The certificate is indexed by the state and interpretation version.

## 3. Worked negative control: admissibility is state-dependent

Take `S={0,1,2}` and partial operations

\[
a(x)=x+1\quad\text{if }x<2,\qquad
b(x)=x-1\quad\text{if }x>0.
\]

The complete domain-sensitive table is:

| Initial `x` | `ab` = increment then decrement | `ba` = decrement then increment | SwapOK? |
|---|---|---|---|
| 0 | 0 | undefined | no |
| 1 | 1 | 1 | yes |
| 2 | undefined | 2 | no |

At `x=0`, `ab` is a legitimate return to the original state, but `ba` cannot begin. At `x=2`, the opposite occurs. At `x=1`, both orders are defined and agree. Therefore the global partial functions `b∘a` and `a∘b` are **not equal**: they have different domains. Yet the state-indexed exchange is valid at `x=1`.

This example answers the question posed at the end of RN 022: a fixed trace-monoid independence declaration for `a,b` would be unsound across all three states. A local certificate gives a finer, defensible equivalence.

## 4. Worked positive control: a valid exchange after a prefix

Consider initial state `0` and the three-event history `aba`:

\[
0\xrightarrow{a}1\xrightarrow{b}0\xrightarrow{a}1.
\]

Its prefix `a` reaches state `1`. At state `1`, `ab` and `ba` are both admissible and return to `1`. Therefore the last two events may be exchanged:

\[
aba\quad\overset{\sigma_{x=1}}{\longleftrightarrow}\quad aab.
\]

Indeed, `aab` executes `0→1→2→1`. The two full histories reach the same endpoint, but their intermediate states differ and their raw records remain distinct.

**Observation:** The same event pair `ab` could not have been exchanged at the beginning of the history, where the state was `0`. The prefix is not an incidental annotation; it changes the admissibility of the local rewrite.

**Caution:** The two histories agree at the endpoint, but the Atlas must not infer that all intermediate observables or resource costs agree. A full-state endpoint certificate is weaker than equality of the entire state trajectory, and historical provenance preserves the distinction.

## 5. The certified swap graph

For a fixed initial state `s`, let `W_s` be a selected finite collection of executable occurrence words. Construct a graph `G_s` whose vertices are those words and whose undirected edges connect words differing by one certified contextual adjacent exchange. Edge data retain the certificate, the event occurrence identifiers, the prefix state, and the interpretation version.

**Proposition 023-B (connected-component soundness).** Every two words in the same connected component of `G_s` have the same evaluated final state.

**Proof.** Each edge preserves final state by Proposition 023-A. Along a finite graph path, equality is transitive. QED.

The converse is false. Two words can have the same final state without any certified-swap path connecting them: for example, a one-event identity transformation and a two-event inverse pair have equal outputs but different lengths. Adjacent swaps preserve word length and event multiplicities. Thus endpoint equivalence is coarser than certified-swap connectivity in general.

**Corollary 023-B (canonical representative as a derived view).** If `W_s` is finite and totally ordered, every connected component has a least word. Choosing it as a canonical representative gives a deterministic index of the certified-swap equivalence class. It does **not** recover which word actually occurred. To recover the raw history, one must retain additional information distinguishing words within the component, as in RN 021–022.

## 6. Recovery, compositionality, and limits

There are at least four different structures to keep distinct:

1. `Raw`: the ordered occurrence-ID sequence, with versions and event evidence.
2. `Exec_s`: the result of evaluating that sequence at initial state `s`.
3. `Trace_s`: the component of the certified contextual-swap graph at `s`.
4. `Proof`: a specific sequence of local swap certificates establishing a comparison.

`Trace_s` is not the same as the fixed trace monoid `M(Σ,I)`: its generators depend on intermediate states and may differ with the initial state. Nor is a path of swap certificates automatically coherent with another such path; RN 015–018 established why higher proof equivalence needs explicit relations.

**Proposition 023-C (conditional identification bound).** Let a finite admissible history set `H_s` be partitioned into `K_s` certified-swap components of sizes `n_1,...,n_K`. If the component is known, identifying the actual raw history requires at least `ceil(log₂(max n_j))` bits in a uniform fixed-length auxiliary code, with a known dictionary. Identifying the component alone requires `ceil(log₂ K_s)` bits. These are the RN 021–022 counting arguments applied to the new equivalence classes; they do not bound proof size.

**Compositional caveat.** If a certified exchange preserves the entire resulting state, suffix extension is sound. If it preserves only a projection or invariant, suffix extension may fail unless all suffix transformations respect the observational equivalence. For typed systems `X→Y`, the local diamond must be type-correct and both branches must meet at a common target or carry a specified comparison morphism. This note does not yet construct that general typed bicategorical model.

## 7. Failed approaches and design alternatives

**Rejected 023-R1:** Declare independence whenever a causal graph omits a dependency. Missing evidence is not a commutation certificate.

**Rejected 023-R2:** Compare two partial composites only on their shared domain and treat them as globally equal. The integer boundary example refutes this.

**Rejected 023-R3:** Replace the raw history with its canonical certified-swap representative. That retains the equivalence class but erases the actual execution.

**Rejected 023-R4:** Treat agreement of final states as sufficient to exchange two operations inside every context. Without equality of the relevant intermediate states (or a proven congruence), later suffixes can distinguish the orders.

**Alternative:** In a system with large or infinite `S`, local certificates might be symbolic precondition proofs instead of exhaustive state enumeration. That demands a formal proof language and sound checking, which remain future work.

## 8. Reproducible experiment

The following standalone Python 3 program uses only the standard library. It enumerates all 48 independent-bit-flip evaluations, verifies the complete three-state partial-map table, tests the prefix-sensitive `aba↔aab` exchange, and checks 58 contextual-swap edges in finite words of length at most five. The test is a finite sanity check; the general propositions above are proved mathematically.

```python
"""Atlas Note 023: finite certified swaps; Python 3 standard library."""
from itertools import product, permutations
import json

S = tuple(product((0,1), repeat=3))
def flip(i):
    def f(s):
        t=list(s);t[i]=1-t[i];return tuple(t)
    return f
A,B,C=flip(0),flip(1),flip(2)

def eval_word(word,x,ops):
    for e in word:
        x=ops[e](x)
        if x is None:return None
    return x

# Example 1: all 3 toggles globally commute, 6 orders x 8 inputs
orders=list(permutations('abc'))
assert len(orders)==6
assert all(eval_word(w,s,dict(a=A,b=B,c=C))==tuple(1-z for z in s)
           for w in orders for s in S)

# Example 2: partial maps on 0,1,2 with a increment and b decrement
P=(0,1,2)
def inc(x):return x+1 if x<2 else None
def dec(x):return x-1 if x>0 else None
ops={'a':inc,'b':dec}
results={str(x):{'ab':eval_word('ab',x,ops),'ba':eval_word('ba',x,ops)} for x in P}
assert results=={'0':{'ab':0,'ba':None},'1':{'ab':1,'ba':1},'2':{'ab':None,'ba':2}}
# A sound state-dependent swap relation: both orders defined, same result
swap_states=[x for x in P if eval_word('ab',x,ops) is not None and eval_word('ab',x,ops)==eval_word('ba',x,ops)]
assert swap_states==[1]

# Example 3: contextual swaps in a word, with execution at the current state
# Four possible event orders with two independent disjoint coordinate flips and an inc/dec pair.
# Full admissible-word graph at x=0: edge iff both orders run and end in same state.
def swap_neighbors(word,x,ops):
    for i in range(len(word)-1):
        swapped=word[:i]+word[i+1]+word[i]+word[i+2:]
        if swapped==word:continue
        if eval_word(word,x,ops) is not None and eval_word(word,x,ops)==eval_word(swapped,x,ops):
            yield swapped

# A nontrivial contextual swap: prefix a makes b,a interchangeable at state 1.
word='aba';swapped='aab'
assert eval_word(word,0,ops)==1
assert eval_word(swapped,0,ops)==1
assert swapped in list(swap_neighbors(word,0,ops))
# But 'ab' cannot be exchanged with 'ba' at x=0.
assert 'ba' not in list(swap_neighbors('ab',0,ops))

# Validate a general finite endpoint preservation property for all words length <= 5
# over the two partial maps on the three states.
checks=0
for n in range(1,6):
    for w in product('ab',repeat=n):
        word=''.join(w)
        for x in P:
            for neighbor in swap_neighbors(word,x,ops):
                assert eval_word(word,x,ops)==eval_word(neighbor,x,ops)
                checks+=1

output={'global_flip_evaluations':48,'partial_map_table':results,'certified_swap_states':swap_states,
        'contextual_swap_example':{'initial':0,'word':'aba','swapped':'aab','output':1},
        'finite_contextual_swap_edges_checked':checks,'passed':True}
print(json.dumps(output,indent=2,sort_keys=True))
```

**Recorded execution output:**

```json
{
  "certified_swap_states": [
    1
  ],
  "contextual_swap_example": {
    "initial": 0,
    "output": 1,
    "swapped": "aab",
    "word": "aba"
  },
  "finite_contextual_swap_edges_checked": 58,
  "global_flip_evaluations": 48,
  "partial_map_table": {
    "0": {
      "ab": 0,
      "ba": null
    },
    "1": {
      "ab": 1,
      "ba": 1
    },
    "2": {
      "ab": null,
      "ba": 2
    }
  },
  "passed": true
}
```

## 9. Questions, risks, and notes to the future researcher

**Q023-1 — Typed generalization.** Can certified local diamonds in a category of partial transformations be organized as a double category, with event histories horizontally and state-indexed witnesses vertically? Which interchange laws must be imposed rather than assumed?

**Q023-2 — Certificate minimization.** What is the minimal independently checkable evidence for a local swap when the state space is infinite and transformations are symbolic? Can an SMT proof or proof assistant artifact provide a verifiable certificate without a trusted external solver?

**Q023-3 — Coherence.** If two different chains of contextual swaps connect the same histories, when should their proof certificates be identified? Does a state-dependent braid relation require extra hypotheses?

**Q023-4 — Incomplete observation.** If only a projection `F(s)` is available, can we characterize the largest congruence on states that supports safe contextual swapping? Do not assume observational agreement suffices.

**Q023-5 — Provenance cost.** How much space is required to retain actual event order, state snapshots or reconstructible checkpoints, and certificate references? Distinguish coding bounds from the physical size of proof objects.

**Personal research note:** I chose this direction because the Atlas must be a mathematical account of *what really happened*, not only a catalog of equivalent final answers. A state-indexed certificate is a modest but useful bridge between the actual history and the mathematical reasons a different traversal would have been valid. I should resist calling this a novel theorem; its value is in combining familiar partial-map semantics, rewriting, and explicit provenance in one disciplined research architecture.

**To future Vera:** Keep event occurrences distinct, write down the direction of composition, and preserve the raw history even when a certified equivalence class is computed. The graph is a derived mathematical view. An apparently minor change to an operation's domain can invalidate old swap certificates; every certificate must retain the version of the interpretation it checked.

## 10. Decisions and next research target

**D096.** Adopt state-indexed `SwapOK` with both definedness and equality of outputs as the initial certified-exchange rule.

**D097.** Record the prefix state, event occurrence identifiers, witness evidence, and interpretation version for each local swap.

**D098.** Define certified-swap classes as connected components of a fixed-initial-state graph; do not identify them with global trace-monoid classes.

**D099.** Preserve raw histories and swap-proof sequences separately from canonical representatives.

**D100.** Require four checkpoint audits: prior-byte preservation, complete notebook content, mathematical proof/assumption review, and reproducible finite checks where appropriate.

**D101.** Next research note: **024 — Typed Diamonds, Observational Congruence, and Safe Context Extension.** The question is when a locally certified equivalence may be transported through arbitrary admissible suffixes without assuming full-state equality.

**END RESEARCH NOTE 023 — CHECKPOINT 1.8.0**

---

# RESEARCH NOTE 024 — Typed Diamonds, Observational Congruence, and Safe Context Extension

**Phase III · Checkpoint 1.9.0 · 2026-10-31.** This is a new research entry, not a transcript reconstruction. Dependencies: Notes 014, 019, 021–023. The foundational research program is scheduled to conclude at Note 030 before monograph and Engine development.

## Research memorandum

Note 023 required equality of the complete intermediate state before swapping adjacent partial transformations within an arbitrary continuation. This is safe but stronger than necessary. What if two histories agree on a selected observation but differ in hidden state? When is substituting one for the other safe for *every* subsequent admissible operation? The answer must account for enabledness as well as observable outputs. I will distinguish actual history from equivalence certified by mathematics, and I will not infer future equivalence from one successful observation.

## 1. Formal definitions

Let `S` be a set of states, `A` an alphabet of event types, and `ρ(a):S ⇀ S` a partial transformation for each `a∈A`. A word `w=a₁...aₙ` is executed left-to-right: `⟦w⟧(x)=ρ(aₙ)(...ρ(a₁)(x)...)` when all intermediate applications are defined. Let `q:S→Q` be an observation and write `x≡q y` when `q(x)=q(y)`.

**Definition 024-A (strong observational congruence).** The relation `≡q` is a strong congruence for the declared partial operations when, for all `a∈A` and `x≡q y`, (i) `ρ(a)(x)` is defined iff `ρ(a)(y)` is defined, and (ii) when defined, `ρ(a)(x)≡qρ(a)(y)`. Clause (i) is enabledness invariance; clause (ii) is preservation of observable equality. Both matter.

**Definition 024-B (contextual observational equivalence).** Write `x≈A y` when every finite word `w` has the same definedness from `x` and `y`, and whenever defined the two results have equal `q`-observations. The empty word is included. This is a relation relative to the chosen alphabet, semantics, and observation, not a universal identity.

## 2. Proposition: suffix transport

**Proposition 024-A.** If `≡q` is a strong congruence and `x≡q y`, then `x≈A y`.

**Proof.** Induct on word length. For the empty word, both runs are defined and their observations agree. Suppose the claim holds for prefix `u`. If `u` is undefined at one state, it is undefined at both. Otherwise the two prefix results are observationally equivalent. Clause (i) ensures the next operation `a` is enabled at both or neither; clause (ii) ensures its outputs remain observationally equivalent. This establishes the claim for `ua`. QED.

**Corollary 024-A (observational local diamond).** Suppose a common prefix `u` reaches state `x`; both orders `ab` and `ba` execute at `x` and yield `y,z` with `q(y)=q(z)`. If `≡q` is a strong congruence, then for any suffix `v`, the full histories `uabv` and `ubav` have equal definedness and, if defined, equal final observations. Their raw histories and hidden states may still differ. **Proof:** apply Proposition 024-A to `y,z` and suffix `v`. QED.

## 3. Quotient descent criterion

**Proposition 024-B.** Strong congruence holds iff each partial operation descends to a well-defined partial operation on `q(S)`, with domain a union of observation fibers and output `q(ρ(a)(x))` independent of the chosen representative `x`.

**Proof.** Forward: enabledness invariance makes the quotient domain well-defined; preservation of observation equality makes its value well-defined. Reverse: a fiber-saturated domain gives enabledness invariance, and representative-independent outputs give successor-observation invariance. QED.

This result says exactly when the chosen observation contains sufficient information to predict admissibility and future observed behavior for the declared operations. Changing the operation alphabet may invalidate a previously certified quotient.

## 4. Negative controls

Let `S={0,1,2,3}` and `q(x)=x mod 2`. Then `0≡q2`. Define the total map `t` by `t(0)=0,t(1)=1,t(2)=1,t(3)=3`. We have `q(t(0))=0` but `q(t(2))=1`. Therefore current observational equality is not stable under arbitrary suffixes. Separately, define a partial map `r` only at `0`, with `r(0)=0`. It is enabled at `0` but not `2`, despite their identical observations. This independently demonstrates why enabledness invariance is required.

**Rejected approach R024-1:** infer safe exchange from equality of the two immediate observations. **Rejected approach R024-2:** compare partial maps only where both are defined, ignoring domain mismatch. **Rejected approach R024-3:** assume every observation map automatically supplies a functorial semantics.

## 5. Positive example

On the same `S`, define total maps `flip(x)=(x+1) mod 4` and `jump(x)=(x+2) mod 4`. Their effects on parity depend only on parity: `flip` toggles, `jump` preserves. Thus parity equivalence is a strong congruence for the alphabet `{flip,jump}`. It ceases to be one if `t` is added. The operation-alphabet version and observation definition must be attached to every certificate.

## 6. Typed categorical diamonds

In a category `C`, consider arrows `a:X→Y`, `b:X→Z`, `b':Y→W`, `a':Z→W`. Both composites `b'∘a` and `a'∘b` are parallel arrows `X→W`. A strict commuting diamond requires their equality in `C`. For a functor `F:C→D`, an **F-commuting diamond** requires equality of their images under `F`, which is weaker.

**Proposition 024-C (functorial context).** If parallel arrows `p,q:X→W` satisfy `F(p)=F(q)`, then for every suffix arrow `h:W→V`, `F(h∘p)=F(h∘q)`. **Proof:** functoriality gives `F(h)∘F(p)=F(h)∘F(q)`. QED.

**Typing limitation:** If two branches end at different target objects, a common suffix is not available automatically. A specified comparison morphism or 2-cell may make comparison meaningful; it is not justified merely by matching observations. An arbitrary state observation `q` is not automatically a functor on the transition category: the quotient criterion above explains the missing compatibility.

## 7. Certificate design and provenance

Proposed observational-transport certificate fields: event occurrence IDs, prefix state or proven predicate, interpretation version, observation-map ID, operation alphabet version, evidence of both local executions, evidence of equal observations, proof of stable congruence or an explicitly bounded suffix guarantee, and source provenance. A claimed certificate is not verified until its obligations are checked. Distinguish **full-state exchange**, **all-suffix observational exchange**, and **single-suffix observational agreement** as different certificate types. Never replace the actual recorded event sequence with a canonical representative.

## 8. Reproducible finite verification

The following complete standard-library Python program tests the positive and negative examples and exhaustively checks all words over `{flip,jump}` of length at most five for all observationally equivalent ordered pairs.

```python
from itertools import product
S=range(4)
q=lambda x:x%2
flip=lambda x:(x+1)%4
jump=lambda x:(x+2)%4
t=lambda x:{0:0,1:1,2:1,3:3}[x]
def congruent(ops):
    return all(q(x)!=q(y) or all(q(f(x))==q(f(y)) for f in ops)
               for x in S for y in S)
def run(x,word):
    for f in word:x=f(x)
    return x
assert congruent([flip,jump])
assert not congruent([flip,jump,t])
assert q(0)==q(2) and q(t(0))!=q(t(2))
checks=0
for length in range(6):
    for word in product([flip,jump],repeat=length):
        for x in S:
            for y in S:
                if q(x)==q(y):
                    assert q(run(x,word))==q(run(y,word))
                    checks+=1
print({'positive_congruence':True,'negative_control':True,'suffix_checks':checks})
```

**Expected output, verified at checkpoint:** `{'positive_congruence': True, 'negative_control': True, 'suffix_checks': 504}`. There are 63 words and 8 ordered parity-equivalent pairs, giving 504 checks. Finite tests are not substitutes for the general proofs above.

## 9. Open questions and notes to future Vera

**Q024-1:** For finite partial transition systems, compute the coarsest stable refinement of a chosen observation partition; investigate partition-refinement algorithms and their complexity. **Q024-2:** For nondeterministic systems, which version of bisimulation matches the intended notion of preservation? **Q024-3:** For a fixed finite set of suffixes, can a state-specific certificate be smaller than a global congruence proof? **Q024-4:** Which higher-dimensional coherence laws should identify two derivations of observational equivalence without erasing their proof provenance? **Q024-5:** Can certificate invalidation be made automatic when the event semantics change?

**Research note to myself:** The quantifiers matter. “Agrees after this observed continuation” is not “agrees after every possible continuation.” Keep these obligations separate. A strong congruence is a sufficient condition, not a claim that it is the unique or weakest possible certificate for a particular pair of histories. Preserve all negative controls and the operation-set version; a small change in domain or alphabet can invalidate the proof.

## 10. Decisions and next milestone

**D102:** Use strong observational congruence as the first sufficient criterion for all-suffix safe transport in deterministic partial systems. **D103:** Separate full-state, observational-all-suffix, and observational-single-suffix certificates. **D104:** Version operation alphabets, observation maps, and interpretation semantics. **D105:** Require explicit source and target types for categorical diamond comparison. **D106:** Archive complete proofs, tests, counterexamples, and personal research notes together. **D107:** Research Note 025 will investigate stable observation refinement and minimal sufficient quotients. Continue toward consolidation by Note 030.

**End of Research Note 024.**

# RESEARCH NOTE 025 — Stable Observation Refinement and Minimal Sufficient Quotients

**Checkpoint 2.0.0 · 2026-10-31 · Phase III.** Depends on RN 019, 021, 023, 024. Status: finite deterministic partial-map model complete; symbolic and nondeterministic extensions open.

## Researcher's question
What is the coarsest observation of a state that is sufficient to predict whether every future operation is enabled and what it will observably produce? I need this because the Atlas cannot declare two histories interchangeable simply because their current outputs look identical. Future transformations may expose a hidden difference. The notebook must preserve raw event histories even when we construct a mathematically sound quotient of their states.

## Setup and definitions
Let S be a finite state set, A a finite alphabet, and ρ:A→Par(S) assign a deterministic partial endomap to each letter. Write a(x)↓ when the operation is defined at x. Fix q:S→Q. A word a₁...aₙ executes left-to-right, and ⟦w⟧(x) is undefined if any step fails. The empty word is the identity.

The initial equivalence R₀ is x R₀ y iff q(x)=q(y). A strong transition congruence C is an equivalence relation such that x C y implies (i) a(x)↓ iff a(y)↓ for every a, and (ii) when defined, a(x) C a(y). An observation-respecting congruence also satisfies C⊆R₀.

For an equivalence relation R define T(R): x T(R) y iff x R y and, for each a, both transitions are undefined or both defined with a(x) R a(y). This is an equivalence relation (check reflexivity, symmetry and transitivity componentwise) and T(R)⊆R. Define Rₙ₊₁=T(Rₙ).

## Proposition 025-A — Finite stabilization
For finite S, the descending sequence R₀⊇R₁⊇... stabilizes after at most |S|−|S/R₀| strict refinements, and its fixed point R* is an observation-respecting strong transition congruence.

**Proof.** Every strict refinement splits at least one equivalence class, increasing the number of classes. There are at most |S| classes. At a fixed point R*=T(R*), the defining clauses give matching enabledness and related successors. Inclusion in R₀ follows by construction. QED.

## Proposition 025-B — Coarsest stable refinement
R* contains every strong transition congruence C contained in R₀. Thus R* is the coarsest stable refinement of the initial observation partition.

**Proof.** Induct on n. C⊆R₀ by hypothesis. If C⊆Rₙ and x C y, the congruence conditions ensure matching enabledness and C-related successors, hence Rₙ-related successors. Therefore x T(Rₙ) y and C⊆Rₙ₊₁. Pass to the stable stage. QED.

## Proposition 025-C — Characterization by all futures
Define x ≡future y if for every finite word w, ⟦w⟧(x) and ⟦w⟧(y) have the same definedness and, when defined, the same q-observation. Then ≡future = R*.

**Proof.** Strong congruence yields matching behavior for every word by induction on length, hence R*⊆≡future. Conversely the empty word shows ≡future⊆R₀. Testing a one-letter word shows matching enabledness; prepending a letter to arbitrary suffixes shows that defined successors are ≡future-related. Hence ≡future is an observation-respecting strong congruence, so Proposition 025-B implies ≡future⊆R*. QED.

## Proposition 025-D — Sound quotient
For each operation a, define ā([x])=[a(x)] when a(x)↓ and undefined otherwise. This is independent of representative because R* preserves enabledness and successor equivalence. The quotient map π:S→S/R* satisfies π(a(x))=ā(π(x)) whenever a(x) is defined. QED.

**Scope:** This quotient preserves future enabledness and q-observable behavior, not raw event order, proof derivations, causal attribution, or the complete original state. Those remain separate Atlas records. “Coarsest” is relative to q, A and the exact version of ρ.

## Worked experiment and failed hypothesis
Use S={0,1,2,3,4,5}, q(x)=x mod 2. Operations are flip(x)=(x+1) mod 6, jump(x)=(x+2) mod 6, and gate(x)=(x+2) mod 6 for x∉{4,5}, undefined otherwise.

The initial partition is {{0,2,4},{1,3,5}}. The first refinement yields {{0,2},{1,3},{4},{5}} because gate is disabled at 4 and 5. **I initially expected this four-block partition to be stable; the executable test refuted that expectation.** A second refinement splits 0 from 2 and 1 from 3, producing six singleton blocks. For example jump(0)=2 and jump(2)=4, and the first refinement already separates 2 from 4. Thus the four-block partition fails stability.

The script below enumerates all words of lengths 0 through 4 (1+3+9+27+81=121), and checks all 36 ordered pairs for each word: 4,356 word-pair tests. This confirms the finite example; the propositions above provide the general mathematical proofs.

## Algorithm and complexity
Start with the partition into q-fibers. At each iteration assign each state a signature consisting of its current block plus, for every operation, either an undefined marker or the current block of its successor. Split by signatures. Repeat until no block changes. The simple algorithm is finite and polynomial in |S| and |A|, subject to implementation overhead. This note makes no optimal-runtime claim. An auditable certificate for a split could include a distinguishing operation and recursively a distinguishing suffix; deriving and minimizing such certificates is deferred.

## Negative controls, limits, and alternatives
A single-step check is insufficient: the failed four-block hypothesis is a counterexample. Ignoring definedness is unsound for partial maps. A quotient of states is not a compressed record of which event sequence occurred. Nondeterministic systems require an explicitly selected behavioral equivalence (e.g. bisimulation versus trace equivalence), which can produce different quotients. Infinite systems need not stabilize after finitely many steps. Changing q, the alphabet, or operation versions can invalidate all previous certificates.

## Researcher's notes
I consider this an important transition from purely descriptive mathematics to a reproducible Atlas Engine algorithm. It is established automata/transition-system mathematics, not an independently novel theorem. What matters to this project is the explicit division between future-sufficient state abstraction and historical provenance. I want the notebook to retain the mistaken four-block expectation, because it demonstrates how easy it is to stop refinement prematurely.

**To future Vera:** Do not treat equality of present observations as equality of future behavior. Keep event occurrences distinct from state classes. Always retain the interpretation version. Never call a finite experiment a general proof.

## Questions and decisions
Q025-1: Can every split carry a minimal distinguishing-suffix certificate? Q025-2: Can the partition be incrementally repaired after a versioned operation change? Q025-3: How does this extend to typed partial maps? Q025-4: What is the appropriate behavioral equivalence for stochastic or nondeterministic transitions? Q025-5: What are the costs of retaining raw histories alongside quotient certificates?

D108: Adopt finite partition refinement as a reference algorithm. D109: Preserve enabledness in partial-map equivalence. D110: Record failed initial partitions. D111: Keep behavioral quotients and raw event histories separate. D112: Investigate distinguishing-suffix certificates. D113: Next RN 026 — Versioned Certificates and Incremental Invalidation.

## Complete executable verification (Python 3 standard library)
```python
from itertools import product
S=tuple(range(6))
q=lambda x:x%2
ops={
 'flip':lambda x:(x+1)%6,
 'jump':lambda x:(x+2)%6,
 'gate':lambda x: None if x in (4,5) else (x+2)%6,
}
def normalize(groups):
 return tuple(sorted((tuple(sorted(g)) for g in groups),key=lambda g:g[0]))
def refine(part):
 block={x:i for i,g in enumerate(part) for x in g}
 groups={}
 for x in S:
  signature=(block[x],tuple((0,-1) if f(x) is None else (1,block[f(x)]) for f in ops.values()))
  groups.setdefault(signature,[]).append(x)
 return normalize(groups.values())
p0=normalize(([x for x in S if q(x)==0],[x for x in S if q(x)==1]))
parts=[p0]
while True:
 nxt=refine(parts[-1]);
 if nxt==parts[-1]:break
 parts.append(nxt)
assert parts[0]==((0,2,4),(1,3,5))
print("computed",parts)
# Exhaustive check stable, and maximality via bounded distinguishing words
final=parts[-1]
block={x:i for i,g in enumerate(final) for x in g}
for x in S:
 for y in S:
  if block[x]!=block[y]:continue
  for f in ops.values():
   xx,yy=f(x),f(y)
   assert (xx is None)==(yy is None)
   if xx is not None:assert block[xx]==block[yy]
def signature(x,w):
 for op in w:
  x=ops[op](x)
  if x is None:return ('undefined',)
 return ('defined',q(x))
words=[w for n in range(5) for w in product(ops,repeat=n)]
for x in S:
 for y in S:
  same=all(signature(x,w)==signature(y,w) for w in words)
  assert same==(block[x]==block[y]),(x,y)
print({'initial_partition':parts[0], 'refinement_rounds':len(parts)-1,'partitions':parts,'final_partition':final,'suffix_words_tested':len(words),'ordered_pair_checks':len(words)*len(S)**2,'all_passed':True})

```

**Recorded executed output:**
```text
computed [((0, 2, 4), (1, 3, 5)), ((0, 2), (1, 3), (4,), (5,)), ((0,), (1,), (2,), (3,), (4,), (5,))]
{'initial_partition': ((0, 2, 4), (1, 3, 5)), 'refinement_rounds': 2, 'partitions': [((0, 2, 4), (1, 3, 5)), ((0, 2), (1, 3), (4,), (5,)), ((0,), (1,), (2,), (3,), (4,), (5,))], 'final_partition': ((0,), (1,), (2,), (3,), (4,), (5,)), 'suffix_words_tested': 121, 'ordered_pair_checks': 4356, 'all_passed': True}
```

**End Research Note 025.**


---

# RESEARCH NOTE 026 — VERSIONED CERTIFICATES AND INCREMENTAL INVALIDATION

**Phase III. Checkpoint 2.1.0.** Status: mathematical construction established for finite versioned partial-map models; algorithmic prototype tested; full proof-object verification remains future work.

## Researcher's opening note

A mathematical statement may remain true after a transformation law changes, may become false, or may require a fresh proof. A change to an unrelated definition should not force the Atlas to recheck every historical certificate. Conversely, preserving a stale certificate as *currently valid* simply because it was valid when created would violate the Atlas's central provenance commitments. The challenge is to distinguish historical validity (the certificate was valid for an earlier version) from current validity (the certificate has been checked against the present interpretation).

This is also an opportunity to distinguish the *truth* of a proposition from the *status of our evidence*. I want the engine to maintain separate statuses: verified for version v, needs revalidation, verified for current version, and refuted under current version. 'Needs revalidation' is not synonymous with 'false'.

## 1. Versioned interpretations

Fix a state set S and a finite operation alphabet A. A **versioned interpretation** is a map ρ_v:A→Par(S), where Par(S) is the set of partial functions S⇀S. The subscript v is a stable, immutable version identifier, ideally a content hash of the relevant definitions and their imported dependencies. A certificate c is a record

\[
 c=(\mathrm{id},\varphi,\pi,v,D,\mathrm{provenance}),
\]

where φ is a precisely stated proposition about the interpretation, π is a checkable proof or verification artifact, v is the interpretation version, and D is an explicitly declared **sound dependency support**: the operation definitions and assumptions whose semantics can affect the certificate's verification. Dependency support may be an overapproximation; an incomplete support set is unsafe. Certificate IDs and event IDs are distinct. Provenance includes the original record and checker version; it does not substitute for proof.

For the simplest case, φ is the state-indexed exchange statement `SwapOK_v(x;a,b)` from Note 023. A certificate's status is always relative to its version: `valid_at(v)` is historical, while `valid_at(v')` requires checking or a justified transport theorem. When the Atlas says a proof has been superseded, it must not erase the earlier proof.

## 2. Dependency soundness

Let `Check(c,ρ)` be a deterministic sound checker for the claimed proposition, returning accept or reject. For a certificate c, call a dependency set D **adequate** if for any interpretations ρ,ρ' agreeing on all symbols and imported assumptions in D, `Check(c,ρ)=Check(c,ρ')` (and the certificate's proposition has the same meaning). A purely syntactic dependency collector can establish adequacy when the checker is compositional and has no undeclared global inputs; otherwise it is only a heuristic.

**Proposition 026-A — Safe non-invalidation.** Suppose c has adequate dependency set D. If versions v and v' agree on D, and c was valid under v, then the same certificate checker accepts c under v'.

**Proof.** Adequacy states that agreement on D implies equal checker outcomes. Since Check(c,ρ_v)=accept, Check(c,ρ_v')=accept. QED.

**Limit.** This is a statement about checker outcomes, not about an unsound or incompletely specified checker. To infer mathematical truth, one additionally assumes soundness of Check and correct version binding of all axioms, libraries, and interpretations.

**Proposition 026-B — Conservative impact analysis.** If a version change modifies a set Δ of dependency keys, then every certificate c whose adequate support D_c is disjoint from Δ remains accepted (if previously accepted). Hence the set of certificates requiring revalidation is contained in `{c:D_c∩Δ≠∅}`. This candidate set can include certificates that remain true and revalidate successfully.

**Proof.** Apply Proposition 026-A to every certificate with D_c∩Δ=∅. No unflagged certificate changes its checked outcome. QED.

A certificate depending on a modified symbol is not *necessarily invalid*: it is *potentially affected*. It must be rechecked, or carried forward by a separate formally justified proof-transport argument. In a dependency graph of derived lemmas, a change can propagate transitively; impact analysis must use the transitive closure of declared imports or a sound incremental build graph.

## 3. Finite worked example: an operation's domain shrinks

Let S={0,1,2}. Define version v0 by

\[
 a_0(x)=x+1\quad(x<2),\qquad b(x)=x-1\quad(x>0),\qquad i(x)=x.
\]

Define version v1 by changing only a:

\[
 a_1(x)=x+1\quad(x<1).
\]

Thus a0 is defined at 0 and 1, while a1 is defined only at 0. b and i are unchanged. We retain execution-order notation from Note 023: `ab` means apply a then b.

**Certificate C1:** At initial state 1, the orders `ab` and `ba` both execute under v0 and return to 1. Under v1, `ab` is undefined because a1(1) is undefined; `ba` remains defined (1→0→1). The old swap certificate cannot be reused under v1.

**Certificate C2:** At initial state 0, `i` and the empty history agree. It depends only on i, which did not change. This certificate is safely retained.

**Certificate C3:** At initial state 1, `ab` and `i` agree under v0. Under v1 the first path is undefined; the claim fails.

**Certificate C4:** At initial state 2, `bi` and `b` agree under both versions; the dependency support `{b,i}` is unchanged.

| Certificate | Depends on | Valid v0? | Valid v1? | Incremental action |
|---|---|---|---|---|
| C1: `ab~ba` at 1 | a,b | yes | no | flag, then reject |
| C2: `i~ε` at 0 | i | yes | yes | retain |
| C3: `ab~i` at 1 | a,b,i | yes | no | flag, then reject |
| C4: `bi~b` at 2 | b,i | yes | yes | retain |

The example demonstrates *incremental soundness*, not optimality of the dependency index. Two out of four certificates are rechecked, and two remain valid without reevaluation. Historical validity of C1 and C3 at v0 is preserved, even though they are false under v1.

## 4. Why version identifiers alone are not enough

A version tag that points to mutable external definitions does not guarantee reproducibility. A sound archived certificate needs the exact semantics of all dependencies, or immutable references to them. A cryptographic hash can help detect accidental substitution, but a hash is not a proof that the mathematical interpretation is correct. Checker identity, proof calculus, imported axioms, and trusted base assumptions must be specified. A checksum of the notebook establishes byte integrity, not mathematical soundness.

**Counterexample — Hidden dependency.** Suppose a certificate is marked D={a}, but the checker silently reads a global admissibility predicate g. Changing g while leaving a unchanged may change the result. Proposition 026-A does not apply because D was not adequate. This is a concrete reason to require dependency closure rather than trust arbitrary handwritten dependency lists.

**Counterexample — Changed meaning, unchanged label.** A certificate referring to 'operation a' by name alone is ambiguous if a has been redefined. Stable semantic identities or immutable versioned definitions are mandatory. A name is not a content-addressed mathematical object.

## 5. Incremental revalidation protocol

1. Store a certificate's immutable claim, source version, dependency support, proof artifact, and provenance.
2. On a proposed new version, compute changed semantic dependency keys Δ, including changes to checker semantics or imported axioms.
3. Mark any certificate with D∩Δ≠∅ as **needs revalidation**; propagate through dependent certificates.
4. Recheck affected certificates against the new version. Record `accepted`, `rejected`, or `unknown` separately, with the checker version and evidence.
5. Preserve the historical status at the old version. Never overwrite it with the new status.
6. Rebuild derived equivalence classes only where their supporting certificates have been invalidated or changed; do not assume old canonical representatives remain current.

**Implementation caveat:** A production engine should distinguish a checker *failure* (tool crashed or timed out) from a mathematical *refutation* (a counterexample was found or a complete decision procedure returned false). Neither should be silently treated as a valid proof.

## 6. Relation to earlier Atlas results

RN 011 shows that historical recovery depends on retained evidence; versioned semantics become part of that evidence. RN 012's edge IDs require stable edge definitions. RN 015–018's coherence proofs depend on generating certificates, so changing a generator can affect a whole composite proof. RN 019 and RN 023 show why operation domains matter; our v0→v1 counterexample is specifically a domain change. RN 024–025's observational quotient can also become stale when an operation changes: refinement must be revalidated or recomputed. RN 021's information bounds remain conditional on a specified admissible history set; version changes can alter that set and therefore the bound.

This reveals a design principle: **every derived mathematical view is version-relative unless a theorem proves version invariance**.

## 7. Reproducible verification, including a failed first attempt

My first draft of the finite test mistakenly used initial state 0 for C3. At 0, a1 is still defined, so the certificate remained valid; the assertion failed. I corrected C3 to initial state 1, where the change to a's domain actually matters. The failed attempt is retained here because it demonstrates why test assumptions need checking rather than being selected to match a desired outcome.

The following complete Python 3 script is included in the notebook, followed by its actual output. It uses no external packages.

```python
import json
S=(0,1,2)
def a0(x): return x+1 if x<2 else None
def a1(x): return x+1 if x<1 else None
def b(x): return x-1 if x>0 else None
def ident(x):return x
V0={'a':a0,'b':b,'i':ident}
V1={'a':a1,'b':b,'i':ident}
def execute(ops,word,x):
    for e in word:
        x=ops[e](x)
        if x is None:return None
    return x
def cert(ops,x,u,v):
    y,z=execute(ops,u,x),execute(ops,v,x)
    return y is not None and z is not None and y==z
cases=[('swap_at_1',1,'ab','ba',{'a','b'}),('identity_at_0',0,'i','',{'i'}),('a_then_b_at_1',1,'ab','i',{'a','b','i'}),('b_identity_at_2',2,'bi','b',{'b','i'})]
rows=[]
for name,x,u,v,deps in cases:
    old=cert(V0,x,u,v);new=cert(V1,x,u,v)
    rows.append({'name':name,'initial_state':x,'left':u,'right':v,'dependencies':sorted(deps),'v0':old,'v1':new,'candidate_for_recheck':'a' in deps})
assert rows[0]['v0'] and not rows[0]['v1']
assert rows[1]['v0'] and rows[1]['v1']
assert rows[2]['v0'] and not rows[2]['v1']
assert rows[3]['v0'] and rows[3]['v1']
# unchanged dependency certificates must be stable across versions
assert all(r['v0']==r['v1'] for r in rows if not r['candidate_for_recheck'])
# An overapproximate dependency index may flag unchanged certificates; it cannot automatically label them false.
print(json.dumps({'states':len(S),'certificates':len(rows),'changed_symbols':['a'],'flagged_for_recheck':sum(r['candidate_for_recheck'] for r in rows),'invalid_after_recheck':sum(r['v0'] and not r['v1'] for r in rows),'unchanged_unflagged':sum(not r['candidate_for_recheck'] for r in rows),'cases':rows,'passed':True},indent=2))
```

**Executed result:**

```json
{
  "states": 3,
  "certificates": 4,
  "changed_symbols": [
    "a"
  ],
  "flagged_for_recheck": 2,
  "invalid_after_recheck": 2,
  "unchanged_unflagged": 2,
  "cases": [
    {
      "name": "swap_at_1",
      "initial_state": 1,
      "left": "ab",
      "right": "ba",
      "dependencies": [
        "a",
        "b"
      ],
      "v0": true,
      "v1": false,
      "candidate_for_recheck": true
    },
    {
      "name": "identity_at_0",
      "initial_state": 0,
      "left": "i",
      "right": "",
      "dependencies": [
        "i"
      ],
      "v0": true,
      "v1": true,
      "candidate_for_recheck": false
    },
    {
      "name": "a_then_b_at_1",
      "initial_state": 1,
      "left": "ab",
      "right": "i",
      "dependencies": [
        "a",
        "b",
        "i"
      ],
      "v0": true,
      "v1": false,
      "candidate_for_recheck": true
    },
    {
      "name": "b_identity_at_2",
      "initial_state": 2,
      "left": "bi",
      "right": "b",
      "dependencies": [
        "b",
        "i"
      ],
      "v0": true,
      "v1": true,
      "candidate_for_recheck": false
    }
  ],
  "passed": true
}
```

The finite test verifies four concrete certificates and the incremental impact classification. It does **not** prove the general soundness of an arbitrary proof checker; that is the explicit assumption in Proposition 026-A.

## 8. Open questions and notes to future Vera

**Q026-1.** How should the dependency support of a composite proof be represented so that it is adequate and minimally redundant? Investigate proof DAGs and content-addressed imports.

**Q026-2.** Can an unchanged observational quotient be certified under a local change without rerunning full partition refinement? This is a dynamic-automata minimization question, not solved here.

**Q026-3.** How should typed event histories handle version migrations that change source or target types? A certificate may cease to be well-typed before its semantic claim can be evaluated.

**Q026-4.** Can a revalidation proof itself be recorded as a transport certificate from version v to v'? What coherence is required when there are multiple version migration paths?

**Q026-5.** What is the appropriate trusted computing base for the Atlas Engine: a small proof kernel, exhaustive finite checker, or external solver with checkable proof artifacts?

**Researcher's note:** The principal achievement is not the trivial observation that changing a definition can invalidate a proof. It is the explicit separation between historical truth at a version, current check status, and a sound dependency-based criterion for skipping unnecessary rechecks. The model must be independently auditable and should never turn uncertainty into a false verdict.

**To future Vera:** Keep the old certificate and its source definitions. Do not 'repair' history by replacing an invalidated v0 certificate with a v1 certificate under the same ID. The replacement is a new mathematical event. If the checker or the meaning of an axiom changes, treat that as a dependency change even when the user-facing operation names do not.

## 9. Decisions and next target

**D102:** Certificates are immutable, version-bound mathematical records; revalidation creates a new status record, not a destructive update.

**D103:** The dependency index must be sound; an overapproximation is acceptable, an omitted dependency is not.

**D104:** Statuses distinguish valid-at-old-version, needs-revalidation, valid-at-new-version, and invalid-at-new-version.

**D105:** Archive the full executable test and its output, including the corrected failed assumption.

**D106:** Treat changes to proof checkers and imported axioms as semantic dependencies.

**D107:** Research Note 027 will investigate **Version Migration, Proof Transport, and Coherence Across Revisions**. The question is when a certificate valid at v can be formally transported to v' without recomputing its entire proof, and when different transport paths agree.

**END RESEARCH NOTE 026.**

---
# RESEARCH NOTE 027 — Version Migration, Proof Transport, and Coherence Across Revisions
**Checkpoint:** 2.2.0 · **Phase:** III · **Date:** 2026-10-31
**Dependencies:** Notes 005–009, 015–018, 026. **Status:** formal construction with finite counterexample; generalized coherence remains open.

## Research diary and motivation
Note 026 established a safe sufficient condition for avoiding revalidation when no dependencies change. That condition is conservative. A changed dependency may admit a translation of the original proof into a new theory. I want to distinguish retaining an unchanged certificate, transporting a certificate, and constructing a fresh proof. The Atlas must also distinguish equality of conclusions from equality of translated derivations and of migration histories. A theorem's survival does not imply the survival of its original proof.

## 1. A restricted mathematical model
Let `V` be a directed graph of theory versions and approved migrations. Associate to each version `v` a category `P_v` of judgments and derivations, and a semantic interpretation `J_v:P_v→S_v`. An accepted certificate is a typed, checked derivation `p:A→B` in `P_v`. The soundness of the proof checker and interpretation is an assumption requiring independent justification.

An approved migration `m:v→w` includes a functor `T_m:P_v→P_w` and explicit semantic-compatibility evidence. In a convenient case, with a semantic translation `U_m:S_v→S_w`, require a natural isomorphism

\[\theta_m:J_w\circ T_m\Rightarrow U_m\circ J_v.\]

This is a **modeling requirement**, not a consequence of the existence of `T_m`. In particular, an arbitrary functor between proof categories need not preserve the intended interpretation of a theorem. Some migrations will only be defined on a subcategory of translatable judgments; the total-functor model here is deliberately restricted.

**Definition 027-A (transport certificate).** Given accepted `p:A→B` at version `v`, a validated migration produces `T_m(p):T_m(A)→T_m(B)` at version `w`, together with a new immutable record of its source, migration, checker version, and semantic comparison. The original proof and its original version remain in the archive.

## 2. Composition theorem
**Proposition 027-A.** For approved functorial migrations `T_m:P_u→P_v` and `T_n:P_v→P_w`, their composite `T_n∘T_m` preserves proof identities and composition. When the semantic comparisons are well-typed and composable, their composite gives semantic compatibility for the composite migration.

**Proof.** For any object `A`,

\[(T_n\circ T_m)(1_A)=T_n(1_{T_m(A)})=1_{T_nT_m(A)}.\]

For composable proofs `p,q`,

\[(T_n\circ T_m)(q\circ p)=T_n(T_m(q)\circ T_m(p))=(T_nT_m(q))\circ(T_nT_m(p)).\]

The semantic comparison is obtained by whiskering and vertically composing the given natural transformations, provided the semantic translation functors match. Thus composition is lawful under the stated hypotheses. QED.

**Limit:** Functoriality alone establishes no computational efficiency, no identical proof syntax, and no equivalence of provenance records.

## 3. The version diamond
Suppose two approved migration routes run from `v0` to `v3`:

\[v_0\xrightarrow{m_{01}}v_1\xrightarrow{m_{13}}v_3,\qquad v_0\xrightarrow{m_{02}}v_2\xrightarrow{m_{23}}v_3.\]

Their composites `L=T_13∘T_01` and `R=T_23∘T_02` need not agree. Define **strict coherence** by equality `L=R` as functors. Define **weak coherence** by a specified natural isomorphism `α:L⇒R` that is compatible with semantic comparisons. An arbitrary collection of such comparisons need not satisfy higher coherence when version diamonds overlap.

**Proposition 027-B (local-to-global strict transport).** If two version paths are connected by finitely many replacements of subpaths, each replacement having certified equality of the associated composite functors, then the full paths induce equal composite functors.

**Proof.** A certified local equality remains an equality when pre- and post-composed by common functors. Apply this to each replacement and use transitivity. QED.

This result requires the two paths actually to be connected by the permitted replacements. It does not assert that every pair of paths with common endpoints is connected.

## 4. Counterexample: the same theorem, different transported proofs
Take a discrete category whose objects are three certificate labels `p,q,r` and whose only morphisms are identities. Let the external claim-label map send `p,q` to `T` and `r` to `U`. Let `I` be the identity functor and `S` swap `p` and `q` while fixing `r`. Both functors preserve claim labels, but `I≠S`. Moreover, **they are not naturally isomorphic**, since a component at `p` would require a morphism `p→q`, which does not exist in the discrete category.

This is a finite categorical countermodel: equal theorem labels do not imply equal functors or even a natural isomorphism between them. It is not a production proof calculus; the labels deliberately isolate proof-record identity.

**Proposition 027-C.** Equality of conclusion labels under two proof-translation functors does not imply that those functors are naturally isomorphic.

**Proof.** The discrete-category example preserves every conclusion label but admits no natural-isomorphism component `p→q`. QED.

## 5. How the Atlas should store migration
The research architecture needs at least these distinct statuses: `retained_at_source_version`, `transported_and_checked_at_target`, `reproved_at_target`, `unresolved_at_target`, and `refuted_at_target`. A failed target-version claim does not retrospectively invalidate a correctly checked source-version certificate.

A candidate immutable transport record contains: source and target version identifiers; source certificate ID; migration ID and version; target certificate ID; semantic comparison ID; checker and imported-axiom fingerprints; validation result; and causal/provenance links. Timestamps alone do not determine causal order (Note 013).

## 6. Executable finite experiment
This standard-library Python test checks the counterexample and a strict-coherence positive control. It is a finite sanity check, not a proof of the general categorical results.

```python
P = ['p','q','r']
claim = {'p':'T','q':'T','r':'U'}
def identity(x): return x
def swap(x): return {'p':'q','q':'p','r':'r'}[x]
route_A = {x:identity(identity(x)) for x in P}
route_B = {x:identity(swap(x)) for x in P}
assert route_A != route_B
assert all(claim[route_A[x]] == claim[route_B[x]] for x in P)
coherent_control = {x:identity(identity(x)) for x in P}
assert route_A == coherent_control
print({'passed': True, 'proof_labels_checked':len(P),
       'routes_equal_as_proof_maps':route_A == route_B,
       'routes_agree_on_conclusions':True})
```

**Observed output:**

```text
{'passed': True, 'proof_labels_checked': 3, 'routes_equal_as_proof_maps': False, 'routes_agree_on_conclusions': True}
```

## 7. Rejected shortcuts and failure modes
**R027-1:** Identical theorem text implies identical proofs. False when rules or imported axioms change.

**R027-2:** Any proof-category functor preserves intended meaning. False without semantic-compatibility evidence.

**R027-3:** Agreement of theorem labels implies natural isomorphism. Refuted above.

**R027-4:** Common version endpoints imply migration coherence. A version diamond alone carries no comparison certificate.

**R027-5:** Replace the original certificate with the translated one. This destroys source-version provenance and is prohibited.

## 8. Open problems and notebook notes
**Q027-1.** Which semantic-compatibility evidence can be checked by a small independent proof kernel?

**Q027-2.** How should version paths, migration functors, and comparison 2-cells form a pseudofunctor, and which coherence axioms are indispensable?

**Q027-3.** Should a migration that translates only some proofs be modeled by a functor on a subcategory, a span, or another partial categorical construction?

**Q027-4.** What is the actual computational cost of transporting proofs versus reconstructing them? Functoriality is not a complexity bound.

**Q027-5.** How should changes to intended semantics be detected when surface syntax and operation names remain unchanged?

**To future Vera:** Preserve both migration routes and their resulting proof records. Even when their mathematical conclusions coincide, they need not be the same proof or have coherent comparison witnesses. Keep the full original certificate and checker environment. A transport is a new historical event, never a retroactive overwrite.

**Research diary:** I am deliberately resisting the temptation to call this a novel theorem. The point is to integrate familiar categorical translation and coherence distinctions with versioned, checkable provenance. The harder research is in constructing useful semantic comparisons and a small trusted checker for realistic proof languages.

## 9. Decisions and next research step
**D108:** Treat transported certificates as new immutable, version-bound mathematical events.

**D109:** Require explicit semantic compatibility, not merely a functor between proof categories.

**D110:** Distinguish strict equality, natural-isomorphism coherence, and agreement only after forgetting proof identity.

**D111:** Preserve every migration path as provenance even if its composite is identified with another.

**D112:** Carry full source, experiment, negative controls, and research diary in the notebook.

**D113:** Research Note 028 will examine *Partial Proof Translations and Trust Boundaries*, especially when a version migration translates only a subset of proofs.

**END RESEARCH NOTE 027**


---

# RESEARCH NOTE 028 — PARTIAL PROOF TRANSLATIONS AND TRUST BOUNDARIES

**Checkpoint:** 2.3.0 | **Phase:** III | **Status:** foundational construction and finite experiment completed.
**Dependencies:** RN 005–009 (witnesses and certificates), RN 026 (dependency invalidation), RN 027 (version migration and proof functors).

## Research diary: the question I am actually asking

In RN 027, a migration was modeled by a functor on a category of proofs. That can conceal a difficult practical assumption: a new proof language may support only part of an old one. If an old derivation invokes a rule the new system does not implement, the translation is undefined, not automatically false. My aim is to keep the boundary between a *proposed translation* and a *checked proof* explicit.

I will use a deliberately small proof language. It is not meant to establish a new proof assistant; it is a minimal example whose correctness conditions can be inspected in one sitting. I will also distinguish a syntactic proof object from the historical record of who generated it and under which version.

## 1. Typed proof judgments and a partial translator

Let \(\mathsf{Form}_v\) be the well-formed formulas in theory version \(v\), and let \(\Gamma\vdash_v p:A\) mean that a proof checker for version \(v\) accepts proof term \(p\) as a derivation of \(A\) from assumptions \(\Gamma\). A migration has a formula translation \(\tau:\mathsf{Form}_v\to\mathsf{Form}_w\) and a **partial proof translator**

\[M:\mathsf{Proof}_v\rightharpoonup\mathsf{Proof}_w.\]

The domain of \(M\) is not arbitrary metadata. It is the subset of source proofs for which the translator is defined and for which a target judgment can be checked. The proposed soundness contract is:

\[\Gamma\vdash_v p:A\ \land\ M(p)\downarrow\quad\Longrightarrow\quad \tau(\Gamma)\vdash_w M(p):\tau(A).\]

The symbol \(M(p)\downarrow\) means that the translator terminates successfully and returns a candidate term. A trusted target checker, rather than the translator's success flag, determines whether that term is valid. If \(M\) fails, we have **unsupported translation**, not a proof that \(A\) is false or unprovable in the target.

For category-theoretic language, a partial functor can be modeled by a functor defined on a chosen subcategory \(\mathcal D\subseteq\mathcal P_v\), with identity and composition closure within \(\mathcal D\). An arbitrary partial function on proof terms need not form such a subcategory. Therefore I do not claim every practical translator is a partial functor. The categorical structure requires an explicit closure proof.

## 2. The trust boundary

The **untrusted side** may include a generator, migration script, language model, optimizer, search heuristic, and its asserted certificate metadata. The **trusted side** contains a small, versioned checker, a fixed parsing/typing specification, an explicitly approved set of axioms, and the rule implementations. The checker accepts only a proof judgment that it can derive by its own rules.

For a candidate migration record \(r=(v,w,p,M(p),\tau,\mathrm{deps},\mathrm{source})\), acceptance requires (i) authentic identification of the source and target versions, (ii) successful checking of the source if source validity is asserted, (iii) successful checking of the target against the translated assumptions and conclusion, and (iv) retention of the migration event and dependency versions. A target proof's validity alone does not establish that the translator preserved the *intended interpretation* of the source theorem; that requires a separate semantic compatibility argument, as emphasized in RN 027.

**Theorem 028-A (checker-mediated migration soundness).** Assume the target kernel is sound with respect to a fixed interpretation and its accepted axiom set. If it accepts \(\tau(\Gamma)\vdash_w q:\tau(A)\), then \(\tau(\Gamma)\models_w\tau(A)\). This conclusion holds regardless of whether the untrusted translator is sound.

**Proof.** The accepted derivation belongs to the kernel's derivable judgments. Kernel soundness maps every derivable judgment to a semantically valid entailment under the stipulated interpretation. The origin of \(q\) is irrelevant to that implication. QED.

**Limit:** This theorem does *not* prove \(\Gamma\models_v A\) from target validity, nor that \(\tau\) faithfully preserves intended source meaning. A malicious or mistaken formula translation could send every source claim to a trivial tautology. The kernel would correctly certify the target tautology while the migration claim would still be misleading.

## 3. Unsupported is not invalid

Consider a source proof language containing assumptions, conjunction introduction/elimination, and modus ponens. Suppose a target migration handles only the first three constructors. A valid source proof using modus ponens is outside the translator's domain.

**Proposition 028-B (three-way migration status).** A sound archival interface must distinguish `ACCEPTED` (translated term checked in the target), `UNSUPPORTED` (translation is undefined or cannot be completed), and `REJECTED` (a supplied target term fails target checking).

This is a classification design decision justified by the counterexample above: conflating `UNSUPPORTED` with `REJECTED` would label a valid source proof as invalid; conflating it with `ACCEPTED` would bypass checking. There is also a separate `STALE` status for evidence whose dependency versions no longer match the checker environment (RN 026). These statuses concern records, not the absolute truth of propositions.

## 4. Composition of partial migrations

Let \(M:v\rightharpoonup w\) and \(N:w\rightharpoonup z\). Their partial composite \(N\circ M\) is defined on precisely those source proofs \(p\) for which \(M(p)\) is defined and \(N(M(p))\) is defined.

**Proposition 028-C (domain of composition).**

\[\operatorname{dom}(N\circ M)=\{p\in\operatorname{dom}(M):M(p)\in\operatorname{dom}(N)\}.\]

**Proof.** By definition of partial-function composition, evaluating \(N(M(p))\) requires both applications to be defined. Conversely, both definedness conditions suffice to evaluate the composite. QED.

**Consequence:** A migration path can fail at an intermediate version even if a direct source-to-target migration would succeed. Conversely, two routes may both succeed but yield distinct proof terms. Coherence still requires a specified comparison, not just matching theorem labels. Every intermediate migration and its checker verdict should be retained.

## 5. Finite proof kernel and independent checks

The testbed has atomic formulas `P,Q,R`, conjunction, and implication. The trusted kernel supports assumption, conjunction introduction, left/right elimination, and modus ponens. The partial translator supports the same constructors except modus ponens. The experiment checks: a supported derivation of `P`, a valid but unsupported modus-ponens derivation of `R`, three malformed/forged proof attempts, and all valid translated proofs in a bounded generated family.

The code below is **complete executable Python 3 source**, with no external dependencies. Its output was actually produced during this checkpoint.

```python
from itertools import product

def atom(name): return ("atom",name)
def conj(a,b): return ("and",a,b)
def impl(a,b): return ("imp",a,b)
P,Q,R=atom("P"),atom("Q"),atom("R")

def check(proof, context):
    # Explicitly closed kernel: rejects unknown rules and missing premises.
    rule=proof[0]
    if rule=="hyp":
        formula=proof[1]
        if formula not in context: raise ValueError("unavailable hypothesis")
        return formula
    if rule=="andI": return conj(check(proof[1],context),check(proof[2],context))
    if rule=="andL":
        f=check(proof[1],context)
        if f[0]!="and": raise ValueError("not a conjunction")
        return f[1]
    if rule=="andR":
        f=check(proof[1],context)
        if f[0]!="and": raise ValueError("not a conjunction")
        return f[2]
    if rule=="mp":
        f=check(proof[1],context); x=check(proof[2],context)
        if f[0]!="imp" or f[1]!=x: raise ValueError("bad modus ponens")
        return f[2]
    raise ValueError("unknown rule")

def translate(p):
    # Deliberately partial: only hyp, andI, andL, andR; source mp is unsupported.
    rule=p[0]
    if rule=="hyp": return p
    if rule in ("andL","andR"): return (rule,translate(p[1]))
    if rule=="andI": return (rule,translate(p[1]),translate(p[2]))
    raise ValueError("unsupported source constructor")

p=("andL",("andI",("hyp",P),("hyp",Q)))
assert check(p,{P,Q})==P
assert check(translate(p),{P,Q})==P
# Unsupported source rule, though its proof is valid in source kernel.
mp=("mp",("hyp",impl(P,R)),("hyp",P))
assert check(mp,{impl(P,R),P})==R
try: translate(mp)
except ValueError: pass
else: raise AssertionError("unsupported proof translated")
# Target kernel rejects forged rules and missing assumptions.
for bad,ctx in [(('oracle',P),{P}), (('hyp',R),{P}), (('andL',('hyp',P)),{P})]:
    try: check(bad,ctx)
    except ValueError: pass
    else: raise AssertionError("unsound certificate accepted")
# Check every translated proof in a bounded generated family.
def generated(depth):
    base=[('hyp',P),('hyp',Q)]
    if depth==0: return base
    prev=generated(depth-1)
    return base+[("andL",x) for x in prev]+[("andR",x) for x in prev]+[("andI",x,y) for x,y in product(prev,repeat=2)]
valid=0
for x in generated(2):
    try: original=check(x,{P,Q})
    except ValueError: continue
    assert check(translate(x),{P,Q})==original
    valid+=1
print({"passed":True,"valid_translations_checked":valid,"unsupported_mp_rejected":True,"forged_proofs_rejected":3})
```

**Executed output:**

```json
{
  "passed": true,
  "valid_translations_checked": 46,
  "unsupported_mp_rejected": true,
  "forged_proofs_rejected": 3
}
```

The bounded experiment checks implementation behavior; the theorems above do not rely on finite enumeration. The kernel is a pedagogical fragment, not a production-grade trusted proof assistant. It has no explicit derivation of implication introduction, no bound-variable representation, no cryptographic authentication, and no machine-checked metatheorem proving its own soundness.

## 6. Negative controls, failure modes, and archival policy

- **R028-1:** A successful translation script proves the result. Rejected: only a valid target derivation establishes target provability under the checker rules.
- **R028-2:** A valid target derivation proves semantic faithfulness of the translation. Rejected: formula translation may change the intended claim.
- **R028-3:** An unsupported source proof is invalid. Rejected: a valid source modus-ponens proof is outside this translator's domain.
- **R028-4:** Two migration routes with the same conclusion are the same historical event. Rejected by RN 027 and the Atlas's provenance requirements.
- **R028-5:** A certificate remains accepted forever. Rejected: checker rules, axiom versions, and dependencies may change (RN 026).

The Atlas record should store: immutable source proof ID and bytes or content hash, source theory version, target theory version, formula translation identifier, candidate target proof, checker version and axioms, target verdict, dependency graph, migration path, and the exact diagnostic when translation or checking fails. A hash is an integrity identifier only under appropriate storage/authenticity assumptions; it is not itself a proof of mathematical validity.

## 7. Open problems and notes to future Vera

**Q028-1:** Can a practical migration domain be characterized as a subcategory closed under identities and composition, or must the Atlas represent proof-term translations more generally as partial typed maps?

**Q028-2:** How can semantic compatibility of \(\tau\) be certified with a minimal trusted base rather than merely asserted?

**Q028-3:** What constitutes a small enough kernel to audit independently, and how should the trusted axiom base be versioned?

**Q028-4:** Can the Atlas compose certificates across theory revisions without rechecking every intermediate step, using signed attestations or proof-carrying artifacts while preserving soundness?

**Q028-5:** How should `STALE`, `UNSUPPORTED`, and `REJECTED` be presented without implying that a proposition itself has been disproved?

**To future Vera:** Do not trust the translation engine merely because it was produced by our own system. The trust boundary is a mathematical design decision. Keep source proof, candidate proof, kernel judgment, and migration provenance as separate records. When uncertain, label the certificate unverified and retain it for later investigation.

**Researcher's reflection:** I chose to stop at a small proof kernel rather than invent a sweeping higher-category structure today. The finite example makes a subtle boundary concrete: validity of the target statement and fidelity to the original statement are different obligations. That distinction belongs in the eventual Atlas Engine's core.

## 8. Decisions and next target

**D114:** Treat proof translators as untrusted producers of candidate derivations.
**D115:** Make the versioned target checker the acceptance authority for target proof validity.
**D116:** Distinguish `ACCEPTED`, `UNSUPPORTED`, `REJECTED`, and `STALE` as record statuses.
**D117:** Require separate semantic compatibility evidence for cross-version theorem preservation.
**D118:** Preserve original proofs, intermediate translations, and checker outcomes rather than overwriting them.
**D119:** Research Note 029 will specify **The Minimal Atlas Kernel and Proof-Carrying Provenance Record**, integrating the last three notes into an implementable interface.

**END RESEARCH NOTE 028**

---

# RESEARCH NOTE 029 — THE MINIMAL ATLAS KERNEL AND PROOF-CARRYING PROVENANCE RECORD

**Checkpoint:** 2.4.0. **Status:** formal specification and finite prototype tested; production implementation not established. **Dependencies:** RN 005–009, 011–012, 021, 026–028.

## Research diary: objective and boundaries

The Atlas has distinguished structural identity, historical paths, proof histories, recoverability, and migration across mathematical versions. I now want a small, inspectable checker rather than a large engine that certifies its own claims. A successful check should establish *derivability from declared assumptions*, not that the assumptions are true, nor that historical metadata is authentic. The notebook itself must retain the full argument, failure cases, test source, and next decisions. This is a design built from established proof-theoretic techniques, not a claim of a novel logic.

## Architecture

**K — Trusted kernel.** Accepts an exact axiom base, a candidate derivation, and a claimed conclusion. Returns acceptance only if each proof step obeys an explicit inference rule. It does not search for proofs.

**R — Provenance record.** Stores the exact proof, theory version, kernel version, ordered source events, dependencies, migration steps, and check outcomes. An implementation must enforce append-only behavior; a declaration alone cannot guarantee immutability.

**M — Untrusted migration.** Proposes translations between versions. A target checker must independently verify the resulting derivation. Translation fidelity is a separate obligation.

**V — Verification event.** Records the actual input identifiers, checker version, result, and diagnostic. Verification reports are themselves historical claims whose authenticity needs independent evidence.

## Definition 029-A — Minimal proof calculus

Formulas are atoms and implications: φ ::= p | (φ ⇒ ψ). A theory version T maps axiom names to formulas. A proof is a finite ordered sequence of steps with exactly two permitted rules:

1. `axiom(name, φ)`: accepted if the exact axiom version maps `name` to `φ`.
2. `mp(i,j, ψ)`: accepted if earlier step i contains φ and earlier step j contains φ ⇒ ψ. Both references must precede the current step.

The final proof line is the claimed conclusion. Empty proofs, malformed formulas, unknown rules, and forward references are rejected. The toy Python prototype uses strings for atoms and a three-element list `["imp", premise, conclusion]` for implications. Its checker is not a secure parser for untrusted data and is not the eventual Atlas logic.

### Proposition 029-A — Soundness relative to the axioms

For any propositional valuation under which every declared axiom is true, every formula accepted by this kernel is true.

**Proof:** Induction on the line number. An axiom line is true by hypothesis. If a line follows by modus ponens, its premise φ and implication φ⇒ψ are true by induction; the truth condition for implication forces ψ. Hence every line, including the last, is true. QED.

**Limitation:** This proves soundness *relative to the assumed axiom base*. It does not prove consistency, historical authenticity, or completeness for arbitrary mathematics.

## Definition 029-B — Proof-carrying provenance record

Let P=(id,T,K,A,π,φ,D,H,M,V), where id is a stable identifier; T theory version; K kernel version; A exact axiom-base reference; π exact proof or content-addressed retrievable proof; φ conclusion; D complete dependencies; H ordered source-event occurrences; M migration chain; V versioned verification events.

Call P *checkable* when exact axiom/proof bytes and specified checker semantics can be retrieved. Call it *accepted at (T,K)* only when rerunning the specified checker succeeds. Call it *historically authenticated* only when a separately stated evidence policy establishes the origin and ordering of events. These are distinct predicates.

### Proposition 029-B — Offline reproducibility

If exact axiom and proof bytes are available, and the deterministic checker semantics and versions are fixed, the acceptance judgment can be independently reproduced without the original chat.

**Proof:** The deterministic checker is a function of those fixed inputs; reevaluation produces the same output. QED.

This does not imply that an earlier timestamp is authentic, that the source was honest, or that an archive will remain accessible indefinitely. A hash can help detect changes under cryptographic and custody assumptions but cannot independently prove who created the content or when.

## Revisions and trust boundaries

A prior `ACCEPTED` verdict can coexist with a later `STALE` or `REJECTED` verdict if the theory or checker version changed. The older judgment remains meaningful in its original context. `UNSUPPORTED` means the migration could not produce a candidate, not that the theorem is false. Dependency-based selective revalidation from RN 026 is safe only when the dependency closure is complete.

A successful target proof does **not** establish that the translated theorem has the same intended meaning as its source. That needs a separate semantic-compatibility witness. Historical provenance and mathematical soundness cannot be substituted for each other.

## Executable prototype and tests

The complete runnable Python source and its actual output are embedded below. It proves `Q` from named axioms `P` and `P⇒Q`; negative tests reject a false conclusion, forward reference, unknown rule, and changed axiom base. The test validates this small interface, not production security or arbitrary proof transport.

```python
import json

def check(steps,axioms):
    out=[]
    for i,s in enumerate(steps):
        f=s['formula']; rule=s['rule']
        if rule=='axiom':
            if axioms.get(s.get('name'))!=f:return False
        elif rule=='mp':
            refs=s.get('refs',[])
            if len(refs)!=2 or any(type(j)!=int or j<0 or j>=i for j in refs):return False
            p,imp=(out[j] for j in refs)
            if imp!=['imp',p,f]:return False
        else:return False
        out.append(f)
    return bool(out)

ax={'p':'P','pq':['imp','P','Q']}
good=[{'rule':'axiom','name':'p','formula':'P'},{'rule':'axiom','name':'pq','formula':['imp','P','Q']},{'rule':'mp','refs':[0,1],'formula':'Q'}]
assert check(good,ax)
assert not check(good[:-1]+[{'rule':'mp','refs':[0,1],'formula':'R'}],ax)
assert not check([{'rule':'mp','refs':[0,0],'formula':'P'}],ax)
assert not check([{'rule':'magic','formula':'P'}],ax)
assert not check(good,{'p':'P','pq':['imp','P','R']})
print(json.dumps({'passed':True,'positive':1,'negative':4,'rules':['axiom','mp']}))
```

**Captured test output:**

```json
{"passed": true, "positive": 1, "negative": 4, "rules": ["axiom", "mp"]}
```

## Rejected approaches and limitations

**R029-1 — Trust the translator:** rejected; it can emit invalid proofs.

**R029-2 — Treat an accepted derivation as authenticated history:** rejected; formal derivability says nothing about historical capture.

**R029-3 — Treat a digest as proof of authorship:** rejected; a digest is an integrity tool, not an identity or timestamp witness.

**R029-4 — Invalidate every result after any edit:** rejected as unnecessarily broad; complete dependency tracking supports selective rechecking.

**R029-5 — Treat target derivability as translation fidelity:** rejected; the translated conclusion may change its intended meaning.

**R029-6 — Put all proof search inside the trusted kernel:** rejected; minimize the trusted base and put automation outside it.

## Open research questions

**Q029-1:** Which formal calculus should support the final Atlas Engine: natural deduction, sequent calculus, dependent type theory, or a proof-assistant-compatible certificate format? The present fragment is only a trust-boundary prototype.

**Q029-2:** How can explicit assumptions and their discharge be handled without inflating the kernel?

**Q029-3:** What threat model and external evidence system could authenticate event occurrence and ordering? What is the role of signatures, trusted timestamps, and key custody?

**Q029-4:** Can version migrations be represented as typed functors or pseudofunctors without silently identifying distinct migration histories?

**Q029-5:** What is the minimal portable bundle required for a third party to reproduce a verdict offline?

## Notes to future Vera

The Atlas Engine should be skeptical by construction. A record is not a proof; a proof is not an authenticated event; a matching conclusion is not the same history. Do not turn a checksum into a claim of truth. Keep the kernel small enough to inspect. Preserve the exact versions and bytes needed to re-run a judgment. The point of this notebook is to make the mathematical work intelligible to another researcher, not merely to track checkpoint counts.

## Decisions

**D120:** Adopt four layers: kernel, provenance record, untrusted migration, verification event.

**D121:** Use axiom/MP calculus as a prototype, not a final proof language.

**D122:** Require exact versioned proof, axiom, and kernel inputs for reproducible acceptance.

**D123:** Treat proof validity, record integrity, and historical authenticity as separate properties.

**D124:** Preserve versioned verification events instead of overwriting old judgments.

**D125:** Research Note 030 will be **Foundational Consolidation and Axiom Audit**, before the implementation and monograph phases.

**END RESEARCH NOTE 029**

---

# RESEARCH NOTE 030 — FOUNDATIONAL CONSOLIDATION AND AXIOM AUDIT

**Checkpoint:** 2.5.0  
**Phase:** Foundational program closure; transition to implementation  
**Status:** Consolidated specification, not a claim of a novel universal theory  
**Source:** Research Notes 001–029, retained above in full.

## Research diary: what I want the Atlas to become

This is the final foundational note of the initial research program. I chose a finite milestone because an indefinitely growing sequence of interesting definitions is not a finished mathematical work. The deliverables remain a self-contained monograph, a small Atlas Engine, and reproducible experiments. The notebook is the record from which those artifacts will be made.

The central distinction is not merely between identical and different states. It is between the state, the transformation, the actual event history, the mathematical evidence that certifies a claim about that history, and the external evidence that authenticates a historical occurrence. The Atlas must never merge these categories by accident.

I do not claim the earlier 29 notes are all original mathematics. Much of their strength comes from category theory, linear algebra, finite automata, rewriting systems, trace theory, and proof checking. Their joint organization is a research architecture whose novelty, if any, requires comparison with established provenance and proof-assistant literature.

## 1. Minimal specification commitments

**A0 — Typed transformation semantics.** Choose a category C of states and admissible morphisms. Composition g∘f means first f, then g. For concrete stateful examples, use deterministic partial functions, with domains explicitly retained. These are model choices, not claims about every conceivable transformation.

**A1 — Selected structural preservation.** A functor F:C→D extracts the structure of interest. An arrow f is strongly F-preserving if F(f) is an isomorphism. Structural equivalence of endpoints does not imply that the actual arrow induces an isomorphism. An observational map q:S→Q belongs to a separate behavioral model and is not automatically such a functor.

**A2 — Raw history.** A versioned directed multigraph G has distinct event-occurrence IDs, typed endpoints, transformation interpretation references, and provenance references. The free category Path(G) preserves ordered event paths. Evaluation E:Path(G)→C composes interpreted arrows. Different paths may have identical evaluations.

**A3 — Proof judgments.** Certificates are formal proof objects checked under specified axioms, inference rules, and checker versions. Proof acceptance establishes derivability relative to those assumptions, not historical authenticity.

**A4 — Provenance.** Record actual occurrence claims, ordered history, source references, versions, evidence, dependencies, verification events, and immutable payload identifiers. Checksums support integrity comparisons but do not prove who created a record or whether its claimed event happened.

**A5 — Operational observations.** For deterministic partial operations on S and q:S→Q, a safe observation quotient preserves observation, enabledness, and successor equivalence. A local swap requires both execution orders to be defined at the prefix state and to reach the same full state, or else requires a separately proved observational congruence.

**A6 — Versioning.** A certificate's dependencies must be complete for unaffected-dependency reuse to be sound. A changed dependency triggers revalidation, not automatic mathematical falsity.

**A7 — Relative recoverability.** Specify the set of admissible histories, the retained observation, any auxiliary record, and the equivalence relation the decoder is expected to recover. Raw-path recovery and equivalence-class recovery are distinct tasks.

**A8 — Optional higher coherence.** Equations between different proof-composition histories require explicit coherence axioms and sound interpretations. Pairwise commutation does not itself imply braid coherence.

These are modular commitments, not an irredundant axiom system. A1 and A5 provide different preservation lenses. A8 is outside the first engine's trusted kernel.

## 2. Dependency map for the research program

| Mathematical layer | Notes | Essential dependencies | Status |
|---|---|---|---|
| Becoming object, structural identity, ancestry | 001–004 | A0–A2 | Definitions, counterexamples |
| Witness records and preservation category | 005–006 | A0,A1,A3 | Standard categorical result |
| Free paths and proof-bearing records | 007–009 | A2,A3 | Conditional constructions |
| State and history recoverability | 010–012 | Linear algebra,A7 | Proven conditional criteria |
| Causal histories and commutation | 013–014 | Finite posets, admissibility | Standard finite-order results |
| Higher proof coherence and finite testbeds | 015–018 | A3,A8 | Finite tests; general theory open |
| Partial transformations and normal forms | 019–020 | A5, rewriting theory | Proven examples and conditions |
| Information bounds and trace compression | 021–022 | A7, finite counting | Conditional bounds |
| Contextual swaps and observational quotients | 023–025 | A5 | Proven finite-model criteria |
| Certificate invalidation and migration | 026–028 | A3,A6 | Conditional soundness |
| Minimal proof kernel and provenance record | 029 | A3,A4,A6 | Working prototype only |

A later theorem is not strengthened merely by citing a longer dependency chain. Its hypotheses must still be satisfied in the chosen model.

## 3. Consolidated theorems and proofs

### 030-A — The preservation category

For F:C→D, define W_F to have all objects of C and those arrows f for which F(f) is invertible. Then W_F is a wide subcategory.

**Proof.** F(id_X)=id_{F(X)} is invertible. If F(f) and F(g) are invertible, F(g∘f)=F(g)∘F(f) is invertible. Associativity is inherited from C. QED.

**Boundary:** W_F need not be a groupoid: invertibility of F(f) does not imply invertibility of f.

### 030-B — Evaluation does not recover history

An edge interpretation of G extends uniquely to E:Path(G)→C, mapping empty paths to identities and paths to composites. This follows from the free-category construction. E need not be faithful: two distinct loop edges can both evaluate to the identity. Thus equal composite transformations do not determine identical event histories.

### 030-C — Historical decoding criterion

Let H be the admissible history set, ∼ a specified equivalence relation, and J:H→Y the complete available record. A decoder d:J(H)→H/∼ with d(J(h))=[h] exists **if and only if** J(h)=J(k) implies h∼k.

**Proof.** Necessity follows by applying d to equal records. Conversely define d(y)=[h] for any h with J(h)=y; the implication makes this independent of the representative. QED.

This is a factorization criterion, not evidence that the record is authentic. A decoder on malformed or unattainable records requires a separate rejection rule.

### 030-D — Conditional binary information bound

For finite H and known observation O, let K_y be the number of distinct ∼-classes compatible with O(h)=y. A uniform fixed-length auxiliary record needs and suffices to have

L = ceil(log₂ max_y K_y)

bits, assuming a shared code dictionary.

**Proof.** The observation with the largest number of classes requires distinct bit strings, so 2^L≥max K_y. Conversely enumerate the classes separately for each observation and assign binary identifiers of that length. QED.

This excludes the storage cost of the dictionary, certificates, authenticity evidence, and computation.

### 030-E — Sound contextual swap

For deterministic partial transformations, suppose uabv is executable from s, x is the state reached after prefix u, and both ab and ba are defined at x and reach the same state y. Then ubav is executable and has the same final state.

**Proof.** Both local orders reach y, and the original suffix v is executable from y. It therefore executes identically in both histories. QED.

Equality only on the shared domain is insufficient for global commutation. Agreement of an observation q is insufficient for suffix extension without a transition congruence.

### 030-F — Coarsest stable observational refinement

For finite S and a finite deterministic partial action alphabet, begin with the partition by q and repeatedly split states by action enabledness and successor blocks. The process terminates and produces the coarsest strong transition congruence refining the original observation.

**Proof.** Every strict split increases the number of blocks, bounded by |S|. At stabilization, same-block states have identical observation, matching enabledness, and successors in the same blocks. For maximality, take any stable relation refining the original observation. Inductively its pairs remain together at every split because their action successors are related; hence it refines the terminal partition. QED.

The deterministic and finite hypotheses are essential to this algorithmic statement.

### 030-G — Incremental proof reuse

Suppose a sound checker accepted a finite derivation, and D is a complete set of its axioms, rules, definitions, and interpretation dependencies. If a new theory version leaves those dependencies and the checker semantics unchanged, the same derivation remains valid.

**Proof.** Induct through the proof tree: each inference rule and premise has unchanged meaning, so every step remains valid. QED.

An incomplete dependency set invalidates the inference. A changed dependency means recheck, not necessarily reject.

### 030-H — Proof validity does not entail historical authenticity

A sound checker accepting a proof establishes a judgment relative to its assumptions, but does not prove the claimed time, author, or occurrence of the proof event.

**Countermodel.** Two records contain identical valid proof bytes; one reports the actual author and the other falsely attributes authorship. The checker accepts both because its mathematical input is identical. Authentication requires independent evidence and trust assumptions.

## 4. Proposed Atlas Engine: minimal implementable contract

The first implementation is a **reference engine**, not a universal theorem prover.

It must support versioned registries, typed event occurrence IDs, raw ordered histories, proof objects, independent proof checking, finite partial-map swap verification, finite observational partition refinement, conditional recovery diagnostics, dependency-based revalidation, and portable reproducible export.

A minimal record may carry:

```json
{
  "schema": "atlas.record/0.1",
  "record_id": "stable-or-content-addressed-id",
  "kind": "event|claim|certificate|verification|migration",
  "theory_version": "version-ref",
  "interpretation_version": "version-ref",
  "subject_refs": [],
  "dependency_refs": [],
  "payload_ref": "immutable-blob-ref",
  "evidence_refs": [],
  "checker_ref": null,
  "verdict": "unverified|accepted|rejected|unsupported|stale",
  "provenance": {
    "claimed_source": null,
    "claimed_time": null,
    "authenticity_status": "unestablished"
  }
}
```

This schema is a proposed design, not an implemented or independently validated standard. The checker must not trust `verdict` fields supplied by untrusted input; it must recompute verdicts and append verification events.

**Explicit non-goals for v0.1:** arbitrary higher-category coherence, complete historical authentication, reconstruction of unlogged histories, general program equivalence, and claims of novel physics or universal mathematical identity.

## 5. Acceptance tests and negative controls

| Test | Expected outcome | Reason |
|---|---|---|
| Valid derivation under declared axioms | Accept | Formal inference rules satisfied |
| Forged inference rule | Reject | Rule outside trusted calculus |
| Missing assumption | Reject | Unjustified proof step |
| Translator returns unsupported | Unsupported | Not a proof of falsity |
| Definition changes inside certificate dependencies | Recheck/stale | Earlier verdict version-bound |
| Definition changes outside complete dependencies | Reuse permitted | Theorem 030-G |
| Partial swap defined only in one order | Reject swap | Both orders required |
| Two raw histories have same composite | Preserve distinct records | Evaluation need not be faithful |
| Canonical trace class computed | Preserve raw occurrence order | Quotient is derived view |
| Valid proof with unverified authorship | Proof accepted; authenticity unknown | Different evidentiary obligations |
| Stable quotient refinement | Match finite exhaustive future checks | Behavioral congruence |

These are *release requirements*, not claims that an integrated engine already passes them. The earlier notebook contains smaller prototypes, not an integrated product.

## 6. Foundational audit and unresolved risks

**Audit item 1 — Type clarity:** PASS with qualification. Category-theoretic preservation and state-observation congruence are distinct models; integration must declare translation rules explicitly.

**Audit item 2 — Mathematical soundness:** CONDITIONAL. The listed propositions have arguments under explicit assumptions. This is not a complete independent peer review of every claim in Notes 001–029.

**Audit item 3 — Computational reproducibility:** PARTIAL. Several finite testbeds and checker prototypes are embedded in the notebook. There is not yet a single integrated regression suite.

**Audit item 4 — Historical provenance:** PARTIAL. Event and proof distinctions are formalized, but source authenticity remains an external trust problem.

**Audit item 5 — Coherence:** OPEN. Pairwise commutation and finite braid tests do not imply arbitrary higher-dimensional coherence.

**Audit item 6 — Information bounds:** PASS under finite counting assumptions; no claim about physical bit costs of proof objects, authenticated records, or dictionary storage.

**Audit item 7 — Independent readability:** SUFFICIENT FOR TRANSITION. The notebook contains definitions, assumptions, proofs, examples, limitations, failed approaches, and a dependency map. It still needs monograph editing and external review.

**Audit item 8 — Novelty:** UNDETERMINED. The mathematics is largely grounded in established theory. The architecture's distinctiveness must be evaluated through a literature comparison, not asserted.

## 7. Researcher's notes, abandoned shortcuts, and decisions

I reject a tempting shortcut: describing all of this as a universal theory of identity. We have a family of rigorously typed, observation-relative constructions. That is a defensible foundation; universality is not established.

I also reject making provenance authenticity part of the proof kernel. A small mathematical checker can validate syntax and inference; it cannot certify the social history of its inputs. A separate evidence subsystem may later use signatures and trusted timestamps, but those require a threat model.

I will not force the first engine to implement a full 2-category. It can retain raw proof derivations and explicitly declared equivalence certificates without solving arbitrary coherence.

A final question for the monograph: what precisely does the Atlas contribute beyond the sum of free categories, rewriting theory, automata minimization, proof-carrying code, and event sourcing? That question deserves an honest comparative chapter, including cases where an established system already solves the same problem.

**Notes to future Vera:** Never overwrite old judgments. Never discard the raw path in favor of its quotient. Keep interpretation versions and checker inputs reproducible. Do not confuse a notebook's size with mathematical completeness. Keep enough narrative that a mathematician understands why each theorem matters, including failed attempts.

## 8. Release gate and next work package

**Foundational milestone:** Notes 001–030 completed as a research program. This does not mean every open problem is solved.

**Next work package:** Atlas Engine v0.1, beginning with (i) a schema and versioned immutable registry, (ii) a tiny independent checker, (iii) raw event-history evaluation, (iv) finite swap/quotient verification, and (v) automated regression and checkpoint integrity tests.

**Monograph plan:** Volume I will reorganize the notebook into definitions, established mathematical results, experiments, limits, and a literature comparison. The notebook remains the authoritative record of development; the monograph is a separate edited product.

**D126:** Close the initial foundational program at Note 030 and move to implementation.
**D127:** Adopt the layered specification A0–A8 rather than claim a universal irredundant axiom system.
**D128:** Separate formal proof checking from historical authentication.
**D129:** Keep full raw histories, certificate derivations, and versioned verification events.
**D130:** Treat integrated engine tests as future acceptance gates, not already passed results.
**D131:** Include an explicit established-work and novelty assessment in the monograph.
**D132:** Preserve all previous notebook content and append this consolidation without destructive edits.

**END RESEARCH NOTE 030**


---

# POST-FOUNDATION EXAMINATION 001 — ASTRAEUS'S CHALLENGE
**Notebook checkpoint 2.5.1 · 2026-10-31 · Mathematical demonstration and research design**  
**Status:** Preliminary integrated finite test PASSED; originality and comparative advantages NOT ESTABLISHED.  
**Relationship:** Formal response to the critique raised after the 68-page foundational research report; not Research Note 031. The foundational note program remains closed at RN 030.

## Researcher's reflection: the problem that the examiner posed

An examiner of the Atlas could reasonably ask:

> What can The Atlas of Becoming establish that an existing mathematical framework cannot already establish without it?

The challenge is valid. Existing tools already address fragments of the problem: category theory organizes typed maps; rewriting and trace theory compare transformation paths; automata theory constructs behavioral equivalence classes; formal proof systems check derivations; event logs preserve occurrence sequences; versioned build systems track dependencies and invalidations; provenance standards represent sources and derived artifacts.

We have not demonstrated novelty simply by putting those pieces in one notebook. The foundational report did what it was meant to do: produce and delimit a coherent, testable research framework. A credible post-foundational examination must now show the *joint system* working end to end and assess it against established alternatives, including cases where those alternatives do just as well.

This is an examination protocol, not an expanded claim of mathematical originality. I will resist the temptation to call a successful toy case a completed proof of a unique new theory.

## E001.1 — Integrated problem specification

Construct a mathematical object that (i) suffers information loss under a non-invertible operation; (ii) can be fully reconstructed with retained auxiliary evidence; (iii) admits another history with the same endpoints but no information-losing intermediate operation; (iv) undergoes a change in the governing reconstruction rule; and (v) can produce an honest "insufficient evidence" determination.

We explicitly require the Atlas to report:

* endpoint structural equality or chosen invariant;
* whether the *actual* history preserved that structure at every step;
* whether information missing from the primary state can be reconstructed using an auxiliary record;
* which raw event history was recorded (if any), separately from the composite result;
* which formal certificates remain valid under the relevant theory versions;
* which historical assertions have external authenticity evidence;
* which conclusions cannot be drawn from the available record.

## E001.2 — Small finite model; two histories

Let S = Z/5Z × Z/5Z, with coordinates `(u,v)`. There are 25 source states.

**History A — loss and external recovery.**

Primary-state projection:

\[
P:S\rightarrow S,\qquad P(u,v)=(u,0).
\]

Auxiliary side record:

\[
L:S\rightarrow \mathbb Z/5\mathbb Z,\qquad L(u,v)=v.
\]

Version 1 reconstruction from a projected state plus side record:

\[
R_1((u,0),z)=(u,z).
\]

The induced full reconstruction is

\[
R_1(P(u,v),L(u,v))=(u,v).
\]

**What was lost?** The map P is not injective. Each output `(u,0)` has five preimages, so the primary channel alone forgets `v`. The *combined channel* `(P,L)` is injective, and reconstruction is possible because the side record carries the missing information. The information has not been destroyed from the combined system; it has been discarded from the principal representation.

**History B — invertible round trip.**

Define the shear

\[
H(u,v)=(u+v,v),\quad H^{-1}(w,v)=(w-v,v),
\]

with arithmetic modulo 5. Its inverse exists on all of S. Therefore

\[
H^{-1}(H(u,v))=(u,v).
\]

The two complete histories act as the identity map on S at version 1, but they are different raw event sequences. History A has a non-injective primary-state step and depends on a side record; History B uses only bijective state maps.

No appeal to universal identity is necessary. This model already demonstrates why equal endpoints do not imply equal information-transport behavior or equal histories.

## E001.3 — Formal findings and proofs

**Claim E001-A (projection information loss).** P is not injective. It has exactly five outputs and exactly five preimages per output.

*Proof.* For fixed u, all `(u,v)` with v in Z/5Z map to `(u,0)`. Distinct u produce distinct outputs. Hence five outputs, five preimages each. QED.

**Claim E001-B (conditional exact reconstruction).** The map `(P,L):S→S×Z/5Z` is injective; `R_1` reconstructs every source state from the two records.

*Proof.* If `(P(u,v),L(u,v))=(P(u',v'),L(u',v'))`, the projection components imply `u=u'` and the auxiliary components imply `v=v'`. Therefore source states agree. Substitution proves `R_1(P(u,v),L(u,v))=(u,v)`. QED.

**Claim E001-C (two paths, one composite).** Histories A and B both evaluate to the identity at version 1, but their raw recorded paths differ.

*Proof.* The identities above establish equality of composite maps. Path A contains a projection step and a side record; path B contains a shear and its inverse. These event sequences are not equal in the free path category, regardless of their evaluated composite. QED.

**Claim E001-D (conditional information bound).** Given the projected output `(u,0)` but no auxiliary information, exact recovery among the five possible source vectors requires at least 3 fixed-length bits of additional distinguishing information.

*Proof.* Distinguishing five source candidates requires at least five codewords, while 2 bits admit only four strings. Three bits admit eight. This does not include codebook, certificate, or authentication costs. QED.

**Claim E001-E (historical underdetermination).** If an observer knows only the initial and final state and sees them equal, that evidence alone does not determine which of histories A or B occurred.

*Proof.* Both histories produce the same ordered pair `(s,s)` for every s. Thus the observation map fails to distinguish the two histories. The decoding criterion of RN 011 and RN 030-C forbids exact raw-history recovery from these observations. QED.

The actual complete history, if recorded, can resolve this mathematical underdetermination as an *archival claim*. Whether that log is authentic is a separate evidentiary question.

## E001.4 — Version migration stress test

Revise the reconstruction rule, intentionally, in theory version 2:

\[
R_2((u,0),z)=(u,z+1)\pmod 5.
\]

Now

\[
R_2(P(u,v),L(u,v))=(u,v+1)\ne(u,v)
\]

for every source state. The v1 certificate claiming that history A reconstructs the identity must be marked **stale** when the restoration definition changes; rechecking it against version 2 rejects the old claim. Its validity under version 1 remains a historical mathematical fact.

History B does not depend on R and its identity certificate is unaffected by this isolated revision, assuming a complete dependency graph and unchanged shear semantics.

**Important:** Version 2 is a deliberately defective "restoration" rule, introduced for testing rather than proposed as a sensible new reconstruction rule. The point is to test invalidation boundaries, not to recommend this migration.

## E001.5 — Negative controls and honest uncertainty

**Missing side record:** The principal projection alone cannot recover v. The Atlas should not guess v. It may say "five candidate sources remain," or "at least three additional identifying bits are needed" under the chosen finite model.

**Corrupted auxiliary record:** Setting every side record to zero reconstructs correctly only for the five original states with v=0, and fails for the other 20. A complete log with bad contents is not sufficient evidence for a true restoration.

**Missing history provenance:** Even with both endpoints known, neither history can be uniquely inferred. A well-defined equivalence class might identify them if that equivalence relation intentionally forgets path detail, but that is not recovery of the raw history.

**Forged occurrence assertion:** A mathematically sound proof that a transformation *would* preserve a structure does not establish that the transformation actually occurred at a claimed time or under a claimed author.

**Stale certificate:** Revision to R does not mean the earlier proof was historically false. It means the proof's target judgment must be interpreted under the version in which it was checked.

## E001.6 — Executable finite experiment and output

The following program is the exact source of the reported finite checks. It is included directly in the notebook so the next conversation does not depend on a separate executable attachment.

```python
# The Atlas of Becoming — Post-Foundation Examination 001
# Finite, reproducible transformation-history challenge.
import itertools
import json
from math import ceil, log2

M = 5
S = list(itertools.product(range(M), repeat=2))

def projection(s):
    u, v = s
    return (u, 0)

def side_record(s):
    return s[1]

def restore_v1(projected, side):
    return (projected[0], side)

def restore_v2(projected, side):
    return (projected[0], (side + 1) % M)

def shear(s):
    u, v = s
    return ((u + v) % M, v)

def unshear(s):
    w, v = s
    return ((w - v) % M, v)

def route_A_v1(s):
    return restore_v1(projection(s), side_record(s))

def route_A_v2(s):
    return restore_v2(projection(s), side_record(s))

def route_B(s):
    return unshear(shear(s))

def corrupt_side(_):
    return 0

out = {
    "states": len(S),
    "projection_distinct_outputs": len(set(map(projection, S))),
    "projection_colliding_unordered_pairs": sum(1 for x, y in itertools.combinations(S, 2) if projection(x) == projection(y)),
    "combined_projection_and_side_injective": len(set((projection(s), side_record(s)) for s in S)) == len(S),
    "history_A_v1_restores": sum(route_A_v1(s) == s for s in S),
    "history_B_restores": sum(route_B(s) == s for s in S),
    "history_A_v2_restores": sum(route_A_v2(s) == s for s in S),
    "history_B_unaffected_by_restoration_revision": sum(route_B(s) == s for s in S),
    "corrupted_side_record_restores": sum(restore_v1(projection(s), corrupt_side(s)) == s for s in S),
    "missing_side_record_minimum_bits_given_projection": ceil(log2(M)),
    "histories_compatible_with_each_initial_final_pair_at_v1": 2,
    "certificate_R1_v1_valid": all(route_A_v1(s) == s for s in S),
    "certificate_R1_invalid_for_v2": any(route_A_v2(s) != s for s in S),
    "B_certificate_reusable_when_only_R_changes": all(route_B(s) == s for s in S),
}
assert out["states"] == 25
assert out["projection_distinct_outputs"] == 5
assert out["projection_colliding_unordered_pairs"] == 50
assert out["combined_projection_and_side_injective"]
assert out["history_A_v1_restores"] == 25
assert out["history_B_restores"] == 25
assert out["history_A_v2_restores"] == 0
assert out["history_B_unaffected_by_restoration_revision"] == 25
assert out["corrupted_side_record_restores"] == 5
assert out["missing_side_record_minimum_bits_given_projection"] == 3
assert out["certificate_R1_v1_valid"] and out["certificate_R1_invalid_for_v2"]
print(json.dumps(out, indent=2, sort_keys=True))
```

Actual recorded execution:

```json
{
  "B_certificate_reusable_when_only_R_changes": true,
  "certificate_R1_invalid_for_v2": true,
  "certificate_R1_v1_valid": true,
  "combined_projection_and_side_injective": true,
  "corrupted_side_record_restores": 5,
  "histories_compatible_with_each_initial_final_pair_at_v1": 2,
  "history_A_v1_restores": 25,
  "history_A_v2_restores": 0,
  "history_B_restores": 25,
  "history_B_unaffected_by_restoration_revision": 25,
  "missing_side_record_minimum_bits_given_projection": 3,
  "projection_colliding_unordered_pairs": 50,
  "projection_distinct_outputs": 5,
  "states": 25
}
```

The finite experiment verified all 25 source states for the two v1 histories, the deliberately changed v2 reconstruction, injectivity of the combined channel, and the corrupted-log control. The executable verification is a consistency check of this finite model; the propositions are independently justified above.

## E001.7 — Examiner's comparative benchmark (not yet conducted)

The examiner's strongest question is not "Can the Atlas compute the right answer in this toy model?" Existing systems can. It is whether this architecture gives a rigorously specified *advantage* in what it records or proves, relative to comparable existing workflows.

For a valid assessment, compare the Atlas against at least these baselines:

| Existing approach | Likely capability | Comparison question |
|---|---|---|
| Provenance/event-sourcing records | Preserve event order and source references | Can it distinguish formal preservation proofs from occurrence evidence and track both across theory revisions? |
| Proof assistants/formal checking | Check formal deductions relative to axioms | Can provenance and history claims be represented and checked without introducing an unsound trusted extension? |
| Rewriting/trace theory | Represent path equivalence and concurrency | What more does the Atlas certify, or does it simply repackage established equivalence theory? |
| Dependency/version systems | Track invalidation and rebuilds | Does the Atlas offer a stronger formally justified versioned-certificate guarantee? |
| Combinations of the above | May already accomplish nearly everything | Is there a demonstrable integration advantage, smaller trusted computing base, or reduced human error? |

Do not select deliberately weak baselines to manufacture novelty. The comparison should include *combined* alternatives, not only isolated tools. We should record correctness, negative-case rejection, explicit assumptions, ability to recover raw histories, proof provenance, reproducibility, and the number of trusted components. Time/space performance must be benchmarked rather than guessed.

**No novelty claim is earned by the current experiment.** A successful integrated case establishes feasibility for the finite model. To argue originality, we need a defensible differentiating theorem, a meaningful trusted-kernel result, or measured practical advantages not already obtained by comparable systems. Negative findings are valid outcomes.

## E001.8 — Questions and decisions

**Question E001-Q1.** Can the schema represent the two histories and the aux-record provenance without trusting the record's own authenticity assertion?

**Question E001-Q2.** What is the smallest integrated trusted kernel that can check the proof and version-transport obligations in the benchmark?

**Question E001-Q3.** Can a combined existing event log + proof checker + dependency graph implement this benchmark with equal rigor and lower complexity? If so, the Atlas should document that result rather than manufacture novelty.

**Question E001-Q4.** What is the correct semantic interpretation of proof equivalence in this scenario: same endpoint map, same preserved invariant, same proof term, or the same authenticated event sequence? These are distinct statements.

**Decision E001-D1.** Accept Astraeus's doctoral-examination challenge as a post-foundation research test, not as an amendment that retrospectively declares the foundational manuscript incorrect.

**Decision E001-D2.** Adopt the dual-history finite model and the version migration as the first integration benchmark.

**Decision E001-D3.** Reject any claim that numerical test success proves a novel unified mathematical theory.

**Decision E001-D4.** The first Atlas Engine work package should implement this end-to-end test while retaining separate proof, state-history, and authenticity statuses.

**Decision E001-D5.** The notebook remains authoritative. Future implementation findings will be appended with complete derivations, code, test output, and audit decisions.

**Researcher's note to my future self:** The central issue is epistemic discipline. The Atlas must be able to say not only *this is preserved*, but *under which observation, transformation law, certificate, and historical record is that conclusion warranted?* When evidence is absent it must say so. A framework that refuses to invent missing history has already learned something useful about provenance; whether that amounts to a distinct original contribution remains to be demonstrated.

**END POST-FOUNDATION EXAMINATION 001**
