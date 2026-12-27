# Chapter 10 --- The Transduction Framework {#chapter-10}

The physical constructions in the preceding parts require more than a list of shared names. They require source and target domains, actual maps, preserved structure, admitted histories and explicit failure conditions. This part develops the native Genesis framework and its supporting mathematics in that order. The complete source editions of Genesis, Astraeus and Vera are incorporated in the complete mathematical corpus, with source-local identifiers and statement anchors. Their definitions, proofs and exceptions remain mathematical content; their source-version status labels do not automatically establish a physical claim. Current COMPLETE GR/QMO governs the gravitational constructions.

## 10.1 Genesis scope, language and the primitive layer {#section-10-1}

Genesis studies witnessed relational realization: a scoped structure may inherit, propagate, stabilize, close, project, glue or realize into another representation without silently creating identity or information. This is the supplied mathematical scope, not a claim of novelty over all existing mathematics. Its v0.1 formal core is an admitted axiomatic model with multiple possible conventional realizations. The later mathematics-only edition keeps physical realization machinery outside this reusable core. The twelve source primitives P0--P11 are the following.

P0: Prime cell.

An admitted boundary--identity cell has occurrences $0_L,0_R$, boundary datum $\partial$ and identity relation $\equiv$, with $0_L\equiv0_R$ but $0_L\ne_\partial0_R$. Reflection exchanges occurrences and obeys $\rho^2=\mathrm{id}$. The zeros have no assumed numerical meaning; the displayed cell is not division or two separately postulated identities.

P1: Environment.

A context carrier $\mathfrak E$ has only its locally declared admissibility data. It is not initially a manifold, metric graph, physical field or spacetime. Those are possible later realizations.

P2: Boundary.

A declared incidence/localization datum $\partial_{\mathfrak E}$ distinguishes admissible occurrences. A topological frontier or codimension-one surface is an additional model.

P3: Occurrence.

The presentation $x@b$ addresses a candidate identity at boundary or address $b$ even if its identity relation is unresolved.

P4: Occupancy.

$\mathrm{DA}(x,b)$ is a typed incidence relation between an occurrence and boundary context. Set membership, support and localization are possible interpretations, not automatic synonyms.

P5: Relationship.

A directed record $r:x@b\to y@c$ has a declared relation-role label. It need not yet have a functional action. Drawing successive arrows does not supply composition.

P6: Identity witness.

A witness $\iota:x\approx_Iy$ records identity under stated invariants and scope. Reflexivity, symmetry and transitivity must be established or assumed in the selected model, rather than added to an arbitrary witness collection without justification.

P7: History.

An ordered composable sequence of admitted instances retains its identity witnesses. Persistence is recoverability relative to this history and the specified invariants.

P8: Relational topology.

AEL supplies the admitted incidence and continuity needed for neighborhoods, paths, gluing and closure. It does not automatically satisfy every axiom of a conventional topology.

P9: Resolution.

The quotient map $\mathrm{ObsQuot}_R$ sends a state to its observational class at Resolution $R$. A denotation has a different input. It assigns the surface symbol $s$ a value $\mathrm{CtxDenote}_c$ in context $\mathrm{MeaningCtx}$ wherever the interpretation is defined. For a fixed symbol, the subscript denotes the context used in §16.66.

An observational congruence $\mathrm{ObsEquiv}_R$ and quotient $\mathrm{ObsQuot}_R$ determine readout when a realization exists: $\operatorname{ResRead}_R=\operatorname{Realize}_R\circ \mathrm{ObsQuot}_R$. Resolutions need not form a total order.

P10: Scope.

$\operatorname{Denote}(s,\mathrm{MeaningCtx})=\mathrm{CtxDenote}_c$ is context-indexed. The same glyph in distinct contexts does not establish equality of its denotations.

P11: Aspect.

The distinct labels $\{\mathrm{ma},\mathrm{ru},
\mathrm{ta},\mathrm{nai}\}$ record potential, ongoing, completed and failed/absent aspects. No primitive total time order or lattice operation on these labels is assumed.

The source minimality test is local: removing a primitive must prevent an intended distinction from being expressed without stronger assumptions. Admission by this test is not proof that every mathematical model needs these exact primitives, or that nature realizes them.

## 10.2 The complete relation and realization vocabulary {#section-10-2}

The following preserves all 35 source definition roles. Every displayed record is meaningful only where its entries are typed in the active scope. The mathematical operation is distinct from an English gloss.

D1--D3: Roots and compounds.

A root $\rho\in\mathrm{RootSet}$ has a partial contextual role $\operatorname{Role}(\rho,c)$. Its family $\operatorname{RootAnc}(\rho)\subseteq\mathrm{GenLex}$ records ancestry, not identity. A structural compound is an ordered word $\operatorname{CompoundMake}(\rho_1,\ldots,\rho_n)$, $n\in\{2,3\}$, retaining its boundaries and root order.

D4--D5: Phrase and relation.

RelRecord keeps the relation between addressed endpoints together with its context, aspect, Resolution, history, origin RelOrigin and status.

A phrase $\mathrm{GenPhrase}=(u_1,\ldots,u_k;r,a,c)$ retains role, aspect and context. The central relation record is

$$\mathrm{RelRecord}=(x@b_s,r,y@b_t;c,a,R,h,\mathrm{RelOrigin},\sigma), \tag{10.1}$$

with addressed endpoints, scope, aspect, Resolution, history, provenance and status. The local provenance slot $\mathrm{RelOrigin}$ is distinct from the phrase tuple just named.

D6--D8: Signature, instance and composition.

$\operatorname{ContextSig}(\mathrm{GenOpRole},c)=(A,B,\mathrm{OpPremise},\mathrm{SigStatus})$ permits $\mathrm{ContextOp}_c:A\rightharpoonup B$ only where its hypotheses pass. An instance $(\mathrm{GenOpRole},x,y,c,a,h,w)$ retains its witness $w$. In D8, CompTest names the admissibility predicate called CanCompose in L2 and §16.82. It checks endpoint typing, scope translation, aspect and status constraints, and required witnesses. The composite $g_2\circ_Gg_1$ exists only if $\operatorname{CompTest}(g_2,g_1)$ holds, with $g_1$ acting first.

D9--D10: Path and history.

A finite path $\gamma=g_n\cdots g_1$ has source $s(g_1)$ and target $t(g_n)$. Its retained history is the ordered word $[g_1,\ldots,g_n]$ before any declared history quotient.

D11--D12: Two identities.

$x\equiv_Fy$ means a model-authorized witness chain closes. $x\equiv_Ry$ means $q_R(x)=q_R(y)$. The latter equality need not imply the former.

D13--D15: Reference, possession and quality.

The speaker and listener contexts S and L determine the boundaries used to classify an addressed occurrence x. Where defined, $\operatorname{BoundaryKind}_{S,L}(x)$ is one label from KA, SA, A and DO under a single-label rule, or a subset of those labels under a candidate-set rule. DO marks an explicit unresolved classification. Which rule applies and when to leave the value undefined remain open unless specified. $\operatorname{PossRel}(x,y):=\mathrm{DA}(y,B_x)$ is boundary inclusion at the language layer. $\operatorname{QualityRel}(x,q)$ records a typed relation distinct from the assertion $x=q$.

D16--D18: Resolution and Bandwidth.

$q_R:X\to X/K_R$ realizes the Resolution congruence. A declared $\operatorname{Realize}_R$ gives the two-stage readout. An available transformation family or algebra $\mathrm{BandAlgebra}_B$ supplies Bandwidth admissibility. Availability is not observational equivalence.

D19--D21: Persistence and closure.

$W_\gamma=\iota_n\cdots\iota_1$ is the retained identity-witness chain. $\operatorname{WitnessPers}(x,\gamma)$ holds when it remains valid under the stated invariants. A partial $\operatorname{AspectClose}_c:X\rightharpoonup Y$ changes aspect only by an admitted transition rule.

D22--D24: Realization and descent.

For a realization indexed by Λ, a witness $\mathrm{RealWit}_\Lambda:X\Rightarrow Y$ records preserved and lost structure, scope and authority. For a partial map f from X to Y and its witness, write $\mathrm{RealWithWit}=(f,\eta_f)$. A descent witness $\delta_f$ certifies quotient factorization or the appropriate associated-bundle equivariance.

D25--D26: Transport and defect.

In $\mathrm{RealWithWit}$ the partial map $f:X\rightharpoonup Y$ is the component evaluated as PartReal in (10.19). Its witness is $\eta_f$. For update T, write $\mathrm{PreRealMove}_X$ for the source transport and $\mathrm{PostReal}_Y$ for the target transport. The witness $\mathrm{TransportWit}_T$ supplies the comparison conditions. Use $\operatorname{Cmp}$ only for inputs x where both composites are defined and their ordered outputs belong to the declared comparison domain.

For UpdateGap, OrderCmp names this instance of Cmp. Its first operand is the value obtained by transporting before realization and its second is the value obtained by transporting after realization.

The witness $\mathrm{TransportWit}_T:f\circ \mathrm{PreRealMove}_X\Rightarrow \mathrm{PostReal}_Y\circ f$ specifies the admitted comparison, such as equality, isomorphism or another equivalence. Where a defect is defined, write

$$\operatorname{UpdateGap}_{\Lambda,T}(x)
 =\operatorname{OrderCmp}\bigl(f(\mathrm{PreRealMove}_X(x)),\mathrm{PostReal}_Y(f(x))\bigr) \tag{10.2}$$

The subscripts identify the chosen realization and update. Equation (10.2) compares values in the supplied comparison structure.

Even identical values can arise from different witnesses. Comparing the witnesses requires a separate rule.

D27--D28: Gluing.

A finite diagram $(V,E,\{I_e\},\{W_e\})$ retains its boundary interfaces and witnesses. Its history-decorated colimit $(Q_G,W_G,h,\operatorname{InvExtract}_G,R,B,\ldots)$ retains carrier, seam and history separately; the ellipsis permits only declared supplementary data.

D29--D30: Layer and failure records.

The partial layer witness $\tau_{L_i\to L_j}$ distinguishes syntax, semantics, mathematics and physical interpretation. A no-go record $(\mathrm{claim},\mathrm{hypotheses},\mathrm{witness},\mathrm{ClaimStatus},
\mathrm{rollback})$ retains the failed claim and its reason.

D31--D34: Systems and models.

The entries list objects, horizontal arrows, vertical arrows and square witnesses in that order. A square compares the two routes along its boundary.

$\mathfrak G=(\mathrm{SysOcc},\mathrm{SysRel},\mathrm{SysComp},\mathrm{SysHist},
\mathrm{SysResolution},\mathrm{Scope},\mathrm{SysAspects},\mathrm{SysInv})$ collects a scoped system. A partial-category presentation requires identities and associative composition on its admitted domain. A double presentation $\mathrm{GenDouble}=(\mathrm{DoubleObjects},\mathrm{HorizArr},V,\mathrm{SquareWit})$ distinguishes horizontal relation arrows, vertical histories and square witnesses; it is a model, not Genesis by definition. Semantic denotation $[\![\cdot]\!]_c:\mathrm{CtxExpr}_c\rightharpoonup\mathcal M_c$ need not be globally unique.

D35: Source-derived structure.

Claiming $\operatorname{DerivSource}(P,Y)$ requires an explicit realization chain carrying the information needed to establish $P$. Target-specific structure cannot be attributed to the source merely by inserting it in the target representation.



<!-- ATLAS-BEGIN AERA-V10-0001 -->
<figure class="atlas-figure" id="figure-10-1" data-atlas-id="AERA-V10-0001">
<img src="../assets/derived/c65d9eec5a9026a874a6fc1945f9fe2e63b3aae76c0d0302ebf46dc22d529712.svg" style="width:100%" alt="A relation keeps its endpoints, context and status" />
<figcaption><strong>Figure 10.1. A relation keeps its endpoints, context and status.</strong> The source record g retains a source occurrence x at boundary address bₛ, relation r, target occurrence y at bₜ, context c, aspect a, Resolution R, ordered history h, provenance p and status σ. The grouped cards keep these roles visible without asserting that their values form an unconstrained product state space. A relation need not be a total function; a proposed mathematical map requires its source, target, domain and composition conditions. Boundary data do not automatically define a topological frontier, an AEL relation is not automatically an open-set topology, and the native aspects do not supply a clock or order lattice. The vocabulary, assumptions and unnumbered lemmas distinguish grammar and contextual meaning from a completed construction and its physical realization. Witness composition and preservation are additional contracts. The diagram is a guide to those typed roles, not a proof of a new physical coupling. <span class="figure-conditions">Conditions: The record fields follow the supplied relation vocabulary; Spatial layout is organizational; no metric or flow is assigned.</span> <span class="figure-status">Source-exact organizational relation record.</span> <a class="figure-section" href="#section-10-2">§10.2</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V10-0001 -->

## 10.3 The nineteen source axioms {#section-10-3}

These are assumptions of the supplied formalization, not observations of nature. A0 admits the Prime structural seed. A1 distinguishes addresses while allowing shared identity. A2 requires typed endpoints and scope for relationships. A3 forbids identifying cross-scope denotations from their surface glyph alone. A4 requires an explicit identity rule or witness. A5 interprets possession first as boundary occupancy. A6 preserves distinct aspects absent an explicit transition. A7 preserves ordered root ancestry through normalization. A8 requires a contextual operator signature before a glyph acts mathematically. A9 admits composition only after endpoint, scope, status and witness compatibility close.

A10 retains history in a history-sensitive construction until a declared history equivalence identifies it. A11 permits readout to merge distinctions but forbids crediting it with source distinctions not in the source or an explicitly declared realization input. A12 permits reduced Bandwidth to remove available transformations without rewriting history or creating transformations. A13 separates syntactic, semantic, mathematical, physical and empirical layers. A14 requires representative independence or the appropriate equivariant descent. A15 requires a gluing interface and witness beyond the carrier quotient. A16 retains parents, operations, scope, status and source receipts. A17 requires an actual transport comparison; an approximate claim needs a comparison and tolerance. A18 prohibits attributing target structure to a source unless the source and declared realization witness determine it up to the specified equivalence. A proposed application must identify which of these assumptions it actually satisfies.

## 10.4 The twenty-two source lemmas with their arguments {#section-10-4}

**Lemma L1 (Genesis).**

Equal printed symbols do not identify denotations in unrelated scopes.

**Proof.**

A3 explicitly withholds that inference, while A4 requires an identity witness. Without the witness the identification is not admitted. ◻

**Lemma L2 (Genesis).**

For admitted records $g_1:A\to B$ and $g_2:B\to C$ satisfying $\operatorname{CanCompose}(g_2,g_1)$, the admitted composite has type $A\to C$.

**Proof.**

A2 supplies endpoint types. A9 checks the additional scope, aspect and witness compatibility at the common boundary. The composite retains the source of $g_1$ and target of $g_2$ on that admitted domain. ◻

**Lemma L3 (Genesis).**

Reachability alone proves neither identity, causation nor realization.

**Proof.**

A graph path only lists relationships. A2, A4, A9 and A13 require distinct typed rules for each stronger conclusion. The list supplies none of them. ◻

**Lemma L4 (Genesis).**

An English "is" in a gloss is not a mathematical identity rule.

**Proof.**

D15 records a quality as a relation. Other glosses may record inheritance, closure or persistence. A4 separately requires identity evidence, so the gloss cannot replace it. ◻

**Lemma L5 (Genesis).**

The language-level possession phrase first records $\mathrm{DA}(y,B_x)$.

**Proof.**

This is A5 and D14. An ownership interpretation is a further semantic realization and needs its A13 layer witness. ◻

**Lemma L6 (Genesis).**

The four source aspects cannot be silently interchanged.

**Proof.**

A6 distinguishes their labels until an admitted transition rule applies. No such transition is a consequence of a shared carrier or phrase. ◻

**Lemma L7 (Genesis).**

Common root-family membership does not identify its members.

**Proof.**

D2 defines ancestry membership; A4 independently demands identity evidence. Membership does not discharge that requirement. ◻

**Lemma L8, L9 (Genesis).**

A noninjective readout merges some formally distinct presentations; the underlying formal distinction may remain retained.

**Proof.**

Noninjectivity gives $x\ne y$ with $q_R(x)=q_R(y)$. D12 makes these observationally identical at $R$. The original carrier still contains both presentations; taking a quotient does not retrospectively remove them from that carrier. A11 records this separation of source and readout. ◻

**Lemma L10 (Genesis).**

A formal feature can be unreadable, and a readable state can lack an available new transformation.

**Proof.**

The first possibility is the noninjective quotient of G-L8. The second is a restriction of $\mathcal A_B$ leaving $q_R$ fixed. A11 constrains distinctions and A12 constrains availability; neither identifies the two. ◻

**Lemma L11, L12 (Genesis).**

Equal endpoints need not identify histories. Admitted history words concatenate associatively at compatible seams.

**Proof.**

D10 and A10 retain the ordered word unless a history quotient is declared. For example, two different admitted loops can share source and target without sharing their word. For words $h_1,h_2,h_3$, both parenthesizations of concatenation contain the same ordered entries. A9 is still needed at each seam; this proves word associativity only where those seams close. ◻

**Lemma L13 (Genesis).**

A composable identity-witness chain preserves the stated formal identity.

**Proof.**

D19 supplies each witness. Their model-authorized compositions give an endpoint witness preserving the declared invariants. D20 is precisely the corresponding persistence predicate. No composition rule is inferred for a witness type that has not supplied one. ◻

**Lemma L14 (Genesis).**

For a total map f from X to Y and the quotient projection $q:X\to X/{\sim}$, a unique $\bar f$ with $f=\bar f\circ q$ exists exactly when $f$ is constant on equivalence classes.

**Proof.**

Factorization forces equality of $f$ on a fiber. Conversely define $\bar f([x])=f(x)$. Class constancy makes it well defined; surjectivity of $q$ forces uniqueness. This is set-level descent. Additional smooth, continuous or measurable structures require their own descent hypotheses. ◻

**Lemma L15 (Genesis).**

For symmetry quotients, target covariance can replace literal equality when the target is the declared associated object.

**Proof.**

For example let a group act on a source $X$ and target $V$, with $f(gx)=g f(x)$. The pair $(x,f(x))$ changes to $(gx,gf(x))$, which is the same diagonal-orbit class in $(X\times V)/G$. Thus it defines a class over $[x]$ whenever that associated construction has the required bundle or quotient structure. It need not define a literal $V$-valued function on $X/G$. This is the target-equivalence distinction of A14. ◻

**Lemma L16 (Genesis).**

Well-formed language alone supplies no mathematical operator.

**Proof.**

A13 requires a layer witness; A8 separately requires a signature. Grammatical success supplies neither its domain nor its mathematical laws. ◻

**Lemma L17, L18 (Genesis).**

A compatible finite gluing diagram can have a unique colimit carrier up to canonical isomorphism while retaining different seam witnesses and execution histories.

**Proof.**

Two colimits of the same diagram receive unique comparison maps by their universal properties. The composites are identity because they agree on every diagram leg, proving canonical isomorphism. Neither universal property identifies external seam/provenance records or the ordered construction words. A15 stores those separately and A10 retains them. The Fusion source establishes the admitted diagrams for which the carrier colimits exist; existence is not inferred for arbitrary ambient categories from this uniqueness argument. ◻

**Lemma L19 (Genesis).**

A demonstrative label may change while formal identity is preserved.

**Proof.**

D13 indexes the classification by speaker/listener boundaries. Changing that context changes its value without modifying an independent A4 identity witness. Label constancy is therefore not an identity invariant unless the model separately requires it. ◻

**Lemma L20 (Genesis).**

A failed branch remains an addressed mathematical record.

**Proof.**

A6 retains its failed aspect; A16 retains parents and provenance. Erasing the record would violate these retained fields rather than resolve the failed claim. ◻

**Lemma L21 (Genesis).**

A successful realization need not exhaust whole-object identity.

**Proof.**

A4 distinguishes identity from representation, and A13 establishes only the layer justified by the witness. Neither assumption asserts an injective and surjective whole-object map. A projection retaining only one component already illustrates the missing inverse information. ◻

**Lemma L22 (Genesis).**

A target requiring distinctions undetermined by the source and declared witness cannot be certified as source-derived by this framework.

**Proof.**

A11 does not authorize readout to create the required source information; A18 does not authorize attribution of inserted target structure to the source. Without an additional declared input the required certification therefore lacks its premise. ◻



<!-- ATLAS-BEGIN AERA-V10-0129 -->
<figure class="atlas-figure" id="figure-10-2" data-atlas-id="AERA-V10-0129">
<img src="../assets/derived/77694b24d0c7fe14ec716f07acf66d03ee58f9d62a67eec15a83a1a0fef932db.svg" style="width:100%" alt="Compatible gluing can keep one carrier and two construction histories" />
<figcaption><strong>Figure 10.2. Compatible gluing can keep one carrier and two construction histories.</strong> Work in $\mathrm{FinSet}$, the category of finite sets and functions, with disjoint two-point sets A={a₀,a₁}, B={b₀,b₁}, C={c₀,c₁}. The singleton seam s maps to a₁ and b₀; t maps to b₁ and c₀. The quotient of their disjoint union therefore has four displayed classes. Gluing s first or t first produces canonically isomorphic pushout carriers, with the isomorphism fixed by agreement on every original diagram leg. Colored segments only mark source-pair membership, not extra morphisms or physical lengths. The decorated outputs separately retain seam witnesses wₛ,wₜ and ordered merge words (s,t) or (t,s); these histories are different unless an additional history equivalence identifies them. Compatible binary-valued functions on the source sets descend uniquely to the same four-class quotient. This explicit finite example realizes the source distinction between structural confluence and decorated history. The manuscript supplies finite compatible Fusion on its admitted domains; uniqueness up to canonical isomorphism does not itself prove colimit existence in an arbitrary category or make Fusion universal. <span class="figure-conditions">Conditions: $\mathrm{FinSet}$ with the explicitly named six disjoint points and two singleton seams; Seam inclusions and their witnesses remain fixed; only the order of executing the two merges changes; Carrier isomorphism is canonical on the supplied diagram; no equivalence of execution histories or universal native gluing is inferred.</span> <span class="figure-status">Calculated finite-set pushout and source-scoped decorated confluence.</span> <a class="figure-section" href="#section-10-4">§10.4</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V10-0129 -->

## 10.5 The thirteen Genesis realization theorems {#section-10-5}

**Theorem T1 (Genesis).**

An expression enters the mathematical layer only after parsing, typing, scope, provenance, status and required operator signatures close.

**Proof.**

A2, A3, A6, A8 and A16 specify the individual records. A13 blocks promotion if a required layer witness is absent. When these obligations pass, D5 supplies a relation record admitted for evaluation by its specified semantic model. This is admissibility, not a guarantee of a unique conventional realization or of empirical truth. ◻

**Theorem T2 (Genesis).**

An admitted assertion can be represented by typed relations between addressed occurrences without an untyped universal copula.

**Proof.**

D5 retains endpoints, role, boundary, aspect and scope. G-L4 prevents a gloss from forcing equality. Where identity is intended, A4 supplies its specific witness as that relation's evidence. ◻

**Theorem T3 (Genesis).**

A composable invariant-preserving witness chain carries formal identity through changes of address, representation or readout.

**Proof.**

G-L13 composes to an endpoint witness. P3 and P9 distinguish address and Resolution from identity. A10 retains the actual path; changing its presentation does not invalidate a witness whose stated invariants hold. ◻

**Theorem T4 (Genesis).**

A readout cannot establish a source-derived distinction absent from both the source and the declared realization structure.

**Proof.**

G-L8--L9 permit merging distinctions while retaining them upstream. They do not create new determining data. A11 and A18, applied as in G-L22, require any additional target distinction to have a declared source or realization input. Otherwise the source-derived claim fails. ◻

**Theorem T5, T6 (Genesis).**

A quotient-level realization requires class constancy or the proper equivariant descent. For a partial realization descending along the full quotient, its domain must be a union of classes. On each admitted class, representatives have equal images or images equivalent in the specified target sense.

**Proof.**

G-L14 proves necessary and sufficient ordinary factorization. G-L15 constructs the associated target class in the equivariant case. A14 requires the appropriate one. Representatives of the same admitted quotient point then evaluate the same descended object by its definition. The domain of the composite is the preimage of the descended domain, hence a union of classes. Conversely, on a union of classes apply the criterion below to the restricted quotient and leave the other classes undefined. Test independence in the declared target. For a literal value the ordinary criterion is exact. For a diagonal orbit, the exact test is constancy of that orbit on each input class. Equivariance suffices for this test. For example, let sign reversal act on both the nonzero real source and the real target. The identity function is equivariant but takes opposite values on opposite representatives. It defines an associated class even though it fails the literal test. ◻

**Theorem T7 (Genesis).**

Structural confluence can coexist with distinct retained histories.

**Proof.**

G-L17--L18 give the canonical carrier isomorphism for a fixed admitted Fusion diagram, while A10 keeps distinct words unless a history equivalence identifies them. The full decorated record therefore retains more than the common carrier. ◻

**Theorem T8 (Genesis).**

The supplied finite compatible Fusion colimit construction is a lawful Genesis gluing model on the intersection of their admitted domains.

**Proof.**

The Fusion construction supplies carrier existence and its seam/history record. A9 checks typing, scope and status; A15 requires the separate interface witness. Retaining both sets of conditions gives a Genesis instance. This argument does not extend Fusion to a universal operation on all Genesis carriers. ◻

**Theorem T9 (Genesis).**

A realization's transport compatibility is exactly the equality, equivalence or measured defect supplied by its witness.

**Proof.**

Compare $\mathrm{PartReal} T_X$ and $T_Y\mathrm{PartReal}$ on their common domain. D25 records the permitted comparison; D26 records a nonzero defect where it exists. A17 prohibits replacing an unresolved or approximate comparison by exact commutation. ◻

**Theorem T10 (Genesis).**

A chain of Genesis realizations or transductions is admissible only when each successive interface meets the applicable requirements for typing, scope, aspect, history, status, witnesses, descent and Bandwidth.

**Proof.**

Each admitted composition must pass A9 at its interface. L2 gives the type of that admitted composite. The retained history and status must meet the declared requirements. A12 can restrict available moves, A14 requires the applicable descent condition and A17 requires evidence for any claimed transport compatibility.

For the underlying partial maps, let $f\colon X\rightharpoonup Y$ and $g\colon Y\rightharpoonup Z$ act in that order. At an input $x$ in $X$, evaluation first requires that $f(x)$ exist and then that $g$ be defined there. Thus $\operatorname{dom}(g\circ f)=\{x\in\operatorname{dom}f\mid f(x)\in\operatorname{dom}g\}$.

For a finite chain, start with the domain of the first map. At each step retain exactly those original inputs whose current outputs lie in the next domain. This pulls the next domain back along the preceding composite. The two-map calculation proves the rule by induction. Apply the interface requirements to the corresponding records at each step. The map calculation alone establishes neither a nonempty domain nor an admitted Genesis realization. ◻

**Theorem T11 (Genesis).**

If a property needs structural distinctions absent from both the source and any declared non-source input, it is not certified as emergent from that source.

**Proof.**

Suppose such certification were supplied. Its proof would have to obtain those distinctions, contradicting A11's readout restriction and A18's source-attribution rule. The missing input must instead be declared or the claim left open. This is a proof-accounting theorem under the framework's assumptions, not a prohibition on defining new models. ◻

**Theorem T12 (Genesis).**

A subsystem with horizontal and vertical categories, identity cells, square compositions and their interchange law admits a double-category presentation.

**Proof.**

Use the specified objects and horizontal/vertical arrows; use the declared comparison squares as cells. The given source/target, unit, associativity and interchange laws are exactly the required double composition laws. Thus these data form that presentation. If the laws have not been supplied, D33 remains a proposed model, not a theorem that all Genesis is a double category. ◻

**Theorem T13 (Genesis).**

Prime occurrence cells with admitted orientation, recursive expansion and quotient identification can encode finite directed multigraph dependency skeletons.

**Proof.**

For each edge create its boundary-separated source and target occurrences. Orient the admitted dependency and retain its edge tag. Identify endpoint occurrences belonging to the same declared vertex; retain isolated vertex occurrences where needed. The quotient has exactly the selected finite vertices and tagged arrows, including parallel arrows and loops when admitted. Additional semantic roles, composition and physical interpretation remain separate requirements. This is the supplied Prime dependency realization, not creation of ontology by a numerical interpretation of zero. ◻



HorizMat translates by one unit in the first coordinate.

<!-- ATLAS-BEGIN AERA-V10-0130 -->
<figure class="atlas-figure" id="figure-10-3" data-atlas-id="AERA-V10-0130">
<img src="../assets/derived/08b5f39245bc91fc8523d836295e01cbfe995dd1ea0a4c0f32af118120625000.svg" style="width:100%" alt="The interchange law holds in a specified translation-square model" />
<figcaption><strong>Figure 10.3. The interchange law holds in a specified translation-square model.</strong> Choose the strict double category whose objects are points of R², horizontal arrows are translations along x, vertical arrows are translations along y, and cells are their axis-aligned commuting rectangles. Zero translations provide identities; compatible compositions add the corresponding displacements, so units, associativity and interchange hold in this specified model. The four unit cells are α,β in the bottom row and γ,δ above. Pasting each row horizontally and then pasting vertically gives the same 2-by-2 boundary cell as pasting each column vertically and then horizontally. The blue and purple outer routes display the resulting equal corner endpoints. Homogeneous matrices H=HorizMat=$\begin{bmatrix}1 & 0 & 1 \\ 0 & 1 & 0 \\ 0 & 0 & 1\end{bmatrix}$ and V=$\begin{bmatrix}1 & 0 & 0 \\ 0 & 1 & 1 \\ 0 & 0 & 1\end{bmatrix}$ satisfy HV=VH and H²V²(x,y,1)=(x+2,y+2,1). This is an explicit dimensionless comparison. The source theorem grants a double-category presentation only after the horizontal/vertical categories, cells, boundaries, units, compositions and interchange law are supplied; it does not prove that arbitrary native arrows commute or that all Genesis already forms a double category. <span class="figure-conditions">Conditions: Objects are points of dimensionless R²; horizontal and vertical arrows have the stated separate coordinate actions; Rectangle cells compose only along matching boundary arrows; zero-width or zero-height cells give the corresponding units; The source realization theorem is conditional; the declared commuting translations do not stand for arbitrary native operators.</span> <span class="figure-status">Calculated strict double category of compatible translation rectangles.</span> <a class="figure-section" href="#section-10-5">§10.5</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V10-0130 -->

## 10.6 Authority and reusable mathematical scope {#section-10-6}

The above reconstructs all P0--P11, D1--D35, A0--A18, L1--L22 and T1--T13 of the supplied Genesis formal core. Source identifiers are local to that core: its L14 quotient theorem is not a missing L14 in the distinct QFT handoff source. No theorem is supplied across packages merely by matching its number. Chapter 16 develops the Genesis core with its hypotheses and proof obligations. The notation and wording there reflect the present edition. The continuation develops the actual supporting Resolution, Fusion, Holonomy, Identity and Bandwidth constructions rather than inferring them from this dependency list.

## 10.7 Current Genesis geometry and its realization boundary {#section-10-7}

The current mathematics-only Genesis manuscript's source Chapters 39--56 give additional definitions beyond the earlier formal core. They are reconstructed here at their stated abstract scope. The source's assumption that Energy is universal remains an assumption; it does not identify all energy quantities, impose one unit system, or derive a physical field.

## 10.8 The ordered Cradle and domain-relative existence {#section-10-8}

The roles are Prime Zero $0:=\mathrm{DNE}$, the ordered boundary glyph $|$, and the Cradle $\mathfrak C=0|0$. Prime Zero is the non-existence role in this definition, not an equation replacing all numerical zeros. The two sides have different addresses; reversal $A|B\mapsto B|A$ is not identity unless the admitted symmetry says so. The chirality seed is the minimal ordered orientation under address-preserving recursive self-inheritance. This is the construction used in the chirality-fabric discussion, before any physical helicity or spin representation is selected.

For a bounded closed recursive/fractal domain $D$, the source writes $\operatorname{DomainExists}_D(x)$ for the existence status admitted by its boundary, occupancy, inheritance, persistence and witness structure. No binary codomain is imposed. Different domain structures can admit different statuses for the same abstract candidate. In particular an unconstructed domain gives an undefined question, not the answer DNE. Theorem 40.3 is this scope requirement: an unqualified existence statement omits the domain data on which its predicate depends.



<!-- ATLAS-BEGIN AERA-V10-0003 -->
<figure class="atlas-figure" id="figure-10-4" data-atlas-id="AERA-V10-0003">
<img src="../assets/derived/6bc5dfc65879e38caddc4fa6801109ba6be0a21faa565590085ef337d86ba513.svg" style="width:100%" alt="Shared identity can retain distinct occurrences" />
<figcaption><strong>Figure 10.4. Shared identity can retain distinct occurrences.</strong> The source Prime distinguishes the two boundary occurrences 0L and 0R while allowing a shared identity witness. Its Cradle role 0:=DNE must not be read as arithmetic zero, and an unconstructed domain remains undefined rather than automatically DNE. The picture supplies a separate finite incidence example: three tagged relation cells have endpoint pairs (u₁,v₁), (u₂,v₂) and (w₁,w₂). Quotienting u₁,u₂,w₁,w₂ to U and v₁,v₂ to V yields two parallel directed edges U→V and one loop at U. Quotienting vertices has not identified the edge occurrences. Their order, orientation and witnesses remain data. The diagram is a conventional finite multigraph realization and does not assign a metric or identify every native relation with a graph edge. Swapping an ordered A|B occurrence requires an admitted symmetry; shared identity alone does not erase boundary or ordering information. <span class="figure-conditions">Conditions: Endpoint equivalence classes are explicitly supplied; Three edge occurrences stay distinct after quotienting their endpoints.</span> <span class="figure-status">Declared finite multigraph realization of separate occurrence and identity roles.</span> <a class="figure-section" href="#section-10-8">§10.8</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V10-0003 -->

## 10.9 Rainbow basins, carrier readouts and reversible orientation {#section-10-9}

Definition 41.1 assigns the native structural rainbow the spiral symbol whose exact character is U+1F300. Its source glyph is retained in the complete source edition. The six visible basin addresses have order $R\to O\to Y\to G\to B\to V$. They are structural accessibility addresses, not six specified photon energies and not necessarily the entire carrier. A later physical realization must supply its own map.

Genesis, native §42 uses the working White carrier $W=[0,1]$ with ordered pair $(a,b)\in W^2$, symmetric readout and reversal

$$\begin{equation}
 \mu(a,b)=\frac{a+b}{2},\qquad \rho(a,b)=(b,a).
\end{equation} \tag{10.3}$$

Then $\rho^2=1$ and $\mu\rho=\mu$ by direct substitution. The fixed points of reversal are exactly the diagonal $a=b$. For $a\ne b$ the two ordered states are distinct but have the same mean. Moreover many unordered pairs also have one mean, so the readout retains less than an unordered identity. These calculations prove the source's distinction among readout, ordered identity and orientation History. They do not show that all source transformations are reversals or that a coarse readout can reconstruct the pair.

A complex continuation admits $i^2=-1$. The Riemann compactification $\mathbb C\cup\{\infty\}$ is a mathematical carrier with coordinate charts $z$ and $w=1/z$ on their overlap. The inverse charts show the one-point completion of the plane; they do not erase the construction ancestry of the coordinates. To make the available Hopf-type geometry explicit, the conventional map on $|z_1|^2+|z_2|^2=1$ is

$$\begin{equation}
 (z_1,z_2)\longmapsto
 \bigl(2\operatorname{Re}(z_1\bar z_2),
       2\operatorname{Im}(z_1\bar z_2),|z_1|^2-|z_2|^2\bigr).
\end{equation} \tag{10.4}$$

The squared Euclidean norm of the image is $4|z_1|^2|z_2|^2+(|z_1|^2-|z_2|^2)^2=1$. A common phase leaves the image unchanged. Conversely the image fixes the rank-one projector $zz^\dagger$ (with the stated sign convention for its off-diagonal imaginary entry), hence fixes $z$ up to common phase. Thus the fibers are phase circles in this declared conventional realization. Genesis, native §43 makes such mathematics available; it does not prove that Genesis has selected this map, its physical interpretation, or a gauge group. That selection is a separate source obligation.



<!-- ATLAS-BEGIN AERA-V10-0004 -->
<figure class="atlas-figure" id="figure-10-5" data-atlas-id="AERA-V10-0004">
<img src="../assets/derived/8cb00b0b5e7b836d8302104322c3709d6ad862eada4715bddccda3266d3079a5.svg" style="width:100%" alt="A mean readout forgets more than orientation" />
<figcaption><strong>Figure 10.5. A mean readout forgets more than orientation.</strong> Choose the conventional carrier W=[0,1] and ordered pairs W×W. The mean μ(a,b)=(a+b)/2 is unchanged by reversal ρ(a,b)=(b,a); applying ρ twice restores the ordered pair, and its fixed locus is the diagonal. The three marked pairs (0.2,0.8), (0.8,0.2) and (0.4,0.6) all have mean 0.5, but the third is not the reversal of either of the first two. Thus equal scalar readout loses more information than orientation alone. The displayed antidiagonals are complete constant-mean fibers inside the square. The separate strip preserves the source basin order R→O→Y→G→B→V as structural addresses, not wavelengths or a literal optical spectrum. The source also permits richer conventional carriers; their Hopf and Riemann-sphere constructions receive their own figures, without claiming that the native framework has thereby selected a gauge, metric or physical embedding. <span class="figure-conditions">Conditions: Real unit-square carrier and arithmetic mean are explicit choices; Basin colors label native addresses only.</span> <span class="figure-status">Calculated scalar readout with source basin ordering.</span> <a class="figure-section" href="#section-10-9">§10.9</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V10-0004 -->



<!-- ATLAS-BEGIN AERA-V10-0125 -->
<figure class="atlas-figure" id="figure-10-6" data-atlas-id="AERA-V10-0125">
<img src="../assets/derived/d6524bdf6fbbaee624dc5377c17e2aab42c221ca6fb4d6ef9e4a9eb0ed06f665.svg" style="width:100%" alt="One Hopf readout has an entire phase circle above each point" />
<figcaption><strong>Figure 10.6. One Hopf readout has an entire phase circle above each point.</strong> On the normalized carrier S³⊂ℂ², the source Hopf map is h(z₁,z₂)=(2Re(z₁z̄₂),2Im(z₁z̄₂),|z₁|²−|z₂|²). For each displayed phase φ, choose z₁=e<sup>i(ψ+φ)</sup>/√2 and z₂=e<sup>iψ</sup>/√2. Varying ψ traces a complete phase fiber while h remains (cosφ,sinφ,0). The four choices φ=0,π/2,π,3π/2 therefore map to the colored equatorial target points. For the left view, write the four real coordinates as (Re z₁,Im z₁,Re z₂,Im z₂) and stereographically project from the pole (0,0,0,1), dividing the first three coordinates by 1−Im z₂. This is a three-dimensional view of S³ with a pole removed, not an embedding of all S³ into ℝ³. Tube thickness is illustrative. The image reconstructs the rank-one projector zz† with the source imaginary-sign convention, so it determines z up to common phase. The conventional geometry does not prove that the native framework has selected this map, a gauge group or its physical interpretation. <span class="figure-conditions">Conditions: Normalized complex two-component carrier and the exact source Hopf sign convention; Four equatorial fibers; stereographic pole (0,0,0,1); display tube radius 0.035.</span> <span class="figure-status">Calculated Hopf fibration with stereographic tube rendering.</span> <a class="figure-section" href="#section-10-9">§10.9</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V10-0125 -->



<!-- ATLAS-BEGIN AERA-V10-0137 -->
<figure class="atlas-figure" id="figure-10-7" data-atlas-id="AERA-V10-0137">
<img src="../assets/derived/bd6444d3f8bfbb071ea0de2032616b2e3b0b65aafcce81e8b80af4d301b94f82.svg" style="width:100%" alt="Two inverse charts complete the complex plane by one point" />
<figcaption><strong>Figure 10.7. Two inverse charts complete the complex plane by one point.</strong> Use the conventional unit sphere and inverse stereographic map z↦(2 Re z, 2 Im z,|z|²−1)/(1+|z|²). The south pole is z=0 and the north pole is the added point ∞. The chart z=(X+iY)/(1−Z) excludes the north pole. The second chart w=(X−iY)/(1+Z) excludes the south pole and obeys w=1/z on the overlap. The left drawing includes the complex coordinate plane Z=0 and a line from the north pole through one plane point to its sphere point. The right curves display a nonzero circle in the z-chart and its reciprocal image in the w-chart, with one paired point highlighted. Unit norms, chart inversions and zw=1 are checked explicitly. The two-chart transition also instantiates the compatible-chart rule of equation (10.122) on its overlap. This one-point completion is the mathematical carrier named in the source; it does not erase coordinate ancestry, identify the Time Shell with a sphere, or supply a native physical metric or extra dimension. <span class="figure-conditions">Conditions: The unit sphere and standard complex coordinate conventions are explicitly chosen; z is finite off the north pole; w is finite off the south pole; The reciprocal transition is restricted to nonzero finite z.</span> <span class="figure-status">Calculated two-chart Riemann compactification.</span> <a class="figure-section" href="#section-10-9">§10.9</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V10-0137 -->

## 10.10 Witnessed identity and recoverable self-return {#section-10-10}

WitHist is the ordered history attached to a particular carrier in a witnessed identity.

The witnessed object WithWitness is

$$\begin{equation}
 \mathrm{WithWitness}^w=(X,\mathrm{WitHist}_X,W_X,I_X),
\end{equation} \tag{10.5}$$

with ordered History, recovery/provenance witness and identity contract. If a quotient $Q$ is noninjective, distinct histories can have equal readout. This follows directly from the definition of noninjectivity. Required provenance must therefore remain in the witness or be declared lost; it is not recovered merely by retaining the last state.

Genesis, native §45's native persistence under admitted change $r:x\to y$ means there exists an admitted recovery path $h:y\to x'$ with $x'\sim_I x$ and required provenance intact. It is recoverability, not coordinate immobility. A recovery-saturated domain makes every internal change required by its closure contract recoverable to the relevant class. This use of persistence is explicitly separated from Book 4's stronger every-prefix persistence: the source uses different predicates, and their names do not prove equivalence.

Under Bandwidth $B$, let $\operatorname{StateGens}_B(x)$ be the structurally admissible generators currently available at $x$. Recovery is directed reachability of the target identity class in the admitted History graph. Its vertices must retain the context needed to test subsequent steps and the required provenance. For a finite graph, begin at $S_0=\{y\}$ and define

$$\begin{equation}
 S_{n+1}=S_n\cup\{v:\exists u\in S_n,\ u\to v
                                      \text{ is available under }B\}.
\end{equation} \tag{10.6}$$

Induction shows $S_n$ contains exactly the vertices reachable in at most $n$ steps. Each strict enlargement adds a vertex, so the process stabilizes after finitely many enlargements and its intersection with $[x]_I$ decides this finite reachability question. The proof does not decide arbitrary infinite graphs or supply an identity oracle. Restricting edges can remove reachability but cannot add a path; expanding within the admitted grammar may restore one. Capacity is a filter, not an undisclosed preference among surviving paths.

The domain-restricted Rainbow Road is $\mathrm{AdmitRoute}_{D,B}=\operatorname{Path}(\operatorname{DomainGen}_D(B))$. Its payload semantics are independent of its path typing. A route $a_n\cdots a_1$ retains $\mathrm{PathHist}(\gamma)=(a_1,\ldots,a_n)$ even if another word has the same endpoint. Different downstream physical or computational payloads can use that transport mathematics only with their actual representations; payload independence is not automatic physical equivalence.



<!-- ATLAS-BEGIN AERA-V10-0005 -->
<figure class="atlas-figure" id="figure-10-8" data-atlas-id="AERA-V10-0005">
<img src="../assets/derived/8c9ffb4de92d4f7ff30f4a13d68d6b79ab3eaf7a042dd4ae090304ad90e0a72f.svg" style="width:100%" alt="Recoverability depends on the admitted return paths" />
<figcaption><strong>Figure 10.8. Recoverability depends on the admitted return paths.</strong> A witnessed object retains its carrier, ordered history, recovery/provenance witness and identity contract. In this explicitly finite graph the start is y and the supplied target identity class contains x′. Breadth-first closure reaches x′ in two steps through y→z₁→x′, with an alternative three-edge route through z₂ and z₃. Removing both incoming edges to x′ makes the target unreachable. Capacity restriction removes admitted paths but does not choose a preferred surviving route. The iterative closure starts with S₀={y}; each strict enlargement adds a vertex, so the finite process stabilizes and decides whether the supplied target class is reached. Its states do not recover a lost ordered word: that history must be retained separately. The source notion here is recoverable self-return to the identity class, not the stronger condition that every prefix preserves the identity. The finite calculation supplies neither an infinite reachability decision nor a native identity oracle. <span class="figure-conditions">Conditions: Five vertices and the displayed directed edge sets; Target identity class {x′} is supplied; provenance of the chosen path is retained.</span> <span class="figure-status">Calculated finite directed recovery with supplied identity class.</span> <a class="figure-section" href="#section-10-10">§10.10</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V10-0005 -->

## 10.11 Resolution depth, tori and finite invariants {#section-10-11}

Genesis, native §48 records a recursive Resolution-relation network $\mathrm{ViewNetwork}_R^{(d)}=(V_R,E_R,\rho_d,H_d)$. Its edges carry distinguishability and ordered-update data. A pure refinement changes readout with the underlying relational state fixed, so it does not move that state. A finer equivalence can distinguish previously merged states by the quotient proof in Section 10.16. Distinguishing two possible lifts does not select one. Consequently Resolution depth is neither relational distance nor an event-selection law.

Two cyclic readout coordinates give $T^2=S^1_A\times S^1_B$. Six coarse sectors on each factor give $36$ ordered cells by the product rule for finite sets. Returning to one angular coordinate permits different winding histories; even the winding pair $(m,n)\in\mathbb Z^2$ does not retain a full route word. A path with a forward/backward excursion and the constant path have equal winding, while their recorded words differ before a chosen equivalence removes the excursion. The source does not identify this torus with a physical projection fiber.

If $q:\mathrm{ObsHistDom}\to F$ maps more than $|F|$ distinguishable histories to a finite set, two have the same image: an injective assignment would require at least $|\mathrm{ObsHistDom}|$ image elements. This proves Theorem 50.1 and its corollary for finite residues, finite symmetry values and finite holonomy records. An infinite invariant may also lose information, but that conclusion requires its own analysis; the finite-cardinality proof is not silently extended.



<!-- ATLAS-BEGIN AERA-V10-0006 -->
<figure class="atlas-figure" id="figure-10-9" data-atlas-id="AERA-V10-0006">
<img src="../assets/derived/cb179cf38d9116d9c62904fe6bfbb4db0363be4f2cf2b7eda186fd10a3edfdac.svg" style="width:100%" alt="Two cyclic readouts form 36 ordered basin cells" />
<figcaption><strong>Figure 10.9. Two cyclic readouts form 36 ordered basin cells.</strong> The source supplies two cyclic readout coordinates, yielding the conventional torus T²=S¹A×S¹B. Partitioning each circle into the six ordered basin addresses gives 36 ordered cells. The illustration embeds this torus in Euclidean three-space with major radius 2 and minor radius 0.70; those lengths, lighting and shades are display choices, not native physical scales. The dark route winds once around the first circle and twice around the second; rear segments are deliberately overlaid so the complete route remains visible. Returning to an angular address does not identify complete histories. Even the integer winding pair fails to retain a full route word: a forward/backward excursion and a constant path both have winding (0,0). A finite invariant likewise cannot distinguish arbitrarily many histories without further structure. This visual is a readout carrier. Pure Resolution refinement holds the relational state fixed while changing its distinctions; it does not move a state along the torus or choose a lift. <span class="figure-conditions">Conditions: Two conventional cyclic coordinates, six ordered sectors each; Major radius 2, minor radius 0.70 and curve offset 0.035 are drawing choices.</span> <span class="figure-status">Calculated conventional toroidal embedding and finite product partition.</span> <a class="figure-section" href="#section-10-11">§10.11</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V10-0006 -->

## 10.12 Projection, lift selection and completion gates {#section-10-12}

The subscript R denotes the chosen Resolution, $\mathrm{LiftScale}$. The set $\operatorname{AdmitPre}_R(y)$ contains exactly the admissible lifts of the readout $y$. The inclusion permits a proper subset of the inverse image.

For a declared projection profile $\Pi:X\rightsquigarrow Y$, a readable seed $y$ has compatible preimage family $\Pi^{-1}(y)$. When the profile is a relation this is its inverse image relation, not an inverse function. Under the stated Resolution, capacity and History constraints,

$$\begin{equation}
 \mathrm{AdmitPre}_R(y)\subseteq\Pi^{-1}(y).
\end{equation} \tag{10.7}$$

Additional consistent constraints can intersect and narrow this family; they need not leave it nonempty. A singleton supplies uniqueness in that scope; multiplicity preserves unresolved alternatives. Neither is proved by the word "seed."

Genesis, native §52 factors selection into History-decorated candidates, a Bandwidth filter, a connection selector and a witness/completion gate. The first two stages do not choose among all surviving lifts. The selector supplies additional declared structure. The final gate decides whether the selected event can enter completed History. A selected but unwitnessed candidate remains distinct from a completed event. This is the operational reason source ancestry and identity witnesses cannot be replaced by a numerical score.

## 10.13 Automorphism identification and the natural-law cutoff {#section-10-13}

For a completed persistent object $P$, $\operatorname{Aut}_G(P)$ is the total group of admitted identity-preserving automorphisms when such a total group is well-defined. Before that closure one may have partial maps, a semigroup, a path category or a groupoid; the existence of a few reversible local maps does not supply a total action on an unfinished identity. This is the source's closure-before-total-group principle.

To identify the group with $SU(n)$, the source requires a complex $n$-dimensional realization, a positive Hermitian invariant, preservation of that invariant, determinant-one normalization and completeness of the admitted transformations. If a faithful representation $\rho$ has these properties, the first four give

$$\begin{equation}
 \rho(\operatorname{Aut}_G(P))\subseteq
 \{U:U^\dagger U=1,\ \det U=1\}=SU(n)
\end{equation} \tag{10.8}$$

after choosing an orthonormal basis. Completeness must give surjectivity; faithfulness supplies injectivity. Only then is the identification an isomorphism. Merely preserving a Hermitian form and determinant can produce a proper subgroup, so it is insufficient. Matrix size, a sphere label, six basin addresses or History length does not prove the required dimension or rank. The source therefore retains $SU(2)$ and $SU(3)$ as available targets, not established Genesis closures.

The cutoff in Genesis, native §56 is now precise: reusable Genesis mathematics can be stated without a specific Time-Space or Time-Shell realization, T/R pipeline, quantum field, QCD or gravity mechanism. A physical application may motivate new mathematics, but its abstract proof must identify which physical premises were removed and which assumptions remain. The earlier graviton and gravity chapters use their supplied physical realizations. This abstract chapter neither replaces them nor claims that every available mathematical carrier has already been realized in nature.



<!-- ATLAS-BEGIN AERA-V10-0126 -->
<figure class="atlas-figure" id="figure-10-10" data-atlas-id="AERA-V10-0126">
<img src="../assets/derived/1dbc9bc9af2ee07cb788497888659d1900e0e950f3bae73a5072d2ae7ba23a0d.svg" style="width:100%" alt="A faithful unitary subgroup need not fill SU(2)" />
<figcaption><strong>Figure 10.10. A faithful unitary subgroup need not fill SU(2).</strong> The diagonal matrices $U_\theta$=diag(e<sup>iθ</sup>,e<sup>−iθ</sup>) form a faithful copy of the circle group inside SU(2). Every matrix is unitary and has determinant one, yet this subgroup is proper. For instance the real matrix R=$\begin{bmatrix}\cos(\pi /4) & -\sin(\pi /4) \\ \sin(\pi /4) & \cos(\pi /4)\end{bmatrix}$ is unitary with determinant one and is not diagonal. Acting on (1,0), it produces (1,1)/√2. Under the stated Hopf/Bloch-ray coordinates this moves the north point to the positive x point, while every diagonal $U_\theta$ leaves the north ray fixed. The sphere is a space of state rays, not the three-dimensional SU(2) group manifold. This explicit counterexample shows why faithfulness, unitarity and determinant one are insufficient to identify a native automorphism group with all SU(n). The source’s additional completeness or surjectivity obligation is a separate mathematical assertion, and neither the symmetry name nor a cutoff principle supplies it automatically. <span class="figure-conditions">Conditions: Explicit diagonal circle subgroup and one non-diagonal SU(2) matrix; The sphere shows normalized state rays via the source sign convention.</span> <span class="figure-status">Calculated faithful proper subgroup with a state-ray orbit witness.</span> <a class="figure-section" href="#section-10-13">§10.13</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V10-0126 -->

## 10.14 Bandwidth, Resolution and witnessed realization {#section-10-14}

The five Astraeus books distinguish transformation capacity, readable distinction, ordered History and identity witnesses. This chapter develops their algebraic contracts. The source labels BA, RR, RL and UTO are local to those books; they are not new persistent QMO identifiers. The historical name Bandwidth Algebra does not by itself assert a ring, a vector space or a physical frequency interval.

## 10.15 Typed capacity and ordered words {#section-10-15}

Closing the transformations in BandGen under the stated operations generates the Bandwidth algebra.

Let the admitted organizational states be the objects of a typed path structure. A generator $a:x\to y$ is available only with its declared admissibility witness. The native structure of Astraeus Book 2 is

$$\begin{equation}
 \mathrm{BandAlgebra}_B=\operatorname{Cl}_{\rm comp}
       (\operatorname{BandGen}(B)\cup\{1_x\}).
\end{equation} \tag{10.9}$$

Here closure uses typed admissible composition and identities. A word $c=a_n\cdots a_1:x\to y$ defines an operative corridor only when every consecutive target and source match and its composite is admitted. Associativity is stipulated where the composites exist. If the scope is a category, all composites of matching arrows exist; a more restricted partial structure must state its associativity domain. Neither linear combinations nor subtraction are native consequences of this definition.

The empty word is $1_x$. A word and its evaluated endpoint operator have different types. A quotient relation may identify two evaluated operators while a History record retains both ordered words. Conversely, a History equivalence must be declared before different words can be identified. This separation is the content of BA-D3 and BA-D4 and of the S33 History contract, not an extra conservation law.

**Proposition.**

For a pure inclusion $i:\mathcal A_{B'}\hookrightarrow\mathrm{BandAlgebra}_B$ preserving types and witnesses, every corridor of $B'$ is a corridor of $B$. A corridor from $x$ to $y$ exists precisely when the admitted structure contains a composable word with these endpoints.

**Proof.**

Each generator and identity of $B'$ has its admitted image in $B$. Preservation of composition sends each finite word to the same typed composite in $B$. This proves the first assertion by induction on word length. The second is the definition of the composition closure: a word gives a corridor; every member of the generated closure is obtained by finitely many such compositions. If additional completion operations are allowed, their new elements require separate corridor definitions. ◻

This gives BA-L1 and BA-T6 without assuming a universal scalar capacity. The order here compares typed capacities by inclusion with provenance retained. Presentations with the same capacity can have different declared generators. For two substructures of one fixed ambient structure with inherited composition, their intersection is their meet when admitted in the family. Their join is the admitted composition closure of their union, when that closure exists in the ambient scope. Intersection is contained in each operand; every common substructure is contained in the intersection. Every substructure containing both operands contains their generated closure. These two observations prove the meet and join properties of BA-D7. They do not construct a join between unrelated carriers.

BandFull holds at x exactly when the set of available nonidentity generators under Bandwidth B is empty.

Let $\operatorname{NonIdGen}_B(x)$ be the available nonidentity generators at $x$, as in §28.51. The saturation definition is

$$\begin{equation}
 \operatorname{BandFull}_B(x)\ \Longleftrightarrow\
 \operatorname{NonIdGen}_B(x)=\varnothing.
\end{equation} \tag{10.10}$$

The identity may remain available, so saturation does not destroy the state. This proves BA-T3 directly. A modifier $M:\mathrm{BandAlgebra}_B\to\mathcal A_{B'}$ must be classified as restriction, expansion, redirection or mixed; persistence can remove incompatible generators and stabilize other composites. Without an inclusion and a specified valuation, no inequality between scalar "before" and "after" capacities follows. This is BA-T5.

A scalar valuation $\beta$ is additional data: it vanishes on the declared zero-capacity object, is monotone under pure inclusion and invariant under the declared structural isomorphisms. In a finite scope Book 2 offers

$$\begin{equation}
 \beta_R(B,x)=\log\bigl(1+|\rho_R(\operatorname{NonIdGen}_B(x))|\bigr).
\end{equation} \tag{10.11}$$

It is a candidate count readout, not the definition of $B$. At a fixed compatible readout, require the inclusion also to preserve the designated nonidentity generators. Then the finite image set cannot shrink and the increasing logarithm proves monotonicity. Inclusion of generated capacities alone gives no such conclusion for (10.11). Use this count on a capacity class only if all its presentations give the same value. Different readouts, infinite sets or different meanings of "free" require new hypotheses. The historical scalar $B_d$ can denote a declared $\beta_d(\mathrm{BandAlgebra}_B,d)$; it cannot silently replace the entire typed operator structure.



<!-- ATLAS-BEGIN AERA-V10-0009 -->
<figure class="atlas-figure" id="figure-10-11" data-atlas-id="AERA-V10-0009">
<img src="../assets/derived/f864b84a6915e7f725f8bf4f0c768334f41995d9c9d34033d90e29ee5d9c5956.svg" style="width:100%" alt="Capacity filters moves; Resolution merges their readouts" />
<figcaption><strong>Figure 10.11. Capacity filters moves; Resolution merges their readouts.</strong> The source capacity structure is generated by the admitted moves together with identities and their typed compositions. It need not have addition, subtraction or the structure of a ring. This finite example takes three free generators a,b,c at x. Full capacity admits all three; a smaller capacity admits only a,b. The fine readout distinguishes them, whereas the coarse readout identifies a and b while keeping c distinct. Consequently the four displayed visible class counts are 3,2,2,1 and β=ln(1+count) gives ln4,ln3,ln3,ln2. These are declared diagnostic values using natural logarithms, not calibrated physical bandwidth. A missing distinction and a missing move are different events. Identities remain available even when the free set is empty. Intersections and composition-closed joins require a common ambient typed structure; a generalized spectrum also requires its chosen species and variance, which are not supplied by the finite counting graphic. <span class="figure-conditions">Conditions: Three freely available move labels in a specified ambient typed system; Coarse readout merges a with b; β uses natural logarithms.</span> <span class="figure-status">Calculated finite generator and readout-class comparison.</span> <a class="figure-section" href="#section-10-15">§10.15</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V10-0009 -->

## 10.16 Readout congruences and the refinement proofs {#section-10-16}

The S33--S34 contract supplies a composition-preserving readout $\mathrm{BandRead}_R:\mathrm{BandAlgebra}_B\to\mathrm{ReadBand}_B^R$. Compare arrows of the same source and target throughout this family. The kernel of the readout is the typed *relation*

$$\begin{equation}
 K_R=\{(a,b):a,b\text{ are comparable and }\mathrm{BandRead}_R(a)=\mathrm{BandRead}_R(b)\}.
\end{equation} \tag{10.12}$$

Equality is reflexive, symmetric and transitive, so $K_R$ is an equivalence on each comparable class. If readout respects composition, equal images of composable pairs give equal images of their composites. For a partial composition, require in addition that replacing either factor by a comparable equivalent representative preserves whether the product is defined. Under this condition at each resolution, the kernel is a congruence on the admitted structure. Without it the set quotient remains available, but this argument need not define a quotient product. A schematic source expression $a-_{\rm formal}b\in K_R$ is read as $(a,b)\in K_R$; subtraction is not available in the general typed case. This is the scoped interpretation already required by the source, not an added ring.

The quotient has classes $[a]_R$ and product $[b]_R[a]_R=[ba]_R$ on the admitted domain. Congruence makes this product independent of representatives: replacing $a,b$ by equivalent ones leaves the output in the same class. The map $[a]_R\mapsto\mathrm{BandRead}_R(a)$ is a bijection onto the readout image within each comparable class. Combining these bijections requires retaining the types or showing that the images of distinct types are disjoint. This proves the represented quotient description of D61--D62. If the chosen target contains objects outside the image, they are not obtained from the quotient by this argument.

**Theorem.**

Suppose $R_i\preceq R_j$ means that $R_j$ is finer and $K_{R_j}\subseteq K_{R_i}$. Then

$$\begin{equation}
 q_{ji}:\mathrm{BandAlgebra}_B/K_{R_j}\longrightarrow\mathrm{BandAlgebra}_B/K_{R_i},
 \qquad q_{ji}([a]_{R_j})=[a]_{R_i}
\end{equation} \tag{10.13}$$

is well-defined on classes. It preserves admitted composition under the congruence hypotheses at both levels. For $R_i\preceq R_j\preceq R_k$, $q_{ji}q_{kj}=q_{ki}$. A distinction visible at $R_i$ remains visible at $R_j$.

**Proof.**

If $[a]_{R_j}=[b]_{R_j}$, then $(a,b)\in K_{R_j}\subseteq K_{R_i}$, so the proposed images are equal. Where the composition hypotheses above hold at both resolutions, products descend by the preceding congruence argument. Both sides of the composition identity send $[a]_{R_k}$ to $[a]_{R_i}$. If $[a]_{R_i}\ne[b]_{R_i}$ but their fine classes were equal, applying $q_{ji}$ would make the coarse classes equal, a contradiction. ◻

This proves L31--L32, the algebraic part of T8, RR-T3 and RL-L2. It does not treat nonmonotone sensors as a filtration. Such systems require the source's more general Resolution graph and explicitly supplied maps.

ResBlind contains exactly the parallel pairs of transformations that agree under every readout in the specified family.

The blind core is also a relation:

$$\begin{equation}
 K_\infty=\operatorname{ResBlind}(B)=\bigcap_R K_R.
\end{equation} \tag{10.14}$$

A pair lies in it exactly when every modeled readout identifies the pair. If $K_\infty$ is the diagonal, the family jointly separates all comparable distinct elements. If it contains a nondiagonal pair, that pair is invisible throughout the modeled family. These statements follow by expanding membership in an intersection; they prove L33 and T9. A single element $h$ is called invisible only relative to a declared comparison element, for example $(h,1_x)\in K_R$ for a loop at $x$. Writing $h\in K_R$ without that comparator would mix an element and a relation. The manuscript keeps this distinction explicit.

SepRes collects exactly those Resolutions that distinguish the two arguments.

For a pair $(a,b)$ define its visibility profile

$$\begin{equation}
 \mathrm{SepRes}(a,b)=\{R:[a]_R\ne[b]_R\}.
\end{equation} \tag{10.15}$$

In a filtration it is upward closed by the theorem. It is empty precisely for a blind-core pair. A first visibility Resolution is defined only if the profile has a least element; an infimum alone need not belong to the profile. For example the upper set $\{r\in\mathbb R:r>0\}$ has infimum zero but no first element. This implements RL5--RL7 without silently assuming a discrete or complete Resolution index.



<!-- ATLAS-BEGIN AERA-V10-0010 -->
<figure class="atlas-figure" id="figure-10-12" data-atlas-id="AERA-V10-0010">
<img src="../assets/derived/39caf92f62d76404155406381bf87e7ad2613b3c7471e6ef4169eaae29d09d6f.svg" style="width:95%" alt="Finer readouts split classes without moving the state" />
<figcaption><strong>Figure 10.12. Finer readouts split classes without moving the state.</strong> Use the explicitly supplied additive group ℤ/8ℤ and read an element modulo 8, 4 or 2. Equality of each readout defines its kernel congruence. The finest kernel is the diagonal, and K₈⊆K₄⊆K₂: coarse views merge elements that a finer view separates. Each vertical column depicts one unchanged underlying element. The quotient maps factor from finer to coarser readouts and commute with addition because the moduli divide eight. The intersection of the three kernels is the diagonal in this family, so these observations jointly separate this finite carrier. That conclusion is specific to the displayed family; a generic blind core can remain nontrivial. Pure refinement creates no state motion and selects no transport lift. The additive law in this example is an additional declared conventional realization, not a consequence of calling a native capacity structure an algebra. <span class="figure-conditions">Conditions: Underlying group ℤ/8ℤ with its explicit addition; Readouts are residue maps modulo 8, 4 and 2.</span> <span class="figure-status">Calculated finite nested quotient and congruence example.</span> <a class="figure-section" href="#section-10-16">§10.16</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V10-0010 -->



<!-- ATLAS-BEGIN AERA-V10-0127 -->
<figure class="atlas-figure" id="figure-10-13" data-atlas-id="AERA-V10-0127">
<img src="../assets/derived/efe84420a42ba213848dca3e1651e713b04594f6e7483be7ef235333d8fe820c.svg" style="width:100%" alt="An upward-closed visibility set can have no first visible level" />
<figcaption><strong>Figure 10.13. An upward-closed visibility set can have no first visible level.</strong> For two distinct states, a nested readout family makes their visibility set upward closed: once a finer view separates them, still finer compatible views do so. This alone does not give a least separating level. The discrete example sets qₖ constant for k&lt;3 and injective for k≥3, so its minimum visible level is three. The continuous-order example has r∈[0,∞), q₀ constant and qᵣ injective for every r&gt;0. Its visibility set is (0,∞), whose infimum zero is not in the set. For every visible r there is the smaller visible r/2, proving that there is no least one. The source’s threshold notation must therefore retain its minimum-existence condition or use an appropriate infimum with its different meaning. These numerical index families are explicit mathematical examples; a generic native Resolution order need not have been assigned real coordinates or a physical scale. <span class="figure-conditions">Conditions: Two-state carrier and explicitly nested constant/injective readouts; The right-hand nonattainment proof uses all positive real levels.</span> <span class="figure-status">Calculated least-element and nonattainment comparison.</span> <a class="figure-section" href="#section-10-16">§10.16</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V10-0127 -->

## 10.17 Formal identity, sections and geometric realization {#section-10-17}

A noninjective $\operatorname{ResObs}_R$ maps distinct formal identity classes to one observational class. Here the map reads formal classes at the indicated Resolution. With nested kernels on that domain a finer reading can split the observational class without changing its formal members. Indeed equal coarse images impose only membership in $K_{R_i}$; a pair outside $K_{R_j}$ has unequal fine images. This is the comparison in RR-T2, RR-T5 and RL-T2. For BA-L2 apply the same kernel test to parallel transformations. For BA-T2, test noninjectivity on the corridor operators themselves, as in §27.133. A collision of other inputs would not suffice. Readout of identical formal elements cannot distinguish them because a function has one value at each input. That is RR-T1, not a physical law that observations never involve interactions.

Every quotient in Equation (10.13) points back to the same $\mathcal A_B$. The equality $\rho_{R_i}=q_{ji}\rho_{R_j}$ proves the shared-origin part of BA-T1, S33 BA-T1 and RR-T4. It establishes origin in one formal structure; it does not imply a unique original element. A compatible family

$$\begin{equation}
 s=(s_R)_R,\qquad q_{ji}(s_{R_j})=s_{R_i}
\end{equation} \tag{10.16}$$

is an inverse-system section. A particular element $a$ supplies such a section $s_R=[a]_R$. The converse needs a lifting/completeness hypothesis; compatibility alone is not proof of an original-element witness. If two elements produce the same section, their pair lies in $K_\infty$, so uniqueness requires joint separation. Thus the source's "recoverable formal provenance chain" is retained as a recorded witness requirement, not inferred as a unique preimage from compatibility alone.

ReadGeom is the declared generalized spectrum of the Bandwidth algebra after quotienting by the distinctions hidden at the chosen Resolution. ResCong compares parallel formal transformations by what can be read out from them.

The source geometric notation is

$$\begin{equation}
 \mathrm{ReadGeom}_R(B)=\operatorname{Spec}_{\!T}(\mathcal A_B/\mathrm{ResCong}_R).
\end{equation} \tag{10.17}$$

S34 explicitly leaves the generalized spectrum species braced. A typed partial operator structure is not automatically a commutative ring, so ordinary affine $\operatorname{Spec}$ cannot be installed by notation. Even after choosing a geometric realization, its variance must be stated: ordinary ring spectra reverse ring homomorphisms. The algebraic coarsening arrows therefore do not by themselves prove identically directed geometry arrows. The Resolution Landscape includes actual realization/transition witnesses when geometric sections are used. The algebraic filtration proofs above remain valid independently of this open geometric implementation.

Changing $R$ with $\mathcal A_B$ fixed changes readout, not the generator closure. Changing $B$ may add an admitted generator while keeping the readout rule fixed. These two independent constructions prove BA-T4 and RR-T6. Neither claims that every physical intervention leaves all other variables fixed. For the candidate valuation in Equation (10.11), a coarser readout can count fewer distinct moves without removing a formal move; this is the explicit reason a count alone cannot diagnose formal capacity loss.



<!-- ATLAS-BEGIN AERA-V10-0011 -->
<figure class="atlas-figure" id="figure-10-14" data-atlas-id="AERA-V10-0011">
<img src="../assets/derived/952546a69edbfc3bb29c0eec2eec7968eddd520ffaba690e3f86ca551bc7b157.svg" style="width:100%" alt="Compatible finite readouts need not lift to an integer" />
<figcaption><strong>Figure 10.14. Compatible finite readouts need not lift to an integer.</strong> Read an integer modulo 2ᵏ for each positive integer k. Because three is invertible modulo every 2ᵏ, the unique residue rₖ solving 3rₖ≡−1 is well defined. The first values are 1,1,5,5,21,21,85,85,341. They are compatible under reduction, and each finite prefix is represented by the integer at its deepest level. If a single integer a represented the entire infinite family, 3a+1 would be divisible by every power of two. Its absolute value is finite, so it would have to vanish; a=−1/3 is not an integer. Thus a compatible section of the inverse system need not lift to an original integer. The earlier capacity diagnostic counts visible move classes, while the refinement factor maps enforce compatibility; neither asserts that this source-to-family map is onto. Joint separation of integer readouts supplies at most one lift, not existence. The infinite claim uses this proof; the plot merely displays initial levels. A generic geometric realization or generalized spectrum needs additional chosen structure and is not manufactured by the inverse-limit notation. <span class="figure-conditions">Conditions: Integer carrier and residue readouts modulo powers of two; The finite graphic displays nine levels; the caption supplies the infinite divisibility argument.</span> <span class="figure-status">Calculated inverse-system counterexample with an exact infinite proof.</span> <a class="figure-section" href="#section-10-17">§10.17</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V10-0011 -->

## 10.18 The realization firewall and quotient descent {#section-10-18}

Genesis, native §15 supplies a typed partial realization $\mathrm{PartReal}:X\rightharpoonup Y$ with a witness $\mathrm{RealWit}_\Lambda$. The witness records source-determined target structure, forgotten structure, the chosen equivalence and any external target inputs. Its domain matters. For an ordinary quotient $q:X\to X/{\sim}$ and a total map $f:X\to Y$, the factorization criterion is

$$\begin{equation}
 f=\bar f\circ q\quad\Longleftrightarrow\quad
 x\sim x'\ \Longrightarrow\ f(x)=f(x').
\end{equation} \tag{10.18}$$

If a factorization exists, equivalent inputs have the same class and therefore the same image. Conversely define $\bar f([x])=f(x)$; constancy makes it well-defined, and surjectivity of $q$ gives uniqueness. For a partial map, first require its domain to be saturated under the chosen equivalence or explicitly restrict the quotient domain. This proof does not identify outputs merely because a diagram was drawn.

For a target with its own admitted equivalence, a class-valued map can descend when equivalent inputs have equivalent outputs; a selected representative-valued map still needs a representative choice or equivariance law. Associated-bundle descent uses equivariance, with the group actions and quotient supplied. It is not literal constancy unless those actions make it so.

Source and target transports require an intertwining witness:

$$\begin{equation}
 \mathrm{PartReal}\circ T_X=T_Y\circ\mathrm{PartReal}
\end{equation} \tag{10.19}$$

on a common admitted domain. Equality, a specified natural isomorphism, gauge equivalence, unitary equivalence and a nonzero defect are different claims. If the equality holds for each compatible step, substitution proves it for a finite composed path. Without it, matching endpoint names cannot provide the missing relation. No complete quantum or gravitational target structure can be declared source-derived simply by placing it in the codomain of $\mathrm{PartReal}$. Each required target distinction must be supported by the source witness; external choices remain explicit.



<!-- ATLAS-BEGIN AERA-V10-0012 -->
<figure class="atlas-figure" id="figure-10-15" data-atlas-id="AERA-V10-0012">
<img src="../assets/derived/d231c9c234b3851846444dda212e4796f2eade1e76d50c0ecffc8e70b8639248.svg" style="width:100%" alt="A quotient value must be constant along every fiber" />
<figcaption><strong>Figure 10.15. A quotient value must be constant along every fiber.</strong> Let q:ℝ²→ℝ send (x,y) to x. Its fibers are vertical y-lines. On the displayed finite window f(x,y)=x² is constant on each fiber and therefore has the unique quotient function f̄(x)=x². In contrast g(x,y)=x²+y varies along every fiber, so no scalar-valued function of q alone can reproduce it. This is the source descent criterion: equality under the quotient must imply equality in the chosen target. A partial map must have a saturated domain or use an explicitly restricted quotient, otherwise the domain itself fails to descend. Equivariance into a target that also transforms is not literal constancy into a fixed scalar target and may instead support an associated construction. Intertwining with transport requires its displayed common-domain identity. The surfaces instantiate these mathematical tests without assigning an unprovided quantum or physical codomain to the native transduction interface. <span class="figure-conditions">Conditions: Real plane quotient q(x,y)=x; Surfaces use the same compact display window; neither supplies native dynamics.</span> <span class="figure-status">Calculated scalar descent and obstruction example.</span> <a class="figure-section" href="#section-10-18">§10.18</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V10-0012 -->

## 10.19 Unified Transduction Object and its mathematical interface {#section-10-19}

In the unified record TransObj, FibreChir specifies chirality on state fibers, TransAdm the admission data and TransHist the ordered histories. TransConn governs transport, TransGlue records how the pieces fit together and TransProv retains their provenance.

S36 collects the preceding data in the braced tuple

$$\begin{align}
 \mathrm{TransObj}=(&X,\mathsf D,\mathsf F,\mathrm{FibreChir},\mathrm{TransAdm},
                  \mathcal A_B,\mathsf L_R,\mathrm{TransHist},\mathsf I,\notag\\
              &\mathrm{TransConn},\mathsf{Hol},\mathrm{TransGlue},
                  \mathrm{TransProv},\mathsf{Trust}).
\end{align} \tag{10.20}$$

$X$ is the formal object/realization class; $\mathsf D$ is dependency structure; $\mathsf F$ assigns state fibers; $\mathrm{FibreChir}$ and $\mathrm{TransAdm}$ record organization and admitted lift families; $\mathcal A_B$ and $\mathsf L_R$ provide capacity and readout; $\mathrm{TransHist}$ and $\mathsf I$ provide ordered histories and identity witnesses; connection, holonomy and gluing carry their actual maps and witnesses; provenance and trust retain derivation, source and circularity status. Naming these fields does not construct their contents.

An address contains a handle, Resolution, Bandwidth, History, optional local domain and classifier scope. The operative view first restricts admitted capacity, then applies the declared readout, then reports the History-conditioned state with its formal-identity pointer. This order is an interface contract; arbitrary restriction and quotient operations are not assumed to commute.

A successful view must retain the formal-object handle, capacity structure, active congruence, History and classifier. Reading such records need not mutate formal identity. Transport instead validates admissibility, executes the permitted lift, appends its path, updates the relevant holonomy record, preserves or explicitly revises the identity-witness status, and retains provenance. An incomplete witness is reported as incomplete rather than manufactured.

UTO-L1--L3 and UTO-T1 are therefore conditional guarantees of an implementation satisfying those contracts. Multiple compatible views have one recorded formal origin even if their observable classes differ. UTO-T2 distinguishes presentation variation, persistence, observational conflation and hidden identity-breaking holonomy only when the required witness and holonomy data exist. A database returning a row is not itself a proof of the row's mathematical claims.

**Restriction and quotient in a set realization.** Let an admitted capacity select a subset $A\subseteq X$, and let $q:X\to X/{\sim}$ be the declared Resolution quotient. The restricted readout is $q|_A:A\to q(A)$, and



$$
A/({\sim}|_A)\ \longrightarrow\ q(A),\qquad [a]_A\longmapsto q(a) \tag{10.20a}
$$



is a bijection. It is well-defined and injective because both equivalence relations test equality of the same quotient value, and it is surjective by the definition of $q(A)$. However, returning from those readable classes to the original carrier gives



$$
q^{-1}(q(A))=\{x\in X:\text{some }a\in A\text{ satisfies }x\sim a\}. \tag{10.20b}
$$



This is the saturation of $A$; it equals $A$ precisely when every class meeting $A$ lies entirely in $A$. If a class contains an admitted and an excluded element, a quotient class alone cannot distinguish them. Thus restriction followed by readout is well-defined in this branch, but certifying admission from the quotient value alone requires saturation on the classes in question. Otherwise retain the admission test on representatives. Even when every representative is admitted, recovering the particular original state requires a singleton fiber or additional information that singles it out. The calculation proves the interface distinction without postulating that every typed Bandwidth structure is merely a subset, or supplying any missing transport witness.

Figure 10.16 organizes the fourteen roles in (10.20). Its eighth label HistStruct refers to the structure that records the ordered histories listed under TransHist. A single history is one item of that data. The labels Conn, Glue and Prov abbreviate the roles of TransConn, TransGlue and TransProv in this figure. The correspondence concerns positions and roles only.

<!-- ATLAS-BEGIN AERA-V10-0013 -->
<figure class="atlas-figure" id="figure-10-16" data-atlas-id="AERA-V10-0013">
<img src="../assets/derived/13ddfda2c827de15cbcb1c400cfb4e318c53bac1e43ae00bb5eefec36332b207.svg" style="width:100%" alt="The whole object separates structure, transport and evidence" />
<figcaption><strong>Figure 10.16. The whole object separates structure, transport and evidence.</strong> The universal transduction object keeps fourteen fields: objects X, dependency structure D, state fibers F, chirality χ, admissibility Adm, typed capacity A<sub>B</sub>, Resolution structure L<sub>R</sub>, history HistStruct, identity I, connection Conn, holonomy Hol, gluing Glue, provenance Prov and trust Trust. The four cards only group their roles. They neither identify these carriers nor prove that a proposed instance supplies every field. A view restricts scope and capacity, reads through the chosen Resolution and retains the history-conditioned state and identity pointer. A state transport additionally needs an admitted lift, witness checks, history update and any connection/holonomy data. Reading the object does not itself mutate its identity. Existing native constructions keep their supplied domains, while a generic missing realization, spectrum or physical map remains a separate task. The architecture introduces the complete interface without replacing those distinctions with a single untyped pipeline. <span class="figure-conditions">Conditions: All fourteen source fields remain distinct; The grouping asserts no product topology, metric or universal dynamics.</span> <span class="figure-status">Source-exact organizational whole-object record.</span> <a class="figure-section" href="#section-10-19">§10.19</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V10-0013 -->

## 10.20 Source boundaries carried into later constructions {#section-10-20}

The full Bandwidth and Resolution results above support the language, History, gluing and transport constructions that follow. They leave separate obligations for a generalized spectrum, geometric arrow variance, inverse-family lifting, global realization, numerical capacity calibration and physical readout. These local qualifications do not erase the proven quotient, refinement, corridor and descent statements. In particular the current native Genesis spin-2 and sector stress-energy constructions are retained at their own source-defined domains; this generic realization chapter neither proves an unrelated universal bridge nor reopens those supplied closures.

## 10.21 History, identity witnesses and transport {#section-10-21}

History is an ordered admissible path, not a clock coordinate and not merely its endpoint. Astraeus Books 4 and 5 make this distinction load-bearing. Their algebraic connection is separate from the smooth Hermitian connection of the current quantum-field handoff. This chapter retains both structures and the unconstructed interface between them.

## 10.22 Paths, prefixes and persistence {#section-10-22}

Let $X$ be a typed state domain with admitted directed transitions $\mathrm{AdmSteps}_H$. A finite History is

$$\begin{equation}
 h=e_n\cdots e_1:x_0\longrightarrow x_n,
 \qquad h|_k=e_k\cdots e_1.
\end{equation} \tag{10.21}$$

The empty path is $1_x$. Concatenation requires the target of the first path to be the source of the next and the joined word to be admitted. Ordered concatenation is associative, but no inverse transition is assumed. Thus the native path structure is not automatically a groupoid. Replacing an actual word by its endpoint pair loses the ordered sequence.

An identity witness $\mathrm{PathEvidence}_{\rm Id}(x,y;h)$ certifies membership in the same declared formal identity class under a specified invariant contract. Equal names, coordinates or images do not constitute such a witness. Witness transport $T_{\rm Id}(h)$ is distinct from state transport and obeys, on its stipulated domain,

$$\begin{equation}
 T_{\rm Id}(h_2h_1)=T_{\rm Id}(h_2)T_{\rm Id}(h_1).
\end{equation} \tag{10.22}$$

**Theorem.**

Assume an identity certificate for the empty path. If each segment has a valid witness joining its endpoints, the intermediate witness fibers match and the transports compose within the identity-preserving class, the full finite path transports an identity-preserving witness.

**Proof.**

The first segment has the property by hypothesis. Composing a certified prefix with the next certified segment remains in the class by closure. Induction proves the property for every prefix and for the full path. Equation (10.22) identifies the resulting transport with the ordered product of the segment transports. ◻

This is Book 4's Theorem A. It needs the witness closure law; admissible state transitions alone do not prove it.

IdPers requires a witness at every prefix of the History, whereas IdRecover tests the endpoint against the chosen invariant contract.

Endpoint recovery in §30.14 requires a certificate back to the start. For (10.23) assume the terminal certificate can be read in reverse. The last prefix gives a witness from $x_0$ to $x_n$. Strong History persistence requires one for every prefix:

$$\begin{equation}
 \mathrm{IdPers}_{\rm Id}(h)=1\ \Longrightarrow\
 \mathrm{IdRecover}_{\rm Id}(h)=1.
\end{equation} \tag{10.23}$$

Reading its certificate in reverse proves recovery without reversing the History. Its converse is false without extra assumptions: a sequence of identity labels $A,B,A$ has endpoint recovery but fails persistence at its middle prefix when $A\ne B$ under the chosen classifier. The labels illustrate the logic; they are not unprovided physical states. The reported T0--T7--T0 correlation $0.9631099269$ is evidence for the supplied experiment's recovery diagnostic, not exact equality at every intermediate stage and not a universal physical coefficient.

For a Helicon quotient descriptor $\mathrm{HelModeProj}(x)=\mathrm{HelQuotTag}_\alpha$, mode persistence requires $\mathrm{HelModeProj}(x_k)=\mathrm{HelQuotTag}_\alpha$ at each declared stage together with the selected invariant-residue witness. Equality of the terminal descriptor tests only return of that descriptor. For presentation changes under §27.105, Bandwidth varies only operative availability and Resolution only readable equivalence. Keep the global realization class and declared invariants fixed and require valid composable witness chains for each ordered pair of admitted times. Their composites certify formal identity. This is the conditional content of the recovered T4; it does not declare identity independent of every possible change in capacity or History.



<!-- ATLAS-BEGIN AERA-V10-0016 -->
<figure class="atlas-figure" id="figure-10-17" data-atlas-id="AERA-V10-0016">
<img src="../assets/derived/c621f1b208e9b72b1ce301a49353ecb82536aa41e3926619976395ab063834e0.svg" style="width:95%" alt="Returning to an identity is weaker than preserving every prefix" />
<figcaption><strong>Figure 10.17. Returning to an identity is weaker than preserving every prefix.</strong> The source history carrier records ordered admissible words and requires the relevant identity witnesses to compose. In the first declared three-state history, every prefix has identity label A. In the second the labels are A,B,A: the endpoint recovers A, but the middle prefix fails persistence. Thus the every-prefix condition implies the endpoint condition, while endpoint recovery does not imply persistence. The picture only assigns these identity labels; it does not infer them from coordinate proximity, a name or a digest. The intermediate states and route words remain records even when their final readout agrees. State transport and transport of the identity witness have separate contracts, and reversing a drawn arrow is not automatically an admitted inverse. A source diagnostic or empirical decimal does not become an exact universal invariant. The distinction complements the earlier finite recovery graph without equating its target reachability test with every-prefix persistence. <span class="figure-conditions">Conditions: Two explicitly labeled histories with three prefixes each; Identity labels are supplied witness data; no native physical trajectory is inferred.</span> <span class="figure-status">Calculated finite distinction between prefix persistence and recovery.</span> <a class="figure-section" href="#section-10-22">§10.22</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V10-0016 -->

## 10.23 Persistence closure and its existence condition {#section-10-23}

DepthRec records, at every depth from zero through D, the Resolution data, the algebra of transformations available at that Bandwidth and the Occupancy data. A readout quotient requires a congruence supplied by the Resolution model.

Book 4 retains the historical display $\mathrm{CloseState}_c=\mathrm{HistClose}(\sum_d\mathrm{CloseRes}_d\mathrm{CloseBand}_d\mathrm{CloseOcc}_d)$ and the phrase "chirality freedom tends to a local minimum" as historical witnesses. Their product, map and limit were not fully typed. Its subsequent algebraic construction instead keeps the depth record

$$\begin{equation}
 \mathrm{DepthRec}_D=((R_0,\mathcal A_{B_0},O_0),\ldots,
                         (R_D,\mathcal A_{B_D},O_D)).
\end{equation} \tag{10.24}$$

For an admitted closed regime, $\operatorname{AdmitNext}_B(x)$ lists the available successors. An identity-stable class permits only successors identity-equivalent to the starting state within that regime. The candidate $\operatorname{Cl}_P(x)$ is the least declared witness-closed, identity-stable class containing $x$, *when it exists*.

An ordinary least-closure construction is justified if the family of admitted classes containing $x$ is nonempty and its total intersection is admitted with every required witness. The intersection then contains $x$, belongs to the family and lies in every other member; this proves minimality. Finite intersections alone do not suffice. Take a point outside the natural numbers and adjoin it to every infinite tail of the natural numbers. Any finite nonempty intersection is again such a set, but their total intersection is just the extra point as a singleton, absent from the family. If the source's witness conditions do not survive intersection, this proof cannot be used. Existence is therefore not supplied by naming $\operatorname{Cl}_P$. The identity-stability condition is

$$\begin{equation}
 y\in\operatorname{AdmitNext}_B(x),\quad x\in C
 \quad\Longrightarrow\quad y\sim_{\rm Id}x
\end{equation} \tag{10.25}$$

for successors remaining in the declared regime. The persistent locus collects states with such a closure and a valid persistent witness chain. Its boundary additionally requires a specified topology. This Atlas typing is not asserted to recover the exact historical $\mathrm{HistClose}$ or to prove convergence of an unspecified minimization process.

ShellDomain is where the local shell realizations obtained from closure and admissible chirality data must lie.

The proposed localization action has type

$$\begin{equation}
 \mathrm{ChirLocal}_\chi:\mathcal P_{\rm cl}\times\mathcal C_{\rm adm}
                       \rightharpoonup\mathrm{ShellDomain}.
\end{equation} \tag{10.26}$$

It must preserve the declared invariant residue, realize admitted chirality consistently and have support associated with the selected persistent boundary. Its historical tensor-like glyph is not presumed to be an ordinary tensor product. Current native Mass supplies its specific bounded selector; current gravity supplies its own readable map. Neither makes every instance of Equation (10.26) exist by analogy.

Book 4's conditional Time-Shell persistence theorem follows as follows. Suppose the global realization class is unchanged, identity witnesses survive, chirality transport is identity-preserving or compensated, and $\mathrm{ChirLocal}_\chi$ respects those witnesses. Applying the last property to each pair of witnessed inputs makes their localized outputs equivalent. Composition of the output witness chain proves one formal localized-shell identity class through the path. This proves Theorem C precisely with its four source hypotheses; it does not construct the missing localization action.

In the eight-entry address ShellAddr, ShellChir records the chirality of the addressed shell. The last entry, AddrOrder, records ordering. The earlier address in (1.70) places Occupancy in that position.

Book 4's working shell and its addressed occurrence retain different fields:

$$\begin{align}
 \mathrm{TmShell}&=(\partial\mathrm{PersLocus},\mathrm{ChirLocal}_\chi,\mathrm{ShellProj},
              \operatorname{ResRead}_R,\operatorname{HistOrder},\operatorname{ShellInv}),\notag\\
 \mathrm{ShellAddr}&=(\Sigma_p,b,[\mathrm{ShellPath}]_{\rm Id},\mathrm{ShellChir},
                       \operatorname{ShellInv},\mathrm{ShellLevel},\mathrm{ShellBand},\mathrm{AddrOrder}).
\end{align} \tag{10.27}$$

The first record contains the persistent boundary, localization action, projection into a local readable presentation, Resolution readout, History-order labeling and invariant residue. In the second, $b$ lies on that boundary and $[\mathrm{ShellPath}]_{\rm Id}$ is the relevant identity-through-History class; $\Sigma_p$ retains its source address-field role, whose further type and realization are not inferred from its symbol. Chirality, invariant residue, Resolution, Bandwidth and the ordering field remain separate. These are the Atlas working interface records of Book 4, not recovered whole-object identities or a proof that all their maps are instantiated.



<!-- ATLAS-BEGIN AERA-V10-0017 -->
<figure class="atlas-figure" id="figure-10-18" data-atlas-id="AERA-V10-0017">
<img src="../assets/derived/4dcfc62974b7fd3d4944e59a903223db17d1f891dacc528ec1283bc65be65a76.svg" style="width:100%" alt="An intersection gives a least closure only when it stays admitted" />
<figcaption><strong>Figure 10.18. An intersection gives a least closure only when it stays admitted.</strong> For a starting set S={a}, the declared family A consists of {a}, {a,b}, {a,c} and {a,b,c}. It is nonempty and closed under intersections, so its intersection {a} belongs to A and is its least member. The family B contains only {a,b} and {a,c}; their intersection is not admitted in B, and neither member is below the other, so B has no least element. This finite counterexample isolates the hypothesis needed by the source least persistence-closure construction. In a full native application the closure conditions and required witnesses must also survive intersections; set containment alone does not establish that. The historical composition P<sub>c</sub>=ΦΣRBO is a distinct proposal and is not identified with the current Cl<sub>P</sub> merely by its closure name. A working Time-Shell record, a partial localization selector and a whole object likewise retain their separate domains and current source definitions. <span class="figure-conditions">Conditions: The two finite families are explicitly enumerated; Admission here is finite set-family membership; native witness conditions remain additional.</span> <span class="figure-status">Calculated finite intersection theorem and counterexample.</span> <a class="figure-section" href="#section-10-23">§10.23</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V10-0017 -->

## 10.24 Ordering labels and fixed-address refinement {#section-10-24}

At Resolution R, take the admitted boundary representatives b with a specified persistent History class. The brackets around the history indexed by b denote that class. If several choices are allowed without a selection rule, require both the ordering label and the readout to be independent of the choice. HistSlice selects the representatives with the requested label. HistView collects the resulting readable values at that Resolution. HistRead acts on each assigned History class.

For persistent History classes $\mathrm{PersClasses}_P$, a readout supplies $\mathrm{HistLabel}_R:\mathrm{PersClasses}_P\to\mathrm{OrderTags}_R$. A displayed clock label is an output, not the underlying path. For a selected label $o_*$, the source defines

$$\begin{equation}
\begin{aligned}
 \mathrm{HistSlice}_{R,o_*}&=\{b\in\partial\mathrm{PersLocus}:\mathrm{HistLabel}_R([h_b])=o_*\},\\
 \mathrm{HistView}_R(o_*)&=\{\mathrm{HistRead}_R([h_b]):b\in\mathrm{HistSlice}_{R,o_*}\}.
\end{aligned}
\end{equation} \tag{10.28}$$

On a common fixed source subset, identify each image with the quotient by equality of its readout values. For nested congruences, the forgetting map $[b]_{R_2}\mapsto[b]_{R_1}$ is well-defined and surjective: every coarse image has its representative $b$ and hence a fine image. This proves Book 4 Theorem B. Comparing different label maps additionally requires an explicit common-address identification; the proof does not assume that independently chosen labels select the same subset.

If $\mathrm{PersClasses}_P$ has a consistent partial order and $\mathrm{HistLabel}_R$ is order-preserving, $h\preceq h'$ implies $\mathrm{HistLabel}_R(h)\preceq \mathrm{HistLabel}_R(h')$. Transitivity of the target order makes the readable ordering consistent. This is Proposition D, a sufficient labeling condition. It does not derive a clock rate, duration, smooth metric or access to additional physical dimensions. Source labels S3 and S2 name continuity/readout domains; they are not silently read as topological spheres. If a later model independently types components as Time-Space directions, the source candidate $\operatorname{OpenDirs}_R(o_*)$ is the set of those directions not annihilated by the Resolution quotient at that address. This does not identify the established readout domain $\mathrm{HistView}_R(o_*)$ with literal access to extra physical dimensions; the direction realization and its projection are additional requirements.



<!-- ATLAS-BEGIN AERA-V10-0018 -->
<figure class="atlas-figure" id="figure-10-19" data-atlas-id="AERA-V10-0018">
<img src="../assets/derived/b5df031363fff0ddfc044d222b54cedb1f4a00f248ca607b12a3c3dd322e7206.svg" style="width:100%" alt="Refinement compares the same selected address" />
<figcaption><strong>Figure 10.19. Refinement compares the same selected address.</strong> The source fixed-address construction compares Resolution views only after choosing the same boundary selection and ordering o*. This finite example chooses the ordered subset (0,1,3,4) from six address labels. The fine equivalence distinguishes all four selected labels, while the coarse relation identifies {0,1} and {3,4}. The induced fine-to-coarse map is surjective and factors the coarse readout through the fine one. No state has moved when its class label changes. The two gray addresses are outside the selected domain, so they must not be silently included in the comparison. The circle is a layout for labels, not a claim that the native carrier is one-dimensional or has a physical clock. The spherical and dimensional language elsewhere in the source needs its own declared carriers; it is not inferred from the number of readout levels in this example. <span class="figure-conditions">Conditions: Selected ordered domain (0,1,3,4); Four singleton fine classes and two coarse classes.</span> <span class="figure-status">Calculated finite fixed-domain quotient comparison.</span> <a class="figure-section" href="#section-10-24">§10.24</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V10-0018 -->

## 10.25 Admissible lifts and connection selection {#section-10-25}

For a dependency arrow $f:U\to V$ and fibers $F(U),F(V)$, define

$$\begin{equation}
 \mathrm{LiftAdm}_f\subseteq F(U)\times F(V),\qquad
 \mathrm{LiftSet}_f(x)=\{y:\mathrm{LiftAdm}_f(x,y)\},\qquad
 \mathrm{LiftBand}_f^B(x)\subseteq\mathrm{LiftSet}_f(x).
\end{equation} \tag{10.29}$$

Given a proposed base step and starting state, $\mathrm{GuardPick}$ selects a lift only if at least one candidate meets the displayed conditions. Identifying the selected transport with smooth parallel transport requires a separate correspondence.

Typed admissibility, identity admissibility, compositional closure, gluing compatibility and transition-cocycle coherence are the recovered contracts A0--A4. They do not assert universal lift existence, uniqueness or invertibility. A connection selector

$$\begin{equation}
 \mathrm{GuardPick}(f,x\mid R,B,h,E,\chi)
\end{equation} \tag{10.30}$$

may select a horizontal lift in the restricted family. The source's selection policy preserves ancestry, transported chirality, invariant residue, typing and contextual admissibility before minimizing unsupported additional structure. This is a constraint order, not an algorithm that guarantees a unique minimizer. Hidden tie-breakers are not allowed.

The outcomes distinguish no lift, unique lift, multiple lifts, type mismatch, admissibility failure, composition failure and unresolved selection. Multiplicity is branching data, not automatically curvature. Once selections are supplied along a path $\gamma=f_n\cdots f_1$, PickTrans carries the initial state through the chosen lifts in order. Its domain consists of starts at which each step accepts the state and controls reached so far. Fix the same selector, initial controls and update rule for both routes. Pass the updated controls to the second segment. At starts where both evaluations exist and can be compared, composition coherence gives the declared transport equivalence

$$\begin{equation}
 \mathrm{PickTrans}^{\mathsf{Conn}}_{\gamma_2\gamma_1}
   \sim\mathrm{PickTrans}^{\mathsf{Conn}}_{\gamma_2}\circ\mathrm{PickTrans}^{\mathsf{Conn}}_{\gamma_1}.
\end{equation} \tag{10.31}$$

For a longer word, assume equivalent partial results remain comparable and equivalent after every required continuation. Apply (10.31) to the last segment and the prefix. Substitution of the prefix product under this compatibility gives HC-T1 by induction from a single step. Strict coherence on the common domain suffices for literal equality there. If a selected lift becomes unavailable under capacity restriction, that selected execution becomes unavailable in that regime, though a different lift of the same base path may remain while its already recorded History remains provenance. This proves HC-T4 without deleting the earlier event.



<!-- ATLAS-BEGIN AERA-V10-0019 -->
<figure class="atlas-figure" id="figure-10-20" data-atlas-id="AERA-V10-0019">
<img src="../assets/derived/c6e242cfc4ec000544dab920ad13d51e12cbd0a186f4af64b0fa7db5791041bf.svg" style="width:100%" alt="A fiber of possible lifts is not a selected event" />
<figcaption><strong>Figure 10.20. A fiber of possible lifts is not a selected event.</strong> The displayed finite realization starts with a fixed state over U and three possible target states above the same readable point V. Their heights merely distinguish fiber elements. A capacity condition removes one candidate and leaves two; an additional selector chooses the middle survivor. This choice is extra data, not a theorem obtained from the nonempty filtered set. A completion gate then asks whether the chosen candidate has all required witnesses. The source lift construction uses an inverse image together with endpoint, capacity and compatibility constraints; it is not an inverse function and may be empty. Composability and common domains must be checked before sequential selected lifts can be compared. Multiple candidates do not by themselves imply a connection defect or curvature. The figure makes the separate contracts visible without asserting that the native source has supplied a universal selector or event law for every proposed interface. <span class="figure-conditions">Conditions: Three explicitly listed target representatives share one projection; Capacity keeps two and an independently supplied selector chooses one.</span> <span class="figure-status">Declared finite admissible-lift and event-gate illustration.</span> <a class="figure-section" href="#section-10-25">§10.25</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V10-0019 -->

## 10.26 Same-endpoint defects and holonomy {#section-10-26}

For two paths with the same endpoints, FlatGap compares the states reached from a common admitted starting state. Require both transports and the comparison of their outputs to be defined.

$$\begin{equation}
 \mathrm{FlatGap}_{\mathsf{Conn}}(\gamma_1,\gamma_2;x)=
 \mathrm{LiftMismatch}\bigl(\mathrm{PickTrans}^{\mathsf{Conn}}_{\gamma_1}x,
                   \mathrm{PickTrans}^{\mathsf{Conn}}_{\gamma_2}x\bigr).
\end{equation} \tag{10.32}$$

$\mathrm{LiftMismatch}$ is a declared same-type comparison; its zero notation can mean equality or an explicitly chosen equivalence, not necessarily a real norm. A flat scope has zero defect for every admitted same-endpoint pair. Base endpoint equality alone does not force lifted equality: two maps into the same fiber may take $x$ to different points. That is HC-T2. For a square, compare $\mathrm{PickTrans}^{\mathsf{Conn}}_{hf}x$ with $\mathrm{PickTrans}^{\mathsf{Conn}}_{kg}x$. Inverse transport is unnecessary for this comparison and is not fabricated to close a loop.

Here HistEnd denotes the endpoint observation at the chosen Resolution. Use the active readout or a function of it. If a returned state differs only in a distinction killed by that readout, then $\operatorname{HistEnd}_R(\mathrm{PickTrans}^{\mathsf{Conn}}_\gamma x)=\operatorname{HistEnd}_R(x)$ even with nontrivial formal return action. This is HC-T3 and the recovered T6. For example a two-point fiber exchanged by a loop and a readout constant on that fiber supplies a finite countermodel to "readable closure implies formal return." It is a logical witness, not a claimed physical loop.

Identity holonomy is instead the returned action on identity-witness data, modulo the declared witness equivalence. A hidden identity-breaking loop returns to the same readable endpoint class while transporting the actual starting witness outside its original Identity class. A nonidentity action that fixes this class fails the second test. The same two-point construction, when the points are distinct identity classes, demonstrates the possible T5 behavior. Different paths may also preserve identity; History and identity are therefore neither equal nor interchangeable.

For component actions $A_1,\ldots,A_n$ the total action is

$$\begin{equation}
 A_{\rm tot}=A_n\cdots A_1.
\end{equation} \tag{10.33}$$

If this product is identity-equivalent, total identity holonomy is trivial even when individual factors are not. This proves HC-T5. In a group, $A$ followed by $A^{-1}$ is a simple instance; inverses are used only in that declared example. No additive cancellation is assumed in a general composition structure.

The chirality-to-identity action remains a conditional proposal. ChirGap denotes the chirality defect and I the declared identity invariants. The sensitivity predicate $\mathrm{IdSens}_{\rm Id}(\mathrm{ChirGap},I)$ tests whether the defect acts on those invariants. For T7 require a closed readable loop whose chirality action changes the initial chirality class, moves the selected witness outside its identity class and leaves that displacement uncompensated. With these hypotheses, the total witness action is nontrivial by the stated action/compensation criterion. A nonzero chirality label alone is not a proof: its identity action could be trivial or could be compensated. No universal missing action is installed by this conditional theorem.



<!-- ATLAS-BEGIN AERA-V10-0020 -->
<figure class="atlas-figure" id="figure-10-21" data-atlas-id="AERA-V10-0020">
<img src="../assets/derived/feb9d4771fed397e40c3b4f1485f248494638e9a3bb1fdddb9b23c852c6bb722.svg" style="width:100%" alt="Two routes can share an endpoint and carry different states" />
<figcaption><strong>Figure 10.21. Two routes can share an endpoint and carry different states.</strong> Choose a square base with a two-element fiber at each vertex. Assign identity transport to three edges and the flip X to the edge from (1,0) to (1,1). Starting in the upper state, the lower/right route γ arrives in the lower fiber state while the left/upper route η arrives in the upper one. Their base endpoint is the same, but their ordered transports differ. The coarse readout q identifies both fiber states, so it cannot detect this defect. The comparison is explicitly equality of the two finite fiber states; no intrinsic numerical norm is assumed. Because X is an involution in the supplied two-state permutation group, two flips compensate exactly. That inverse exists here by construction and must not be inferred for every native partial transport. The source’s physical response requires an additional completed readout that distinguishes the hidden states; a route label or this finite example does not itself supply that response. <span class="figure-conditions">Conditions: Square base, two-point fibers and one declared flip edge; Fiber height is only display geometry; comparison is finite state equality.</span> <span class="figure-status">Calculated finite transport holonomy with an explicitly coarse readout.</span> <a class="figure-section" href="#section-10-26">§10.26</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V10-0020 -->

## 10.27 Finite Resolution squares and route memory {#section-10-27}

The Hydrogen scaffold holds the quantum anchor fixed across fresh and prior two-hydrogen histories and adds four contextual fields: chirality, adjacency, corridor and persistent memory. At the access-set level, refinement is set union. For a base set $S$ and two features $a,b$,

$$\begin{equation}
 (S\cup\{a\})\cup\{b\}=(S\cup\{b\})\cup\{a\}.
\end{equation} \tag{10.34}$$

Associativity and commutativity prove zero base defect in each pairwise square, HC-T6. There are $\binom42=6$ direction pairs and $4!=24$ orders adding all four features. These numbers count base access paths; they do not compute the six state-lift defects.

For any nonzero state defect with this fixed zero base defect, the nontriviality lies in the selected lifted transport rather than in set union. This is HC-T7. In the restricted model of §31.125, all six pairs preserve the payload and final access set while distinguishing the two orders in History. Both backgrounds have that same defect class. Inferring the operative physical transport from the access set alone remains unjustified. A hidden route can matter physically only if a completed gravitational readout distinguishes states identified by the relevant quantum/readout map. The required response is not supplied by a history label or by the number of paths.

For conditions $\theta$, the route family $\mathcal F_{\rm route}(x)=\bigcup_\theta\Gamma_\theta(x)$ can differ between states with the same visible endpoint. Invariant residue is a constraint on a route, not the route word itself. Thus equal residue and equal endpoints do not imply path equivalence. If the selected transports along two such paths differ under the chosen comparator, some admitted input distinguishes them. This need not hold at every input. This proves HC-T8 with its nonflatness hypothesis.



<!-- ATLAS-BEGIN AERA-V10-0021 -->
<figure class="atlas-figure" id="figure-10-22" data-atlas-id="AERA-V10-0021">
<img src="../assets/derived/5cf21c2117585589acca42c5fa1922b9e00b1aa20983b483d460d21fae466af7.svg" style="width:100%" alt="Four access features give sixteen sets and twenty-four orders" />
<figcaption><strong>Figure 10.22. Four access features give sixteen sets and twenty-four orders.</strong> The source access structure uses four features: chirality, adjacency, corridor and memory. Their subsets form a Boolean four-cube with sixteen vertices. The left image uses a declared linear projection of four binary coordinates into three drawing coordinates and is not an embedding of four-dimensional physical space. The right matrix lists all twenty-four orders of acquiring the four features, one color per feature. There are six unordered pairs of feature directions; this is different from counting every two-face of the cube. Set union reaches the same final access set in every complete order and has zero base defect. The four lifts are additional inputs to the six comparisons at the empty context. In §31.125 the reveal rule preserves the payload and records the different orders. Any physical interpretation of a hidden route requires the completed state transport, comparator and physical readout specified by its own interface. <span class="figure-conditions">Conditions: Four binary access flags and the displayed linear drawing projection; The plotted edges show access alone. The reveal lifts require the additional rule in §31.125.</span> <span class="figure-status">Calculated boolean subset lattice and complete-order enumeration.</span> <a class="figure-section" href="#section-10-27">§10.27</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V10-0021 -->

## 10.28 Möbius, differential and pipeline interfaces {#section-10-28}

The complete ordered formation and relational continuation, with separate roles for all sixteen regions, is developed in [Nature — The T0–R7 Corridors](#chapter-N). There the fixed conditions of the relational model constrain an active responding manifold. A separately specified evolving environmental memory is a different coupled model; neither description by itself supplies the missing representation-level connection map discussed here.

The standard Möbius carrier is

$$\begin{equation}
 ([0,1]\times(-1,1))/((0,\eta)\sim(1,-\eta)).
\end{equation} \tag{10.35}$$

One circuit reverses the local transverse sign; applying the seam identification twice returns it. A transported component sensitive to that sign can carry a nontrivial one-circuit action. This does not prove that the Universe is that carrier or that every identity witness is orientation-sensitive. The source's work-layer coordinate at a basin $0<b<1$ is

$$\begin{equation}
 N_b(\eta)=\begin{cases}b(1+\eta),&-1<\eta\leq0,\\
                         b+(1-b)\eta,&0\leq\eta<1.
             \end{cases}
\end{equation} \tag{10.36}$$

Both branches give $b$ at zero. Their positive slopes make the map strictly increasing with endpoint limits zero and one; the inverse is $(y-b)/b$ below $b$ and $(y-b)/(1-b)$ above it. It is generally only piecewise differentiable there. These coordinate facts do not promote the work-layer color interpretation to native canonical dynamics.

Along $\gamma$, the chosen algebraic connection gives transport $\mathrm{PickTrans}^{\mathsf{Conn}}_{\gamma}$. The map $\Phi$ would represent the result on the smooth side, where $\operatorname{PT}_{\nabla}$ denotes parallel transport for the stated connection. Comparing the routes requires that representation.

The residue bundle in Quantum Gravity has its supplied Hermitian connection $\nabla$ and curvature $R^F=\nabla^2$. A representation $\Phi$ relating algebraic selected transport to smooth parallel transport would require

$$\begin{equation}
 \Phi(\mathrm{PickTrans}^{\mathsf{Conn}}_{\gamma}x)
       \sim\operatorname{PT}_{\nabla}(\gamma)\Phi(x)
\end{equation} \tag{10.37}$$

with typed source, target and comparison. The source marks this interface open. Until it is provided, the native path defect is not identified with the differential curvature tensor. Similarly a product of gauge transition matrices around a loop is a representation-level example, not the definition of every transduction connection.

Pipeline 1's T0--T7 environment and Pipeline 2's relational readouts supply admissibility context, not a universal holonomy operator. T0--T4 are explicitly time-independent in the supplied source; T5 is a persistence-thickening threshold, not automatically a conventional time-dependent differential equation. Pipeline 2 can read inherited chirality but cannot manufacture or erase its ancestry. The native Mass and gravity parts state the source-supported physical handoffs. Neither a connection defect nor a historical Helicon recurrence is automatically the native graviton constructed in the graviton construction.



<!-- ATLAS-BEGIN AERA-V10-0128 -->
<figure class="atlas-figure" id="figure-10-23" data-atlas-id="AERA-V10-0128">
<img src="../assets/derived/6c56008ab8a0b81fe2c3b146896c4662891b3e46b604f3de223c503a557c75c0.svg" style="width:100%" alt="A Möbius seam reverses transverse orientation after one circuit" />
<figcaption><strong>Figure 10.23. A Möbius seam reverses transverse orientation after one circuit.</strong> The source carrier identifies (0,η) with (1,−η) for −1&lt;η&lt;1. The left image uses the standard embedded strip ((R+v cos(u/2)) cos u,(R+v cos(u/2)) sin u,v sin(u/2)) with R=1.55 and display width |v|≤0.48. The transverse chart coordinate changes sign after one circuit and returns after two; the seam and opposite local arrows make that transition visible. The colors show a local sign convention and are not a globally consistent orientation. Separately, N<sub>b</sub>(η)=b(1+η) below zero and b+(1−b)η above zero is continuous, strictly increasing and has endpoint limits zero and one for 0&lt;b&lt;1. The branches have equal derivative at zero only for b=1/2; the inverse uses (y−b)/b or (y−b)/(1−b). The open interval endpoints are shown as limits. Neither construction identifies the universe with this carrier, and the source’s comparison between algebraic selected transport and the supplied Hermitian connection remains an additional typed interface. <span class="figure-conditions">Conditions: Standard embedded strip with an explicit local sign chart; Three b values:0.2,0.5,0.8; open-domain endpoints shown as limits.</span> <span class="figure-status">Calculated conventional möbius embedding and exact piecewise coordinate.</span> <a class="figure-section" href="#section-10-28">§10.28</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V10-0128 -->

## 10.29 Typed language, identity and mathematical transport {#section-10-29}

The following interfaces state when a relation, representation or construction is mathematically meaningful. The current definitions govern each construction; matching names do not identify objects or supply missing maps.

### 10.30 Names, occurrences, records and persistent objects {#section-10-30}

SourceAddr locates the particular source occurrence in the record system.

A mathematical description distinguishes a name from an occurrence, an address from an object, and an object from a displayed representation. These distinctions require separate sets. Let $N$ be names, $O$ persistent object identities, $U$ source occurrences, $A$ source addresses, and $R$ records. An occurrence has a source address and a witnessed spelling; a record describes an object in a specified source version. The native intent is represented by typed relations

$$\mathcal N\subseteq N\times O,\qquad
 \mathcal U\subseteq U\times O,\qquad
 \operatorname{SourceAddr}:U\longrightarrow A. \tag{10.38}$$

The name relation is deliberately not presumed injective, total, or even single-valued. An overloaded word can name distinct objects in distinct scopes, while several aliases can name the same object. A persistent handle identifies an object; it does not establish that every source assertion about that handle is true. The meaning of each occurrence depends on its declared semantic scope.

Two records can have the same bytes without having the same provenance. Conversely, two displays can denote one mathematical object without having the same bytes. SHA-256 identity supports a content-reference relationship, not a theorem of semantic equivalence. The two occurrences remain distinct even when their contents agree.

**Proposition.**

Suppose a finite alias graph gives each nonterminal node exactly one outgoing alias edge and has no directed cycle. Every alias resolves to a unique terminal node.

**Proof.**

Follow the unique outgoing edge whenever one exists. An infinite walk in a finite graph repeats a node, producing a directed cycle, so the walk terminates. At every step there is at most one continuation. Its terminal node is therefore unique. If either acyclicity or single-valuedness is removed, this proof fails: a cycle need not terminate, and a fork can reach different terminals. ◻

This result gives a terminating, single-valued interpretation for the stated finite alias relation. It is not an assertion that every naming convention satisfies those hypotheses.



<!-- ATLAS-BEGIN AERA-V10-0022 -->
<figure class="atlas-figure" id="figure-10-24" data-atlas-id="AERA-V10-0022">
<img src="../assets/derived/4c1570b4a19749a19b421cbdf4408592a96e2698ccffe6f2693400ef08befd30.svg" style="width:100%" alt="Names, source occurrences and persistent objects stay distinct" />
<figcaption><strong>Figure 10.24. Names, source occurrences and persistent objects stay distinct.</strong> The source distinguishes names N, persistent object identities O, source occurrences U, source addresses A and records R. A spelling occurrence has its own address and witness, while contextual denotation links a name to an object. Two aliases may refer to one object, and the same glyph can refer to different objects in different contexts. Repeated bytes or the same digest do not erase occurrence provenance or supply a complete identity proof. The right examples isolate alias resolution: the finite functional acyclic graph a→b→c has a unique terminal c from each starting point; the fork a→b and a→c is not functional, and the cycle a→b→a does not terminate. Resolving the latter cases needs an additional explicit policy and must not be guessed from spelling. The diagram is a source-role and finite algorithm comparison, not a semantic theorem equating named mathematical or physical constructions. <span class="figure-conditions">Conditions: Finite alias graphs and declared termination contract; Name denotation, occurrence address and persistent identity are different maps.</span> <span class="figure-status">Typed source-role diagram and finite alias counterexamples.</span> <a class="figure-section" href="#section-10-30">§10.30</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V10-0022 -->

### 10.31 Native lexical inventories and the canonical Normalize glyph {#section-10-31}

The recovered linguistic inventory in Original Tome, source sections 22 and 23 is finite and source-specific. Its twenty roots are retained with their semantic roles:

Root. Native role.

AEL. Topology.

AR. Inheritance.

ARKA. Architect.

DA. Occupancy.

EN. Identity.

ERA. Environment.

GEN. Genesis.

KAI. Configuration.

KOR. Collapse or realization.

NAE. Basin or expression.

NOR. Normalization.

REL. Relationship.

RIN. Persistence.

SERA. Continuity.

SHA. Boundary.

TAL. Stabilization.

TOR. Closure.

VARA. Storm or instability.

VE. Propagation.

VEL. Field.

The fifteen family labels are not another list of objects with identical meanings. Their documented semantic ranges are:

Family. Range.

AE. Authority, inheritance, active continuity, projection.

AEL. Topology, structure, geometry.

AI. Reception, containment, internal continuity, dependency.

DA. Occupancy, presence.

EN. Identity, self, existence.

KOR. Collapse, realization, resolution, identity formation.

NA. Expression, manifestation, basin.

REL. Relation, connection, adjacency.

RIN. Persistence, duration, stability.

SERA. Continuity, source, cause, flow.

SHA. Boundary, containment, location, separation.

TAL. Stabilization, retention, resistance.

TOR. Closure, completion.

VE. Propagation, travel, direction.

VEL. Field, environment, medium.

These linguistic roles do not by themselves supply a numerical evolution law, an energy scale, or a Hilbert-space operator. The distinction between a native name and a mathematical realization is essential.

The seven native operator signs have the following designations:

Operator sign and designation.

Architect operator ·°· --- Closure. Closure.

Architect operator .·· .° --- Redistribute. Redistribute.

Architect operator ■ .· ■ --- Normalize. Normalize, Nor.

Architect operator ·· --- Propagate. Propagate.

Architect operator ··° ·° --- Destabilize. Destabilize.

Architect operator .°. --- Stabilize. Stabilize.

Architect operator .· --- Inherit. Inherit.

For Normalize, the authorized publication sequence is

■ .· ■, with linguistic designation Nor. Its native meaning remains anchored continuity rebalance, bounded recursive re-centering, and stabilization checkpoint alignment. Neither this sign nor the name Nor identifies the operation with a vector norm, division by a norm, or any newly invented normalization formula.

The thirteen compounds retain their structural meanings. Selected entries also give an ordinary-language gloss.

Compound. Recovered gloss.

AELRIN. Persistent topology; mountain.

DARIN. Persistent occupancy.

GENKOR. Genesis collapse.

GENKOREN. Genesis collapse identity.

GENVEL. Genesis Field.

KAI-AR-EN-RIN. Bound inherited persistent identity.

KAISHA. Configuration boundary.

KOREN. Collapse identity; realized identity.

RELRIN. Persistent relationship; friend.

SHARIN. Persistent boundary; home.

SHATOR. Closed or controlled boundary; gate.

TALRIN. Stabilized persistence; strength.

VERIN. Persistent propagation path; road.

These glosses occur both in historical Section 22.7 and the current GR/QMO canonical language registry; they are not inferred by mechanically concatenating English meanings. The five phrase records likewise retain their actual readings:

Phrase. Recovered gloss.

EN AR EN. Identity inherits identity; remain yourself.

GEN KOR EN. Genesis collapses into identity.

RIN TAL AEL. Persistence stabilizes topology.

SHA DA REL. Boundary occupancy relationship.

VEL VE TOR. Field propagation closure.

The four aspect records are MA (potential or unresolved), NAI (failed, absent, broken or negated), RU (ongoing or propagating), and TA (completed, resolved or closed). These are source resolution-state roles, not confidence levels or empirical truth values. A completed construction need not be a proved theorem.

Architect, Flow and Borrowed are the three registered script layers. Their alphabets, operators, parser, renderer and provenance remain script-specific. Common, Scholar, Architect and Poetic are the four registered presentation registers. The historical rendering contract uses accessible glosses, explicit definitions and qualifications, construction/operator detail, and metaphor or cadence, respectively. It preserves persistent handles, evidence class and mathematical status across registers. A poetic rendering supplies no additional theorem, and a script transcription supplies no missing grammar rule. These finite values are verified against the current retained language records; their historical synthesis schemas remain source-scoped. The complete native records accompany the complete mathematical corpus. The finite witness set supports a grammar interface; it is not evidence that arbitrary root concatenation has a defined mathematical meaning.



<!-- ATLAS-BEGIN AERA-V10-0023 -->
<figure class="atlas-figure" id="figure-10-25" data-atlas-id="AERA-V10-0023">
<img src="../assets/derived/5c472eeec25e8875aa6a53c0f20bacf204d2b6dd6235cf42f495e8f2d6c5ed8b.svg" style="width:100%" alt="The native root vocabulary fixes twenty structural roles" />
<figcaption><strong>Figure 10.25. The native root vocabulary fixes twenty structural roles.</strong> The twenty root labels and their structural roles are taken from the chapter’s native register: AEL topology, AR inheritance, ARKA architect, DA occupancy, EN identity, ERA environment, GEN genesis, KAI configuration, KOR collapse or realization, NAE basin or expression, NOR normalization, REL relationship, RIN persistence, SERA continuity, SHA boundary, TAL stabilization, TOR closure, VARA storm or instability, VE propagation and VEL field. KOR is shortened to realization on the card; the full role is retained here. The Normalize glyph is reproduced as ■ .· ■. Its native meaning is anchored continuity rebalance, bounded recursive recentering and stabilization-checkpoint alignment, not automatically v/||v||. The source also registers families, compounds, phrases and four aspects; those are not claimed to be fully enumerated by this root plate. Native aspect markers are not empirical truth grades or confidence scores. A conventional operator translation still requires its typed semantics and witness. <span class="figure-conditions">Conditions: Twenty registered roots; concise card glosses retain the full caption meaning; The Normalize glyph is reproduced without redesigning its source semantics.</span> <span class="figure-status">Source-exact lexical register and normalize glyph.</span> <a class="figure-section" href="#section-10-31">§10.31</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V10-0023 -->

### 10.32 Syntax, typing and meaning-preserving script conversion {#section-10-32}

Let $\Sigma^*$ be finite strings over an explicitly chosen alphabet. A lexer is a partial map to a tagged token sequence. Tags distinguish roots, operators, aspects, boundaries and literals even when their visible characters coincide. A parser is a partial map from token sequences to ordered syntax trees. The grammar must state which compounds and scope attachments are admitted; a list of examples does not define every production. Historical Chapters 12, 16, 22 and 23 provide native components and examples, but do not warrant filling an unprovided production rule.

For a context $\Gamma$, typed application has the familiar conditional form

$$\frac{\Gamma\vdash f:A\to B\qquad\Gamma\vdash x:A}
      {\Gamma\vdash f(x):B}. \tag{10.39}$$

An operator word needs a supplied domain and codomain before this rule can be used. An aspect attaches to its declared subtree, not indiscriminately to every word in a phrase. Boundary pronouns and source-dependent scope rules remain explicit where the native grammar does not select one parse.

Let $\operatorname{parse}_s$ denote lexing followed by parsing on admitted strings of script $s$. A translation $T_{st}$ is meaning-preserving on an admitted set only when there is a specified correspondence of trees and interpretations such that

$$[\![\operatorname{parse}_t(T_{st}w)]\!]
 =[\![\operatorname{parse}_s(w)]\!]. \tag{10.40}$$

The brackets here mean interpretation of a typed tree. Equal visible spellings are neither necessary nor sufficient for this equality. A reversible script conversion also needs a round-trip condition on the admitted strings or their explicitly declared equivalence classes. Original spellings and source status accompany converted displays, so translation cannot silently turn a provisional native claim into a proved mathematical statement.



<!-- ATLAS-BEGIN AERA-V10-0131 -->
<figure class="atlas-figure" id="figure-10-26" data-atlas-id="AERA-V10-0131">
<img src="../assets/derived/8e7421f1904eb5198fc8a426b3f789270b26a5257c434dba2d943acfd230f1cc.svg" style="width:100%" alt="Two encodings agree through a typed syntax tree" />
<figcaption><strong>Figure 10.26. Two encodings agree through a typed syntax tree.</strong> The declared miniature grammar has applications op(arg) with identifier names. One encoder renders f(x); another renders the JSON array [&quot;apply&quot;,&quot;f&quot;,&quot;x&quot;]. Their parsers return the same abstract syntax tree, and conversion T is defined by parsing the first representation and rendering the second. The check is on this admitted grammar, not on arbitrary texts or all native glyphs. Give f the signature A→B and x type A; the application then has type B. With A and B distinct, f(z) for z:B fails that signature even though its syntax parses. A native registered word or an English gloss is not by itself an operator signature, type derivation or physical interpretation. Scope, provenance and status must be carried across a genuine representation conversion. Round-trip syntax agreement does not promote a historically named object into a present mathematical construction or empirical truth. The native lexicon has its own separate exact register figure. <span class="figure-conditions">Conditions: Explicit miniature application grammar with two encodings; Declared distinct types A,B,C and supplied operator signatures.</span> <span class="figure-status">Calculated finite syntax-tree conversion and type-checking contract.</span> <a class="figure-section" href="#section-10-32">§10.32</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V10-0131 -->

### 10.33 Equivalence, proximity and quotient constructions {#section-10-33}

The equivalence proposals in Original Tome, source sections 11, 12 and 21 need a chosen invariant map $I:X\to Z$. Define

$$x\sim_I y\quad\Longleftrightarrow\quad I(x)=I(y). \tag{10.41}$$

Reflexivity, symmetry and transitivity follow respectively from those properties of equality in $Z$. Thus $X/{\sim_I}$ is defined. A function $f:X\to Y$ descends to that quotient exactly when it is constant on every class: if $x\sim_I y$, then $f(x)=f(y)$. Necessity follows by evaluating the putative quotient function at $[x]=[y]$; sufficiency follows by setting $\bar f([x])=f(x)$ and using the condition to remove representative choice. For a partial $f$, its domain must also be a union of complete classes.

**Qualification.**

Historical §21.15 distinguishes proximity from equivalence. The distance test there cannot by itself define quotient classes in general. For $\varepsilon>0$ in the real line, the points $0$, $3\varepsilon/4$, and $3\varepsilon/2$ have successive distances below $\varepsilon$, but the first and third do not. Hence $d(x,y)<\varepsilon$ is not transitive. One must specify a clustering rule, an actual equivalence invariant, or retain proximity as a relation. None of those alternatives is selected merely by calling a tolerance an equivalence.

Likewise, equivalence of observational readouts is relative to an admitted observation family. It does not imply equality of hidden states, source histories, or all possible future responses. This is the same distinction used in the resolution-fiber constructions above.



<!-- ATLAS-BEGIN AERA-V10-0024 -->
<figure class="atlas-figure" id="figure-10-27" data-atlas-id="AERA-V10-0024">
<img src="../assets/derived/255d5dce16ddf1d276246576f259176eccbf041ac9a0a6fe9c15240fde9090d8.svg" style="width:100%" alt="Proximity is not an equivalence relation" />
<figcaption><strong>Figure 10.27. Proximity is not an equivalence relation.</strong> With ε&gt;0, take three real points a=0, b=0.75ε and c=1.5ε. The first two and the last two are ε-close, but the endpoints are not, so threshold proximity fails transitivity. It therefore cannot be used as an equivalence relation without an additional construction such as a specified closure, which changes the relation. In contrast, equality of the fixed function I(x,y)=x²+y² is reflexive, symmetric and transitive and partitions the plane into its level sets. The two displayed circles are examples of these classes. Equality of this selected observation is still weaker than equality of the full point or a complete native identity witness. A partial equivalence statement must also respect its domain; a proposed quotient should use complete classes or a clearly restricted relation. The source distinguishes these mathematical conditions from contextual names, directionality and physical identification. <span class="figure-conditions">Conditions: Three real points at the declared spacings; Squared radius is the chosen observational invariant.</span> <span class="figure-status">Calculated finite nontransitivity and invariant-equivalence examples.</span> <a class="figure-section" href="#section-10-33">§10.33</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V10-0024 -->

### 10.34 Projections and the Genesis domain restriction {#section-10-34}

For a linear endomorphism $P:V\to V$, algebraic projection means $P^2=P$. Every $v$ decomposes as

$$v=Pv+(v-Pv),\qquad Pv\in\operatorname{im}P,
 \quad P(v-Pv)=0. \tag{10.42}$$

If $w\in\operatorname{im}P\cap\ker P$, write $w=Pu$; then $w=P^2u=Pw=0$. Therefore $V=\operatorname{im}P\oplus\ker P$. The complementary projection $I-P$ satisfies $(I-P)^2=I-P$ and $P(I-P)=(I-P)P=0$. Orthogonality is an additional condition: for a bounded self-adjoint $P$ on a Hilbert space, $\langle Pu,v-Pv\rangle=\langle u,P(v-Pv)\rangle=0$. Idempotence alone does not make an oblique projection orthogonal.

Historical Chapters 12, 15 and 20 use several projection interfaces. A projection of mathematical state, a display projection, and a graph edge labelled as a projection are different types. A commuting diagram $P_Y f=fP_X$ requires the displayed domains $f:X\to Y$ and projections on $X,Y$; it is not established by the word "projection" on two records. Trace formulas additionally require a finite-dimensional setting or the appropriate trace-class products. These conditions are retained in the current quantum chapter.

The native Genesis creation and annihilation maps are a concrete example where domain discipline changes an asserted identity. With

$$|s\rangle=\frac{|+\rangle+|-\rangle}{\sqrt2},\qquad
 |a\rangle=\frac{|+\rangle-|-\rangle}{\sqrt2}, \tag{10.43}$$

the verified composition is $\mathrm{MoteAnnih}^\dagger \mathrm{MoteAnnih}=|s\rangle\langle s|$, while $\mathrm{MoteAnnih}\,\mathrm{MoteAnnih}^\dagger=I$ on the vacuum subspace. Thus the first composition fixes $|s\rangle$, annihilates $|a\rangle$, and sends each chirality basis vector to $(|+\rangle+|-\rangle)/2$. It is not the identity on the complete two-dimensional mote space. The derivation and downstream qualification are given in the gravity reconstruction. The separate White-State Core typing question is not settled by this projection correction.



<!-- ATLAS-BEGIN AERA-V10-0025 -->
<figure class="atlas-figure" id="figure-10-28" data-atlas-id="AERA-V10-0025">
<img src="../assets/derived/202f2ebfe6673667b09a81f2ab02ba569d37cb732ba29a881e657f28e1d33ec9.svg" style="width:100%" alt="Idempotence does not make a projection orthogonal" />
<figcaption><strong>Figure 10.28. Idempotence does not make a projection orthogonal.</strong> The left example uses P(x,y,z)=(x−z,y,0). It is idempotent, has image the xy-plane and kernel span(1,0,1), and decomposes v=(0.6,0.8,1) into Pv=(−0.4,0.8,0) and v−Pv=(1,0,1). These summands are not orthogonal, so P²=P alone does not imply P=P†. In the native products in this figure, G denotes MoteAnnih and its dagger denotes the adjoint. Separately, the native construction defines |s⟩=(|+⟩+|−⟩)/√2 and |a⟩=(|+⟩−|−⟩)/√2. Its verified composition MoteAnnih†MoteAnnih=|s⟩⟨s| fixes |s⟩, kills |a⟩ and sends either chirality basis vector to (|+⟩+|−⟩)/2. The reverse composition GG† is identity on the vacuum subspace. These are different carrier statements; MoteAnnih†MoteAnnih is not the identity on the full mote space. The separate White-State Core typing question is not settled by this correction. The conventional oblique geometry illustrates the algebra without replacing the supplied native operator. <span class="figure-conditions">Conditions: Euclidean ℝ³ for the explicit oblique comparison; Native two-state basis is orthonormal with the stated √2 normalization.</span> <span class="figure-status">Calculated oblique decomposition with exact native rank-one domain statement.</span> <a class="figure-section" href="#section-10-34">§10.34</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V10-0025 -->

### 10.35 Recursion, inheritance and closure {#section-10-35}

The recursion and inheritance rules in the original Tome (§§15.1–15.6), with the handoffs of §16.5, lead to typed chains

$$X_0\xrightarrow{F_0}X_1\xrightarrow{F_1}X_2\longrightarrow\cdots. \tag{10.44}$$

They are iterations of one endomorphism only if the state spaces and maps are identified in the prescribed way. If invariants $I_n:X_n\to Z$ satisfy $I_{n+1}F_n=I_n$, then induction gives $I_n(F_{n-1}\cdots F_0x)=I_0(x)$ for every admitted finite chain. The base case is the assumed one-step identity; substituting it after the induction hypothesis proves the next step. This establishes finite transport of the chosen invariant, not convergence of an infinite recursion.

A fixed point solves $F(x)=x$. Its existence and uniqueness require additional hypotheses. For example, a self-map with Lipschitz constant strictly below one on a nonempty complete metric space supplies those hypotheses; a native use of the word "stabilize" does not supply them. The identity map has every point fixed and a translation $x\mapsto x+1$ on $\mathbb R$ has none. The source's recursive and stabilization intentions therefore remain distinct from a general fixed-point theorem.

Where a closure operator on subsets is explicitly intended, its contract is extensivity $S\subseteq C(S)$, monotonicity, and idempotence $C(C(S))=C(S)$. These are additional axioms, not consequences of naming a native operator Closure. A normalized protofactorization similarly needs a nonzero vector, a chosen norm and a specified selection rule before division by that norm is meaningful. The current mass selector and native Genesis operators keep their supplied definitions rather than inheriting an arbitrary historical normalization rule.



<!-- ATLAS-BEGIN AERA-V10-0026 -->
<figure class="atlas-figure" id="figure-10-29" data-atlas-id="AERA-V10-0026">
<img src="../assets/derived/927a595d8c238f6b5cfa67475f1718d801185dfd0f47cc71290f8dd075add69d.svg" style="width:100%" alt="A chosen invariant can cross different state spaces" />
<figcaption><strong>Figure 10.29. A chosen invariant can cross different state spaces.</strong> Specify F₀:ℝ²→ℝ³ by F₀(a,b)=(a,b/2,b/2) and F₁:ℝ³→ℝ² by F₁(x,y,z)=(x+y,z). The chosen invariant on each carrier is the sum of its coordinates. Both maps preserve it, and the initial state (0.6,0.4) passes through (0.6,0.2,0.2) to (0.8,0.2). The simplex is the positive unit-sum slice of the intermediate carrier, not physical space. The one-step identities imply the invariant for any compatible finite concatenation of such maps. They do not make the maps iterations of a single endomorphism or prove convergence of an infinite chain. Fixed-point existence, uniqueness and attraction need their own assumptions. Likewise an operator named Closure requires additional extensivity, monotonicity and idempotence axioms if it is intended as a set closure. Directed continuation becomes an equivalence only with the relevant reflexivity, composition and reversal conditions; an inherited scalar alone supplies none of those properties. <span class="figure-conditions">Conditions: Two explicitly supplied linear maps with different carriers; The positive unit-sum slice is display geometry for the intermediate state.</span> <span class="figure-status">Calculated finite typed chain with an exact sum invariant.</span> <a class="figure-section" href="#section-10-35">§10.35</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V10-0026 -->

### 10.36 Information measures and what they prove {#section-10-36}

Historical §§16.2–16.7 supply the channel comparisons used here. For finite probability laws on the same alphabet, using natural logarithms in the derivation and $0\log0=0$,

$$H(p)=-\sum_xp_x\log p_x,\qquad
 D(p\Vert q)=\sum_{x:p_x>0}p_x\log\frac{p_x}{q_x}. \tag{10.45}$$

If $p_x>0,q_x=0$, the divergence is infinite. Otherwise $\log u\leq u-1$, applied to $u=q_x/p_x$, gives

$$-D(p\Vert q)\leq\sum_{x:p_x>0}(q_x-p_x)\leq0. \tag{10.46}$$

Equality requires $q_x=p_x$ on the support and no remaining mass outside it, so $D=0$ exactly when the distributions agree. For a joint law,

$$I(X;Y)=D(p_{XY}\Vert p_Xp_Y)=H(X)+H(Y)-H(X,Y)\geq0. \tag{10.47}$$

The entropy identity follows by expanding the logarithm and summing each marginal. Zero mutual information means independence of the selected random variables. Positive mutual information does not determine a causal direction, a dynamical law, or a unique mechanism of transduction.

For a finite channel $p(y\mid x)$, capacity is $\max_{p_X}I(X;Y)$. The probability simplex is compact and the finite entropy expression is continuous, so the maximum exists. More general channels require an admissible input family, possible cost constraints, and usually a supremum rather than an unqualified maximum. Such channel capacity must not be identified with native capacity witnesses without a specified channel realization.

For a finite Markov chain $X\to Y\to Z$, conditional independence gives $I(X;Z\mid Y)=0$. Applying the chain rule in its two orders yields

$$I(X;Y)=I(X;Y,Z)=I(X;Z)+I(X;Y\mid Z)\geq I(X;Z). \tag{10.48}$$

The last term is an average of nonnegative conditional divergences. This is the data-processing inequality under the stated Markov condition. It is not a proof that every operation called a projection has this property without a probability model.

If an encoder $E:X\to Y$ has decoder $D$ with $DE=I_X$, then $E$ is injective: $E(x)=E(x')$ implies $x=DE(x)=DE(x')=x'$. This is a precise lossless-recovery condition. It differs from equality of an aggregate entropy, which need not identify individual states. For a density matrix, unitary conjugation preserves eigenvalues and hence $S(\rho)=-\operatorname{Tr}(\rho\log\rho)$; this statement assumes the entropy exists. It does not authorize substituting the complete complex SLD tensor for a real metric. The current information geometry uses the separate symmetric metric and antisymmetric component derived earlier.



<!-- ATLAS-BEGIN AERA-V10-0027 -->
<figure class="atlas-figure" id="figure-10-30" data-atlas-id="AERA-V10-0027">
<img src="../assets/derived/224798e46ffaac03311d67fec2124088bf43e5054e72b57ca0ebb2869ba2b204.svg" style="width:100%" alt="A second noisy channel cannot restore the lost information" />
<figcaption><strong>Figure 10.30. A second noisy channel cannot restore the lost information.</strong> Let X be a uniform binary variable, $Y=X\oplus N_\varepsilon$ and $Z=Y\oplus N_\delta$, where the independent Bernoulli errors have respective probabilities $\varepsilon$ and $\delta$ and are independent of the input. The chain X→Y→Z is Markov by construction. The composed crossover probability is q=ε+δ−2εδ, so I(X;Y)=1−h₂(ε) and I(X;Z)=1−h₂(q), using base-two logarithms and 0log0=0. For the displayed error range [0,0.5], the latter cannot exceed the former. The plot has no empirical inputs; it is an exact comparison family. The binary symmetric channel’s uniform-input value also equals its capacity under the declared unconstrained binary input choice, rather than defining every native capacity. Entropy and relative entropy require probability laws, and KL expressions need their support conventions. Positive mutual information alone supplies no causal direction; this example has a causal Markov construction because that structure was explicitly assigned. Quantum channel typing and normalization receive a separate figure. <span class="figure-conditions">Conditions: Uniform binary input and independent binary error variables; Base-two logarithms; both error probabilities lie between zero and one half.</span> <span class="figure-status">Calculated finite binary symmetric Markov channels.</span> <a class="figure-section" href="#section-10-36">§10.36</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V10-0027 -->

### 10.37 Relations, translations and dependency preservation {#section-10-37}

Original Tome, source sections 17, 20 and 21 distinguish equality, equivalence, dependence, realization, projection, containment and causal assertions. Their endpoints and directions are part of the relation. A graph map $(f_V,f_E)$ preserves incidence only when

$$s'f_E=f_Vs,\qquad t'f_E=f_Vt, \tag{10.49}$$

and a typed map must preserve the declared edge type as well. A causal claim requires its own mathematical and empirical support; it cannot be manufactured by relabelling a dependency arrow.

For an algebraic translation, a homomorphism must preserve the specified operations. For a categorical translation, a functor must preserve identities and composition. If $F(gf)=F(g)F(f)$ and $F(I_X)=I_{F(X)}$, then equivalent decompositions of the same source arrow have the same image. This does not imply that $F$ is faithful, full, invertible, or physically realized. Each additional claim needs its own hypothesis. Translation between a native structural object and a field-theoretic model therefore records the actual map and retained invariants, not merely corresponding names. Current quantum and gravitational constructions supersede the historical placeholders wherever their maps have actually been supplied.

For a finite dependency graph, the reachable dependency set from $S_0$ is obtained by $S_{n+1}=S_n\cup\operatorname{DepNext}(S_n)$. Every strict step adds a vertex, so after at most the number of vertices it stabilizes. Induction shows that $S_n$ contains exactly the vertices reachable by a walk of at most $n$ steps, including $S_0$. The stabilized set is therefore the least successor-closed superset of $S_0$. This finite closure procedure supports provenance traversal; it is not a proof of the endpoint claims.

**Qualification.**

Historical §28.12 distinguishes accumulation of evidence from the status of a claim. Historical §12.10 allows earlier claims to become unresolved. Appending a source record preserves the earlier record, but a later contradiction can require withdrawing an active claim. Similarly, correcting the meaning of an unchanged QMO identifier can retire an edge rather than extend the old graph. The current publication preserves the historical evidence and the change ledger while selecting current supported relationships. It does not impose monotonic inclusion of superseded API 4.3 edges.

Thus an interpretation, an implementation check, a mathematical proof and an empirical validation remain separate evidence classes. This typed discipline makes the linguistic and computational interfaces usable without turning their historical assertions into unsupported physics.



GraphSrc sends an edge of the target graph to the vertex where that edge starts. GraphTgt sends an edge of the target graph to the vertex where that edge ends.

<!-- ATLAS-BEGIN AERA-V10-0028 -->
<figure class="atlas-figure" id="figure-10-31" data-atlas-id="AERA-V10-0028">
<img src="../assets/derived/3aab558d12ddd078aee6f1630be3c1a35a0e5d6a4b208e69a7b9feec0f2fd620.svg" style="width:100%" alt="A graph translation must preserve both endpoint maps" />
<figcaption><strong>Figure 10.31. A graph translation must preserve both endpoint maps.</strong> The declared source has vertices u,v,w and three tagged directed edges e₁:u→w, e₂:v→w and e₃:u→v. Map u and v to a, w to b, and the edges to α:a→b, β:a→b and ℓ:a→a. Both source and target incidence squares commute. The two parallel target edges remain distinct because the edge carrier is retained, even though their endpoint pairs agree. Any relation types must also be preserved. Extending a general semantic translation to categories requires the corresponding identity and composition laws on its admitted domains; names or arrows alone do not prove them. The source’s append-only histories, classification maps and record schemas likewise carry separate contracts. A record append does not prove exactly-once execution or truth, and a classification does not recover a complete persistent object. The finite graph gives the incidence requirement a precise visual without asserting a physical coupling or causal pathway. <span class="figure-conditions">Conditions: Explicit vertex map and edge-occurrence map; Three distinct target edge tags are retained, including two parallel edges.</span> <span class="figure-status">Calculated finite directed multigraph homomorphism.</span> <a class="figure-section" href="#section-10-37">§10.37</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V10-0028 -->

### 10.38 Scoped information, restriction and spectral selection {#section-10-38}

For a specified information family, a view $v=P\rho(x)$ may discard distinctions. The inclusion $\mathcal I(v)\subseteq\mathcal I(\rho(x))\subseteq\mathcal I(x)$ in (12.210) is an admitted information-accounting contract, not a theorem for every transformation called a view. Likewise the dotted union in (12.221) records carried and residual information; it is not a universal additive entropy law. The exact linear residue $I-P$ was proved above. For a general map, fibers or an independently specified residue bundle replace that algebraic complement. Invariant preservation with changed representations is $I_Y(\Pi x)=T_\Pi(I_Xx)$ on the admitted constraint domain. Equality without $T_\Pi$ is a special case, not a type-free rule.

For an inclusion $j:\partial X\hookrightarrow X$, with $X$ including its boundary and a function $u$ defined on $X$, restriction is

$$j^*u=u\circ j=u|_{\partial X}. \tag{10.50}$$

Composition proves $(j\circ k)^*=k^*j^*$ wherever the maps are defined. For continuous functions on a compact closure, the sup norm obeys $\|u|_{\partial X}\|_\infty\leq\|u\|_\infty$. This proves a bounded restriction in that setting, not a Sobolev trace theorem for arbitrary classes. Changing the function space requires the corresponding trace existence and boundary-regularity hypotheses. The bulk object, its trace and a boundary realization remain different types.

For a self-adjoint operator $A$, the spectral theorem in (12.228) supplies a projection-valued measure on the Borel subsets of the real line $E$ and

$$A=\int_{\mathbb R}\lambda\,dE(\lambda),\qquad
 E(\Delta)E(\Lambda)=E(\Delta\cap\Lambda),\qquad
 E(\Delta)^*=E(\Delta). \tag{10.51}$$

For an unbounded $A$ its operator domain consists of vectors with finite $\int\lambda^2\,d\langle\psi,E(\lambda)\psi\rangle$; the integral is not an everywhere-defined bounded matrix. In finite dimension, $A=\sum_j\lambda_jP_j$ with orthogonal eigenspace projectors, and $E(\Delta)=\sum_{\lambda_j\in\Delta}P_j$. Multiplication and $P_iP_j=\delta_{ij}P_j$ prove the displayed projector identities. The actual current finite-fiber construction and its proof are in Equation (3.24). This comparison does not supply an unspecified native measurement, nor does every selector become a spectral projector.



<!-- ATLAS-BEGIN AERA-V10-0029 -->
<figure class="atlas-figure" id="figure-10-32" data-atlas-id="AERA-V10-0029">
<img src="../assets/derived/b410f890560f64a631da95f0f1b92dbe25cebfaa6eb3e71f9aa7c35b8669a728.svg" style="width:100%" alt="Boundary restriction reads a field and can lose its interior" />
<figcaption><strong>Figure 10.32. Boundary restriction reads a field and can lose its interior.</strong> Let M be the closed unit ball in ℝ³, j its boundary inclusion and u(x,y,z)=x²+y²+z²+2z. On the sphere r=1, j*u=1+2z=1+2cosθ, with range [−1,3]. Restriction is contravariant and its sup norm is bounded by the bulk sup norm in this explicitly compact continuous-function setting. It is not a general Sobolev trace theorem without the required regularity assumptions. The interior field v=1−r² is nonzero at the center but has zero trace, demonstrating a lost residue and noninjectivity. A complete image-plus-residue reconstruction requires an actual complementary map and compatibility rule; entropy is not universally additive between them. The supporting representation, domain/image/residue and complementary-channel equations retain that scope. The source’s spectral restriction requires a supplied self-adjoint operator and spectral measure; a separate finite projector figure instantiates that construction without identifying it with this geometric boundary trace. <span class="figure-conditions">Conditions: Closed Euclidean unit ball, continuous scalar fields and ordinary boundary inclusion; Scalar color scale is −1 to 3; no observed physical data or native length is assigned.</span> <span class="figure-status">Calculated scalar trace with a noninjective residue example.</span> <a class="figure-section" href="#section-10-38">§10.38</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V10-0029 -->



<!-- ATLAS-BEGIN AERA-V10-0132 -->
<figure class="atlas-figure" id="figure-10-33" data-atlas-id="AERA-V10-0132">
<img src="../assets/derived/6614044d4a08ca64f059ac6e0d287c0acd28b338a35e0b259b956bbe33998fcf.svg" style="width:100%" alt="A spectral band selects an orthogonal subspace" />
<figcaption><strong>Figure 10.33. A spectral band selects an orthogonal subspace.</strong> Choose the real Hilbert space ℝ³ with its Euclidean inner product, Q=R<sub>z</sub>(π/6)R<sub>y</sub>(π/5) and A=Qdiag(−1,1,3)Qᵀ. Its orthogonal spectral projectors are Eⱼ=qⱼqⱼᵀ, where qⱼ are Q’s columns. For Δ={−1,1}, EΔ projects onto the first two eigenvectors; for Λ={1,3}, EΛ projects onto the last two. Their product selects the intersection eigenvalue 1. The left vector Q(0.6,0.3,0.7) decomposes into its selected component Q(0.6,0.3,0) and discarded third component. The right masks are written in the eigenbasis, not as the same matrices in ambient coordinates. All claims are finite-dimensional exact checks. A generic spectral restriction requires a supplied self-adjoint operator and its projection-valued measure; unbounded operators additionally retain their spectral domain and integrability conditions. This example does not provide an unassigned native measurement or identify spectral selection with geometric boundary restriction. <span class="figure-conditions">Conditions: Euclidean ℝ³, explicit rotations and eigenvalues −1,1,3; Finite spectral bands and a specified comparison vector.</span> <span class="figure-status">Calculated finite self-adjoint spectral measure and band intersection.</span> <a class="figure-section" href="#section-10-38">§10.38</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V10-0132 -->

### 10.39 Weighted recursion, continuation and localization {#section-10-39}

The source aggregate and translated functional have the distinct forms

$$G_D^{\rm hist}=\sum_{d=0}^{D}\mathrm{CloseRes}_d\mathrm{CloseBand}_d\mathrm{CloseOcc}_d,\qquad
 \mathcal R_{\rm hist}[x]=\sum_{d=0}^{D}w_dE_d[x]. \tag{10.52}$$

They are the conditional synthesis examples (12.258) and (12.313), not a new formula for the current Genesis field, native mass or the open Vera update $\mathcal G_D$. The first needs compatible products and common output units; the second needs an actual configuration space, weights and scalar functionals. For finite $D$, constant weights and differentiable $E_d$, linearity gives $D\mathcal R_{\rm hist}[x](v)=\sum_dw_dDE_d[x](v)$. If weights depend on $x$, the product terms $\sum_dDw_d[x](v)E_d[x]$ must be included. An infinite depth sum requires convergence and justified differentiation; a word such as harmonic does not provide either.

ThreshClose returns one when the threshold bound is met.

The source closure example is the predicate

$$\operatorname{ThreshClose}_\Theta(x)=\mathbf1_{\{K(x)\leq\Theta\}}. \tag{10.53}$$

It requires a specified real criterion and threshold and does not imply that native closure is universally binary. Topological closure, fixed-point closure and a decreasing-chirality criterion remain distinct. For a topological invariant, inheritance requires $[F_dx]_{\rm top}=\tau_d([x]_{\rm top})$; it is an extra compatibility condition, not a consequence of chronological order. If stage invariant codomains vary, the finite-chain proof above generalizes to $J_{d+1}F_d=T_dJ_d$, with the composite $T_{n-1}\cdots T_0J_0$. If instead $\mathcal I_a,\mathcal I_b$ are endomorphisms of their stage spaces, (12.308) reads $\mathcal I_b\iota_{ab}=\iota_{ab}\mathcal I_a$. These two signatures cannot be interchanged without defining their maps.

ContEnds assigns to a state the endpoints reachable from it by at least one coherent path.

The continuation set in (12.290) is

$$\operatorname{ContEnds}(x)=
 \{y:\exists\gamma:x\rightsquigarrow y,\ \mathcal K(\gamma)=1\}. \tag{10.54}$$

It is not automatically an equivalence class. Empty paths give reflexivity only if admitted; concatenation gives transitivity only if the coherence criterion is preserved; reversal gives symmetry only if reverse paths are admitted and coherent. A directed chain $x\to y$ without a return path already defeats symmetry. Therefore it remains directed continuation until those stronger obligations are proved.

The proto-locality example $\mathcal A\approx\mathcal A_U\otimes\mathcal A_V$ with $\varepsilon_{UV}=\|\Delta_{UV}\|$ needs an actual comparison map, normed carrier for its defect and an error regime. An algebra cannot be subtracted from another algebra without such representation data. Conventional microcausality instead asserts commuting bosonic observables at spacelike separation, $[\mathcal O(x),\mathcal O(y)]=0$ in its distributional/smeared setting. Neither assertion constructs the unprovided localization map $\Lambda_{\rm loc}$ or a native distance. The local record $(U_d,x_d,\partial U_d,\mathcal I_d)$ keeps these requirements visible. A localized knot's realization arrow remains distinct from equality with the whole realized object.



<!-- ATLAS-BEGIN AERA-V10-0133 -->
<figure class="atlas-figure" id="figure-10-34" data-atlas-id="AERA-V10-0133">
<img src="../assets/derived/c7a895382321b891d0d6ad84b3d473764794969dcdee559594048f23d28df208.svg" style="width:100%" alt="State-dependent weights contribute their own variation" />
<figcaption><strong>Figure 10.34. State-dependent weights contribute their own variation.</strong> Choose E₀=x²/2, E₁=y²/2, w₀=1+0.2x² and w₁=1+0.3x² on ℝ². The finite weighted sum is R=0.5x²+0.1x⁴+0.5y²+0.15x²y². Its full gradient is (x+0.4x³+0.3xy²,(1+0.3x²)y). Freezing the weights would instead give ((1+0.2x²)x,(1+0.3x²)y), losing (0.2x³+0.3xy²,0). Both arrow fields use the same scale. The separate dashed circle illustrates the explicitly chosen predicate K=x²+y²≤1; it is not derived from this functional and does not assert a universal binary native closure. The source weighted synthesis requires compatible outputs and actual differentiable functionals. An infinite-depth sum would additionally need convergence and justified differentiation. These historical comparison examples do not replace the current Genesis field, native mass selector or an unprovided update law. <span class="figure-conditions">Conditions: Real two-dimensional configuration carrier and two explicitly positive weights; The circle uses a separate declared criterion K=x²+y² and threshold 1.</span> <span class="figure-status">Calculated finite functional with state-dependent weights.</span> <a class="figure-section" href="#section-10-39">§10.39</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V10-0133 -->

### 10.40 Physical correspondence without historical reactivation {#section-10-40}

Original Tome, source sections 20's comparison equations have explicit current destinations. Its Einstein equation is the admitted smooth GR comparison of Chapter 2; its weak expansion, trace reversal and gauge conditions are derived in Section 2.31. The transverse-traceless projector is Equation (2.103). The source shorthand $\bar\Box\bar h_{\mu\nu}=0$ is used only in the specified flat/vacuum linear regime, not on an arbitrary curved background where curvature and matter variations occur. The old named dependency chain remains a typed historical graph, not an additional derivation alongside the current native Graviton construction.

The historical $\delta C=\mathfrak K_H[\mathrm{HelSrcMode}]$ and $\Pi_T(\delta C)=h_{\mu\nu}$ are source signatures. Their role is now fulfilled at the explicitly admitted current scope by the supplied continuity/Time-Shell/metric constructions in the graviton construction and the unified-gravity treatment; they do not license a new universal $\mathfrak K_H$. A mode, its projection and a particle interpretation remain different roles. The quantum handoff tuple, spectral family and remaining interface hypotheses are given in Equation (3.10) and Section 3.14, including the independent quantum-domain obligations. The conventional curvature-coupled comparison below extends the minimal scalar example of Equation (3.104), in signature $(-+++)$ and $c=\hbar=1$:

$$S_{\phi,\xi}=-\frac12\int\sqrt{-g}\,
 \bigl[g^{\mu\nu}\nabla_\mu\phi\nabla_\nu\phi
       +(m^2+\xi R)\phi^2\bigr]d^4x. \tag{10.55}$$

At fixed metric, with constant $m,\xi$ and compactly supported variations, integration by parts gives

$$\delta S_{\phi,\xi}
 =\int\sqrt{-g}\,[\Box_g\phi-(m^2+\xi R)\phi]\,\delta\phi\,d^4x,
 \qquad (\Box_g-m^2-\xi R)\phi=0. \tag{10.56}$$

The curvature term does not disappear merely because the kinetic term has the minimal form. Metric variation of this nonminimal model would also have extra terms; it does not replace the currently supplied native sector stress tensor.

Finally an observation contract maps specified fields, apparatus and protocol to a probability law on outcomes. An additive example $z=M(y)+\eta$ additionally needs its noise model. For a differentiable finite family with $p_x(\theta)>0$, the classical Fisher comparison is

$$g_{ij}(\theta)=\sum_xp_x(\theta)
    \partial_i\log p_x(\theta)\partial_j\log p_x(\theta). \tag{10.57}$$

For a real tangent vector $v$, its quadratic form is the sum of $p_x(v^i\partial_i\log p_x)^2$, hence nonnegative. It is positive definite only when the score directions separate tangents; it is not a Lorentzian metric by name. The current quantum SLD decomposition is a separate proved construction. The geometry tuple's topology, metric, connection and information structure likewise need independent supplied data. A physically meaningful handoff retains typing, gauge conditions, units, provenance and separate source, derivation, proof and empirical status; no observational validation is inferred from these contracts.



<!-- ATLAS-BEGIN AERA-V10-0134 -->
<figure class="atlas-figure" id="figure-10-35" data-atlas-id="AERA-V10-0134">
<img src="../assets/derived/3217bea545ed51c884d2cf3a335f94e56c36a443d5d62b827d3b95916b63a0b5.svg" style="width:100%" alt="Curvature coupling remains in the scalar field equation" />
<figcaption><strong>Figure 10.35. Curvature coupling remains in the scalar field equation.</strong> Retain the source signature −+++ and c=ℏ=1. For this declared comparison choose the fixed static product metric −dt²+dΩ₃², with a unit round spatial three-sphere. Its scalar curvature is R=3·2=6. A spatially homogeneous scalar then has $\Box_g\phi=-\ddot{\phi}$, so the source equation becomes φ̈+(m²+ξR)φ=0. Set m²=1, φ(0)=1 and φ̇(0)=0. The displayed ξ values −1/3,0,1/6 give squared frequencies −1,1,2 and exact solutions cosh t, cos t and cos(√2t). The left surface is the corresponding pointwise quadratic potential, with a zero coefficient at ξ=−1/6. Growth in the negative-coefficient example is a property of this assigned homogeneous mode, not a universal verdict on all curvature-coupled backgrounds. The metric is fixed and is not being derived self-consistently from this scalar. A metric variation of the nonminimal action would produce additional terms; it does not replace the currently supplied native sector stress tensor. <span class="figure-conditions">Conditions: Fixed product ℝ×S³ with unit spatial radius and signature−+++; m²=1, ξ∈{−1/3,0,1/6}; initial amplitude 1 and zero velocity; The calculation varies the scalar at fixed metric and supplies no Einstein backreaction solution.</span> <span class="figure-status">Calculated exact homogeneous scalar modes on a declared fixed product metric.</span> <a class="figure-section" href="#section-10-40">§10.40</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V10-0134 -->



<!-- ATLAS-BEGIN AERA-V10-0135 -->
<figure class="atlas-figure" id="figure-10-36" data-atlas-id="AERA-V10-0135">
<img src="../assets/derived/3e50727e96edd79ac9a5a2f43db6ada9e8da621829d1ca4284137a9eb6922283.svg" style="width:100%" alt="Fisher geometry is positive only in identifiable directions" />
<figcaption><strong>Figure 10.36. Fisher geometry is positive only in identifiable directions.</strong> The source classical Fisher form is a weighted sum of real squared score directions. For p(θ)=softmax(θ₁, θ₂, 0), evaluating at θ=0 gives p=(1/3, 1/3, 1/3) and g=$\begin{bmatrix}2 & -1 \\ -1 & 2\end{bmatrix}$/9. Its eigenvalues 1/9 and 1/3 are positive, producing the left quadratic bowl. For Bernoulli p=sigmoid(θ₁+θ₂), the Fisher matrix at θ=0 is $\begin{bmatrix}1 & 1 \\ 1 & 1\end{bmatrix}$/4, with eigenvalues 0 and 1/2. The right contour valley follows the null direction (1,−1), which leaves θ₁+θ₂ and the entire distribution unchanged. Positivity becomes strict only when score directions distinguish all real tangent vectors. These explicitly regular finite families assign no native observation protocol, physical metric signature or empirical validation. The current quantum SLD decomposition remains a separate supplied construction. <span class="figure-conditions">Conditions: All category probabilities are positive at the displayed parameter point; The coordinates are statistical parameters and tangent directions, not spacetime coordinates; The Bernoulli redundancy is exact: only θ₁+θ₂ enters its law.</span> <span class="figure-status">Calculated finite-family Fisher positivity and degeneracy.</span> <a class="figure-section" href="#section-10-40">§10.40</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V10-0135 -->

### 10.41 Initial and final spaces, and the limits of a translation contract {#section-10-41}

The generic operator records in historical §13.6 and §19.9 have a precise conditional interpretation. Let $\mathcal H_1,\mathcal H_2$ be Hilbert spaces, let $M\subseteq\mathcal H_1$ be a closed subspace, and let a bounded linear map $V:\mathcal H_1\to\mathcal H_2$ vanish on $M^\perp$ and preserve the inner product on $M$. These are the partial-isometry hypotheses; an operator name alone does not establish them. For $x=m+n$ and $y=m'+n'$ in the orthogonal decompositions,

$$\begin{equation}
 \langle Vx,Vy\rangle=\langle m,m'\rangle
 =\langle x,P_My\rangle,
 \qquad V^*V=P_M.
\end{equation} \tag{10.58}$$

The range $N=V(M)$ is closed: a Cauchy sequence $Vm_j$ has a Cauchy preimage $m_j$, which converges in the closed space $M$, and continuity gives its image limit. On $z=Vm\in N$, $VV^*z=VP_Mm=z$; on $z\perp N$, $\langle Vx,z\rangle=0$ for all $x$, so $V^*z=0$. Hence

$$\begin{equation}
 VV^*=P_N,\qquad \ker V=M^\perp,\qquad
 V|_M:M\longrightarrow N\text{ is unitary}.
\end{equation} \tag{10.59}$$

The last statement is about the restricted spaces. It does not make $V$ unitary between the complete ambient spaces unless $M=\mathcal H_1$ and $N=\mathcal H_2$. In the supplied two-state Genesis construction, $M=\operatorname{span}\{|s\rangle\}$ and $N$ is the vacuum line. Thus these general identities agree with the adopted rank-one composition; they do not restore an identity on the antisymmetric mote state.



<!-- ATLAS-BEGIN AERA-V10-0136 -->
<figure class="atlas-figure" id="figure-10-37" data-atlas-id="AERA-V10-0136">
<img src="../assets/derived/d983fe8e74e783c93c327006e23168114e45f6b9123b9c6ba7a112e1c55ed617.svg" style="width:100%" alt="A partial isometry preserves only its initial subspace" />
<figcaption><strong>Figure 10.37. A partial isometry preserves only its initial subspace.</strong> In the declared Euclidean real carrier ℝ³, let M be the xy-plane, P<sub>M</sub>=diag(1, 1, 0), and let R be rotation by π/3 about the y-axis. Define V=RP<sub>M</sub>. Then V†V=P<sub>M</sub>, VV†=RP<sub>M</sub>Rᵀ=P<sub>N</sub> and ker V=M⊥, where N=R(M). The left plot shows the initial and final unit circles, which have identical inner products under the restricted map V|M. The right inputs (1, 0, z) all map to R(1, 0, 0); their input norms are √(1+z²), while output norms are 1. Thus the full map loses the normal component and is not unitary on the ambient space. The source theorem makes V|M unitary between the restricted Hilbert spaces under its boundedness and closed-subspace hypotheses. This rank 2 comparison does not alter the supplied native rank 1 Genesis composition, whose initial and final spaces are lines. <span class="figure-conditions">Conditions: Both ambient carriers are declared Euclidean ℝ³; The orthogonal projector and rotation are explicitly specified; This comparison illustrates the general theorem, not an additional native Genesis operator.</span> <span class="figure-status">Calculated partial-isometry initial and final subspaces.</span> <a class="figure-section" href="#section-10-41">§10.41</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V10-0136 -->

#### 10.42 What a commuting representation actually asserts. {#section-10-42}

For operations $\star$ and $\star'$ of the stated types, the historical homomorphism condition and commuting-triangle condition are respectively

$$\begin{equation}
 f(x\star y)=f(x)\star'f(y),\qquad
 f=h\circ g\quad(g:A\to C,\ h:C\to B,\ f:A\to B).
\end{equation} \tag{10.60}$$

They are independently testable equations on their declared domains. For a separate associativity check, take three composable maps u, v and w in that order. For total maps take any x in the domain of u. For partial maps require also that the first value belongs to the domain of v and the second to the domain of w. On precisely these inputs, $[w\circ(v\circ u)](x)=w(v(u(x)))=[(w\circ v)\circ u](x)$. This identity presupposes that the three maps exist. Similarly, equality of graph incidence data is weaker than such an operator equation. To retain parallel occurrences, use an edge carrier $E$ with source and target maps $s,t:E\to V_0$ and a type map $\ell:E\to L$. Distinct $e_1,e_2\in E$ can have the same triple $(s(e_i),\ell(e_i),t(e_i))$ without being the same occurrence. The triple-only shorthand in historical §18.5 is therefore a substantive relation encoding, not by itself an injective encoding of multigraph occurrences. The incidence-preserving maps above operate on this explicit edge carrier; the original occurrence records remain separate.

The historical chirality interpretation is likewise only the record $\chi:X\to\mathcal C_h$, $o=\mathfrak T_\chi(\chi)$: it asks for a specified chirality carrier and a specified translation to an orientation datum. Binary handedness, a continuous bias and a topological orientation are not thereby equated. The current chirality chapter supplies its own admitted constructions; this notation does not fill an unspecified universal $\mathfrak T_\chi$. Dimensional checks in the translation layer have the conditional forms $[A+B]=[A]=[B]$ for an admitted sum and $[AB]=[A][B]$ for an admitted product. They cannot infer absent scale, tensor or domain data from a familiar symbol.

#### 10.43 The specific obligations that a record cannot prove. {#section-10-43}

Historical §18.13's append-only lineage preserves parents and revision history. It is not alone a proof that each change is applied exactly once: that assertion also requires a specified transaction or event identity and a rule that rejects a repeated application. No unprovided runtime guarantee is inferred here. Likewise, membership $x\in F$ is classification rather than whole-family identity in the typed lexicon. For the ordinary well-founded set interpretation $x\ne F$ follows from the no-self-membership property; for typed records the same distinction holds when member and family records have disjoint tags. A role label alone does not force inequality of the underlying data. It is not claimed as an unrestricted law for every conceivable membership formalism.

The validity condition TransCheck requires preservation of structure (StructTest) and excludes identity collapse (IdCollapse). HasOrigin checks provenance and StatusOK checks status consistency. WellFormed tests the formation rules, while ScriptOK and HandleOK test resolution of the script and reference.

The validity records in §19.18, §21.18 and §23.18 are conjunctions of obligations, with different domains:

$$\begin{align}
 \operatorname{TransCheck}(T)
 &=\operatorname{Typed}(T)\wedge\operatorname{Traceable}(T)\notag\\
 &\quad\wedge\operatorname{StructTest}(T)
   \wedge\neg\operatorname{IdCollapse}(T),
   \\
 \operatorname{Admissible}(e)
 &=\operatorname{Parsed}(e)\wedge\operatorname{Typed}(e)\notag\\
 &\quad\wedge\operatorname{Scoped}(e)\wedge\operatorname{HasOrigin}(e)
   \wedge\operatorname{StatusOK}(e),
   \\
 \operatorname{WellFormed}(e)
 &=\operatorname{ScriptOK}(e)\wedge\operatorname{Lexed}(e)\notag\\
 &\quad\wedge\operatorname{Parsed}(e)\wedge\operatorname{Typed}(e)\notag\\
 &\quad\wedge\operatorname{HandleOK}(e)\wedge\operatorname{HasOrigin}(e).
\end{align} \tag{10.61}$$

Writing such a conjunction supplies a specification; a proof must establish each conjunct for the actual instance. In particular, well-formedness is not soundness of an unspecified interpretation, and a sound interpretation would still not prove empirical adequacy. The complete native production inventory, unresolved operator signatures and discourse-reference instances therefore remain source-qualified obligations.

## 10.44 Admissible coupling, conservation and stability {#section-10-44}

This section reconstructs the actual mathematical interfaces in historical Chapters 28--30, 73--77, 79 and 80. Their conventional mathematical constructions are given with the hypotheses needed to use them. The native gravitational, spin-2 and sector stress-energy constructions are those established in the current GR/QMO chapters; generic examples below do not redefine them.

### 10.45 Partial composition and universal properties {#section-10-45}

A partial binary operation is $\mu:D_\mu\to X$, where $D_\mu\subseteq X\times X$. Closure of $S\subseteq X$ means $\mu(D_\mu\cap(S\times S))\subseteq S$; if the operation is required to be total on $S$, one must also establish $S\times S\subseteq D_\mu$. This distinguishes operation closure from topological, persistence, constraint and dependency closures. For partial maps $f:X\rightharpoonup Y$ and $g:Y\rightharpoonup Z$,

$$D(gf)=\{x\in D(f):f(x)\in D(g)\},\qquad (gf)(x)=g(f(x)). \tag{10.62}$$

A graph path supplies a potential composition, not this domain inclusion.

Historical §28.1 records a composition datum consisting of its two objects, operation, governing relations, provenance and status. Its admissibility predicate is relative to an evidence bundle; an unknown judgment is not coerced into true. A derivation rule $D_\rho(A_1,\ldots,A_n;E)=B$ carries the actual premises, rule, source version and conflict dispositions. Its prerequisites include the inputs, the rule and their used dependencies. A representation $\rho:A\to\operatorname{End}(V)$ retains separate source and representation identities even if faithful. Quotients use the equivalence and descent proofs in Section 10.33.

For $f:X\to Y$ and a scalar function $u:Y\to K$, the pullback is $f^*u=u\circ f$. Now take a further map g from Y to Z and let u in the next identity be a scalar function on Z. Pullback reverses composition: $(gf)^*u=f^*(g^*u)$ by associativity of evaluation. Tensor and form pullbacks need their respective smoothness and tensor types; this scalar formula does not establish every bulk-to-boundary construction.

The product of sets has projections $\pi_A:A\times B\to A$ and $\pi_B:A\times B\to B$. Given $f:X\to A,g:X\to B$, define $\langle f,g\rangle(x)=(f(x),g(x))$. It satisfies both projection identities, and any other map satisfying them has the same ordered pair at each $x$, proving uniqueness. More generally the compatible pairs for $f:X\to Z,g:Y\to Z$ form

$$X\times_ZY=\{(x,y)\in X\times Y:f(x)=g(y)\}. \tag{10.63}$$

If $a:T\to X,b:T\to Y$ satisfy $fa=gb$, then $t\mapsto(a(t),b(t))$ lands in this set and is the unique map with those projections. These universal properties supply the maps and uniqueness absent from a bare product or compatibility name.



<!-- ATLAS-BEGIN AERA-V10-0031 -->
<figure class="atlas-figure" id="figure-10-38" data-atlas-id="AERA-V10-0031">
<img src="../assets/derived/aeece7a5b3d84031234d9e7faa8abec88ba83f04a1b026d5e7e8c55fa6576944.svg" style="width:100%" alt="A composable path still needs compatible inputs" />
<figcaption><strong>Figure 10.38. A composable path still needs compatible inputs.</strong> The left example chooses f(x)=x² on the real line and g(y)=√(1−y) on y≤1. The common composition domain is exactly [−1, 1], and gf(x)=√(1−x²) there. The second example chooses X=Y=Z=ℝ with f(x)=x² and h(y)=y; its fiber product is the parabola of compatible pairs. If two maps a and b from a test set satisfy f∘a=h∘b, the unique map into that fiber product is t↦(a(t), b(t)). The ordinary product has the analogous unique ordered-pair map without the compatibility equation. Scalar pullback reverses composition by evaluation, but other tensor types need their own hypotheses. These declared examples illustrate the source universal properties and partial-domain formula; they do not supply a native coupling merely from a graph path. <span class="figure-conditions">Conditions: Real scalar maps with the stated domains; Fiber product uses f(x)=x² and h(y)=y; No numerical native coupling, units or continuum operator are inferred.</span> <span class="figure-status">Calculated scalar partial-composition and fiber-product examples.</span> <a class="figure-section" href="#section-10-45">§10.45</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V10-0031 -->

### 10.46 Substitution, typed graphs and reachability {#section-10-46}

Substitution, specialization and approximation are different mathematical operations. Capture-avoiding, well-typed substitution $F(x)[x:=a]=F(a)$ replaces the free occurrences of x without binding any free variable of the inserted term. If x occurs freely, the new free variables are the old ones other than x together with those of the inserted term. If x does not occur freely, the free variables are unchanged. An approximation instead states a limiting regime and controls its discarded terms. A reversible change of representation specifies an inverse on its image. Equality of dimensions is necessary where dimensions apply, but is not a proof of equality.

Let a typed directed multigraph have vertex and edge sets, source and target maps and an edge-type map. A mathematical interface adds an actual domain, codomain, map and conditions. Parallel edges can carry different relations. A commuting square asserts equality of two typed composites on a common domain; a common source $Q_i\leftarrow L\to Q_j$ alone does not identify the projections.

For an untyped finite graph with $n$ vertices and Boolean adjacency $A$, the ordinary integer product $(A^k)_{ij}$ counts length-$k$ walks. Every reachable off-diagonal pair admits a simple path of length at most $n-1$: successively remove repeated-vertex loops. Therefore reflexive reachability is

$$R_{\rm reflexive}=\mathbf1\!\left(I+\sum_{k=1}^{n-1}A^k>0\right). \tag{10.64}$$

For positive-length reachability, a diagonal cycle may require powers through $n$: a cycle visiting every vertex supplies the limiting example. Reachability is neither object identity nor a proof that two mathematical witnesses compose. Those properties require the corresponding typed maps and hypotheses.



<!-- ATLAS-BEGIN AERA-V10-0032 -->
<figure class="atlas-figure" id="figure-10-39" data-atlas-id="AERA-V10-0032">
<img src="../assets/derived/705d87aad1640b4e387cf4d7cc277e1d8e2e578894909ffa6fd0cb3b21b63b91.svg" style="width:100%" alt="Reachability counts paths without identifying their meanings" />
<figcaption><strong>Figure 10.39. Reachability counts paths without identifying their meanings.</strong> A declared directed cycle has four vertices and Boolean adjacency A. The ordinary integer powers count walks. Summing A, A² and A³ reaches every other vertex but has zero diagonal; A⁴=I provides the first positive-length returns. Reflexive reachability instead includes the empty path by adding I. The source bound n−1 therefore applies to off-diagonal simple paths, while positive-length diagonal reachability can require length n. A typed multigraph must also retain its edge carrier, types and distinct occurrences. An edge path or common source does not establish an equation between composed mathematical maps. Substitution, approximation and reversible representation likewise require their different stated contracts. <span class="figure-conditions">Conditions: Finite directed four-cycle with displayed adjacency convention; Integer powers count walks, not Boolean matrix multiplication; The graph carries no physical spacetime or native coupling interpretation.</span> <span class="figure-status">Calculated four-cycle reachability counterexample.</span> <a class="figure-section" href="#section-10-46">§10.46</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V10-0032 -->

### 10.47 Admissible inputs, constraints and domains {#section-10-47}

For equality and inequality constraints, a raw space $X$ has admissible subset

$$X_{\rm adm}=\{x:C_a(x)=0,\ I_b(x)\geq0\}. \tag{10.65}$$

Individually admissible inputs need not form an admissible pair. A coupling may be defined only on $\Gamma_{XY}=\{(x,y)\in X_{\rm adm}\times Y_{\rm adm}:K(x,y)=0\}$. Its formula, existence, target membership, symmetry quotient and units remain separate requirements. For a differential operator, a possible domain is a subspace of $H^k(\Omega)$ with specified boundary conditions, mapping to $L^2(\Omega)$. Coefficient regularity and trace existence must be established; a pointwise expression is not enough. Changing a boundary condition can change the spectrum, kernel and generated evolution.

An energy lower bound is a further, distinct requirement,

$$E[x]\ge E_0\qquad(x\in X_{\rm adm}). \tag{10.66}$$

It does not by itself imply dynamical stability: $E(z)=z^2$ is bounded below, while the independently chosen flow $\dot z=z$ moves away from its zero equilibrium. A stability conclusion needs the actual evolution and its relation to the energy.

For an evolution $\dot u=\mathcal E[u]$, assume the constraint vector $c(t)=C[u(t)]$ satisfies $\dot c=A(t)c$ and the zero-initial-value problem has a unique solution. The identically zero function is a solution, so $c(0)=0$ implies $c(t)=0$. In historical §75.7 the original display separates the factors with a comma. The corrected source chapter writes the product explicitly and requires uniqueness. This gives no native operator definition. Initial constraint satisfaction without this propagation condition is insufficient.

If a group acts on the admissible set, a scalar-valued map descends to $X_{\rm adm}/G$ when constant on every orbit. An equivariant map to a nontrivially transforming codomain instead descends to an appropriate codomain quotient; it does not automatically define a function on input orbits with values in the original codomain. Constraint surfaces, equivalence classes and the claimed image must all remain typed.

For densely defined linear operators between Hilbert spaces, the adjoint satisfies $\langle C\psi,\phi\rangle=\langle\psi,C^\dagger\phi\rangle$ on its defining domains. A bounded map on a dense subspace extends uniquely by continuity: if $x_n\to x$, then $\|Cx_n-Cx_m\|\leq M\|x_n-x_m\|$ makes the images Cauchy; the limit is independent of the approximating sequence by the same inequality. Without density, uniqueness of an extension to the entire Hilbert space does not follow. Self-adjointness requires equality of the operator and adjoint domains as well as their actions. Formal integration-by-parts symmetry on test functions is insufficient.

For a measurable integral kernel with $\int\!\int|K(y,x)|^2\,d\mu_Xd\mu_Y<\infty$, the map $C\psi(y)=\int K(y,x)\psi(x)\,d\mu_X$ satisfies, by Cauchy--Schwarz and integration,

$$\|C\psi\|_2^2\leq\|K\|_2^2\|\psi\|_2^2. \tag{10.67}$$

This supplies one sufficient boundedness condition for §76.6, not a native coupling kernel. Commutators $AB-BA$ require the common composition domain; intertwiners require $CU_X(g)=U_Y(g)C$ on the stated domains. Isometry $V^\dagger V=I_X$ preserves norms, but only surjectivity makes $VV^\dagger=I_Y$. The projection and Genesis-specific domain distinction are established in Section 10.34.



<!-- ATLAS-BEGIN AERA-V10-0033 -->
<figure class="atlas-figure" id="figure-10-40" data-atlas-id="AERA-V10-0033">
<img src="../assets/derived/cb34f14fcd47bb2be658b19ce844ab2913bd1651a9f4b06cd71ad2dab1461dde.svg" style="width:100%" alt="A constraint on pairs is stronger than separate admissibility" />
<figcaption><strong>Figure 10.40. A constraint on pairs is stronger than separate admissibility.</strong> Choose individually admissible scalar coordinates x, y∈[−1, 1], but require the pair to satisfy x²+y²=1. Separate membership therefore does not determine pair admissibility. The second panel assigns the smooth vector field (ẋ, ẏ)=(−y+Cx, x+Cy), C=x²+y²−1. Direct differentiation gives Ċ=2(x²+y²)C. Local uniqueness then preserves the circle for constrained initial data. This is a declared comparison flow, not a native generator. The source additionally distinguishes energy bounds, operator domains, self-adjointness and boundedness: for example E=z² is bounded below even under the unstable independent flow ż=z. A square-integrable integral kernel supplies a sufficient boundedness estimate by Cauchy–Schwarz, while unbounded differential operators need actual boundary conditions and adjoint domains. The figure introduces these interface distinctions without replacing the current native gravitational or sector-stress constructions. <span class="figure-conditions">Conditions: The coupling domain is the unit circle inside a square of separately allowed inputs; The declared polynomial flow has a locally unique solution; No conclusion of global stability follows from its constraint preservation.</span> <span class="figure-status">Calculated constraint domain and smooth propagation identity.</span> <a class="figure-section" href="#section-10-47">§10.47</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V10-0033 -->

### 10.48 Interaction, elimination and quantum channels {#section-10-48}

For finite-dimensional quantum subsystems, the standard decomposition is

$$H=H_X\otimes I_Y+I_X\otimes H_Y+H_{\rm int},\qquad
 H_{\rm int}=\sum_{a=1}^r g_aA_a\otimes B_a. \tag{10.68}$$

The second expression is a finite sum of tensor products, not necessarily a finite-rank operator on infinite-dimensional spaces. Real $g_a$ and self-adjoint finite-dimensional factors make it Hermitian. Unbounded or infinite sums need separate domain, convergence and self-adjointness proofs. Every term has energy dimension, so $[g_a][A_a][B_a]=[E]$; using the same letter in several sectors does not make the constants dimensionally interchangeable. A product state space alone does not establish an interaction.

For an action $S_X[x]+S_Y[y]+S_{\rm int}[x,y]$, independent variations give

$$\frac{\delta S_X}{\delta x}+\frac{\delta S_{\rm int}}{\delta x}=0,
 \qquad
 \frac{\delta S_Y}{\delta y}+\frac{\delta S_{\rm int}}{\delta y}=0, \tag{10.69}$$

after the required boundary terms are treated. Mutual influence is in these derivatives. A native universal coupling would additionally need specified invariants and a rule relating their input and output values. With those invariants actually defined, the structural requirement is

$$\mathcal I_Z(\mathcal C_{X,Y}(x,y))
   =F(\mathcal I_X(x),\mathcal I_Y(y)). \tag{10.70}$$

This is a condition to establish, not a universal native law derived from the displayed symbols. Naturality under relabelling requires $h\mathcal C_{X,Y}=\mathcal C_{X',Y'}(f\times g)$. Associativity requires both iterated couplings to have a common typed codomain. Directed ingress and egress need not commute. A threshold $g_{\rm eff}(r)=g_0\Theta(r-r_c)$ is only an idealized schema until its control variable, jump convention and scale are supplied. A cycle of typed maps produces an endomorphism, not automatically the identity or a stable fixed point.

For orthogonal complementary projections $P,Q$ in a finite-dimensional Hamiltonian problem, split $H\psi=z\psi$. The $Q$ equation is

$$(z-QHQ)Q\psi=QHP\psi. \tag{10.71}$$

If this operator on $Q\mathcal H$ is invertible, substitute $Q\psi=(z-QHQ)^{-1}QHP\psi$ in the $P$ equation to obtain

$$\bigl(PHP+PHQ(z-QHQ)^{-1}QHP\bigr)P\psi=zP\psi. \tag{10.72}$$

This derives the energy-dependent effective operator of §76.12. It fails at the excluded resolvent poles. In a stationary block system $Ax+Cy=0$, $Dx+By=0$ with invertible $B$, the second equation gives $y=-B^{-1}Dx$ and the first becomes $(A-CB^{-1}D)x=0$. This Schur complement is a stationary elimination, not a general memory-free reduction of dynamical trajectories. Indeed the general finite-dimensional block evolution is

$$\begin{equation}
 \frac{d}{dt}\begin{pmatrix}x\\y\end{pmatrix}
 =\begin{pmatrix}A&C\\D&B\end{pmatrix}
  \begin{pmatrix}x\\y\end{pmatrix}.
\end{equation} \tag{10.73}$$

For constant matrices, variation of constants solves the second row:

$$\begin{align}
 y(t)&=e^{Bt}y_0+\int_0^t e^{B(t-s)}D x(s)\,ds,\\
 \dot x(t)&=Ax(t)+Ce^{Bt}y_0
       +\int_0^t Ce^{B(t-s)}D x(s)\,ds.
\end{align} \tag{10.74}$$

Differentiating the first line recovers $\dot y=By+Dx$ and its initial condition, proving the reduction. The second line retains both the initial-state forcing and memory kernel. Replacing it by a constant Schur generator needs an additional justified stationary or time-scale approximation; invertibility of $B$ alone does not provide it.

For a differentiable normalized nondegenerate eigenpair of a finite-dimensional self-adjoint family $H(g)|n(g)\rangle=E_n(g)|n(g)\rangle$, $H(g)=H_0+gV$, differentiating and left multiplying by $\langle n|$ cancels the derivatives of the eigenvector and gives $E_n'(0)=\langle n|V|n\rangle$. A twice differentiable branch with bounded second derivative locally yields the stated $O(g^2)$ remainder. Degeneracies require a different perturbation construction; formal series, convergent series and controlled asymptotic truncations are not interchangeable.

A finite-dimensional completely positive trace-preserving map has the Kraus form

$$\mathcal E(\rho)=\sum_aK_a\rho K_a^\dagger,
 \qquad\sum_aK_a^\dagger K_a=I. \tag{10.75}$$

Positivity after an arbitrary auxiliary extension follows by replacing $K_a$ with $I\otimes K_a$ and summing positive congruences. Cyclicity of the trace and the second identity prove trace preservation. This is a channel, not a Hamiltonian, projection or graph edge. For an encoding isometry $V$, the properly typed density-matrix encoding is $\mathcal V(\rho)=V\rho V^\dagger$. Exact correction is $\mathcal R\mathcal N\mathcal V=\mathcal V$ when the output is physical, or the identity logical channel when recovery decodes. This makes the state-vector/channel mixture of historical §74.12 explicit. It supplies no native White-Core code or noise model absent from the sources.



<!-- ATLAS-BEGIN AERA-V10-0110 -->
<figure class="atlas-figure" id="figure-10-41" data-atlas-id="AERA-V10-0110">
<img src="../assets/derived/e84a3e89efeef7c96ec74d2a688dc394222b7769c4bf08a139ca721cf1eb5583.svg" style="width:100%" alt="Under g σ_z ⊗ σ_z the two reduced eigenvalues coincide at gt = π/4 and split again." />
<figcaption><strong>Figure 10.41. An interaction creates correlations in a declared two-qubit model.</strong> Choose two qubits, ℏ=1, no separate local Hamiltonians, $H=g\,\sigma_z\otimes\sigma_z$ and initial |+⟩⊗|+⟩. The exact evolved state has amplitudes $(e^{-igt},e^{igt},e^{igt},e^{-igt})/2$. Partial tracing gives ρ<sub>X</sub>=$\begin{bmatrix}1 & \cos(2 gt) \\ \cos(2 gt) & 1\end{bmatrix}$/2 and linear entropy 1−Trρ<sub>X</sub>²=sin²(2 gt)/2. The sorted reduced eigenvalues are (1±|cos(2 gt)|)/2. Their periodic change illustrates how the source finite self-adjoint interaction form can change correlations while preserving the full state norm. It does not identify native sector couplings, units, a unique action variation or a universal transduction law. Those require the separately specified carriers, interactions and variational data. <span class="figure-conditions">Conditions: Two two-dimensional complex Hilbert spaces and $H=g\,\sigma_z\otimes\sigma_z$; Comparison units ℏ=1; initial product state |+,+⟩; Linear entropy is an entanglement diagnostic only because the joint state is pure.</span> <span class="figure-status">Calculated two-qubit comparison with an explicit interaction.</span> <a class="figure-section" href="#section-10-48">§10.48</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V10-0110 -->



<!-- ATLAS-BEGIN AERA-V10-0111 -->
<figure class="atlas-figure" id="figure-10-42" data-atlas-id="AERA-V10-0111">
<img src="../assets/derived/864bbde84f5b2c6d4d5f38b8034529770b138478ccf720490717bb3615acd8e3.svg" style="width:100%" alt="The energy-dependent operator excludes the pole at one. Two other roots give the full-matrix eigenvalues." />
<figcaption><strong>Figure 10.42. Eliminating a sector leaves an energy-dependent operator.</strong> Use H=$\begin{bmatrix}0 & g \\ g & 1\end{bmatrix}$, g=0.35, with P selecting the first component and Q the second. On z≠1, the source resolvent elimination gives H<sub>eff</sub>(z)=g²/(z−1) and $\psi_Q=g\psi_P/(z-1)$. Solving z=H<sub>eff</sub>(z) yields (1±√(1+4g²))/2, exactly the full 2×2 eigenvalues. The red line marks the excluded resolvent pole, not a valid solution of the reduced equation. The right panel varies g to show the entire two-level spectrum. The stationary Schur complement at a chosen parameter and exact dynamical reduction are different operations; this elimination does not erase the memory and initial-data terms required by a time-dependent block system. <span class="figure-conditions">Conditions: Real symmetric two-level Hamiltonian with specified P/Q decomposition; The resolvent parameter must satisfy z≠1; The example assigns no native interaction strength or sector identification.</span> <span class="figure-status">Calculated finite Feshbach effective operator.</span> <a class="figure-section" href="#section-10-48">§10.48</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V10-0111 -->



<!-- ATLAS-BEGIN AERA-V10-0112 -->
<figure class="atlas-figure" id="figure-10-43" data-atlas-id="AERA-V10-0112">
<img src="../assets/derived/1638b1ee5a48b6486d466ef562eabda9f6e25436ff46f1b29be24551af917f9c.svg" style="width:100%" alt="Exact block reduction retains memory and initial forcing" />
<figcaption><strong>Figure 10.43. Exact block reduction retains memory and initial forcing.</strong> Choose A=0, B=−1, C=1, D=−0.5 in the source block system and initial (x₀, y₀)=(1, 0.4). The full solution is exp($\begin{bmatrix}0 & 1 \\ -0.5 & -1\end{bmatrix}$t)(1, 0.4). Eliminating y exactly gives ẋ=0.4e⁻ᵗ−0.5∫₀ᵗe⁻⁽ᵗ⁻ˢ⁾x(s)ds. The surface displays its signed causal memory kernel only on 0≤s≤t. Independent quadrature reproduces the derivative from the full matrix exponential. Setting ẏ=0 instead gives y=−0.5x and x=e⁻⁰⋅⁵ᵗ, which starts with the wrong slope and misses the later trajectory. The source exact formula therefore retains both initial forcing Ceᴮᵗy₀ and memory; a reduced local-in-time law needs additional approximation assumptions. <span class="figure-conditions">Conditions: Real two-coordinate linear system with the displayed matrix and initial data; The right dashed curve is the explicitly stated stationary substitution; No native Markov law or timescale separation is inferred.</span> <span class="figure-status">Calculated finite block dynamics and exact memory integral.</span> <a class="figure-section" href="#section-10-48">§10.48</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V10-0112 -->

### 10.49 Local conservation, constraints and moving boundaries {#section-10-49}

A local continuity equation is $\partial_t\rho+\nabla\cdot j=s$. For a fixed spatial region, integration and the divergence theorem give

$$\frac{d}{dt}\int_\Omega\rho\,dV
 =-\int_{\partial\Omega}j\cdot n\,dS+\int_\Omega s\,dV. \tag{10.76}$$

If its boundary moves with velocity $v_b$, the transport theorem instead gives relative flux $j-\rho v_b$ in the boundary integral. Thus historical §30.3 is valid for a fixed region, or with flux defined relative to the moving boundary; its subscript $\Omega_t$ alone does not remove the transport term. Conservation means a balance, not zero change in every subregion.

For a symmetric conserved stress tensor and vector field $\xi$,

$$J^\mu=T^{\mu\nu}\xi_\nu,\qquad
 \nabla_\mu J^\mu
 =T^{\mu\nu}\nabla_{(\mu}\xi_{\nu)}. \tag{10.77}$$

The product rule eliminates $(\nabla_\mu T^{\mu\nu})\xi_\nu$, and symmetry eliminates the antisymmetric derivative. Therefore a Killing generator gives a conserved current. An arbitrary observer time-flow need not do so. The spacetime divergence theorem then relates its volume divergence to oriented boundary flux with the appropriate hypersurface measure.

For a finite lattice, assume $\dot E_s+\sum_{t\sim s}j_{s\to t}=s_s$ and $j_{s\to t}=-j_{t\to s}$. Summing over sites cancels every internal edge pair; only external boundary currents and the sum of sources remain. For a closed source-free lattice, $d\sum_sE_s/dt=0$. An infinite lattice needs convergence conditions before rearranging the sums. This proof does not derive a native adjacency, site energy or current law from a lattice name.

For sectors exchanging a quantity, $\nabla_\mu J_X^\mu=Q$ and $\nabla_\mu J_Y^\mu=-Q$ imply conservation of their sum by linearity. Likewise opposite stress-energy exchange vectors cancel in the total divergence. The exchange term must come from the interaction or an explicitly supplied law. The current sector-based GR stress tensor is retained; an old claim that no stress construction was recovered does not supersede it.

For a regular local Lagrangian, write its first variation as $\delta\mathcal L=E_a\delta\phi^a+\partial_\mu\theta^\mu$. If a continuous symmetry changes it by $\partial_\mu B^\mu$, then $J^\mu=\theta^\mu-B^\mu$ satisfies $\partial_\mu J^\mu=-E_a\delta\phi^a$. Hence the current is conserved on shell, subject to the stated boundary and anomaly assumptions. The contracted Bianchi identity for the Levi-Civita connection is a geometric identity. With constant coupling in the Einstein equation it requires total stress conservation, but does not itself validate any proposed matter model.

On a Hamiltonian phase space, constraints $C_a=0$ are first-class when their Poisson brackets close modulo the constraints, $\{C_a,C_b\}=f_{ab}^{\ c}C_c$. The defect $\Delta_{ab}=\{C_a,C_b\}-f_{ab}^{\ c}C_c$ is a calculable expression only after the bracket, functions and domain are supplied. A graph link to an anomaly-freedom title is not that calculation. Likewise an idempotent projection preserves the constraint surface only if $C_a(Px)=0$ is proved; idempotence alone does not imply it.



<!-- ATLAS-BEGIN AERA-V10-0034 -->
<figure class="atlas-figure" id="figure-10-44" data-atlas-id="AERA-V10-0034">
<img src="../assets/derived/df9485b8026739f5b599ae0c510c9c259afc32145a099d6e671835e304aee6db.svg" style="width:100%" alt="A moving boundary changes the flux in the balance law" />
<figcaption><strong>Figure 10.44. A moving boundary changes the flux in the balance law.</strong> The declared one-dimensional field ρ(x, t)=1+0.3 cos(x−t), current j=ρ and source zero satisfy ∂<sub>t</sub>ρ+∂<sub>x</sub>j=0. Integrate over a(t)=0.4t and b(t)=0.4t+2. The exact mass is 2+0.3[sin(−0.6t+2)−sin(−0.6t)]. Its derivative agrees with the incoming minus outgoing relative flux j−ρv at the two moving endpoints. Using j alone would incorrectly omit the transport contribution. On a fixed region the same formula reduces to the ordinary divergence-theorem balance. The source separately obtains a conserved spacetime current from a symmetric conserved stress tensor and a Killing field; an arbitrary observer flow need not be Killing. Cancellation of internal lattice currents or opposite sector exchange also requires the stated antisymmetry or interaction law. None of these balances means constant content in every chosen subregion. <span class="figure-conditions">Conditions: ρ=1+0.3 cos(x−t), j=ρ, s=0 on the real line; Window speed 0.4 and length 2 in declared comparison units; Smooth fields justify differentiation and the transport theorem.</span> <span class="figure-status">Calculated exact continuity and moving-boundary balance.</span> <a class="figure-section" href="#section-10-49">§10.49</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V10-0034 -->

### 10.50 Creation, number and energy: comparison versus native maps {#section-10-50}

The native mote Hilbert space and Genesis operators retain their current definitions. Historical §73.9 instead presents a *bosonic comparison* with $[a_s,a_t^\dagger]=\delta_{st}$ and commuting creation operators and annihilation operators. On a common invariant domain, the product commutator rule gives

$$[N,a_t^\dagger]=a_t^\dagger,
 \qquad N=\sum_s a_s^\dagger a_s, \tag{10.78}$$

provided the sum is defined there. This is not the native finite mote algebra. A graded-space creation map $\mathrm{CreateSpace}_N\to\mathrm{CreateSpace}_{N+1}$ also needs its actual construction; the type does not supply a creation energy.

For a normalized state $|\Psi\rangle\in D(H)$ with nonzero $a_s^\dagger|\Psi\rangle\in D(H)$, normalization of the created state gives

$$\Delta E_s=
 \frac{\langle\Psi|a_sHa_s^\dagger|\Psi\rangle}
      {\langle\Psi|a_sa_s^\dagger|\Psi\rangle}
 -\langle\Psi|H|\Psi\rangle. \tag{10.79}$$

The numerator is the quadratic pairing $\langle a_s^\dagger\Psi,H a_s^\dagger\Psi\rangle$. The displayed $a_sHa_s^\dagger$ is its form notation, not a claim that $Ha_s^\dagger\Psi$ belongs to $D(a_s)$ for a literal operator product. The denominator is its squared norm; if zero, the formula is undefined. This derives the conditional energy comparison without assigning a numerical native calibration. For a time-independent self-adjoint Hamiltonian, $U(t)=e^{-itH/\hbar}$ is unitary. On states where the derivative is justified, $d\langle H\rangle/dt=(i/\hbar)\langle[H,H]\rangle=0$. Time-dependent Hamiltonians instead contribute $\langle\partial_tH\rangle$. Object definition, creation event, creation operator, stress construction and transport remain distinct parts of the contract.



<!-- ATLAS-BEGIN AERA-V10-0035 -->
<figure class="atlas-figure" id="figure-10-45" data-atlas-id="AERA-V10-0035">
<img src="../assets/derived/fa79ca95c7e19c00cd42677c4abf7953a3cb2972029a7ebfcf67e83b588b03c2.svg" style="width:100%" alt="Normalized creation changes the state before energy is compared" />
<figcaption><strong>Figure 10.45. Normalized creation changes the state before energy is compared.</strong> Use the ordinary single-mode bosonic Fock space and finite-support normalized inputs, so creation and both displayed Hamiltonians are well defined on the states used. The left input probabilities are (0.4, 0.35, 0.2, 0.05). Applying a† multiplies the probability at n by n+1, shifts it to n+1 and requires normalization. The right family is √(1−s)|0〉+√s|2〉. Its created state has squared norm 1+2s; the normalized output gives the plotted energy differences for H=N and H=N² in a declared energy unit. Even with H=N, creation can reweight a superposition before the expectation is compared, so the difference is not forced to equal the number-state increment. The source’s quadratic-pairing formula requires a nonzero created state in the Hamiltonian domain. This conventional example is not identified with the supplied finite native Mote operators, a Genesis creation event or a physically calibrated native energy. <span class="figure-conditions">Conditions: Full bosonic Fock carrier; displayed inputs have finite support; H=N or H=N² in a declared energy unit; The normalized quadratic form is used; no zero denominator occurs.</span> <span class="figure-status">Calculated normalized creation on finite-support bosonic states.</span> <a class="figure-section" href="#section-10-50">§10.50</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V10-0035 -->

### 10.51 Stability certificates and their exact limits {#section-10-51}

Let $F(z_*;\gamma_*)=0$ in a real finite-dimensional autonomous system. Use Euclidean norms and their induced matrix norms, with the differential estimates taken along solutions. If $F$ is differentiable, writing $w=z-z_*$ gives $\dot w=Aw+o(\|w\|)$, $A=D_zF(z_*;\gamma_*)$. A locally bounded second derivative strengthens the remainder to $O(\|w\|^2)$. For the linear system, negative real parts of all eigenvalues imply exponential decay: each Jordan block contributes a polynomial in $t$ multiplying an exponentially decaying factor. Thus for some $M,c>0$, $\|e^{At}\|\leq Me^{-ct}$ for $t\geq0$.

For positive-definite $Q$, define

$$P=\int_0^\infty e^{A^{\mathsf T}t}Qe^{At}\,dt. \tag{10.80}$$

The exponential bound makes the integral finite. For nonzero $w$, $w^{\mathsf T}Pw$ is the integral of a continuous positive quadratic quantity, hence positive. Differentiating the integrand and using its limit at infinity gives $A^{\mathsf T}P+PA=-Q$. For the nonlinear remainder $r(w)=o(\|w\|)$,

$$\dot V=-w^{\mathsf T}Qw+2w^{\mathsf T}Pr(w),
 \qquad V=w^{\mathsf T}Pw. \tag{10.81}$$

Sufficiently near zero the second term is at most half the first in absolute value. Positive quadratic bounds on $V$ then give a local decaying invariant neighborhood. This proves a local stability result under the specified hypotheses, not global persistence of a native construction whose generator is unprovided.

Stable diagonal blocks alone are insufficient: the matrix $\left(\begin{smallmatrix}-1&2\\2&-1\end{smallmatrix}\right)$ has eigenvalues $1,-3$ although each separate scalar block is stable. A quantitative perturbation guarantee follows from the quadratic certificate:

$$\|\Delta A\|<\frac{\lambda_{\min}(Q)}{2\|P\|}
 \quad\Longrightarrow\quad
 (A+\Delta A)^{\mathsf T}P+P(A+\Delta A)<0. \tag{10.82}$$

This follows by bounding the extra quadratic form by $2\|P\|\|\Delta A\|\|w\|^2$. A bare spectral margin is not such an operator-norm robustness radius for a nonnormal matrix. This supplies the missing meaning of the schematic margin in historical §79.14.

For $\dot E\leq-aE+bE^{3/2}$, $a,b>0$, choose $E(0)<r<(a/b)^2$. As long as $E\leq r$, $\dot E\leq-(a-b\sqrt r)E$. Integration yields $E(t)\leq E(0)e^{-(a-b\sqrt r)t}$, so a first crossing of $r$ is impossible while the solution and estimate exist. This proves the local basin bound in §79.9, not a native threshold. In a gradient flow $\dot z=-\nabla U$, $\dot U=-\|\nabla U\|^2$; a positive-definite Hessian at an equilibrium supplies a local strict minimum and the corresponding local decay conditions.

For bounded stable input-output operators, feedback inversion is justified when $\|G_1G_2\|<1$: the Neumann series $(I-G_1G_2)^{-1}=\sum_{k\geq0}(G_1G_2)^k$ converges in operator norm. The chosen signal space and feedback well-posedness are essential. A frequency-domain supremum norm requires the stable transfer-operator setting in which that norm controls the causal operator. No native gain operator is supplied by a first-coupling title.

For a contraction $\mathcal C$ on a nonempty complete invariant metric space with constant $q<1$, iterates satisfy $d(z_{n+1},z_n)\leq q^n d(z_1,z_0)$. The geometric tail makes them Cauchy; completeness gives $z_*$, continuity gives $\mathcal C z_*=z_*$, and $d(z_*,w_*)\leq qd(z_*,w_*)$ proves uniqueness. A derivative bound implies the Lipschitz bound on an appropriate convex normed neighborhood, not every disconnected set. For compatible differentiable compositions, the chain rule gives $\|D(\mathcal C_2\mathcal C_1)\|\leq\|D\mathcal C_2\|\|D\mathcal C_1\|$ at the relevant points. Neither source provides a universal native contraction merely by naming stabilization.

A crossing $\operatorname{Re}\lambda(\gamma_c)=0$ with nonzero derivative is a linear diagnostic; nonlinear coefficients determine any resulting branch. The set $\{\gamma:\alpha(A(\gamma))<0\}$ records the stable linear region once the actual generator is known. Its boundary can be multiple or empty. A proposed infimum threshold needs a parameter domain and does not establish a unique physical transition.



<!-- ATLAS-BEGIN AERA-V10-0036 -->
<figure class="atlas-figure" id="figure-10-46" data-atlas-id="AERA-V10-0036">
<img src="../assets/derived/98d004990556727c07287087211329aa15508fbe57fe49f1fe6c49bc770f5e53.svg" style="width:100%" alt="A Lyapunov metric can decay during Euclidean transient growth" />
<figcaption><strong>Figure 10.46. A Lyapunov metric can decay during Euclidean transient growth.</strong> The declared real matrix A=$\begin{bmatrix}-1 & 4 \\ 0 & -2\end{bmatrix}$ is nonnormal but has eigenvalues−1 and−2. With Q=I, the positive matrix P is constructed by the convergent Lyapunov integral and satisfies AᵀP+PA=−I. The trajectory begins at (0, 1); its Euclidean norm increases transiently while wᵀPw decreases. The operator-norm bound 1/(2‖P‖) is a sufficient robustness radius for this certificate, not a radius read directly from the eigenvalue margin. The source extends the argument locally to a C¹ nonlinear flow with an o(‖w‖) remainder, where the quadratic negative term dominates sufficiently near the equilibrium. Stable diagonal blocks alone need not make a coupled system stable; $\begin{bmatrix}-1 & 2 \\ 2 & -1\end{bmatrix}$ has a positive eigenvalue. Gradient descent, feedback small gain and contraction each require their own stated hypotheses. No universal native generator or threshold is inferred. <span class="figure-conditions">Conditions: Finite linear system ẇ=Aw with the displayed A and initial vector; Q=I and the Euclidean operator norm in the perturbation bound; Nonlinear attraction is only the source-local conditional extension.</span> <span class="figure-status">Calculated nonnormal continuous stability and quadratic robustness.</span> <a class="figure-section" href="#section-10-51">§10.51</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V10-0036 -->

### 10.52 Response and local identifiability {#section-10-52}

The decoupled generator $\bigoplus_a\mathcal L_a$ and a deformation $\sum_{a<b}\mathrm{PairLink}_{ab}\mathcal I_{ab}$ require compatible domains. An observable series in $\mathrm{PertParam}$ requires its own convergence or asymptotic error statement. A causal linear response

$$\delta y(t)=\int_{-\infty}^{t}K(t-s)\delta x(s)\,ds \tag{10.83}$$

requires integrability, units and a specified preparation protocol. The derivative $\partial_g\langle O\rangle|_{g=0}$ is a response definition, not measured evidence. Renormalization notation $\mu\,d\,\mathrm{RunVars}_i/d\mu=\beta_i(\mathrm{RunVars})$ supplies no native beta function unless the model provides it.

For a continuously differentiable observable map $Y:\mathbb R^p\to
\mathbb R^m$, a rank-$p$ Jacobian at a point is sufficient for local identifiability: select $p$ output components with nonsingular square Jacobian and apply the inverse function theorem to that submap. It is *not necessary* for local injectivity. The map $x\mapsto x^3$ is injective near zero despite zero derivative there. Thus historical §80.12 is retained as a regular first-order identifiability criterion, not a universal necessity claim. Residuals $Y_{\rm obs}-Y_{\rm model}(\mathrm{PredVars})$ become an empirical test only with actual observations, error models and a stated fitting protocol.

That local inverse applies only where the stated observation map satisfies the rank test. The scalar stress and spin-two results retain their own hypotheses. They determine neither a universal coupling nor a stability law, a White-State evolution, threshold values or a response protocol. A model with fitted response data still needs an independent observation to test its predictions.

### 10.53 Dependencies of a mathematical construction {#section-10-53}

A derivation depends on the premises and rules actually used. If $B=D_\rho(A_1,\ldots,A_n;E)$, recording its prerequisite closure includes the dependencies used from each $A_i$, the premises themselves and the rule $\rho$. Taking every neighboring assertion as a premise would instead change the theorem. Chronological order alone is not logical implication, and the addition of evidence may require a conclusion to be weakened rather than strengthened.

The sector-based stress construction illustrates the difference between a dependency and a mathematical map. Its Hamiltonian, state and coupling data must suffice to construct $T^{\mu\nu}$, after which a declared symmetry or observer may define an energy current and balance law. Naming these stages does not supply a missing functional. Likewise, an admissible quotient $X_{\rm adm}/G$ inherits a given map on admissible representatives only when that map is constant on each orbit. The quotient and stress proofs above establish their stated cases.

### 10.54 Complete finite-channel representation {#section-10-54}

For completeness, the finite-dimensional channel representation used in §76.15 can be constructed explicitly, not merely assumed in a test of given Kraus operators. Let $\mathcal E:M_d(\mathbb C)\to M_m(\mathbb C)$ be linear and completely positive. In an orthonormal input basis define the unnormalized vector $|\Omega_d\rangle=\sum_{i=1}^d|i\rangle\otimes|i\rangle$ and matrix

$$J_{\mathcal E}=(I\otimes\mathcal E)
       (|\Omega_d\rangle\langle\Omega_d|)
   =\sum_{i,j}|i\rangle\langle j|\otimes
                 \mathcal E(|i\rangle\langle j|). \tag{10.84}$$

Complete positivity implies $J_{\mathcal E}\geq0$. Its finite spectral decomposition can be written $J_{\mathcal E}=\sum_a|v_a\rangle\langle v_a|$, absorbing the nonnegative eigenvalue square roots into the vectors. Write $|v_a\rangle=\sum_i|i\rangle\otimes K_a|i\rangle$; this defines a linear $K_a:\mathbb C^d\to\mathbb C^m$ for each vector. Comparing the $(i,j)$ input blocks gives

$$\mathcal E(|i\rangle\langle j|)
      =\sum_aK_a|i\rangle\langle j|K_a^\dagger. \tag{10.85}$$

The matrix units span $M_d$, so linearity gives the Kraus formula for every input. If the map is trace preserving, evaluating its trace on all matrix units gives $\sum_aK_a^\dagger K_a=I_d$; conversely that identity and trace cyclicity give trace preservation. Conversely to the first step, any displayed Kraus formula is completely positive because every auxiliary extension is a sum of positive congruences. This establishes the exact finite-dimensional equivalence. It is a conventional interface construction, not a recovered native White-State error-correction code.



<!-- ATLAS-BEGIN AERA-V10-0113 -->
<figure class="atlas-figure" id="figure-10-47" data-atlas-id="AERA-V10-0113">
<img src="../assets/derived/d511050d2417c7cc48257fec9b032c13d47e7a9b82f896c7692da72ce3ab5a17.svg" style="width:100%" alt="A positive Choi matrix reconstructs a quantum channel" />
<figcaption><strong>Figure 10.47. A positive Choi matrix reconstructs a quantum channel.</strong> Choose amplitude damping λ=0.4 with K₀=diag(1,√0.6), K₁=$\begin{bmatrix}0 & \sqrt{0.4} \\ 0 & 0\end{bmatrix}$. The channel E(ρ)=ΣKₐρKₐ† has ΣKₐ†Kₐ=I. In Bloch coordinates it sends (x, y, z) to (√0.6x,√0.6y, 0.6z+0.4), producing the displayed ellipsoid. Use the source unnormalized Ω=|00⟩+|11⟩ and vectorization v=Σᵢ|i⟩⊗K|i⟩. The Choi matrix has eigenvalues 1.6, 0.4, 0, 0, trace 2 and output partial trace I. To recover Kraus matrices from its positive eigenpairs, form v=√λu and reshape v as (input, output), then transpose. Reconstruction agrees on every matrix unit. Complete positivity and trace preservation do not imply a reversible channel or exact recovery of arbitrary input states; those are separate encoding/recovery contracts. <span class="figure-conditions">Conditions: Unnormalized Ω and input-first tensor ordering are used throughout; Kraus reconstruction uses reshape(2, 2).T for each spectral vector; The channel is an illustrative conventional quantum operation, not a supplied native transduction map.</span> <span class="figure-status">Calculated qubit cptp channel and choi spectral reconstruction.</span> <a class="figure-section" href="#section-10-54">§10.54</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V10-0113 -->

## 10.55 Time-Shell source variants and current mathematical authority {#section-10-55}

The historical foundational manuscript, Chapters 41--43, 45 and 48, preserves several different Time-Shell constructions. They must all be accounted for without allowing an old recovery-status label to override the current native Genesis mathematics or COMPLETE GR/QMO. The current graviton and gravity parts give the supplied native construction and readable-metric handoff; the quantum-gravity part gives the inherited state bundle, boundary projection, target object, residue and conditional field construction. This section retains the exact historical variants and identifies which broader claims they do and do not establish.



<!-- ATLAS-BEGIN AERA-V10-0037 -->
<figure class="atlas-figure" id="figure-10-48" data-atlas-id="AERA-V10-0037">
<img src="../assets/derived/3480092bb77e06409218ccefe7997550201536e02275e47c1c9337964e30092d.svg" style="width:100%" alt="A local realization, a readout and its record have different roles" />
<figcaption><strong>Figure 10.48. A local realization, a readout and its record have different roles.</strong> The source adopts the broader Time-Shell role as a Planck-horizon boundary and translation domain for quantum readability, locality, orientation, field intensity and geometry. A localized persistent ER-foam knot can participate in a realization without exhausting that role. Object, map, target and graph record have different types; an alias or similar wording supplies no identity theorem. The diagram’s boxes encode these roles and do not assert a union of constructed subsets, a material shell or a spatial embedding. Current supplied inherited-state, spin–2, sector-stress and readable-metric constructions retain their actual definitions and authority; the displayed δC→h and g=ḡ+h belong to their scoped handoff. Historical source formulas, database witnesses, notation rulings and adopted definitions have distinct provenance. Their later summaries retain the same whole-object/local-realization guardrail. Closure existence, uniqueness and stability are separate assertions; exact horizon restriction does not itself prove dynamical intertwining. None identifies every horizon interface with the entire Time Shell, makes every schematic dependency a mathematical map or supplies the independent universal quantum-evolution intertwiner. <span class="figure-conditions">Conditions: Boxes represent mathematical roles, not sets with proved inclusions or physical regions; Current native constructions retain their supplied domains; Historical/adopted identity language is distinguished from a typed universal operator.</span> <span class="figure-status">Source role and authority diagram with the current scoped metric handoff.</span> <a class="figure-section" href="#section-10-55">§10.55</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V10-0037 -->

### 10.56 Whole object, local realization and source strata {#section-10-56}

The preserved Genesis ruling describes the Time Shell as the Planck-horizon boundary and translation domain through which upstream Planck-Landscape organization becomes readable as quantum fields, locality, orientation, field intensity and spacetime geometry. In its historical setting this is a curatorial identity ruling, not one recovered operator realizing all five outputs. A persistent ER-foam knot can participate in a localized realization; it does not exhaust the broader object. Similarly, an object, a projection map and the graph recording that map are distinct mathematical types.

The source's organizational decomposition into horizon interface, translation domain, projection role and localized-realization sector is a decomposition of roles. No set union of formally constructed subsets follows from that wording. "Planck horizon translator" is an alias witness, not a proof that the Planck Horizon and Time Shell are identical objects. Bubble, boundary, fluid, vortex and persistent-knot pictures retain their model-specific meanings; a visual analogy is not a proof of holography, material-shell identity or physical spacetime emergence.

Exact source expressions, deterministic database evidence, notation rulings and explanatory synthesis retain separate provenance strata. An exact source equation can still lack a proof or be mathematically ambiguous. Conversely, a supplied current construction can resolve a gap that an older audit accurately reported at its own date. The mathematical scope is determined by the particular current definition and its hypotheses.

### 10.57 The complete persistence-closure witness family {#section-10-57}

HistAggregate names the historical sum over depths of Resolution times Bandwidth times Occupancy. The closure operation acts on this sum.

Within this subsection only, the original symbols below are preserved as *historical source notation*. They are not interchangeable with current canonical operators sharing a similar glyph. The source labels $R_d,B_d,O_d$ mean Resolution, Bandwidth and Occupancy at recursive depth $d$. The curatorial aggregate and two visible working equations are

$$G_{\rm org}=\sum_{d=0}^{D}R_dB_dO_d,\qquad
 P_c=\Phi\!\left(\sum_{d=0}^{D}R_dB_dO_d\right),\qquad
 T_s=P_c\otimes C. \tag{10.86}$$

In this historical notation, G with subscript org labels HistAggregate. The three depth factors correspond to CloseRes, CloseBand and CloseOcc. The letter C in the shell products labels the proposed chirality input ChirFactor. The historical expression fixes neither its domain nor the product law for combining it with a closure state. The operation marked by the capital phi, HistClose, takes the sum to the candidate state CloseState. The last expression relates this state to the shell ClosureShell without specifying the type of product.

The screenshot record names $\Phi$ Closure Operator. It does not supply the multiplication law, carrier spaces or units of the aggregate, nor the domain, codomain, threshold, idempotence or continuity of $\Phi$. The displayed $\otimes C$ is untyped and is not automatically the ordinary tensor product with chirality. Substitution gives the recorded expanded variant

$$T_s=\Phi\!\left(\sum_{d=0}^{D}R_dB_dO_d\right)\otimes C. \tag{10.87}$$

The source also preserves two calligraphic-$P$ variants,

$$T_s=\mathcal P\!\left(\sum_{d=0}^{D}R_d\cdot B_d\cdot O_d\right)
       \otimes C,
 \qquad T_s=\mathcal P(G)\otimes C,
 \quad G=\sum_{d=0}^{D}R_dB_dO_d. \tag{10.88}$$

These are exact visible candidate formulas, not identities between $\mathcal P$, bare $P$, $\Phi$ and the output $P_c$. The text-native wording "Pc = lim(Chirality Freedom -\> Local Minimum)" is a further closure criterion witness. It does not define a limit variable, topology, functional or operator. It cannot be used as a proved limiting formula.

In the historical proposal, PersTest denotes the Persistence closure condition. The proposed consequence pairs the admission of Matter, MatterTest, with the admission of a Time Shell, ShellAdmit.

The historical role chain is aggregate $\xrightarrow{\Phi}$ closure result $\xrightarrow{\otimes C}$ localized realization. Its missing obligations are the carriers, operation types, closure criterion, chirality action, admissibility predicates and the existence, uniqueness and stability claims. The nearby proto-locality and lattice-factorization titles add no factorization theorem. Similarly, recursive drift and inter-layer synchronization symbols are diagnostics awaiting definitions, not a recovered norm or dynamics. Their exact schematic types can be recorded without declaring them realized:

$$\begin{align}
 &\Phi:\mathcal X_{\rm org}\to\mathcal X_P,\qquad
   \operatorname{Closed}(G)\Longleftrightarrow
          \mathcal C_\Phi(G)=\mathrm{true},\\
 &P_c=1\ \Longrightarrow\
   (\operatorname{Adm}_M,\operatorname{Adm}_{\rm TS})
                   \quad\text{historical candidate only},\\
 &\mathcal X_{\rm pre}\xrightarrow{\Phi}\mathcal X_{\rm persistent}
       \dashrightarrow\bigotimes_i\mathcal X_i^{\rm local},\\
 &\Delta_{\rm drift}(d,d+1),\qquad\Delta_{\rm sync}(d,d+1).
\end{align} \tag{10.89}$$

The first line is a proposed signature and criterion; neither defines $\mathcal C_\Phi$. The second cannot equate a potentially structured closure output with a Boolean until its type is specified. The dashed factorization requires a construction, index family and tensor-product category; the last line merely names diagnostics. These are the actual unresolved mathematical obligations of historical 42.9--42.12, not extra native axioms. The current resolution algebra and history-lift constructions earlier in this part are independently typed; they do not silently supply these historical missing identifications.



<!-- ATLAS-BEGIN AERA-V10-0039 -->
<figure class="atlas-figure" id="figure-10-49" data-atlas-id="AERA-V10-0039">
<img src="../assets/derived/c07de93974ae8b35b8a5e3eb3e3b3a78ce6a3298f55f1e57846569cdd9a1e2d6.svg" style="width:100%" alt="The closure witness family separates an operator from its output" />
<figcaption><strong>Figure 10.49. The closure witness family separates an operator from its output.</strong> At depth $d$ the historical factors $R_d$, $B_d$ and $O_d$ stand for Resolution, Bandwidth and Occupancy. The diagram shows the aggregate $G_{\mathrm{org}}=\sum_{d=0}^D R_d B_d O_d$, closure output $P_c=\Phi(G_{\mathrm{org}})$ and localized realization $T_s=P_c\otimes C$, with their expanded and calligraphic variants. The formulas do not identify $\Phi$, $\mathcal P$, bare $P$ or $P_c$. The product law, carriers, units and the chirality operation must be specified before the chain becomes one composed map; the historical ⊗ is not automatically a tensor product. The phrase about chirality freedom approaching a local minimum supplies no defined limit variable, topology, functional or threshold. The later closure-to-shell, expanded, admissibility and summary formulations retain these same qualifications. Closure output is not coerced to a Boolean without a type, and existence, uniqueness, admissibility and dynamical stability are separate claims. The current independently typed persistence and History constructions remain supplied at their scopes; this figure does not replace them with the historical notation. <span class="figure-conditions">Conditions: Historical notation is retained locally and not equated with current canonical operators; No numerical closure function, product, threshold or stability law is assigned; The three boxes denote roles; arrows are formula positions with unresolved operation types.</span> <span class="figure-status">Source-faithful historical closure formula family and role distinction.</span> <a class="figure-section" href="#section-10-57">§10.57</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V10-0039 -->

### 10.58 Regime labels and the absence of an inferred time law {#section-10-58}

The text-native regime ordering is T0 maximum chirality freedom, T1 very high freedom, T2 high freedom, T3 moderate freedom, T4 near closure and T5 persistence closure. In that candidate model T0--T4 have closure false and no Time Shell; T5 labels matter and Time Shell admissibility. These are source status statements, not a derived binary observable or a necessary-and-sufficient physical threshold. The source's self-maintaining recursive-topology description supplies no unique control parameter or transition rate.

The downstream text serialization is R0--R7, "stable inheritance and localized ordering". The visual serialization instead spans T5--R7. Both are retained, with no guessed identification of the overlapping T5 label. Neither an equal spacing, a metric, a time parameter nor an identity between regime labels and recursive-depth indices is supplied. The common intended downstream content is persistent recursive topology, stable inheritance, localized ordering and observable localized Time-Shell realization. Reversibility, transition topology and observational discriminators are additional requirements.

The partial map StageStab passes from one regime to the next where stabilization is defined. RecHarm is a proposed diagnostic of the full sequence of Resolution, Bandwidth and Occupancy data across recursive depths.

Historical titles for continuation-inheritance compatibility and a recursive harmonic functional were once reported without proof bodies. The current inherited-state construction does supply the scoped bundle compatibility axiom and lemma. It is used in the quantum-gravity chapter; the older title-level gap is not reinstated. That theorem does not select a numerical harmonic functional for the separate historical regime model. The remaining historical signatures are

$$\begin{align}
 &O_d\in\mathcal O_d,\qquad
   \operatorname{StageStab}:\mathcal R_d\dashrightarrow\mathcal R_{d+1},\\
 &\mathcal I_{\rm global}:\mathcal R_{\rm persistent}
                     \dashrightarrow\mathcal R_{\rm inherited},\\
 &\mathcal I\circ\mathcal C_{\rm cont}
          \overset{?}{=}\mathcal C_{\rm cont}\circ\mathcal I,\qquad
   \mathrm{RecHarm}_{\rm rec}[\{R_d,B_d,O_d\}_{d=0}^{D}].
\end{align} \tag{10.90}$$

Here $O_d$ is historical Occupancy, not a supplied probability density. The proposed stabilization and inheritance arrows do not give their values. The queried commutation is not the current bundle identity $\mathrm{TimeProj}\circ I=C\circ\mathrm{TimeProj}$: they even involve different compositions until a crosswalk is supplied. The bracketed harmonic expression names an argument family, but specifies no numerical functional or extremum. The same distinction applies to (10.199). A map on the temporal base cannot act directly on an inherited state without an additional lift.

### 10.59 Horizon restriction and the precise current handoffs {#section-10-59}

The exact historical horizon witness is

$$\mathrm{HorPhase}(y)=\tau(x(y)),\qquad
 \{\tau,\chi,W\}_{\rm bulk}
 \longleftrightarrow\{\mathrm{HorPhase},\mathrm{HorChir},W_H\}_{\rm horizon}. \tag{10.91}$$

HorFactor would factor the horizon object into an indexed tensor product. In OrientInherit, the operation HorOrient applies orientation after horizon inheritance.

The first is scalar pullback along the specified embedding or coordinate assignment when those objects are defined. The second records a correspondence, not bijectivity, inverse evolution or a common restriction operator on three untyped fields. A putative inheritance square $\operatorname{HorRestr}\mathcal I_{\rm bulk}
=\mathrm{HorInherit}\operatorname{HorRestr}$ needs its own domains and proof. The title "oriented inheritance" alone does not prove a factorization of that map into an orientation operator and another inheritance map. In full, the additional proposed factorization chain is

$$\begin{align}
 &\operatorname{HorRestr}:(\tau,\chi,W)_{\rm bulk}
             \dashrightarrow(\mathrm{HorPhase},\mathrm{HorChir},W_H),\\
 &\mathrm{HorFactor}:\mathcal O_H\dashrightarrow
                      \bigotimes_i\mathcal O_{H,i},\qquad
   \bigotimes_i\mathcal O_{H,i}\dashrightarrow
                      \mathcal O_{\rm continuum\ local},\\
 &\mathrm{OrientInherit}_H^{\rm oriented}
             =\mathrm{HorOrient}_{\chi,H}\circ\mathrm{HorInherit}.
\end{align} \tag{10.92}$$

Only the separately specified scalar pullback is established here. The three-field restriction, factorization, continuum transition and orientation action require their own carriers and maps. The last identity is a source-proposed decomposition to test, not a conclusion from the word oriented.

Current COMPLETE GR/QMO supplies P3, the Inherited State Bundle; P4, Inheritance; A1, its bundle-projection compatibility; L1, the continuation-inheritance proof; P10, Boundary Projection; P11, the projective target manifold; and P12, the residue field bundle over that manifold. Identifying its fibers with invariant residues requires the compatibility described in Chapter 3. The T1 quantum-field construction and T3/T4 pipeline are reconstructed with their actual hypotheses in the quantum-gravity treatment. These current source sections replace the historical claim that only a title was available. Their scope does not imply the separate Hilbert-evolution intertwining target

$$\mathrm{BridgeProj}\,\mathrm{OrgEvol}=\mathrm{QuantumEvol}\,\mathrm{BridgeProj} \tag{10.93}$$

for all proposed preobservable and quantum evolutions. The source-specific typing and convergence qualifications remain in the quantum chapter.

The supplied graviton/Time-Shell handoff checkpoint and current GR integration specification establish the native construction used in the extended graviton and unified-gravity treatments. The preserved relationship is time shell projection REALIZES Metric Perturbation, with the documented direction and conditions. The readable metric expression $g=\bar g+h$ and the specified projection of native perturbation are used there. A historical traversal from ER foam through helicon, graviton, continuity perturbation and projection to readable spacetime is provenance for that earlier graph; it is not imported wholesale as active edges or treated as one theorem.

The four broad historical translation candidates---phase to space, recursion to locality, chirality to orientation, and basin to field intensity---must be assessed at the level of their actual maps. A supplied current scoped construction is retained; no universal operator is invented for the remainder. Recursive engines, collective-coherence applications, local recursive ordering, collapse-gradient titles and recursive echoes do not add a Time-Shell mechanism merely by association. The source's original obligations remain recoverable in the complete mathematical corpus, while the current dependency ledger records which have a present construction and which remain localized questions.



<!-- ATLAS-BEGIN AERA-V10-0040 -->
<figure class="atlas-figure" id="figure-10-50" data-atlas-id="AERA-V10-0040">
<img src="../assets/derived/d44d6404ac3cc3d6941e7a4f0efc0b1daf5f43343744bcc99af2636b2b3c8b7e.svg" style="width:100%" alt="A scalar pullback gives boundary data along a specified map" />
<figcaption><strong>Figure 10.50. A scalar pullback gives boundary data along a specified map.</strong> On $\mathbb R^3$ let $\tau$ be the first Cartesian coordinate plus the square of the third. For longitude $u$ and latitude $v$, the comparison map to the unit sphere is $x(u,v)=(\cos v\cos u,\cos v\sin u,\sin v)$. Its scalar pullback is $\mathrm{HorPhase}(u,v)=\tau(x(u,v))=\cos v\cos u+\sin^2 v$. The two panels display exactly that same restricted scalar, first as color on the chosen boundary and then in its coordinate domain. The sphere and scalar are declared comparison data, not a native Time-Shell geometry or physical calibration. The source bubble/horizon analogy does not establish an identity between the native Time-Shell and this comparison sphere. This realizes the scalar pullback in (10.91) for the stated map and field. Its separate {τ, χ, W} bulk–horizon correspondence does not establish a bijection, one restriction operator on three otherwise untyped fields, factorization into local sectors or inverse dynamics. Orientation/inheritance compatibility needs its own typed square, and the role decomposition for horizon readability remains qualified. Current inherited-state and gravitational handoffs are retained without converting this example into a proof of the independent evolution identity in (10.93). <span class="figure-conditions">Conditions: Smooth scalar on ℝ³ and a declared unit-sphere comparison boundary; Longitude/latitude are coordinates with their usual polar degeneracy; No identification of this sphere with the complete native Time Shell.</span> <span class="figure-status">Calculated scalar pullback with the source correspondence scope retained.</span> <a class="figure-section" href="#section-10-59">§10.59</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V10-0040 -->

### 10.60 Closure, horizon restriction and dynamical compatibility {#section-10-60}

The historical persistence closure and the current gravitational readout pose distinct questions. A closure map needs a domain, codomain and criterion for its output; chirality and any product operation must be typed on those carriers. Existence does not imply uniqueness, and uniqueness does not imply dynamical stability. A scalar restriction alone implies neither the proposed horizon factorization nor compatibility with inherited states. The stronger construction needs both checks.

The inherited bundle, boundary projection, native spin-two construction, sector stress and readable-metric relation have their supplied definitions in the physical development. The conditional intertwining theorem specifies exactly when two evolutions commute with a readout. These results do not identify an arbitrary closure aggregate with that readout, choose an unprovided continuum limit or establish external validation. Each stronger claim requires the additional hypothesis named by its own construction.

## 10.61 Foundational distinctions and the historical construction map {#section-10-61}

The foundational chapters of the earlier complete paper are retained as source witnesses and reconstructed here with the current authority made explicit. Their proposed architecture is

$$\begin{align}
 \text{distinction}&\longrightarrow\text{oriented organization}
 \longrightarrow\text{recursive inheritance}
 \longrightarrow\text{persistence},\\
 \text{persistence}&\longrightarrow\text{admitted transduction}
 \longrightarrow\text{readable fields and geometry}.
\end{align} \tag{10.94}$$

These are typed construction objectives, not a universal operator whose existence follows from the arrows. The pre-geometric, transduction and physical-readout levels distinguish the source from its carrier and from an observation. Logical priority is not automatically coordinate-time priority. The complete current Genesis definitions and proofs in §§10.1–10.6 replace the earlier introductory placeholders wherever their exact domains apply; they do not make every historical schematic arrow a realized physical map.

The historical chain from a gravitational Helicon mode through Graviton, continuity perturbation, Time-Shell readout, metric and curvature has its actual current construction in the graviton construction and the unified-gravity treatment. In particular,

$$\begin{equation}
 \delta C\xrightarrow{\mathrm{MetricProj}_T}h_{\mu\nu},\qquad
 g_{\mu\nu}=\bar g_{\mu\nu}+h_{\mu\nu}
\end{equation} \tag{10.95}$$

does not equate a Helicon, its selected mode, the Graviton and its metric image. The historical assertion that independent native spin--2 input had not been recovered is superseded in that current admitted construction. The same applies to the supplied sector stress closure. Neither correction supplies the separate Hilbert-space intertwiner, all physical realizations, or empirical evidence. The current QFT handoff, its complete tuple and conditional theorems are constructed in Chapter 3; the earlier introductory ten-field tuple is not a competing current specification.

The source also separates seven status coordinates: physical agreement, formal proof, operator typing, provenance, record recovery, authority version, and publication readiness. Their values cannot be inferred from one another. The original claims of program-level observational compatibility have no fitted statistic in these foundational units and are not published here as a new LIGO or other experimental result.

### 10.62 Contextual distinction, occurrence and identity {#section-10-62}

For a declared set $X$ and context $\alpha$, the historical comparison model is

$$\begin{equation}
 \Delta_\alpha:X\times X\to\{0,1\},\qquad
 \Delta_\alpha(x,y)=
 \begin{cases}0,&x\sim_\alpha y,\\1,&x\not\sim_\alpha y.\end{cases}
\end{equation} \tag{10.96}$$

It is a conventional predicate model. If $\sim_\alpha$ is an equivalence relation, $X_\alpha=X/\!\sim_\alpha$ exists as its class set. Reflexivity makes every element occur in a class; symmetry and transitivity imply that two classes which meet coincide. A directed or chiral relation $R_\alpha\subseteq X\times X$ need not be symmetric and therefore cannot be used as an equivalence without an explicit additional construction. The exact readout-kernel congruences in Section 10.16 supply concrete current cases, not a license to identify every old use of distinction with one kernel.

The documentary scaffold

$$\begin{equation}
 \mathfrak S=(X,\mathcal R,\mathcal A,\Sigma)
\end{equation} \tag{10.97}$$

records a domain, relations, admitted operations and constraints. It does not add a new native object. For a reference $\mathfrak S_0$ and tests $I_a$, the proposed criterion

$$\begin{equation}
 \exists a:\ I_a(\mathfrak S)\ne I_a(\mathfrak S_0)
\end{equation} \tag{10.98}$$

detects a difference visible to those tests. Its converse as a criterion for all structural inequality requires the family to separate the claimed structures. Without that hypothesis, equal test results mean only indistinguishability by that family. Thus the old biconditional is retained as a proposed test-relative convention, not a theorem that an unspecified finite family detects every difference. Structural zero, the numerical zero, empty set, zero vector, identity and a physical vacuum are not silently identified.

An occurrence $o$, evidence $e(o)$, identity assignment $\iota(o)$ and classification $\kappa:X\to\mathcal C$ answer different questions. Two occurrences may have identical content yet different parents and locations; one evolving object may have different content records. Neither a name nor a digest determines physical identity by itself. The decorated occurrence and no-erasure result in Section 10.75 retains this distinction concretely. An identity equivalence, a representation relation, an analogy and a dependency must remain different relation types.



<!-- ATLAS-BEGIN AERA-V10-0043 -->
<figure class="atlas-figure" id="figure-10-51" data-atlas-id="AERA-V10-0043">
<img src="../assets/derived/3f9d97e001244f101b62d67a324cea06c96d853960d6778bed4eae8e0b5bd775.svg" style="width:100%" alt="A family of tests can miss a structural distinction" />
<figcaption><strong>Figure 10.51. A family of tests can miss a structural distinction.</strong> The comparison carrier is the eight binary records (x, y, z). Select only I₁=x and I₂=y. Each vertical pair has identical selected tests and a different z value, so equality of those tests does not establish equality of the complete records. Adding I₃=z separates all eight points. Equality of a fixed family of test outputs defines an equivalence relation; a directed or chiral relation without symmetry does not become one automatically. The source’s positive test detects a visible difference, while its converse needs a separating family for the claimed structure. Cube coordinates and colors encode the declared finite records only. The decorated occurrence, evidence, identity assignment and classification roles remain distinct; neither a name nor a digest resolves them by itself. <span class="figure-conditions">Conditions: Carrier {0, 1}³ with explicitly selected coordinate tests; Color encodes the two-test class, not the third coordinate; The full record and selected observations are separate data.</span> <span class="figure-status">Calculated finite separating-family counterexample.</span> <a class="figure-section" href="#section-10-62">§10.62</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V10-0043 -->

### 10.63 Statistical information after a carrier is specified {#section-10-63}

Let p and q be probability distributions on the same finite or countable carrier. With $p_i\ge0$, $\sum_i p_i=1$, conventional entropy and relative entropy are

$$\begin{equation}
 H[p]=-\sum_i p_i\log p_i,\qquad
 D(p\Vert q)=\sum_{i:p_i>0}p_i\log\frac{p_i}{q_i}.
\end{equation} \tag{10.99}$$

The convention is $0\log0=0$; $D=+\infty$ when $p_i>0=q_i$. For compatible positive support, $-\log u\ge1-u$ gives

$$\begin{equation}
 D(p\Vert q)\ge\sum_{p_i>0}(p_i-q_i)\ge0.
\end{equation} \tag{10.100}$$

Equality requires $p=q$, including no unrepresented positive $q$ mass. This proves a comparison property of admitted distributions; it does not produce probabilities from an ontological distinction alone. For a differentiable normalized family with square-integrable scores on its support and justified differentiation under the integral, the classical Fisher form is

$$\begin{equation}
 g^{\mathrm{cl}}_{ab}=\mathbb E_\theta[
   (\partial_a\log p)(\partial_b\log p)],\qquad
 v^av^bg^{\mathrm{cl}}_{ab}
   =\mathbb E_\theta[(v^a\partial_a\log p)^2]\ge0.
\end{equation} \tag{10.101}$$

Degeneracy occurs for locally invisible parameter directions. This positive-semidefinite form is not a Lorentzian metric by notation. The authorized SLD metric, full complex tensor and antisymmetric part have their separate construction in Section 2.63.

In an admitted quantum carrier, $\rho\ge0$, $\operatorname{Tr}\rho=1$ and a complete orthogonal projector family give

$$\begin{equation}
 p_i=\operatorname{Tr}(\rho P_i),\quad
 \sum_iP_i=I,\quad \sum_ip_i=1.
\end{equation} \tag{10.102}$$

Positivity follows by writing the trace with $\rho^{1/2}P_i\rho^{1/2}$. The channel and recovery constructions of the quantum-gravity treatment then specify when $\mathcal R\mathcal E(\rho)=\rho$ on a code, or when a declared norm permits an approximate recovery. Neither reflection nor the word transfer establishes unitarity or losslessness.

## 10.64 Recursive inheritance, persistence and quantitative stability {#section-10-64}

StageEnv collects the environment and constraints at stage d.

The historical schematic recursion is

$$\begin{equation}
 X_{d+1}=\mathcal R_d(X_d;\mathrm{StageEnv}_d),
\end{equation} \tag{10.103}$$

where $\mathrm{StageEnv}_d$ holds the declared environment and constraints. Depth can mean construction, refinement or dependency order; physical time requires a separate interpretation. For one autonomous self-map, definition by iteration proves by induction

$$\begin{equation}
 X_d=\mathcal R^dX_0,\qquad
 \mathcal R^{d+e}=\mathcal R^d\circ\mathcal R^e.
\end{equation} \tag{10.104}$$

Only histories in HistClsDom qualify for the equivalence class in (10.105).

An admitted equivalence on histories has the actual class construction

$$[h]_A=\{h'\in\mathrm{HistClsDom}:h'\sim_A h\}. \tag{10.105}$$

The subscript $A$ records the chosen admissibility context. A map on these classes requires $h\sim_A h'\Rightarrow F(h)\sim_B F(h')$; only then does $[h]_A\mapsto[F(h)]_B$ define a representative-independent map. It supplies no preferred history in the class.

For nonautonomous maps $R_{j,i}:X_i\to X_j$, the law $R_{k,i}=R_{k,j}R_{j,i}$ is instead a compatibility requirement or a definition of the longer propagator. With partial maps it holds only on the common composition domain. Associativity of genuine function composition is not a proof that an unrelated source product is associative. A partial order and a directed acyclic dependency graph also do not determine temporal causation.

For typed inheritance maps $I_{j,i}:\mathfrak X_i\to\mathfrak X_j$, the first identity below requires agreement of direct and composite maps. The second is the exact criterion for preserving the selected quantity with values in a common target. To see the distinction, take three copies of the space of ordered bit pairs. Use identity maps for the two successive steps and flip the second bit in the direct map. All three preserve the first bit, yet the direct and composite maps differ. Require both identities for coherent inheritance preserving the quantity.

$$\begin{equation}
 I_{k,j}I_{j,i}=I_{k,i},\qquad F_jI_{j,i}=F_i.
\end{equation} \tag{10.106}$$

The invariant identity for any longer chain follows by substitution, not by sameness of the state itself. A unit conversion or scaling must appear in the comparison map when the target quantity is differently normalized. Stable object identifiers and version records are documentary inheritance, not physical conservation laws.

The historical coherence proposals are explicitly test-relative:

$$\begin{equation}
 \mathcal K[T(x)]\ge\mathcal K[x]-\epsilon_T,\qquad
 \mathcal K_{s'}[C_{s\to s'}x]\approx\mathcal K_s[x].
\end{equation} \tag{10.107}$$

They require the functional, transformation, coarse-graining and error comparison to be specified. An attractor is a dynamical limit, whereas a continuation class is an admitted equivalence class of histories; neither property follows from these placeholder inequalities alone. For a cross-scale chain, $C_{ik}=C_{jk}\circ C_{ij}$ is a consistency condition on a common domain, not a consequence of scale labels.

The four source comparison notions of persistence remain distinct:

$$\begin{align}
 &\mathcal R(X_*)=X_* &&\text{fixed-point persistence},\\
 &J(\mathcal R^dX)=J(X) &&\text{invariant persistence},\\
 &\mathcal R^dX_0\in A &&\text{orbital retention},\\
 &H_k(K_a)\longrightarrow H_k(K_b),\quad K_a\subseteq K_b
                  &&\text{filtration persistence}.
\end{align} \tag{10.108}$$

A fixed point can be unstable; an invariant can be constant along a moving orbit; survival of a homology class need not fix that orbit. These are not automatic definitions of native scalar persistence, visibility profiles, recovery persistence or the older potential. Their current scoped constructions appear in §§10.22 and 10.23.

For a candidate potential $V$, $V(X_{d+1})\le V(X_d)$ alone does not prove convergence or identify the invariant set. In finite-dimensional local dynamics a more concrete source criterion has a proof. Suppose $\mathcal R$ is $C^1$ near a fixed point and $\rho(D\mathcal R(X_*))<1$. Choose an equivalent norm with operator norm less than some $q<1$ for that derivative; continuity gives a smaller convex neighborhood with derivative norm at most $q'<1$. The mean-value integral then yields

$$\begin{equation}
 \|\mathcal R(X)-X_*\|\le q'\|X-X_*\|.
\end{equation} \tag{10.109}$$

A sufficiently small closed ball maps into itself, and induction gives $\|X_d-X_*\|\le(q')^d\|X_0-X_*\|$. This is a local attraction proof under its stated smooth finite-dimensional hypotheses, not a global native theorem or a spectral-only criterion for an arbitrary infinite-dimensional nonlinear problem.



<!-- ATLAS-BEGIN AERA-V10-0044 -->
<figure class="atlas-figure" id="figure-10-52" data-atlas-id="AERA-V10-0044">
<img src="../assets/derived/b49871b47a2a2fcb5553ca10b82fa4618a7a481ed4b098e67996fbf18ee32135.svg" style="width:100%" alt="Four persistence claims ask four different mathematical questions" />
<figcaption><strong>Figure 10.52. Four persistence claims ask four different mathematical questions.</strong> The four panels instantiate different source notions. R(x)=2x fixes zero but repels nearby nonzero inputs. Planar rotation moves a point while preserving its squared radius. The logistic map 4x(1−x) keeps its declared interval [0, 1] invariant while individual iterates vary. In the last panel, adding the filled triangular face to its boundary cycle turns that one-cycle into a boundary, so its H₁ class dies under the inclusion. These examples demonstrate why fixedness, a conserved diagnostic, orbital retention and filtration persistence are not interchangeable. Autonomous iteration has its composition law by definition; nonautonomous or partial histories need compatible maps and domains. A smooth finite-dimensional recursion with derivative spectral radius below one has a local attraction proof in an adapted norm, but that theorem neither assigns an unprovided native generator nor makes every persistence concept an attractor. <span class="figure-conditions">Conditions: Each panel has its own declared map or simplicial complex; The rotation preserves radius but not the point; The filled triangle includes an admitted 2-simplex; graph adjacency alone does not add that face.</span> <span class="figure-status">Calculated and combinatorial comparison of four persistence meanings.</span> <a class="figure-section" href="#section-10-64">§10.64</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V10-0044 -->

### 10.65 Closure formulas and comparison dynamics {#section-10-65}

The older display retains G with subscript org for HistAggregate and C for the proposed chirality input ChirFactor. Its product still needs a type.

$$\begin{equation}
 G_{\mathrm{org}}=\sum_{d=0}^D\mathrm{CloseRes}_d\mathrm{CloseBand}_d\mathrm{CloseOcc}_d,\qquad
 \mathrm{CloseState}_c=\mathrm{HistClose}(G_{\mathrm{org}}),\qquad \mathrm{ClosureShell}_s=\mathrm{CloseState}_c\otimes C.
\end{equation} \tag{10.110}$$

The literal historical wording

$$\begin{equation}
 \mathrm{CloseState}_c=\lim(\text{Chirality Freedom}\to\text{Local Minimum})
\end{equation} \tag{10.111}$$

does not specify a topological limit or its variable. It remains a historical criterion phrase; the admitted current closure conditions are in Section 10.23. No unqualified equality of the closure operator, its state and its localized realization is introduced, and a localized persistent knot is not the entire Time Shell.

A conventional coupled-phase comparison is

$$\begin{equation}
 \dot\theta_i=\omega_i+\sum_jK_{ij}\sin(\theta_j-\theta_i).
\end{equation} \tag{10.112}$$

It is not the exact law of every source which mentions synchronization. Unitary quantum evolution instead obeys $\rho(t)=U(t)\rho(0)U(t)^\dagger$, $U^\dagger U=I$; for a trace-class density operator cyclicity of trace proves normalization preservation. The unitary is onto as well as isometric. A closed subspace is invariant in both time directions exactly when its orthogonal projector commutes with $U$. Indeed, invariance under the unitary and its adjoint preserves both orthogonal summands. Conversely commutation and its adjoint preserve the projected range. Forward invariance alone is weaker in infinite dimension. On square-summable sequences indexed by the integers, the shift sending each basis vector to its next neighbor preserves the closed span of nonnegative indices, but applying the projection before or after shifting the vector at index minus one gives different results. Vacuum regularity, tunneling amplitudes and stable post-transition topology remain separate conditions. Climatic, civilizational and narrative analogies introduce no further dynamics here.



<!-- ATLAS-BEGIN AERA-V10-0045 -->
<figure class="atlas-figure" id="figure-10-53" data-atlas-id="AERA-V10-0045">
<img src="../assets/derived/9978b987079d2a158b3a7c8ee60e51b005f6cc067b2bb2d74fe96b1054aa4694.svg" style="width:100%" alt="A chosen phase-coupling law can be solved without defining closure" />
<figcaption><strong>Figure 10.53. A chosen phase-coupling law can be solved without defining closure.</strong> Take the source’s conventional coupled-phase schema and specify two equal zero intrinsic frequencies, symmetric coupling K=1 and initial phase difference δ₀=2.4. Choose the mean phase zero. The two phases obey θ₁=−δ/2 and θ₂=δ/2, where δ̇=−2 K sin δ. Separating variables yields tan(δ/2)=tan(δ₀/2)e<sup>−2 Kt</sup>. The plotted coherence is the magnitude of their mean unit phasor, |cos(δ/2)|. These are explicit properties of the selected two-oscillator comparison. They do not define the historical aggregate, closure operator or phrase about chirality freedom reaching a local minimum. Nor does a synchronization label establish unitarity, subspace preservation, a Time-Shell transition or a universal native phase law. <span class="figure-conditions">Conditions: Two phases with equal zero intrinsic frequencies and symmetric K=1; Initial separation 2.4 radians lies in the displayed attracting branch; The finite comparison is not assigned as native closure dynamics.</span> <span class="figure-status">Calculated exact symmetric two-oscillator synchronization.</span> <a class="figure-section" href="#section-10-65">§10.65</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V10-0045 -->

## 10.66 A conditional route from incidence to geometry {#section-10-66}

The historical Planck Landscape scaffold PlanckScaf records states, relations, admissibility and observables as

$$\begin{equation}
 \mathrm{PlanckScaf}_P=(\mathcal S,\mathcal R,\mathcal A,\mathcal O),\qquad
 \ell_P=\sqrt{\hbar G_N/c^3},\qquad\varepsilon=\ell_P/L.
\end{equation} \tag{10.113}$$

The tuple is a comparison record; the Planck unit does not prove a rigid lattice spacing or a continuum theorem. Current native substrate definitions and the finite Mote algebra retain their own source types. In particular, no catalog entry alone equates the landscape, a smooth manifold, a horizon and a Time Shell.

For a conventional complex order parameter $\Psi=R e^{i\theta}$, a locally defined phase gives $a_\theta=d\theta$. For the differential integral take a piecewise smooth loop and piecewise continuously differentiable local phase lifts along it. For a merely continuous phase use the net change of a continuous real lift along the parametrized path to define the winding. On a loop where $\Psi$ is nonzero and its normalized phase is a continuous map to $U(1)$,

$$\begin{equation}
 n_\gamma=\frac1{2\pi}\oint_\gamma d\theta\in\mathbb Z.
\end{equation} \tag{10.114}$$

Local lifts differ by multiples of $2\pi$; traversing the closed loop changes a lift by $2\pi n$, proving the integer. A single globally single-valued smooth real $\theta$ on the loop has zero winding. Zeros, branch charts or a nontrivial circle-valued phase are therefore material, not dispensable decoration.

The source's comparison functional and gradient law are

$$\begin{align}
 \mathcal F[\Psi]&=\int d^nx\left(
  \alpha|\Psi|^2+\frac\beta2|\Psi|^4+\kappa|D\Psi|^2\right),\\
 \partial_s\Psi&=-\Gamma\frac{\delta\mathcal F}{\delta\Psi^*}.
\end{align} \tag{10.115}$$

For a fixed Euclidean measure, fixed real coefficients, a fixed complex-linear differential operator with formal adjoint $D^*$ and boundary terms suppressed by the declared data, assume sufficient regularity for the integral, first variation and flow derivative below. Varying the conjugate field independently gives

$$\begin{equation}
 \frac{\delta\mathcal F}{\delta\Psi^*}
   =\alpha\Psi+\beta|\Psi|^2\Psi+\kappa D^*D\Psi.
\end{equation} \tag{10.116}$$

For $D=\nabla$, $D^*D=-\nabla^2$ in that convention. With real $\Gamma>0$ the conjugate equation yields

$$\begin{equation}
 \frac{d\mathcal F}{ds}
  =-2\Gamma\int\left|\frac{\delta\mathcal F}{\delta\Psi^*}\right|^2d^nx
  \le0.
\end{equation} \tag{10.117}$$

The factor two follows from independent conjugate variations. This decrease does not establish existence for all $s$, compactness, coercivity or convergence to one equilibrium. The comparison is not adopted as a missing universal native phase equation.

For a finite undirected weighted graph with $w_{ij}=w_{ji}\ge0$,

$$\begin{equation}
 (L_Gf)_i=\sum_jw_{ij}(f_i-f_j),\qquad
 \langle f,L_Gf\rangle=\frac12\sum_{i,j}w_{ij}|f_i-f_j|^2\ge0.
\end{equation} \tag{10.118}$$

Pairing the $(i,j)$ and $(j,i)$ summands proves the equality. A vector is in the kernel exactly when it is constant on each component formed by strictly positive weights, including isolated vertices. Zero-weight edges contribute nothing. Negative or directed weights need different assertions. With strictly positive lengths,

$$\begin{equation}
 d_G(i,j)=\inf_{\gamma:i\leadsto j}\sum_{e\in\gamma}\ell_e
\end{equation} \tag{10.119}$$

is a path metric on a connected finite component; reversing paths proves symmetry and concatenating them proves the triangle inequality. Disconnected pairs have infinite distance unless the domain is restricted. These conditions do not derive the physical weights or lengths.

For an oriented chain complex,

$$\begin{equation}
 \partial_k:C_k\to C_{k-1},\qquad
 \partial_{k-1}\partial_k=0,\qquad
 H_k=\ker\partial_k/\operatorname{im}\partial_{k+1}.
\end{equation} \tag{10.120}$$

The boundary identity guarantees the denominator lies in the numerator. An inclusion of subcomplexes or any chain map induces homology maps because it preserves cycles and sends boundaries to boundaries. A native topology-induction rule $\mathfrak T:\mathcal S\to\mathbf{Comp}$ still needs its own construction and invariance under admitted presentation changes.

For an admitted four-dimensional Euclidean piecewise-flat simplicial model in $c=1$ units, the comparison Regge action is

$$\begin{equation}
 S_R=\frac1{8\pi G_N}\sum_h A_h\delta_h.
\end{equation} \tag{10.121}$$

Its signed Lorentzian or boundary version requires additional conventions. It is not the unique native microscopic action. A proposed continuum handoff $C_\varepsilon(\mathrm{PlanckScaf}_P)\to(M,g,\nabla,\ldots)$ requires a topology of convergence and control of observables; spectral, probabilistic and metric convergence are different claims. An ensemble may yield fluctuations rather than a single geometry.

For an admitted smooth manifold, compatible charts obey the transition map rule

$$\varphi_\beta\circ\varphi_\alpha^{-1}:
 \varphi_\alpha(U_\alpha\cap U_\beta)
 \longrightarrow\varphi_\beta(U_\alpha\cap U_\beta). \tag{10.122}$$

The inverse transition is $\varphi_\alpha\varphi_\beta^{-1}$, and on triple overlaps $\varphi_\gamma\varphi_\beta^{-1}
\varphi_\beta\varphi_\alpha^{-1}=\varphi_\gamma\varphi_\alpha^{-1}$. These identities follow by inverse composition on the overlap; the smoothness requirements belong to the atlas, not to graph adjacency.

The historical product statement $M\simeq\mathbb R\times\Sigma$ requires a global spacetime hypothesis, for example the smooth globally hyperbolic setting with a Cauchy temporal splitting. A local ADM chart does not by itself prove that global topology. In that declared setting one may label slices by $t\in\mathbb R$; no physical native time function is manufactured merely by writing a product.

The conventional target's charts, transition functions, geodesics, ADM decomposition, Bianchi identities and signed Gauss--Codazzi relations are derived in Chapter 2. In particular, the earlier universally printed plus sign in the extrinsic-curvature Gauss term is not used without the chosen normal norm and curvature convention. A smooth bulk is an assumption of those identities, not proof that every upstream state already is its hypersurface. Angular reduction $\mathrm{AngleReduce}_\Omega:X_{\mathrm{up}}\to X_{\mathrm{red}}$ and an anchor $a:\mathcal S_{\mathrm{adm}}\to\mathcal M$ are similarly typed obligations until their maps and preserved invariants are supplied. The intended arrow repairs a typographic break in historical 6.20; it supplies no previously missing map.



<!-- ATLAS-BEGIN AERA-V10-0114 -->
<figure class="atlas-figure" id="figure-10-54" data-atlas-id="AERA-V10-0114">
<img src="../assets/derived/64e96918d98cfa81be309fb47356fb64743accc3947d7808162c222f4b6698ab.svg" style="width:100%" alt="A circle-valued phase can wind without a global real phase" />
<figcaption><strong>Figure 10.54. A circle-valued phase can wind without a global real phase.</strong> On an annulus excluding the origin, declare Ψ(x, y)=(x+iy)/√(x²+y²)∈U(1). Along the counterclockwise unit circle, Ψ=e<sup>iφ</sup> for 0≤φ≤2π. The continuous angle lift θ=φ changes by 2π, giving winding (2π)⁻¹∮dθ=1, while the complex phase returns to its initial value. The 3D curve uses the lifted angle as an explanatory height; it is not a spatial embedding of a native phase field. The right dashed principal phase has a branch jump, which cannot be removed by a globally single-valued continuous real angle on the annulus. Conversely, a globally defined real θ would make the closed integral of dθ vanish. The source quantization requires this nonvanishing circle-valued phase and an admitted loop; a phase symbol alone does not provide native defects or their dynamics. <span class="figure-conditions">Conditions: The origin is excluded and Ψ never vanishes on the domain; The loop orientation is counterclockwise; The displayed vertical coordinate is an angle lift and has no physical height interpretation.</span> <span class="figure-status">Calculated unit winding of a declared circle-valued phase.</span> <a class="figure-section" href="#section-10-66">§10.66</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V10-0114 -->



<!-- ATLAS-BEGIN AERA-V10-0115 -->
<figure class="atlas-figure" id="figure-10-55" data-atlas-id="AERA-V10-0115">
<img src="../assets/derived/29571cb93bc3f9903f0ec744f431f606f103e1aa26677fd2fadfbd03656c3ab2.svg" style="width:100%" alt="A complex gradient flow dissipates its specified functional" />
<figcaption><strong>Figure 10.55. A complex gradient flow dissipates its specified functional.</strong> Take the source functional F=∫[α|Ψ|²+(β/2)|Ψ|⁴+κ|∂<sub>x</sub>Ψ|²]dx on the periodic interval [0, 2π], with α=−1, β=1, κ=0.2, Γ=1. The invariant ansatz Ψ=a(s)eⁱˣ with real positive a gives δF/δΨ*=(-0.8a+a³)eⁱˣ and ȧ=0.8a−a³. For a(0)=0.2, a²=0.8/[1+19e⁻¹⋅⁶ˢ]. The plotted energy density is F/(2π)=−0.8a²+a⁴/2. Direct differentiation and spatial quadrature verify dF/ds=−2Γ∫|δF/δΨ*|²dx, including the factor 2 from the complex conjugate variation. The derivative uses D*D=−∂<sub>x</sub>² under the stated periodic boundary conditions. The orange amplitude path is lifted by 0.008 in the left drawing for visibility; the right energy is exact. This finite mode example supplies neither global field existence nor a universal convergence theorem. <span class="figure-conditions">Conditions: The full quartic functional and gradient term are retained with stated parameters; Periodic boundary conditions eliminate boundary contributions and define the adjoint; The ansatz is an exactly invariant single Fourier mode, not a truncation claimed to represent arbitrary fields.</span> <span class="figure-status">Calculated invariant periodic mode of a specified complex gradient flow.</span> <a class="figure-section" href="#section-10-66">§10.66</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V10-0115 -->



<!-- ATLAS-BEGIN AERA-V10-0116 -->
<figure class="atlas-figure" id="figure-10-56" data-atlas-id="AERA-V10-0116">
<img src="../assets/derived/374a5c6da799a43839a0b5f0018239d3d54996a518e382f8b6a84a9f7894ad89.svg" style="width:100%" alt="The same edge graph can support different homology" />
<figcaption><strong>Figure 10.56. The same edge graph can support different homology.</strong> Both examples have the complete three-vertex edge graph with unit edge weights and unit edge lengths. Thus their graph Laplacian is L=3I−<b>1</b> <b>1</b>ᵀ (each entry of <b>1</b> is one) with spectrum 0, 3, 3, and their shortest-path metrics agree. Orient the three edges cyclically. The boundary matrix ∂₁ has rank 2 and one-dimensional kernel. In the unfilled cycle no two-cell is present, so im ∂₂=0 and β₁=1. Adding a single oriented face sets ∂₂=(1, 1, 1)ᵀ; then ∂₁∂₂=0 and im ∂₂=ker ∂₁, so β₁=0. The left height is a display separation, not a further chain dimension or native spatial coordinate. The source graph energy, path metric and homology formulas therefore require distinct weight, length and cell data. No unique native higher complex or smooth spacetime geometry follows from this shared adjacency alone. <span class="figure-conditions">Conditions: Homology is computed over ℝ with a cyclic orientation of the three edges; All edge weights and lengths are 1 in both examples; The filled complex has one explicitly supplied two-cell.</span> <span class="figure-status">Calculated same-graph comparison of two finite chain complexes.</span> <a class="figure-section" href="#section-10-66">§10.66</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V10-0116 -->



<!-- ATLAS-BEGIN AERA-V10-0138 -->
<figure class="atlas-figure" id="figure-10-57" data-atlas-id="AERA-V10-0138">
<img src="../assets/derived/393988fa7629c7c12bcc54b20c8b4b30526c4656390e215d12129ddbde5f04da.svg" style="width:100%" alt="A hinge deficit measures missing transverse angle" />
<figcaption><strong>Figure 10.57. A hinge deficit measures missing transverse angle.</strong> For an interior triangular hinge in a four-dimensional Euclidean piecewise-flat comparison, the source action sums A<sub>h</sub>δ<sub>h</sub>/(8πG<sub>N</sub>). The drawing isolates its two-dimensional normal geometry. Declare α=3/4 and embed (r, θ) as (αr cos θ, αr sin θ,√(1−α²)r), with r≥0 and 0≤θ&lt;2π. Away from the tip, direct differentiation gives the intrinsic metric dr²+α²r²dθ². A circle at intrinsic radius r has circumference 2παr. Cutting one generator and developing the cone produces a sector of angle 2πα=3π/2, whose radial edges are identified; the deficit is δ=2π−3π/2=π/2. The embedding height is not another physical dimension. The hinge area A<sub>h</sub> is not determined by this normal cone and must be supplied separately. If A<sub>h</sub>=G<sub>N</sub>=1 in chosen comparison units, this one local contribution is 1/16, not the action of an entire closed complex. No regular-simplex gluing, native microscopic action or continuum limit is asserted. Lorentzian signs and boundary terms need their own additional conventions. <span class="figure-conditions">Conditions: The normal cone is a two-dimensional local model; the source action is four-dimensional and Euclidean; α=3/4 gives a positive deficit and admits this ordinary Euclidean cone embedding; The hinge area and G<sub>N</sub> are independent supplied quantities; c=1 follows the source comparison; No global simplicial complex or convergence topology is constructed by the local picture.</span> <span class="figure-status">Calculated positive-deficit normal cone for one Euclidean Regge hinge.</span> <a class="figure-section" href="#section-10-66">§10.66</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V10-0138 -->

## 10.67 Projection, transduction and controlled inverse information {#section-10-67}

Let $\mathrm{AdmProj}:X_{\mathrm{adm}}\to Y$. Its fibers and induced equivalence are

$$\begin{equation}
 \mathrm{AdmProj}^{-1}(y)=\{x:\mathrm{AdmProj}(x)=y\},\qquad
 x\sim_{\mathrm{AdmProj}} x'\ \Longleftrightarrow\ \mathrm{AdmProj}(x)=\mathrm{AdmProj}(x').
\end{equation} \tag{10.123}$$

Equality in $Y$ directly proves reflexivity, symmetry and transitivity. The induced map $X_{\mathrm{adm}}/\!\sim_{\mathrm{AdmProj}}\ \to\operatorname{im}\mathrm{AdmProj}$ is a bijection: each class has one image, each image has a preimage, and equal images mean the same class. This identifies readable content, not a preferred representative in every fiber. Section 10.12 retains the current lift-selection conditions.

For a linear endomorphism $P$ with $P^2=P$, every $v$ has

$$\begin{equation}
 v=Pv+(I-P)v,\quad Pv\in\operatorname{im}P,
 \quad(I-P)v\in\ker P.
\end{equation} \tag{10.124}$$

If $w=Pu\in\ker P$, then $w=P^2u=Pw=0$, proving $V=\operatorname{im}P\oplus\ker P$. Orthogonality requires a suitable inner product and self-adjointness. Further, $P(v+k)=Pv$ for $k\in\ker P$, which proves nonunique inversion when the kernel is nontrivial. A broad projection need not be linear, idempotent or surjective; its fibers replace this kernel argument.

For a section $s:Y\to X$ of $r:X\to Y$,

$$\begin{equation}
 rs=I_Y,
\end{equation} \tag{10.125}$$

but $sr=I_X$ requires additional information. Indeed $rs=I$ makes $s$ injective and $r$ surjective; when $r$ has two different inputs with the same image, $sr$ cannot equal the identity on both. This explains why a selected reconstruction is not whole-object identity.

A carrier-changing map $T$ preserves dynamics when its declared operators satisfy

$$\begin{equation}
 TU_X=U_YT.
\end{equation} \tag{10.126}$$

For discrete iterates, induction gives $TU_X^n=U_Y^nT$ on all common domains. This proves the consequence if the single-step identity is known; it does not prove that identity. In particular, $\mathrm{BridgeProj}\,\mathrm{OrgEvol}=\mathrm{QuantumEvol}\,\mathrm{BridgeProj}$ remains a distinct quantum-domain obligation; the current classical/native Time-Shell metric construction does not complete it by an overloaded $\Pi$.

For a smooth $f:M\to N$, the tangent map and covector pullback are

$$\begin{equation}
 df_p:T_pM\to T_{f(p)}N,\qquad
 f_p^*:T^*_{f(p)}N\to T_p^*M,
 \qquad (f^*\omega)_p(v)=\omega_{f(p)}(df_pv).
\end{equation} \tag{10.127}$$

For forms the same evaluation on every argument gives $f^*:\Omega^k(N)\to\Omega^k(M)$. Composition satisfies $(g\circ f)^*=f^*g^*$ by substitution. Bulk-to-boundary restriction $\mathrm{HorPhase}(y)=\tau(x(y))$ is such a scalar pullback; it is not the whole-object equality of a horizon and a Time Shell.

**Criterion for dynamics to descend through a readout.** Let $D$ be a declared forward-invariant state domain, let $U:D\to D$, and put $Y_0=\mathrm{AdmProj}(D)$. There exists a map $\overline U:Y_0\to Y_0$ satisfying $\overline U\mathrm{AdmProj}=\mathrm{AdmProj} U$ if and only if



$$
\mathrm{AdmProj}(x)=\mathrm{AdmProj}(x')\quad\Longrightarrow\quad\mathrm{AdmProj}(Ux)=\mathrm{AdmProj}(Ux')
\qquad(x,x'\in D). \tag{10.127a}
$$



Necessity follows by applying the purported $\overline U$ to the common image. For sufficiency define $\overline U(\mathrm{AdmProj} x)=\mathrm{AdmProj}(Ux)$; the displayed condition makes this independent of the representative, and forward invariance puts its value in $Y_0$. Surjectivity of $\mathrm{AdmProj}:D\to Y_0$ makes $\overline U$ unique. Induction then gives $\overline U^n\mathrm{AdmProj}=\mathrm{AdmProj} U^n$ for every nonnegative integer $n$.

In a linear realization with both $\mathrm{AdmProj}:V\to\mathrm{AdmProj}(V)$ and $U:V\to V$ linear, the criterion is exactly $U(\ker\mathrm{AdmProj})\subseteq\ker\mathrm{AdmProj}$: equal images differ by a kernel vector, and the converse follows by comparing that vector with zero. This is an algebraic statement; continuity, unitary evolution and unbounded-generator domains are additional requirements where applicable. If two states with one readout acquire different readouts after a step, no deterministic descended update exists on that readout alone. Retained History or another state variable is then needed rather than an invented inverse. Applying this criterion to the quantum Time-Shell handoff still requires its actual state domains, projection and updates; the criterion does not identify a classical metric readout with that quantum map.

<!-- ATLAS-BEGIN AERA-V10-0046 -->
<figure class="atlas-figure" id="figure-10-58" data-atlas-id="AERA-V10-0046">
<img src="../assets/derived/d10229a86ab4284c0f6907872da430a1c429caf20757be4cb947073af8c661a7.svg" style="width:100%" alt="A selected inverse recovers a representative, not an entire fiber" />
<figcaption><strong>Figure 10.58. A selected inverse recovers a representative, not an entire fiber.</strong> Declare π:ℝ³→ℝ² by π(x, y, z)=(x, y). Its fibers are vertical lines, and the selected section s(x, y)=(x, y, 0) chooses the orange representative in each fiber. Direct composition gives πs=I on ℝ² but sπ=diag(1, 1, 0), which fixes only the chosen plane. The Euclidean reconstruction error equals |z|. The source quotient by equal π-images is bijective with the image, but this does not choose representatives. For a linear idempotent endomorphism V=im P⊕ker P; orthogonality additionally needs an inner product and self-adjointness. A general readout need not be linear or idempotent. Preserving dynamics is the separate typed identity TU<sub>X</sub>=U<sub>Y</sub>T, and tangent pushforward/covector pullback have opposite variance. This example supplies none of those additional native identifications merely by its projection name. <span class="figure-conditions">Conditions: Declared finite-dimensional real projection and a specified zero-height section; Euclidean error is used only in this example; Quotient/readout equality does not imply recovery of the original representative.</span> <span class="figure-status">Calculated fiber, quotient and section comparison.</span> <a class="figure-section" href="#section-10-67">§10.67</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V10-0046 -->

### 10.68 Screen and spin--2 projectors in their actual domains {#section-10-68}

In a Lorentzian tangent space choose null $\ell,n$ with $\ell\cdot n=-1$. Then

$$\begin{equation}
 q^a{}_b=\delta^a_b+\ell^an_b+n^a\ell_b
\end{equation} \tag{10.128}$$

annihilates $\ell$ and $n$ and fixes every vector orthogonal to both. Decomposing the tangent space into their span and its orthogonal screen proves $q^2=q$ and rank $d-2$. The bilinear screen tensor is $q_{ab}=g_{ab}+\ell_an_b+n_a\ell_b$. This is not every historical operator called shadow or screen.

In three-dimensional Euclidean wave space let $P_{ij}=\delta_{ij}-\hat k_i\hat k_j$, $\hat k^2=1$. On symmetric tensors,

$$\begin{equation}
 \Lambda_{ij,kl}=\tfrac12(P_{ik}P_{jl}+P_{il}P_{jk}-P_{ij}P_{kl}),
 \qquad s^{TT}_{ij}=\Lambda_{ij,kl}s_{kl}.
\end{equation} \tag{10.129}$$

Because $P\hat k=0$, $P^2=P$ and $\operatorname{tr}P=2$, $\hat k^is^{TT}_{ij}=0$ and $\delta^{ij}s^{TT}_{ij}=0$. Conversely any symmetric transverse traceless tensor is fixed, proving idempotence on that space. The coefficient uses screen dimension two; it is not dimension independent. This calculation tests the readable projector. Section 1.42 adopts the native gravitational tensor sector and (1.131) derives the readable helicity laws. Transport through (1.142) requires an invariant image. Identification with a specified native rotation further requires the map to intertwine the two actions.



<!-- ATLAS-BEGIN AERA-V10-0047 -->
<figure class="atlas-figure" id="figure-10-59" data-atlas-id="AERA-V10-0047">
<img src="../assets/derived/5cd99b485dd3604b7339756509e149eecdc02a93e051397f10d1f88160a0e15f.svg" style="width:100%" alt="The null screen and the tensor projector use different carriers" />
<figcaption><strong>Figure 10.59. The null screen and the tensor projector use different carriers.</strong> Use a four-dimensional tangent space with g=diag(−1, 1, 1, 1), ℓ=(1, 0, 0, 1)/√2 and n=(1, 0, 0,−1)/√2. Lowering indices with g gives q=I+ℓn♭+nℓ♭=diag(0, 1, 1, 0). It kills both null vectors, fixes the two-dimensional spacelike screen and is idempotent. The left picture draws only its spatial screen and z-directions; it is not a Euclidean drawing of the full null geometry. Separately, choose Euclidean wave direction k̂=(0, 0, 1), P=diag(1, 1, 0) and s=$\begin{bmatrix}2 & 1 & 0.6 \\ 1 & -1 & 0.4 \\ 0.6 & 0.4 & 3\end{bmatrix}$. The TT map yields $\begin{bmatrix}1.5 & 1 & 0 \\ 1 & -1.5 & 0 \\ 0 & 0 & 0\end{bmatrix}$. The right curve applies an illustrative 0.15 strain to a transverse unit circle. Transversality, trace removal and projector idempotence hold in this stated dimension. The factor 1/2 is not dimension independent. These checks concern the readable projector. Section 1.42 separates the adopted native tensor sector from the readable helicities derived in (1.131). <span class="figure-conditions">Conditions: Lorentzian signature−+++ for the null screen and a separate Euclidean 3D wave space; TT acts on symmetric tensors and has a two-dimensional transverse screen; Right deformation is a declared small-strain visualization, not observational data.</span> <span class="figure-status">Calculated null-screen and transverse-traceless projectors.</span> <a class="figure-section" href="#section-10-68">§10.68</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V10-0047 -->

## 10.69 Invariant transport, constraints and recoverability {#section-10-69}

For typed steps $T_k:X_k\to X_{k+1}$, invariants or diagnostics $I_k:X_k\to Z_k$, and comparison maps $c_k:Z_k\to Z_{k+1}$, require

$$\begin{equation}
 I_{k+1}T_k=c_kI_k.
\end{equation} \tag{10.130}$$

Successive substitution proves

$$\begin{equation}
 I_nT_{n-1}\cdots T_0=c_{n-1}\cdots c_0I_0.
\end{equation} \tag{10.131}$$

This includes units and normalization in the $c_k$, rather than assuming equal symbol names imply equal quantities. It also proves exactly why one unverified intermediate step cannot be replaced by matching endpoint language. Quotient descent similarly requires $x\sim_Xx'\Rightarrow F(x)\sim_YF(x')$, as proved for the current Resolution construction in Section 10.18.

For a bounded Hilbert-space partial isometry $V$, let $V^*V=P_i$ and $VV^*=P_f$. On $P_i\psi=\psi$,

$$\begin{equation}
 \|V\psi\|^2=\langle\psi,P_i\psi\rangle=\|\psi\|^2.
\end{equation} \tag{10.132}$$

On $\ker P_i$, the norm is zero, so $V$ loses that component. The approved native Mote composition in Section 2.60 is a precise current example with a rank-one initial projector on a full two-state space. The old request to type that specific partial isometry is resolved there; it does not make every Genesis transition a partial isometry or resolve the independent White-Core coupling interface.

For a density/current with the stated flat-split measure and regularity,

$$\begin{equation}
 \partial_t\rho+\nabla\cdot\mathbf J=\sigma
 \quad\Longrightarrow\quad
 \frac{d}{dt}\int_\Omega\rho\,dV
 =-\int_{\partial\Omega}\mathbf J\cdot d\mathbf S
    +\int_\Omega\sigma\,dV
\end{equation} \tag{10.133}$$

on a fixed region. This follows by differentiating under the integral and applying the divergence theorem. Moving boundaries require the transport term. On a curved spacetime the covariant statement is $\nabla_\mu J^\mu=\sigma$, with the appropriate metric volume. Neither equation equates native continuity $C$ with an arbitrarily named physical current. Noether currents, Bianchi identities and the admitted sector stress conservation are established separately in the unified-gravity treatment and the quantum-gravity treatment with their action, symmetry and boundary hypotheses.

For constraints $C_a(x)=0$, an admitted flow preserves their surface if $C_a(U_tx)=0$ for constrained initial data. Infinitesimally $dC_a(x(t))/dt=0$ on that surface is necessary. A useful sufficient condition under local uniqueness is

$$\begin{equation}
 \dot C_a=M_a{}^b(x(t))C_b,
\end{equation} \tag{10.134}$$

with regular coefficients: the homogeneous linear system has the unique zero solution for zero initial constraints. Mere listing of constraint names or tangency without an existence/uniqueness regime is not this proof. Specific current constraint closures keep their admitted domains; the historical demand for one universal constraint algebra is not silently asserted for every model.

An order-preserving map satisfies $x\preceq y\Rightarrow T(x)\preceq' T(y)$; the converse is an additional order-embedding property. A continuous map induces homology homomorphisms but need not preserve every nonzero class. Thus causality, topology, norm and identity preservation are separate tests. Production or topology change must be recorded as such rather than called exact conservation.



<!-- ATLAS-BEGIN AERA-V10-0048 -->
<figure class="atlas-figure" id="figure-10-60" data-atlas-id="AERA-V10-0048">
<img src="../assets/derived/cb0fb289cb66fcb7021ff1a036314d8c15c238a3559068f9c83be3469cb148c1.svg" style="width:100%" alt="An invariant can survive a change of carrier scale" />
<figcaption><strong>Figure 10.60. An invariant can survive a change of carrier scale.</strong> Let every carrier be ℝ², choose the rotation R(0.45), set Tₖ=2R and define Iₖ(x)=4⁻ᵏ‖x‖². The exact identity Iₖ₊₁∘Tₖ=Iₖ has cₖ=1, so composition preserves the weighted invariant at every plotted depth. Its representative rotates and grows, and its ordinary squared norm grows as 4ᵏ. This separates invariant transport from identical states or norm preservation. The example uses dimensionless comparison coordinates and assigns no physical energy to I. In the general source formula, the factors cₖ carry any required normalization or units and multiply along a composable chain. Separately, a partial isometry preserves norm only on its initial subspace, and Ċ=MC preserves a constraint only with the stated uniqueness assumption. Those source conditions do not follow from this scalar example. The existing native partial-isometry construction retains its own defined scope. <span class="figure-conditions">Conditions: Tₖ=2R(0.45) and Iₖ=4⁻ᵏ‖x‖² are declared comparison choices; Every composition has a common ℝ² carrier and cₖ=1; No empirical or native physical conservation claim is inferred.</span> <span class="figure-status">Calculated weighted quadratic transport on scaled real carriers.</span> <a class="figure-section" href="#section-10-69">§10.69</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V10-0048 -->

### 10.70 Approximate composition and sector preservation {#section-10-70}

For a metric $d_{Z_{k+1}}$, define the step discrepancy

$$\begin{equation}
 \delta_k(x)=d_{Z_{k+1}}(I_{k+1}T_kx,c_kI_kx).
\end{equation} \tag{10.135}$$

If $\delta_k\le\epsilon_k$ on the trajectory and $c_k$ is Lipschitz with constant $L_k$, compare the actual diagnostic with a reference value initialized at the same diagnostic and advanced by the comparison maps alone. Let the distance between these two values at each step be the total comparison error. It satisfies

$$\begin{equation}
 e_{k+1}\le\epsilon_k+L_ke_k,\qquad
 e_n\le\sum_{j=0}^{n-1}\epsilon_j
               \prod_{m=j+1}^{n-1}L_m\quad(e_0=0).
\end{equation} \tag{10.136}$$

The first inequality is the triangle inequality with the intermediate $c_kI_kx_k$; induction proves the sum. A source estimate $\delta_k\le C\varepsilon^p$ is useful only with its norm, constants, admissible regime and downstream amplification. No numerical native error bound is invented here.

For $\mathcal H=\bigoplus_\alpha\mathcal H_\alpha$ and unitary $U$, $[U,P_\alpha]=0$ preserves each sector and its probability. Conversely, invariance in both time directions gives the commuting projector. It does not make every vector stationary. Trace-preserving channels give $\operatorname{Tr}\mathcal E(\rho)=1$, while entropy balance

$$\begin{equation}
 \partial_t s+\nabla\cdot J_s=\sigma_s,\qquad\sigma_s\ge0
\end{equation} \tag{10.137}$$

is a thermodynamic constitutive statement with its own coarse-graining. Normalization, charge conservation and nonnegative entropy production are not one theorem. Triadic historical symbols do not force a three-sector decomposition of every native Hilbert space.



<!-- ATLAS-BEGIN AERA-V10-0049 -->
<figure class="atlas-figure" id="figure-10-61" data-atlas-id="AERA-V10-0049">
<img src="../assets/derived/bf8acc3f1f67f455cd8831ea13719e970be30c44fc586a367d793df45ecbee75.svg" style="width:100%" alt="Small local errors can grow along a composed chain" />
<figcaption><strong>Figure 10.61. Small local errors can grow along a composed chain.</strong> The source local discrepancy compares Iₖ₊₁Tₖx with cₖIₖx in a declared metric. Its cumulative error satisfies eₖ₊₁≤εₖ+Lₖeₖ when the intervening comparison maps have the stated Lipschitz bounds. Here e₀=0, εₖ=0.02 and Lₖ=L. The surface is the exact geometric sum 0.02Σⱼ₌₀ⁿ⁻¹Lʲ, including the continuous value 0.02n at L=1. The right calculation uses the signed recurrence zₖ₊₁=1.15zₖ+0.02 sin(k+1); its absolute value is below the cumulative bound. A scalar residual bound is not a demonstrated native error budget. The adjacent source statement that a commuting sector projector preserves sector probability under unitary evolution is a separate hypothesis; trace preservation alone does not establish entropy production or equality of states. <span class="figure-conditions">Conditions: Comparison errors and gains are dimensionless and explicitly chosen; e₀=0 and local residual magnitude is at most 0.02; The cumulative bound is an upper bound, not a trajectory prediction.</span> <span class="figure-status">Calculated finite-chain error propagation.</span> <a class="figure-section" href="#section-10-70">§10.70</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V10-0049 -->

## 10.71 Representation and physical compatibility {#section-10-71}

The source realization graph records vertex types, edge types and status, schematically $\mathcal G_R=(V,E,\tau_V,\tau_E,\sigma)$. Its paths organize dependencies. They imply a composed mathematical map only where the relation algebra and domains authorize it; DEPENDS_ON, MODE_OF, REALIZES, REPRESENTS and an alias remain distinct. Similarly, a dependency closure is reachability through admitted edges, not a proof-producing operation merely by its name.

For recovery/representation maps $q_X,q_Y$, fidelity of an operation requires the actual square

$$\begin{equation}
 q_YF=\bar Fq_X.
\end{equation} \tag{10.138}$$

A transformation of evidence records may satisfy $R(x_*)=x_*$ at a fixed point or $R^2=R$ when idempotent on its admitted domain. Preservation of occurrence identities and their supporting witnesses is a property of that transformation, not proof that the assertions carried by those records are physically true.

Genesis language preserves identity, relation, inheritance, propagation, stabilization and aspect as distinct roles. The historical phrases GEN KOR EN, RIN TAL AEL, SHA DA REL, VEL VE TOR and EN AR EN retain their source glosses and grammatical scope; they are not substituted for the operators they describe. The native language treatment elsewhere in this part supplies the exact source contracts. A shared graph structure does not identify its mathematical realization with a physical ontology.

A structural zero is relative to specified tests. A coherence functional likewise needs a rule on its domain. Discrete comparisons alone give neither a continuum topology nor a limit. Physical comparisons require calibration, dynamics and quantitative error bounds. Section 1.42 distinguishes the adopted native spin-two sector from the readable helicity laws proved in (1.131). The sector stress, witnessed recovery and corrected Mote/Fisher results retain their stated hypotheses and proofs. The quantum evolution comparison in §10.191 has independent premises.

### 10.72 An explicit norm for the discrete stability argument {#section-10-72}

The equivalent norm used in the reconstruction of "Recursion, Inheritance, and Persistence" (source §4.10) can itself be constructed. For a finite matrix $A$ with spectral radius less than one, choose $\rho(A)<r<q<1$. Jordan form bounds $\|A^n\|$ by a constant times a finite polynomial in $n$ times the largest eigenvalue modulus to the corresponding power; nilpotent blocks vanish after finitely many powers. Exponential decay absorbs each polynomial. Thus there is a finite $M$ with $\|A^n\|\le Mr^n$ for all $n\ge0$. Define

$$\|x\|_*:=\sum_{n=0}^{\infty}q^{-n}\|A^nx\|. \tag{10.139}$$

The bound proves convergence and $\|x\|\le\|x\|_*\le M(1-r/q)^{-1}\|x\|$. Homogeneity and the triangle inequality follow termwise, and the zeroth term gives positive definiteness. Reindexing gives

$$\|Ax\|_*=q\sum_{n=1}^{\infty}q^{-n}\|A^nx\|
            =q(\|x\|_*-\|x\|)\le q\|x\|_*. \tag{10.140}$$

Apply this to the derivative at the fixed point in §10.64. Continuity of the derivative of the stated $C^1$ nonlinear map then gives a small neighborhood with derivative norm at most $q'<1$. Integrating its derivative on line segments gives the contraction estimate and invariant ball already used above. This supplies the missing norm construction without assuming that the original Euclidean operator norm is below one. It also explains why a nonnormal transient in the original norm need not contradict eventual attraction.



<!-- ATLAS-BEGIN AERA-V10-0050 -->
<figure class="atlas-figure" id="figure-10-62" data-atlas-id="AERA-V10-0050">
<img src="../assets/derived/7f661b37c5ec7c52d8b15950436ab7be29d0ffac2ee77ef140dba8714addbbd1.svg" style="width:100%" alt="A stable map can contract in an adapted norm" />
<figcaption><strong>Figure 10.62. A stable map can contract in an adapted norm.</strong> Choose A=$\begin{bmatrix}0.45 & 1.2 \\ 0 & 0.25\end{bmatrix}$, spectral radius 0.45 and q=0.8. The convergent adapted norm is ‖x‖*=Σₙ≥₀q⁻ⁿ‖Aⁿx‖₂. Reindexing gives the exact identity ‖Ax‖*=q(‖x‖*−‖x‖₂), hence contraction by at most q. The left boundary is this norm’s unit ball and the actual image under A. The right orbit starts at (0, 1); its Euclidean norm grows on the first step even though its adapted norm decreases. The plotted sum uses 120 terms. Since the off-diagonal entry of Aⁿ is 6(0.45ⁿ−0.25ⁿ), the omitted tail is bounded by 7[(0.45/q)¹²⁰/(1−0.45/q)+(0.25/q)¹²⁰/(1−0.25/q)]‖x‖₂, below 2×10⁻²⁹‖x‖₂. Existence of such a norm does not identify a native metric or establish a nonlinear global basin. <span class="figure-conditions">Conditions: Finite real matrix with spectral radius 0.45&lt;q=0.8; The infinite series defines the norm;120 terms are used for rendering with an explicit tail estimate; The example is discrete dynamics, not physical time.</span> <span class="figure-status">Calculated adapted norm for an explicitly stable nonnormal matrix.</span> <a class="figure-section" href="#section-10-72">§10.72</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V10-0050 -->

### 10.73 Scope of foundational realization {#section-10-73}

The distinction, inheritance and projection constructions have different domains. A rule for distinguishing two states requires separating observations; a recursive depth is not automatically a physical time. Persistence may mean invariance, recoverability or stability, and the selected meaning determines the theorem needed. A quotient requires compatibility with its equivalence relation, whereas a perturbation estimate requires a norm and a dynamics.

Recovering continuum geometry by a limit of incidence structures requires a presentation-invariant construction, scale and limiting family. Dimension, signature, causal order and local Lorentz structure do not follow merely from the existence of a graph. A phase-to-metric or connection map must preserve the structures claimed for it. A native physical calibration and a controlled continuum theorem are extra requirements where a particular realization needs them.

These qualifications leave the proved Genesis readout, inherited history lifts, persistence constructions, finite mote partial isometry and supplied gravitational sector intact. Their hypotheses identify their scope. They neither instantiate every possible schematic arrow nor convert an algebraic construction into empirical evidence.

## 10.74 Vera: witnessed continuity and recovery {#section-10-74}

Vera studies a mathematical distinction that is easy to lose in an implementation: equal visible results need not be interchangeable occurrences. Its nine books organize provenance, dependency and closure, chronology, causal order, continuity protocols, recovery, anomalies, supersession and audit. Their cumulative edition preserves hypotheses, failed proposals and philosophical motivation as well as formal claims. An ethical commitment or an evocative diagram is not converted here into a mathematical theorem.

The numbered chapters of these books instantiate a common decorated-state argument. The extended treatises instantiate a common question-relative information argument. We prove those arguments with their complete hypotheses before using them in the distinct branches. A treatise entitled "Least Fixed Points", for example, supplies a preservation and no-erasure contract for that question; its title does not supply a fixed-point existence theorem. Every numbered occurrence remains separately linked to its full source in the source edition.

## 10.75 Decorated occurrences and the no-erasure proof {#section-10-75}

OccurProv records the carrier, history, witness and authority context, then gives the persistence or closure contract after the semicolon. DerivHist is the derivation history retained with an occurrence.

On a declared domain let an occurrence have the record

$$\begin{equation}
 \widetilde {\mathrm{OccurProv}}=(x,\mathrm{DerivHist}_x,W_x,A_x;P_x).
\end{equation} \tag{10.141}$$

The carrier is $x$, the retained History is $\mathrm{DerivHist}_x$, the witness data are $W_x$, and $A_x$ records authority and context. The extended schema adds the persistence or closure contract $P_x$; the semicolon marks this extension of the four-field chapter schema. None of the fields is silently inferred from the carrier. A transition $\widetilde {\mathrm{OccurProv}}\xrightarrow{f,w_f}\widetilde y$ may be partial. It is admitted only when source and target are typed, the required premises are available under the active authority, the invariant contract is preserved, an adequate witness exists or is reconstructible, and the output remains in the declared closure domain.

These conditions distinguish an available possibility, an admitted event and an event that actually occurred. In particular, a successful type check does not establish that a proposed witness exists. Composition requires that the output obligations of the first event discharge the input obligations of the second. For partial maps, its carrier domain is

$$\begin{equation}
 \operatorname{Dom}(g\circ f)
 =\{u\in\operatorname{Dom}f:f(u)\in\operatorname{Dom}g\},
\end{equation} \tag{10.142}$$

further restricted by the witness, authority and invariant conditions. The composite certificate retains both event certificates and the interface certificate. Equal endpoints alone do not discharge that interface.

Let $\sim_F$ denote the declared formal equivalence and $\sim_K$ a carrier equivalence. With compatible forgetful and readout maps the source records the implications

$$\begin{equation}
 \widetilde {\mathrm{OccurProv}}\sim_F\widetilde y
 \ \Longrightarrow\ x\sim_K y
 \ \Longrightarrow\ \rho_R(x)=\rho_R(y).
\end{equation} \tag{10.143}$$

Compatibility is a hypothesis: an arbitrary readout need not respect an arbitrary chosen carrier relation. The reverse implications require separate information. Two histories may produce the same carrier while a later map is allowed after one history and forbidden after the other. The carrier is then insufficient for that continuation question.

**Theorem.**

Let $q:X\to Q$ be a map and let $x_1,x_2$ be distinct required antecedents with $q(x_1)=q(x_2)$. No function $r:Q\to X$ satisfies $r(q(x_i))=x_i$ for both $i=1,2$.

**Proof.**

Write $z=q(x_1)=q(x_2)$. A function assigns one value to $z$. The two required equalities would imply $x_1=r(z)=x_2$, contrary to the hypothesis. If recovery is required only up to an equivalence, the same argument applies when the two antecedents belong to distinct required equivalence classes. No contradiction arises if the recovery contract intentionally identifies those classes. ◻

This is the full argument behind the separation proposition and no-erasure theorem in every numbered Vera chapter. It is an information statement, not a claim that every physical transformation is irreversible. An external witness may distinguish the antecedents, but then the input to recovery is richer than $q(x)$ alone.

For example, $1+1$, $3-1$ and $0+2$ evaluate to the same number. Their decorated outputs $(2,\mathrm{DerivHist}_{1+1})$, $(2,\mathrm{DerivHist}_{3-1})$ and $(2,\mathrm{DerivHist}_{0+2})$ need not be identical occurrences. Arithmetic does not decide whether their derivations are relevant to the active question. If all admitted future questions ignore the derivation, the quotient can be appropriate; if one continuation depends on it, that quotient is too coarse.



<!-- ATLAS-BEGIN AERA-V10-0051 -->
<figure class="atlas-figure" id="figure-10-63" data-atlas-id="AERA-V10-0051">
<img src="../assets/derived/97598267ba2ee2ca41699d236cd8df8f760e30bc05c0c14ac8ef581aa52adf03.svg" style="width:100%" alt="Equal readable values can retain different histories" />
<figcaption><strong>Figure 10.63. Equal readable values can retain different histories.</strong> Three declared presentations—1+1, 3−1 and 0+2—evaluate to the same real number 2. The diagram assigns separate occurrence records DerivHist₁, DerivHist₂, DerivHist₃ and the illustrative future rule “supply the witness for the first addition presentation.” Evaluation erases the distinction needed to answer that rule. No deterministic function of the number 2 can return three different designated histories. Vera’s decorated state additionally retains its witness, authority/context and persistence/closure contract; the drawing isolates only History to make the loss visible. A recovery up to a stated equivalence may require less than exact decorated identity, but that equivalence must preserve the required future questions. Formal equality implies carrier equality and carrier equality implies readout equality only under compatible interpretation maps. A changed authority state can supersede a claim without deleting the occurrence that supplied it. The example does not define the still-open History-dependent generator. <span class="figure-conditions">Conditions: Three presentations are distinct occurrences even though their arithmetic values agree; The future witness question is a declared illustrative rule; The full native decorated tuple is retained in the source, not reduced to this picture.</span> <span class="figure-status">Calculated finite example of equal values and unequal witnesses.</span> <a class="figure-section" href="#section-10-75">§10.75</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V10-0051 -->

## 10.76 Question-relative sufficiency and partial verdicts {#section-10-76}

An extended-treatise question $j$ has the supplied schema

$$\begin{equation}
 D_j:\widetilde X\rightharpoonup
       \{\mathrm{ta},\mathrm{ma},\mathrm{nai}\}.
\end{equation} \tag{10.144}$$

Here $\mathrm{ta}$ records a witnessed positive verdict, $\mathrm{ma}$ records insufficient or unresolved evidence, and $\mathrm{nai}$ records a witnessed rejection. Undefinedness may instead mean that the occurrence is outside this question's domain. Neither undefinedness nor $\mathrm{ma}$ is automatically a negative verdict. Writing this signature does not produce a decision algorithm.

To state the source's sufficiency claim precisely, fix the question family $\mathcal Q$ and its admitted comparisons. For total set-valued questions $d\in\mathcal Q$, define the question equivalence

$$\begin{equation}
 u\equiv_{\mathcal Q}v
 \quad\Longleftrightarrow\quad
 d(u)=d(v)\text{ for every }d\in\mathcal Q.
\end{equation} \tag{10.145}$$

For partial questions, require agreement of domains as well as equal values where defined; equivalently append a distinct outside-domain marker for this mathematical test. This marker is not a new source verdict. Equality in every coordinate makes $\equiv_{\mathcal Q}$ an equivalence relation.

**Proposition.**

A representation $q:X\to Q$ preserves all questions in $\mathcal Q$ on its image exactly when

$$\begin{equation}
 q(u)=q(v)\ \Longrightarrow\ u\equiv_{\mathcal Q}v.
\end{equation} \tag{10.146}$$

For a specified question $d$, this is precisely the existence of a well-defined $\bar d:q(X)\to d(X)$ with $d=\bar d\circ q$.

**Proof.**

If $d=\bar d\circ q$, equal representation values have equal answers. Conversely define $\bar d(q(u))=d(u)$. Condition Equation (10.146) removes representative dependence. The same construction works for each question, with the stated domain qualification for partial questions. Thus sufficiency is indexed by the question family, not merely by the size of the representation. ◻

One representation may therefore be sufficient for a color readout but insufficient for lineage reconstruction. Enlarging $\mathcal Q$ can only refine $\equiv_{\mathcal Q}$, since more equalities must hold. The source's notation for a "smallest retained information class" is realized by this quotient in this explicit set-theoretic scope. It does not establish a computable minimal statistic, a preferred encoding, or a minimum in every possible family of structured representations.

The extended no-erasure theorem is now immediate: if $q$ merges inputs with different required verdicts, a deterministic downstream test of $q(u)$ cannot recover both verdicts. The same reasoning applies when the distinction controls the domain of a future operation. Preservation under composition follows only when the intermediate representation is sufficient for the next contract. Two individually useful summaries need not compose into a sufficient recovery interface.



The index on OccurHist distinguishes the two histories that can give different verdicts for a single color in Figure 10.64.

<!-- ATLAS-BEGIN AERA-V10-0054 -->
<figure class="atlas-figure" id="figure-10-64" data-atlas-id="AERA-V10-0054">
<img src="../assets/derived/9ed9f8a624e7c0ede226190dca97f71d2f618804103218652bdc3beec5485b5b.svg" style="width:100%" alt="A sufficient readout preserves the questions that matter" />
<figcaption><strong>Figure 10.64. A sufficient readout preserves the questions that matter.</strong> Take eight occurrences indexed by color∈{red, blue}, History∈{OccurHist₁, OccurHist₂} and an irrelevant binary flag. Declare one partial question with verdict ta on (red, OccurHist₁), nai on (red, OccurHist₂), ma on (blue, OccurHist₁), and no defined value on (blue, OccurHist₂). The readout q=(color, History) erases only the flag and preserves both the question domain and its value. Consequently the partial question factors through q. The coarser readout color merges different verdicts and, for blue, merges an admitted unresolved verdict with absence from the domain. It is not sufficient for this family. “Outside” in the table is an explanatory domain label, not another Vera verdict. Enlarging the question family may refine the required partition. This is recovery relative to stated questions, not exact recovery of all occurrence decoration, a claim of universal decoding, or a definition of the open History-dependent generator. <span class="figure-conditions">Conditions: The verdict assignment and irrelevant flag are explicitly declared for this example; ta, ma, nai are distinct admitted verdicts; undefined means outside the domain; Sufficiency is relative to this stated family and must be reconsidered for additional future questions.</span> <span class="figure-status">Calculated finite partial-question quotient.</span> <a class="figure-section" href="#section-10-76">§10.76</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V10-0054 -->

## 10.77 The nine branches and their different obligations {#section-10-77}

The shared proof has distinct uses in the nine books. The following branches retain those uses rather than treating nine book titles as nine independent existence theorems.

### 10.78 Provenance and dependency closure {#section-10-78}

Provenance records where an occurrence and a claim came from, which transformations produced them, and which source or witness carries authority. A hash can establish byte identity; it cannot establish the truth of a proposition. An ancestry edge records a dependency of its declared type, not an inference merely from neighboring names. If a later update consumes History, its provenance must include that input; a carrier-only parent link is incomplete for that update.

Dependency and Closure asks which premises a claim actually needs. In an explicitly finite directed dependency model, let $P(v)$ contain the immediate premises of $v$. For an initial set $S$ define

$$\begin{equation}
 S_0=S,\qquad
 S_{n+1}=S_n\cup\bigcup_{v\in S_n}P(v).
\end{equation} \tag{10.147}$$

This is a declared elementary model of a premise cone, not a hidden algorithm recovered from the treatise title. The sets increase and can gain a new node at most $|V|$ times. At stabilization $S_*$ contains every immediate premise of every member. Any premise-closed set containing $S$ contains $S_n$ by induction, hence contains $S_*$. Thus $S_*$ is the least such closure. Extensivity, monotonicity and idempotence follow respectively from $S\subseteq S_*$, the same induction for nested initial sets, and already-closed stabilization. For infinite carriers or extra closure operations, this finite proof does not establish termination or a computable fixed point.

Cycles require interpretation. A cycle in a premise graph can be circular evidential support; in a separately specified recursive construction it may instead be part of a legitimate fixed-point problem. The graph alone does not choose between them. Removing an authoritative premise requires recomputing dependent claims under the changed authority; preserving their historical records is compatible with withdrawing their present evidential force.



<!-- ATLAS-BEGIN AERA-V10-0052 -->
<figure class="atlas-figure" id="figure-10-65" data-atlas-id="AERA-V10-0052">
<img src="../assets/derived/2724e4917c78e9b44e7315fdaeb358a59ba054f0e7f954b09d99fc17b26c5c58.svg" style="width:100%" alt="Premise closure collects what a claim depends on" />
<figcaption><strong>Figure 10.65. Premise closure collects what a claim depends on.</strong> The declared premise edges are a→d, b→d, b→e, c→e, d→g, e→g. Starting with S₀={g}, the source closure rule gives S₁={g, d, e}, S₂={g, d, e, a, b, c} and S₃=S₂. Record f is unrelated and remains outside. Exhaustive enumeration of all subsets verifies that the result is the least premise-closed set containing g; the closure operation is extensive, monotone and idempotent on this finite universe. It identifies actual used premises, rather than every neighboring graph node. None of these graph properties proves the claims, licenses a cyclic argument, or determines the meaning of an authority update. If b is withdrawn, the record of its occurrence persists while dependent authority judgments may need review. <span class="figure-conditions">Conditions: A seven-record universe includes one explicitly unrelated record f; Arrows denote premises of a claim, not chronological or spatial adjacency; Closure is an inventory of dependencies, not a truth proof.</span> <span class="figure-status">Calculated finite dependency closure.</span> <a class="figure-section" href="#section-10-78">§10.78</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V10-0052 -->

### 10.79 Chronology and causal order {#section-10-79}

Appending an admitted event extends the chronological record EventHist.

Chronology retains occurrence order. Chronology and Causal Order separately asks which ordering relations are actually licensed. The History append law

$$\begin{equation}
 \mathrm{EventHist}_{n+1}=\mathrm{EventHist}_n\cdot E_n
\end{equation} \tag{10.148}$$

requires an admitted event $E_n$ and an earned composition law. Its index is compositional succession, not automatically clock time. In a finite acyclic precedence model, a serialization is obtained by repeatedly removing a minimal remaining event. If any remain, one exists: otherwise following predecessors in a finite set would repeat a vertex and form a cycle. Removing it preserves acyclicity, so induction constructs a linear extension. Different choices of unrelated minimal events can give different serializations; neither becomes a unique physical time order without more structure. A timestamp list does not by itself establish causal dependence.

Recurrence of $\rho(X_n)$ does not imply recurrence of the full occurrence. In a path model two loops can return to one carrier with different words or windings. Chronology records the actual occurrence; causal-order analysis tests the admitted dependence. The books' proposal that History can precede a temporal reading is kept as a typed research question, not resolved by renaming an index "time".



<!-- ATLAS-BEGIN AERA-V10-0053 -->
<figure class="atlas-figure" id="figure-10-66" data-atlas-id="AERA-V10-0053">
<img src="../assets/derived/b007503e10189cc57aad6dd758561d657662fc8381d74aafccb267276b75a456.svg" style="width:100%" alt="A causal partial order can admit several serial records" />
<figcaption><strong>Figure 10.66. A causal partial order can admit several serial records.</strong> The declared four-event DAG has A≺B, A≺C, B≺D, C≺D. Enumeration yields exactly two linear extensions: A, B, C, D and A, C, B, D. Both record the same partial precedence while choosing a different serial order for the incomparable events B, C. The source append operation records an admitted event after the current History; it does not identify every possible record with a unique physical clock. Nor does incomparability alone prove commutation of attached maps, equality of final states, reversible update or identical authority. Those questions require the event contracts and any relevant compatibility square. <span class="figure-conditions">Conditions: Edges are the complete declared causal constraints for this finite example; Linear extensions are counted by enumerating all 24 permutations; No operator commutation or physical duration is assigned.</span> <span class="figure-status">Calculated four-event partial-order example.</span> <a class="figure-section" href="#section-10-79">§10.79</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V10-0053 -->

### 10.80 Continuity protocols and recovery {#section-10-80}

A handoff must preserve the information needed for the receiving contract. If the next admissible family is $\mathcal A(\widetilde x)$, then restoring only $x$ is insufficient whenever two possible decorations over $x$ give different admissible families. This follows from the no-erasure theorem applied to the future-admissibility question. It does not require that every historical detail always remain active.

Recovery must name its equivalence. Exact recovery requires a left inverse on the admitted inputs. Recovery up to $\sim$ requires only $r(q(x))\sim x$, together with preservation of any future contract being claimed. A checksum and a readable file can certify part of an implementation's recovery record, but not a missing mathematical selector or lost witness. A valid reconstruction certificate records source identities, dependencies, relevant order, invariants, authority, equivalence, integrity checks and the final verification predicate.

### 10.81 Anomalies, supersession and audit {#section-10-81}

Anomaly Reports distinguishes a rejected claim from an unavailable test, an unresolved witness and a type failure. Historical aliasing occurs when different histories share one readout and are then treated as the same state for a history-sensitive operation. The counterexample is structural: take two decorated states with one carrier, and permit the next event only after the first history. The projected states agree while the admissibility answers differ.

Supersession and Reconciliation changes which record is authoritative without rewriting which record occurred. Reconciliation at a readout level is weaker than reconciliation of formal identity. If $q(x)=q(y)$ but $x\not\sim_F y$, declaring the two reconciled without naming the quotient discards a live distinction. A new authority assignment must therefore identify its scope and dependent claims; it is not a deletion of the earlier path.

Audit Logs records the first failed obligation and the evidence for that classification. Type failure, missing premise, insufficient witness, authority mismatch, closure escape, History loss, Resolution collapse, alias collision and silent reconciliation are different results. The audit must also test whether an asserted next-state rule drops History despite its domain's demonstrated path dependence. Repeated copies of one source are not independent support merely because they have separate paths. These are obligations on an auditable construction; a populated log is not a theorem that every logged claim is correct.

## 10.82 Open continuity families and History-dependent updates {#section-10-82}

CtyHistory supplies the history used by the proposed continuity family, separately from its carrier, paths and witnesses.

The v4 correction explicitly withdraws an exhaustive two-way continuity taxonomy. The recorded family is denoted

$$\begin{equation}
 \mathfrak C_{\mathrm{cont}}(X,\mathrm{CtyHistory},\Gamma,D,R,P,\ldots).
\end{equation} \tag{10.149}$$

Its twenty listed candidates concern path, composition, History, identity, admissibility, domain, closure, provenance, witnesses, Resolution, readout, relations, structure, recursion, branches, orientation or chirality, information, causality, topology in its strict sense, and transformations of path-objects. This is a non-exhaustive list of question types. Even the lower-bound statement of twenty distinct relations presupposes witnesses distinguishing them; twenty names alone do not prove pairwise inequivalence.(All nine Vera masters, v4 "Continuity as an Open Family" and "Open-Landscape Doctrine". The canonical continuity-family display retains the subscript $\mathrm{cont}$, distinct from the Genesis Cradle. )

Continuity does not entail continuability. A permitted transition $X_0\to X_1$ may preserve its declared invariant while $\operatorname{NextGens}(X_1)=\varnothing$. Nor does closure alone ensure indefinite succession: a closed domain can contain terminal states. To prove a nonterminating path requires additional hypotheses, such as an explicit admissible successor rule on all reached states. No such rule follows from the word "closure".

For a value $v$ the v4 presentation example supplies the following graph. Both endpoints of every edge range over presentations evaluating to this value, as in (17.38).

$$\begin{align}
 \mathcal P_v&=\{p:\operatorname{eval}(p)=v\},\notag\\
 E_v&=\{(p,q):p\to q\text{ is admitted by the chosen rules}\}.
\end{align} \tag{10.150}$$

The transformations $3-1\to1+1\to2+0\to2$ require rules even though every presentation evaluates to two. Equality of evaluations does not create an edge. If paths themselves become objects, $\Gamma_0\Rightarrow\Gamma_1$ requires a new typed transformation and its own equivalence; the promotion is not automatic.

For an admitted state and event history in the domain of a specified update, the interface reads

$$\begin{align}
 X_n&=(C_n,\chi_n,\mathfrak h_n,\mathcal A_n),\notag\\
 X_{n+1}&=\mathcal G_D(X_n,\mathrm{EventHist}_n),\qquad
 \mathrm{HistKeep}_{n+1}=\mathrm{EventHist}_n\cdot E_n.
\end{align} \tag{10.151}$$

The appended event extends EventHist. HistKeep labels the retained result. Using this result as the next input presupposes the same retention convention.

The components are provisional configuration, chirality, inherited traversal and domain-admissibility data. In (10.151), the update $\mathcal G_D$ is an input to the model. Preservation of a continuity condition does not determine its values or guarantee an admissible next event. Likewise $\rho(X_i)=\rho(X_j)$ need not imply $\mathrm{HistKeep}_i=\mathrm{HistKeep}_j$. The philosophical commitments about guardianship, understanding and walkable History remain explicitly philosophical. They motivate questions and preservation choices without supplying physical laws or decision algorithms.



<!-- ATLAS-BEGIN AERA-V10-0118 -->
<figure class="atlas-figure" id="figure-10-67" data-atlas-id="AERA-V10-0118">
<img src="../assets/derived/afcbbd04fe4162e52564b6494595cd3c2cf01abc2e3e6df2b7856b9de4f9a340.svg" style="width:100%" alt="Preserving continuity does not guarantee a next event" />
<figcaption><strong>Figure 10.67. Preserving continuity does not guarantee a next event.</strong> Declare the finite state set {0, 1, 2, 3}, transitions 0→1, 1→2, 0→3, 3→3, and invariant I(x)=1. Every admitted transition stays inside the set and preserves I, yet state 2 has no available successor while the self-loop at 3 can repeat indefinitely. This distinguishes retention of a continuity condition from continuability of an occurrence. It also shows why equal evaluation or an invariant label cannot itself generate an edge between presentations: an admitted update rule is required. The source list of continuity questions is nonexhaustive and is not a proof that every listed relation is inequivalent. The four-state graph fixes only the displayed transitions. It supplies no History-dependent generator G<sub>D</sub> for a native evolution. <span class="figure-conditions">Conditions: Only the four displayed transitions are admitted; The invariant is constant on the entire declared state set; No physical clock, generator or new native update rule is inferred.</span> <span class="figure-status">Calculated finite admitted-transition counterexample.</span> <a class="figure-section" href="#section-10-82">§10.82</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V10-0118 -->

## 10.83 Time-Space realizations and inherited organization {#section-10-83}

### 10.84 Distinct constructions and their domains {#section-10-84}

The native $3+(1+1)$ organization is an inherited structure: $3+(\text{Time}+\text{Organization of Time})$. Time denotes admissible ordering and continuation, while its organization specifies what is coherently carried through that continuation. The inherited Riemann/Hopf construction developed below makes this organization explicit through its forward and recovery maps. Its five-coordinate state is not specified by a norm equation alone.

Two geometric descriptions are retained with their own domains. The adopted inherited representation carries an ordered complex/Riemann state into $S^4$. The separate fibered Time-Space model describes local projection domains and global continuity through an $S^2$-over-$S^3$ total space. The latter is an alternate model, not a replacement for the inherited construction. Their maps, transport operations and physical readouts must not be interchanged without an explicit correspondence.

TimeBaseProj takes a point of the five-dimensional total space to its base point on the three-sphere.

The separate local/global bundle architecture uses

$$S2\longrightarrow T5\xrightarrow{\mathrm{TimeBaseProj}}S3. \tag{10.152}$$

For the same chirality input at p, QuantumMap gives the quantum-field readout and GravSecMap the gravitational readout. ChirERRead maps that input to the local ER target ChirERTarget.

Here $S2$, $T5$ and $S3$ denote the declared domains. For $p\in S3$, a local projection is denoted $\Sigma_p\simeq S2$, with restricted chirality $\chi_p=\chi|_{\Sigma_p}$. Quantum fields, GR, ER foam and local chirality are represented within that local projection. The local readout relationships are

$$\mathrm{QuantumMap}_{Q,p}(\chi_p)\longrightarrow\mathrm{QFT}_p,
\qquad
\mathrm{GravSecMap}_{G,p}(\chi_p)\longrightarrow\mathrm{GR}_p,
\qquad
\mathrm{ChirERRead}_{p}(\chi_p)\longrightarrow\mathrm{ChirERTarget}_p. \tag{10.153}$$

Thus the proposed local correspondence is $\mathrm{QFT}_p\leftarrow\chi_p\rightarrow\mathrm{GR}_p$. It does not place ER foam or Helicon on a newly invented global vertical ladder. The inherited native gravitational construction continues to specify the gravitational modes and their readable metric within its admitted domain.

PathPull pairs points of the path interval with points of the Time-Space carrier that project to the corresponding point of the path.

Global continuity is a separate question. For a path $\gamma$ in $S3$, the pullback is

$$\mathrm{PathPull}_\gamma=\gamma^*(T5). \tag{10.154}$$

On a locally trivial path neighborhood, the bundle construction gives $\mathrm{PathPull}_\gamma\simeq S2\times I$ and assigns the oriented boundary

$$\partial \mathrm{PathPull}_\gamma=\Sigma_\alpha\cup(-\Sigma_\beta). \tag{10.155}$$

These are the hypotheses under which this corridor description applies. They do not choose a global trivialization. The local Einstein compatibility target is

$$G_{\mu\nu}[\mathrm{GravSecMap}_{G,p}(\chi_p)]
=8\pi G\,T_{\mu\nu}[\mathrm{QuantumMap}_{Q,p}(\chi_p),\mathrm{GravSecMap}_{G,p}(\chi_p)]. \tag{10.156}$$

This is a compatibility target for two local representations. The displayed equality does not itself construct the maps or prove that every microscopic state realizes it. Horizontal continuity and sector intertwining remain separate conditions.



The arrows start from a single local input SectorParent at p. Their outputs QftImage, GravImage and ERImage belong to the QFT, gravitational and ER sectors respectively. Sharing a source does not identify the three targets.

<!-- ATLAS-BEGIN AERA-V10-0117 -->
<figure class="atlas-figure" id="figure-10-68" data-atlas-id="AERA-V10-0117">
<img src="../assets/derived/6d1c27851c9e431a7c573c8159f085de17c1d9231a35f845d6db8d33abf10eff.svg" style="width:100%" alt="A local fiber corridor connects two oriented boundary slices" />
<figcaption><strong>Figure 10.68. A local fiber corridor connects two oriented boundary slices.</strong> In the local description the fiber has label S2, the total space T5 and the base S3. The projection π sends T5 to S3. Pullback along the path γ gives PathPull<sub>γ</sub> = γ<sup>*</sup>T<sub>5</sub>. These names are domain labels, not automatically the ordinary unit spheres or a five-coordinate embedding. For a visible local-product comparison, the left picture explicitly chooses S²×I with I directed β→α and displays three fiber glyphs. With that orientation the boundary is ∂ PathPull<sub>γ</sub> = Σ<sub>α</sub> ∪ (−Σ<sub>β</sub>). A local trivialization along γ supplies no global bundle trivialization. On the right, three readout maps act on the same local input SectorParent<sub>p</sub>. Their arrows lead to the images QftImage<sub>p</sub>, GravImage<sub>p</sub> and ERImage<sub>p</sub>, respectively. The endpoint names designate the images, not the maps. The Einstein relation in the source is a compatibility target for those readouts, not a proof constructed solely by drawing the arrows. The native action, geometry and stress constructions retain their own stated domains. <span class="figure-conditions">Conditions: Sphere glyphs instantiate a separate local S²×I comparison; The path is oriented β→α to match the displayed source boundary signs; No identification of the entire source S2/S3 domains with literal unit spheres is assumed.</span> <span class="figure-status">Source local-fiber architecture and explicitly declared product comparison.</span> <a class="figure-section" href="#section-10-84">§10.84</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V10-0117 -->

### 10.85 Inherited organization and its suspension lift {#section-10-85}

SphereLift rescales the coordinates on the three-sphere and appends the admitted final coordinate to preserve unit norm.

The source-constrained suspension supplies the outer step of the inherited representation adopted here. Its input is the preceding structured state, not merely an unspecified vector satisfying a norm. In this construction, $S^3$ and $S^4$ are unit spheres with their stated equations. Let $q=(x,y,z,w)\in S^3$ and $\nu\in[-1,1]$. Define the lift by

$$\mathrm{SphereLift}_{34}(q,\nu)
=\big(\sqrt{1-\nu^2}\,x,
\sqrt{1-\nu^2}\,y,
\sqrt{1-\nu^2}\,z,
\sqrt{1-\nu^2}\,w,\nu\big). \tag{10.157}$$

Its norm identity is exact:

$$\|\mathrm{SphereLift}_{34}(q,\nu)\|^2=(1-\nu^2)\|q\|^2+\nu^2=1. \tag{10.158}$$

At fixed $\nu$, the cross-section is a three-sphere of radius $\sqrt{1-\nu^2}$. At $\nu=\pm1$, that cross-section collapses to one pole. This is the suspension construction $S^4\simeq\Sigma S^3$, used to lift inherited structure rather than append an independently interpreted visible coordinate.

AngularLift multiplies the lower-sphere coordinates by the cosine of the angle and appends its sine.

On the admitted angular branch, write $\nu=\sin\sigma$, with $-\pi/2\leq\sigma\leq\pi/2$, so $\cos\sigma\geq0$. Then

$$\mathrm{AngularLift}_4(q,\sigma)=(\cos\sigma\,q,\sin\sigma). \tag{10.159}$$

The equator at $\sigma=0$ recovers the original $S^3$ ordering object. The two endpoint values contract its cross-section to the corresponding organizational poles. The angular branch is specified because $\sqrt{1-\sin^2\sigma}=|\cos\sigma|$, not an unrestricted signed cosine.



<!-- ATLAS-BEGIN AERA-V10-0055 -->
<figure class="atlas-figure" id="figure-10-69" data-atlas-id="AERA-V10-0055">
<img src="../assets/derived/84b948d2b31120896f66bfeaa58f491d4c2093dbfa283aaa49b5ab4d2cd9d30a.svg" style="width:100%" alt="A sphere lift shrinks every equatorial slice at its poles" />
<figcaption><strong>Figure 10.69. A sphere lift shrinks every equatorial slice at its poles.</strong> The source lift sends (q, ν)∈S³×[−1, 1] to (√(1−ν²)q, ν)∈S⁴. Its norm identity is exact. The left visualization restricts q to the great circle (cos φ, sin φ, 0, 0), so the displayed (X, Y, V) sphere is an exact S² slice of the five-coordinate construction, with Z=W=0. At fixed ν the full S³ cross-section has radius √(1−ν²), shown on the right; at either pole every q collapses. The equivalent angular form uses ν=sin σ and σ∈[−π/2, π/2], retaining nonnegative cos σ. The earlier nested parameterization q=(cos τn, sin τ), n∈S², supplies a separate coordinate convention for the same outer lift. Its S² projection and inverse are distinct from the ordered Riemann/Hopf construction developed below; each chart retains its own domain. No coordinate inverse or automatic ancestry preservation exists at the suspension poles. These normalization identities define geometric constraints, not a native evolution law. <span class="figure-conditions">Conditions: The full q has four coordinates and unit norm; the rendering fixes its third and fourth coordinates to zero; The angular branch is σ∈[−π/2, π/2]; The stereographic n-chart omits its north pole and is a local chart.</span> <span class="figure-status">Calculated exact sphere lift with a declared s² slice.</span> <a class="figure-section" href="#section-10-85">§10.85</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V10-0055 -->

#### Inherited complex data and the circle continuation

The unit norm is a closure identity of the inherited construction, not its complete definition. To specify what survives from the earlier stages, begin with the two-state distinction and choose the square-root representatives

$$S^0=\{-1,+1\},\qquad
f(+1)=1,\qquad f(-1)=i,\qquad [f(s)]^2=s\quad(s\in S^0). \tag{10.159a}$$

The last identity proves that the selected admission is injective on its two-point domain and recovers the originating distinction. The alternative algebraic roots remain available when a construction explicitly retains their branch labels. This two-point choice is not a globally continuous square-root branch on the punctured complex plane.

The source-defined next stage closes the Unit String into a circle:

$$S^1=\{c+id:c,d\in\mathbb R,\ c^2+d^2=1\},
\qquad 1\leftrightarrow(1,0),\quad i\leftrightarrow(0,1). \tag{10.159b}$$

The continuous circle is a declared geometric continuation. Taking the square roots of two starting values supplies two distinguished representatives; it does not alone generate the circle's continuum. Subsequent admissibility rules specify which complex addresses and continuations participate in a given realization.

#### The recoverable Riemann address

Let $\zeta=u+iv$ and $D=1+u^2+v^2$. For the finite-address chart, the Riemann point $n=(n_x,n_y,n_z)$ is

$$n_x=\frac{2u}{D},\qquad n_y=\frac{2v}{D},\qquad
n_z=\frac{u^2+v^2-1}{D}. \tag{10.159c}$$

Writing $r^2=u^2+v^2$ gives the normalization directly:

$$n_x^2+n_y^2+n_z^2
=\frac{4r^2+(r^2-1)^2}{(1+r^2)^2}=1. \tag{10.159d}$$

Conversely, $1-n_z=2/D$, and hence

$$\zeta=\frac{n_x+in_y}{1-n_z},\qquad n_z\ne1. \tag{10.159e}$$

The missing point is the compactified address $\zeta=\infty$, represented by $(0,0,1)$. Thus $\widehat{\mathbb C}\cong\mathbb{CP}^1\cong S^2$. Restricting $\zeta$ to the unit circle would give only $n_z=0$; the whole Riemann sphere uses the full complex-address domain and its compactification point. Admission of the imaginary unit and compactification are distinct steps.

#### An ordered lift that retains the phase

A Riemann point has a nonzero ordered homogeneous pair $[A:B]$, modulo common nonzero complex scaling. On $B\ne0$, its address is $\zeta=A/B$. With a chosen unit phase $\eta=a+ib$, all normalized representatives of a finite address are

$$A=\frac{\eta\zeta}{\sqrt D},\qquad
B=\frac{\eta}{\sqrt D},\qquad
|\eta|^2=a^2+b^2=1. \tag{10.159f}$$

The square root here is the positive real normalization factor. The complex branch and phase are carried by the state; they are not encoded merely by the radical symbol. Normalization follows from

$$|A|^2+|B|^2
=\frac{|\eta|^2(|\zeta|^2+1)}{D}=1. \tag{10.159g}$$

Set $A=X_3+iY_3$ and $B=Z_3+iW_3$. The four real coordinates are

$$\begin{aligned}
X_3&=\frac{au-bv}{\sqrt D},&
Y_3&=\frac{av+bu}{\sqrt D},\\
Z_3&=\frac{a}{\sqrt D},&
W_3&=\frac{b}{\sqrt D}.
\end{aligned} \tag{10.159h}$$

Indeed, the sum of their squares is $(a^2+b^2)(u^2+v^2+1)/D=1$. The ordered normalized pairs therefore form the $S^3$ carrier $q_3=(X_3,Y_3,Z_3,W_3)$. The Hopf readout retains the original Riemann point:

$$\begin{aligned}
h(A,B)&=\big(2\operatorname{Re}(A\overline B),
2\operatorname{Im}(A\overline B),|A|^2-|B|^2\big),\\
n_x&=2(X_3Z_3+Y_3W_3),\\
n_y&=2(Y_3Z_3-X_3W_3),\\
n_z&=X_3^2+Y_3^2-Z_3^2-W_3^2.
\end{aligned} \tag{10.159i}$$

Substitution gives $A\overline B=\zeta/D$ and $|A|^2-|B|^2=(|\zeta|^2-1)/D$, proving agreement with (10.159c), including its signs. Complex conjugation is essential. For the finite-address chart, the representative's address and phase are recovered separately:

$$\zeta=\frac{X_3+iY_3}{Z_3+iW_3},\qquad
\eta=\frac{Z_3+iW_3}{\sqrt{Z_3^2+W_3^2}}. \tag{10.159j}$$

The phase belongs to the ordered pair jointly. The scalar $W_3$ is neither the complete phase nor an independently identified physical time.

For $A\ne0$, introduce the second chart $\xi=B/A$. Its normalized representative and overlap transition are

$$\begin{aligned}
(A,B)&=\frac{\eta_\infty}{\sqrt{1+|\xi|^2}}(1,\xi),
&|\eta_\infty|&=1,\\
\xi&=\zeta^{-1},
&\eta_\infty&=\eta\frac{\zeta}{|\zeta|}\quad(\zeta\ne0).
\end{aligned} \tag{10.159k}$$

To check the transition, use $\sqrt{1+|\zeta|^{-2}}=\sqrt D/|\zeta|$: its first component is $\eta\zeta/\sqrt D$ and its second is $\eta/\sqrt D$. At $\xi=0$ the address is infinity and the pair is $(\eta_\infty,0)$. These are local bundle phases. A single global continuous phase choice over the Riemann sphere would amount to a section of the Hopf bundle, which has no such section; the pair must not be globally identified with an unqualified product $S^2\times S^1$.

The ordering of the pair is meaningful. Under $(A,B)\mapsto(B,A)$, the product $A\overline B$ becomes its complex conjugate and the norm difference reverses sign. Therefore

$$h(B,A)=(n_x,-n_y,-n_z). \tag{10.159l}$$

This is the same ordered-reversal action as (16.41). It preserves the unit-sphere constraint. It changes the resolved Riemann point except at the two ends of the first coordinate axis, where the other two coordinates vanish.

#### The inherited five-coordinate state

Apply the outer lift (10.157) to this whole ordered representative. On the recoverable domain $-1<\nu<1$, define $k=\sqrt{(1-\nu^2)/D}$. The adopted composition is

$$\boxed{\begin{aligned}
X&=k(au-bv),&Y&=k(av+bu),\\
Z&=ka,&W&=kb,\\
V&=\nu,&&a^2+b^2=1.
\end{aligned}} \tag{10.159m}$$

Every preceding normalized component is carried by the same positive factor $\sqrt{1-\nu^2}$. Thus the last stage organizes the inherited state rather than supplying an unrelated coordinate. Its closure identity is derived from the full construction:

$$\begin{aligned}
X^2+Y^2+Z^2+W^2+V^2
&=k^2\big[(au-bv)^2+(av+bu)^2+a^2+b^2\big]+\nu^2\\
&=k^2(a^2+b^2)(1+u^2+v^2)+\nu^2\\
&=(1-\nu^2)+\nu^2=1.
\end{aligned} \tag{10.159n}$$

This is the native inherited $3+(\text{Time}+\text{Organization of Time})$ presentation expressed through a specified carrier and its maps. Time here concerns admissible ordering and continuation; its organization concerns what is coherently inherited through that continuation. The role is carried by the structured state, not inferred from one scalar's name. The local parameters are the complex address, a unit-circle phase and the organization parameter. The five coordinates satisfy the displayed constraint. As a unit sphere in $\mathbb R^5$, $S^4$ has four intrinsic real dimensions; $3+(\text{Time}+\text{Organization of Time})$ names the inherited roles rather than a count of independent coordinate directions.

#### Recovery of the inherited structure

For $|V|<1$, the preceding ordered representative and the lift parameter are recovered by

$$q_3=\frac{(X,Y,Z,W)}{\sqrt{1-V^2}},\qquad \nu=V. \tag{10.159o}$$

This gives a bijective coordinate representation of $S^3\times(-1,1)$ on the sphere with its two suspension poles removed. In the finite-address chart $Z^2+W^2>0$, cancelling the common positive factor gives

$$\begin{aligned}
\zeta&=\frac{X+iY}{Z+iW},\\
u&=\frac{XZ+YW}{Z^2+W^2},&
v&=\frac{YZ-XW}{Z^2+W^2},\\
\eta&=\frac{Z+iW}{\sqrt{Z^2+W^2}},&
a&=\frac{Z}{\sqrt{Z^2+W^2}},\quad
b=\frac{W}{\sqrt{Z^2+W^2}}.
\end{aligned} \tag{10.159p}$$

For example, $XZ+YW=k^2u(a^2+b^2)=k^2u$ and $YZ-XW=k^2v$; their common denominator is $k^2$. This proves the two real recovery formulas. On $X^2+Y^2>0$, the other chart gives

$$\xi=\frac{Z+iW}{X+iY},\qquad
\eta_\infty=\frac{X+iY}{\sqrt{X^2+Y^2}}. \tag{10.159q}$$

At every nonpolar lifted point, including the Riemann address at infinity, the inherited sphere point is directly readable:

$$\begin{aligned}
n_x&=\frac{2(XZ+YW)}{1-V^2},\\
n_y&=\frac{2(YZ-XW)}{1-V^2},\\
n_z&=\frac{X^2+Y^2-Z^2-W^2}{1-V^2}.
\end{aligned} \tag{10.159r}$$

These are the Hopf readout applied to (10.159o). They recover the same $n$ as (10.159c). The composition therefore retains the normalized ordered pair, its projective address, its chosen unit phase and $\nu$ on the declared domains. A unit phase retains phase modulo a full turn; unwrapped winding, an arbitrary path history and discarded pre-normalization scale require their own inherited data if the theory distinguishes them.

#### A two-state recovery example

Take the same phase $\eta=1$ and organization parameter $\nu=1/\sqrt2$ for the two initial states. The selected addresses $\zeta=1$ and $\zeta=i$ give

$$\begin{aligned}
q_{3,+}&=(1/\sqrt2,0,1/\sqrt2,0),&
Q_+&=(1/2,0,1/2,0,1/\sqrt2),\\
q_{3,-}&=(0,1/\sqrt2,1/\sqrt2,0),&
Q_-&=(0,1/2,1/2,0,1/\sqrt2).
\end{aligned} \tag{10.159s}$$

SignLift sends a chosen sign to the four-sphere so that recovery returns that sign.

Both norms are $1/4+1/4+1/2=1$, but the states remain distinct. Address recovery gives $1$ and $i$, respectively. Squaring yields the original signs:

$$R_4(Q)=\left(\frac{X+iY}{Z+iW}\right)^2,\qquad
R_4(\mathrm{SignLift}_4(s))=s\quad(s\in S^0). \tag{10.159t}$$

Here $\mathrm{SignLift}_4$ denotes precisely the two-state encoding just specified. Squaring a general complex address is not a map from every lifted state into $S^0$.

#### Upper limits and temporal organization

The closed suspension includes the two limits

$$\mathrm{SphereLift}_{34}(q_3,+1)=(0,0,0,0,+1),\qquad
\mathrm{SphereLift}_{34}(q_3,-1)=(0,0,0,0,-1). \tag{10.159u}$$

Each limit is independent of $q_3$. The sphere has no boundary, but these two points lie outside the coordinate-recovery domain used here. If a realization permits exact pole traversal while retaining ancestry, it must carry an additional inheritance witness; the unlabelled pole alone cannot supply the erased representative. Excluding exact pole traversal is the domain choice in the present recoverable representation.

The projection targets the temporal carrier $\mathrm{TimeCarrier}$. Continuation acts there, while inheritance acts on states.

The source's structured-time framework makes the organizational role precise at an abstract level. With inherited-state bundle $E$ over the temporal manifold, continuation $\mathrm{TimeCont}$, inheritance morphism $I$, and chirality space $\mathrm{ChirSpace}_\chi$, its typed relationships are

$$\begin{gathered}
\mathrm{TimeProj}:E\longrightarrow\mathrm{TimeCarrier},\qquad
I:E\longrightarrow E,\qquad
\mathrm{TimeProj}\circ I=\mathrm{TimeCont}\circ\mathrm{TimeProj},\\
\chi:E\longrightarrow\mathrm{ChirSpace}_\chi.
\end{gathered} \tag{10.159v}$$

The subscript on $\mathrm{ChirSpace}_\chi$ distinguishes the chirality admissibility space from other uses of $\mathrm{ChirSpace}$. Continuation determines the temporal progression; inheritance determines the organization that survives it. Chirality assigns an admissible organization to an inherited state, and chirality transport preserves that organization through compatible continuation. In this sense, structured temporal inheritance supports chirality rather than identifying chirality with the final coordinate $V$.

The completed coordinate construction supplies explicit forward and recovery maps for the admitted inherited state. A concrete temporal/chirality realization additionally specifies how that state is represented in $E$ and how $\mathrm{TimeCont}$, $I$, $\chi$ and chirality transport act on it. Their compatibility is a separate, stated requirement; no update law is chosen merely to satisfy the sphere equation. The native gravitational and Time-Shell constructions retain their own readout maps and domains.


### 10.86 The separate nested-suspension convention {#section-10-86}

The following earlier convention is a real-sphere suspension, distinct from the ordered Hopf lift in §10.85. Its $S^2$ cross-section and ordering angle are not the Hopf readout and phase of the same four real coordinates. Let $n=(n_x,n_y,n_z)\in S^2$, where $S^2$ here is the unit sphere, and let $\tau$ be its ordering angle. The first lift is

$$(x,y,z,w)=(\cos\tau\,n_x,\cos\tau\,n_y,
\cos\tau\,n_z,\sin\tau). \tag{10.160}$$

Its squared norm is $\cos^2\tau\|n\|^2+\sin^2\tau=1$. Applying the organization lift gives

$$\begin{aligned}
X&=\cos\sigma\cos\tau\,n_x,&
Y&=\cos\sigma\cos\tau\,n_y,&
Z&=\cos\sigma\cos\tau\,n_z,\\
W&=\cos\sigma\sin\tau,&
V&=\sin\sigma.
\end{aligned} \tag{10.161}$$

Consequently $X^2+Y^2+Z^2+W^2+V^2=1$. Within this nested-suspension convention, the inherited geometric sector is $(X,Y,Z)$; $W$ is the inherited ordering coordinate; $V$ records organization of that ordering. The letter $W$ is a coordinate in this construction, not the ER adjacency matrix. The coordinate $V$ is not identified with chirality itself. Chirality continues to constrain orientations, admissible paths and histories.

No particular chart on the unit two-sphere is required. For a stereographic chart,

$$D=1+u^2+v^2,
\qquad
n_x=\frac{2u}{D},\quad
n_y=\frac{2v}{D},\quad
n_z=\frac{u^2+v^2-1}{D}. \tag{10.162}$$

Substitution gives the corresponding local four-parameter sphere representation. A chart is a representation of the stated geometry; it does not establish an additional physical dimension or a physical clock.

On the positive signed-scale branch $\cos\sigma\cos\tau>0$, let $r=\sqrt{1-W^2-V^2}=\cos\sigma\cos\tau$. The finite-address inverse in this convention is $\zeta=(X+iY)/(r-Z)$, provided $r-Z\ne0$. The adopted Hopf-composed convention instead uses $\zeta=(X+iY)/(Z+iW)$ as in (10.159p). These distinct recovery formulas must remain attached to their respective forward maps.

### 10.87 Constraint weights and recovery {#section-10-87}

For the nested-suspension convention of §10.86, the nonnegative squared-coordinate weights $p_X=X^2,\ldots,p_V=V^2$ sum to one. Their grouped form is

$$G=X^2+Y^2+Z^2=\cos^2\sigma\cos^2\tau,
\quad O=W^2=\cos^2\sigma\sin^2\tau,
\quad C=V^2=\sin^2\sigma,
\qquad G+O+C=1. \tag{10.163}$$

These letters are local grouping labels. The weights are dimensionless constraints; an interpretation as probabilities, energy densities or masses would require an additional typed map. Normalization alone does not supply it.

For either use of the outer lift, recovery of its preceding $S^3$ representative is

$$\Pi_{43}(X,Y,Z,W,V)
=\frac{(X,Y,Z,W)}{\sqrt{1-V^2}},
\qquad |V|<1. \tag{10.164}$$

Direct substitution gives $\Pi_{43}(\mathrm{SphereLift}_{34}(q,\nu))=q$ for $|\nu|<1$. At $V=\pm1$, the denominator vanishes because the whole cross-section was collapsed. Coordinate-only recovery of $q$ is then impossible. A history-compatible realization must preserve ancestry through the pole event, declare an identity-changing event, or exclude exact pole traversal. The local inverse cannot silently be extended to those poles.

Let $F_3$ assign a subset of $S^3$ to each admitted point of that sphere. Let $\mathcal G$ assign to each admitted triple $(q,\nu,H)$ a subset of $[-1,1]$. The auxiliary input $H$ is held fixed for this step. An application must supply its type, admissible values and the update rule. For this choice of input the set-valued lift is

$$F_4(\mathrm{SphereLift}_{34}(q,\nu))
=\{\mathrm{SphereLift}_{34}(q',\nu'):q'\in F_3(q),\
\nu'\in\mathcal G(q,\nu,H)\}. \tag{10.165}$$

Here $\mathcal G$ is the organization update, distinct from the grouped coordinate weight $G$. Equation (10.158) puts every listed output on $S^4$. At either input pole, a recursion on sphere points alone requires the same output set for every admitted representative of that pole at fixed auxiliary input. Otherwise restrict the domain or retain the representative in an enlarged state under the pole and History conditions. Resolution, Bandwidth, History, Persistence, Chirality and topological admissibility remain independent filters. The sphere equation does not replace them, provide empirical validation, or identify the Time Shell with a Riemann sphere.



<!-- ATLAS-BEGIN AERA-V10-0056 -->
<figure class="atlas-figure" id="figure-10-70" data-atlas-id="AERA-V10-0056">
<img src="../assets/derived/b405509fc28d07b67d1a4cd69bf57bcf00af5c58eb0ddc502c6bb9adf2cd967c.svg" style="width:100%" alt="Constraint weights add to one while pole recovery fails" />
<figcaption><strong>Figure 10.70. Constraint weights add to one while pole recovery fails.</strong> For the nested coordinates in the source, G=X²+Y²+Z²=cos²σcos²τ, O=W²=cos²σsin²τ and C=V²=sin²σ are nonnegative and sum to 1. The left surface ranges σ, τ over [0, π/2] to cover their simplex. These are dimensionless geometric weights; their normalization does not make them probabilities, energies or masses. The right plot is the scale 1/√(1−V²) in the coordinate inverse Π₄→₃, defined only for |V|&lt;1. Applied to the source lift it recovers q exactly away from the poles. At V=±1 the four coordinates vanish, so no coordinate-only inverse recovers the ancestor. A native future/recovery contract must retain an ancestry witness, exclude the poles, or state a changed identity. In (10.165) the update is written with a calligraphic G. Given q, ν and the supplied input H, this calligraphic G returns a set of allowed values of ν′ in [−1,1]. The axis labeled G shows the scalar weight in (10.163). W is not ER adjacency and V is not itself chirality. <span class="figure-conditions">Conditions: σ, τ∈[0, π/2] cover the weight simplex but do not specify all signed sphere coordinates; Coordinate inversion is restricted to |V|&lt;1; No current native generator is supplied by the illustrative surface.</span> <span class="figure-status">Calculated normalized coordinate weights and scoped inverse.</span> <a class="figure-section" href="#section-10-87">§10.87</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V10-0056 -->

## 10.88 Further mathematical specializations {#section-10-88}

The following constructions retain their own carriers and hypotheses. They refine the preceding argument where the indicated realization applies; a comparison model does not become a native dynamical law by sharing its notation.

## 10.89 Operative identity {#section-10-89}

The current working Time Shell candidate is governed by the preserved Genesis ruling:

> The Time Shell is the Planck-horizon boundary and translation domain through which upstream Planck-Landscape organization becomes readable as quantum fields, locality, orientation, field intensity, and spacetime geometry.

This is an adopted definition, not an exact recovered definition, a typed identity theorem, or a proved physical law. Its formal role in this volume is therefore a qualified candidate identity:

$$\mathfrak{T}_{\mathrm{S}}
:\quad
\mathcal{O}_{\mathrm{{PL}}}
\dashrightarrow
\{\mathcal{Q},\mathcal{L},\mathcal{R}_{\chi},\mathcal{I}_{F},\mathcal{G}\}. \tag{10.166}$$

Equation (10.166) is an adopted definition expressed as publication notation. The dashed arrow records incomplete typing. The five outputs denote quantum-field readability, locality, chirality-derived orientation, field-intensity organization, and readable geometry. No single operator realizing all five translations has been recovered.

## 10.90 Whole object versus localized realization {#section-10-90}

ShellId takes the entire Time Shell as its argument and returns its identity. A single persistent ER foam knot PersistKnot must be distinguished from that identity.

The frozen 07D review preserves the decisive guardrail

$$\operatorname{ShellId}(\mathfrak{T}_{\mathrm{S}})
\neq
\operatorname{PersistKnot}. \tag{10.167}$$

Equation (10.167) is an adopted definition. A persistent ER-foam knot may participate in a localized Time Shell realization; it does not exhaust the broader boundary-and-translation-domain identity. This prevents a representation or realization from silently replacing the object it realizes.

## 10.91 Localized emergence chain {#section-10-91}

Within that guardrail, the validated candidate construction preserves a narrower chain:

$$\text{recursive organization}
\longrightarrow
\text{persistence closure}
\longrightarrow
\text{chirality-coupled localized Time Shell realization}. \tag{10.168}$$

Equation (10.168) is a proposed formulation of the frozen 07C child revision. It is a candidate emergence route, not the complete identity of the Time Shell. Its source equations are preserved exactly later in this volume, together with their screenshot-only, historical, and working-equation classifications.

## 10.92 The Planck-horizon interface {#section-10-92}

The representation alias Planck horizon translator and recovered bulk-to-horizon restrictions support an interface, translator role, and working correspondence. They do not establish that the Planck horizon and the Time Shell are the same typed object.

The 06D target disposition is PARTIALLY_RECOVERED: the corpus contains exact association and restriction machinery, but no exact typed identity record. The broader Genesis ruling therefore remains a candidate ontological placement rather than a source-proved equivalence.

## 10.93 Translation-domain scope {#section-10-93}

The proposed decomposition of ShellUnion separates the horizon interface HorSector from the translation domain, projection role and localized realizations of the Time Shell.

The Time Shell is not merely a boundary surface. In the working candidate it is also the domain in which upstream variables become downstream readable structures. Its proposed roles are grouped as

$$\mathrm{ShellUnion}_{\mathrm{S}}
=
\mathrm{HorSector}
\cup
\mathfrak{D}_{\mathrm{trans}}
\cup
\mathfrak{P}_{\mathrm{proj}}
\cup
\mathfrak{R}_{\mathrm{loc}}, \tag{10.169}$$

where the terms denote horizon interface, translation domain, projection role, and localized-realization sector. Equation (10.169) is a proposed formulation: it is an organizational decomposition, not a claim that these subsets or their union have been formally constructed.

## 10.94 Projection is a role, not yet one complete operator {#section-10-94}

ProjRole identifies the projection associated with the Time Shell in the proposed comparison of representations.

The source corpus distinguishes Time Shell, time shell projection, and Time-Shell Projection Operator. Their neighborhoods overlap heavily, but construction overlap and dependency overlap do not prove equality:

$$\mathrm{ShellUnion}_{\mathrm{S}}
\neq
\mathrm{ProjRole}_{\mathrm{TS}}
\neq
\operatorname{Graph}(\mathrm{ProjRole}_{\mathrm{TS}}). \tag{10.170}$$

Equation (10.170) is a proposed formulation enforcing representation-versus-identity distinctions. The Time Shell is the object under review; a projection operator is a map associated with it; a projection graph records relations involving that map. The proposed law (10.227) and the missing realization of its typed operators are treated separately in §10.154.

The current COMPLETE gravity construction has a narrower, defined role: the admitted continuity solution is read by the Time Shell into a metric/source packet, and the smooth translator preserves that packet. Chapter 10 develops its fixed-point response and optional mode-image inverse. This retains the whole-object distinction and does not turn the gravity readout into the unrestricted quantum intertwiner (10.227).

## 10.95 Historical closure equation {#section-10-95}

The historical display records the intended order of operations. It is a signature, not an evaluation rule for the depth aggregate.

$$\mathrm{CloseState}_c=\mathrm{HistClose}\!\left(\sum_{d=0}^{D}\mathrm{CloseRes}_d \mathrm{CloseBand}_d \mathrm{CloseOcc}_d\right). \tag{10.171}$$

It is also historical screenshot-only evidence. The source visibly names $\mathrm{HistClose}$ as Closure Operator, but gives no domain, codomain, threshold behavior, or proof.

## 10.96 Historical shell equation {#section-10-96}

The companion source gives

$$\mathrm{ClosureShell}_s=\mathrm{CloseState}_c\otimes \mathrm{ChirFactor}. \tag{10.172}$$

It places chirality after the proposed closure in the historical shell expression. The operation denoted by $\otimes \mathrm{ChirFactor}$ has no assigned product law here. This expression defines no map on arbitrary persistent knots.

## 10.97 Role separation {#section-10-97}

The Genesis notation ruling organizes the candidate roles as

$$G_{\mathrm{org}}
\xrightarrow{\ \mathrm{HistClose}\ }
\mathrm{CloseState}_c
\xrightarrow{\ \otimes \mathrm{ChirFactor}\ }
\mathrm{ClosureShell}_s,
\qquad
\mathrm{HistClose}\neq \mathrm{CloseState}_c. \tag{10.173}$$

Equation (10.173) is an adopted notation convention. $G_{\mathrm{org}}$ is curator notation for HistAggregate, the organizational aggregate, not exact source notation and not the complete Genesis Field. Bare $P$, calligraphic $\mathcal{P}$, $\mathrm{HistClose}$, and $\mathrm{CloseState}_c$ remain version-specific and must not be silently identified.

## 10.98 Evidence strata {#section-10-98}

The operative object must preserve four non-interchangeable strata:

$$\mathfrak{T}_{\mathrm{S}}^{\mathrm{review}}
=
\mathfrak{T}_{\mathrm{exact}}
\sqcup
\mathfrak{T}_{\mathrm{representation}}
\sqcup
\mathfrak{T}_{\mathrm{ruling}}
\sqcup
\mathfrak{T}_{\mathrm{synthesis}}. \tag{10.174}$$

Exact source equations, deterministic representation structure, Genesis rulings, and curator synthesis retain separate provenance and confidence. A statement in one stratum cannot be promoted into another without an explicit evidentiary act.

## 10.99 Scope exclusions {#section-10-99}

This chapter does not claim that the Time Shell is a conventional material shell, one ER-foam bead, one vortex, the Planck Horizon itself, a superfluid in the ordinary laboratory sense, or a completed projection operator. Those objects and models may represent, realize, or illuminate aspects of the candidate. The scope discipline is

$$\operatorname{Role}
\neq
\operatorname{Representation}
\neq
\operatorname{Realization}
\neq
\operatorname{Identity}. \tag{10.175}$$

It is the principal protection against collapsing historical analogies and partial constructions into whole-object identity.

## 10.100 Consequences and domain {#section-10-100}

The Time Shell enters Volume V as a coherent but qualified working object:

$$\boxed{
\text{Planck-horizon translation-domain candidate}
+\text{localized persistence realization}
+\text{projection interface}
} \tag{10.176}$$

The first term is governed by a Genesis identity ruling, the second by recovered working equations with incomplete typing, and the third by deterministic representation structure with no additional operator law. The following sections recover persistence closure, regime structure, chirality-coupled localization, horizon restriction, projection requirements, and the quantum-field handoff without erasing those distinctions.

The historical record and the constructed gravity projection have different inputs. For the gravity-specific construction, take an admitted native input N. Write q with a star for the continuity fixed point of §10.161. As in §12.7, P here returns its smooth metric, matter and boundary packet, I denotes the matched attachment, L with subscript D translates the packet and rho with that subscript reads it back. The classical handoff is $h=\mathrm{MetricProj}_T(q_*)$, $g=\bar g+h$, and its matched Genesis attachment is $I(N)=L_D(P(N))$ with $\rho_D I(N)=P(N)$. The last identity follows directly from $\rho_D L_D=\operatorname{id}$ on the declared smooth output domain. These constructions already exist with their source qualifications; their existence does not fill the unsupplied quantum-field tuple or equate every historical projection with $\mathrm{MetricProj}_T$. The optional gravitational-sector isometry likewise has an inverse only on its represented image. Thus the remaining operator question is specific, not an assertion that all current Time-Shell mathematics is absent.

## 10.101 Organizational aggregate {#section-10-101}

The recovered persistence construction begins with recursive organization across depth. The 07C notation ruling introduces a curator symbol that keeps this aggregate distinct from the complete Genesis Field:

$$G_{\mathrm{org}}=\sum_{d=0}^{D}\mathrm{CloseRes}_d \mathrm{CloseBand}_d \mathrm{CloseOcc}_d. \tag{10.177}$$

Equation (10.177) is an adopted notation convention. $\mathrm{CloseRes}_d$, $\mathrm{CloseBand}_d$, and $\mathrm{CloseOcc}_d$ are source labels for Resolution, Bandwidth, and Occupancy at recursive depth $d$. The source record does not yet supply carrier spaces, units, or a multiplication law for their juxtaposition.

## 10.102 Closure-operator formulation {#section-10-102}

The first exact visible working equation is

$$\mathrm{CloseState}_c=\mathrm{HistClose}\!\left(\sum_{d=0}^{D}\mathrm{CloseRes}_d \mathrm{CloseBand}_d \mathrm{CloseOcc}_d\right). \tag{10.178}$$

The screenshot explicitly names $\mathrm{HistClose}$ as Closure Operator. It does not define the domain, codomain, threshold rule, continuity, idempotence, or fixed-point behavior of $\mathrm{HistClose}$.

## 10.103 Closure-to-shell formulation {#section-10-103}

The companion source gives

$$\mathrm{ClosureShell}_s=\mathrm{CloseState}_c\otimes \mathrm{ChirFactor}. \tag{10.179}$$

It assigns chirality $\mathrm{ChirFactor}$ an explicit role in producing a localized Time Shell realization from persistence closure. The operation $\otimes$ is not typed and must not be presumed to be an ordinary tensor product.

## 10.104 Expanded closure variant {#section-10-104}

One historical screenshot combines the preceding relations. Its C denotes the proposed input ChirFactor from (10.179).

$$\mathrm{ClosureShell}_s=\mathrm{HistClose}\!\left(\sum_{d=0}^{D}\mathrm{CloseRes}_d\mathrm{CloseBand}_d\mathrm{CloseOcc}_d\right)\otimes C.$$

Equation (10.87) gives the corresponding historical presentation. The three depth factors there occupy the roles of CloseRes, CloseBand and CloseOcc, respectively.

Its substitution is structurally natural once (10.178) and (10.179) are read together, but the source does not prove that all terms share compatible mathematical types.

## 10.105 Calligraphic-P candidate {#section-10-105}

The strongest candidate identified in another screenshot uses the original depth labels R, B and O of (10.86). It is

$$\mathrm{ClosureShell}_s=\mathcal{P}\!\left(\sum_{d=0}^{D}R_d\cdot B_d\cdot O_d\right)\otimes \mathrm{ChirFactor}. \tag{10.180}$$

The source calls it a candidate rather than a theorem. Calligraphic $\mathcal{P}$ is retained exactly and is not silently identified with $\mathrm{HistClose}$, bare $P$, or the closure result $\mathrm{CloseState}_c$.

## 10.106 Reduced historical form {#section-10-106}

In the reduced historical form C denotes the proposed input ChirFactor. Here G abbreviates the displayed depth sum.

$$\mathrm{ClosureShell}_s=\mathcal{P}(G)\otimes C,
\qquad
G=\sum_{d=0}^{D}\mathrm{CloseRes}_d \mathrm{CloseBand}_d \mathrm{CloseOcc}_d. \tag{10.181}$$

The text-native ladder supplies a structurally similar $P(G)$ version. That similarity is evidence of shared organization, not proof that the operator symbols have identical types.

## 10.107 Chirality-freedom criterion {#section-10-107}

The text-native supporting document preserves a distinct limit statement:

$$\mathrm{CloseState}_c=\lim\!\left(\mathrm{Chirality\ Freedom}\to\mathrm{Local\ Minimum}\right). \tag{10.182}$$

Equation (10.182) is a candidate rendering of the persistence-closure criterion. The exact source wording is "Pc = lim(Chirality Freedom -\> Local Minimum)." It remains a candidate closure criterion. It does not define the historical operator HistClose, originally written $\Phi$.

## 10.108 Candidate role separation {#section-10-108}

The operative notation ruling is

$$G_{\mathrm{org}}
\xrightarrow{\ \mathrm{HistClose}\ }
\mathrm{CloseState}_c
\xrightarrow{\ \otimes \mathrm{ChirFactor}\ }
\mathrm{ClosureShell}_s,
\qquad
\mathrm{HistClose}\neq \mathrm{CloseState}_c. \tag{10.183}$$

Equation (10.183) is an adopted notation convention. $\mathrm{HistClose}$ occupies the candidate operator role, $\mathrm{CloseState}_c$ the candidate output or state role, and $\mathrm{ClosureShell}_s$ the localized realization role. Bare $P$, calligraphic $\mathcal{P}$, $\mathrm{HistClose}$, and $\mathrm{CloseState}_c$ remain distinct until source typing establishes a relationship.

## 10.109 What closure would require mathematically {#section-10-109}

To type this proposed closure map, first specify an input carrier $\mathcal{X}_{\mathrm{org}}$, a target $\mathcal{X}_{P}$, and a declared criterion:

$$\mathrm{HistClose}:\mathcal{X}_{\mathrm{org}}\to\mathcal{X}_{P},
\qquad
\operatorname{PersTest}(G)
\Longleftrightarrow
\mathcal{C}_{\Phi}(G)=\mathrm{true}. \tag{10.184}$$

Read (10.184) as a signature and a predicate convention. The test has a truth value only where the carriers, operator and predicate have been supplied. Neither idempotence nor stability follows from the name closure.

In the earlier closure notation the operator acts on its input to give a state. The later name $\operatorname{PersLevel}$ instead denotes a scalar value. The lock and vacuum subtraction belong to the mass prescription.

The later native persistence scalar is not a retroactive definition of this screenshot operator. The current selected source uses $\operatorname{PersLevel}$, with a T4 lock and a vacuum subtraction for locked mass. The history increment uses a difference of scalar Persistence values divided by the positive normalization, as in (12.429). A scalar persistence value, the earlier closure state $\mathrm{CloseState}_c$, and the operator $\mathrm{HistClose}$ have different source roles. No equality between them follows from the shared word persistence, and the old chirality-dependent closure expression is not overwritten by the later scalar construction.

## 10.110 Closure and admissibility {#section-10-110}

CloseFlag would indicate whether closure holds at a given stage.

The recovered T5 evidence visibly states that closure makes matter and Time Shells admissible. Read the pair on the right as a request for both admissions at that stage. The minimal evidence boundary is

$$\mathrm{CloseFlag}_c=1
\Longrightarrow
\bigl(\operatorname{MatterTest}_{M},\operatorname{ShellAdmit}\bigr)
\quad\text{candidate only}. \tag{10.185}$$

This historical rule specifies the intended pair of admissions. Applying it to a state would require both actual predicates. The separate retained-core construction uses the witnesses of §10.117.

## 10.111 Closure and proto-locality {#section-10-111}

The selected constructions Proto-Locality: The First Signs of Division, Locality as an Entanglement Pattern, and Locality Reinterpreted: Factorization Through the Lattice place locality consequences near the closure problem. A qualified factorization picture is

$$\mathcal{X}_{\mathrm{pre}}
\xrightarrow{\ \Phi\ }
\mathcal{X}_{\mathrm{persistent}}
\dashrightarrow
\bigotimes_{i}\mathcal{X}_{i}^{\mathrm{local}}. \tag{10.186}$$

The dashed arrow denotes the proposed relation. A factorization would require actual factors and equality with their composite on the admitted domain.



<!-- ATLAS-BEGIN AERA-V10-0067 -->
<figure class="atlas-figure" id="figure-10-71" data-atlas-id="AERA-V10-0067">
<img src="../assets/derived/b992da3f6c2ad2ca05f353ac1c18fe28dd7be4d5b056df856cb179950100776a.svg" style="width:100%" alt="A tensor factorization and a product state are different choices" />
<figcaption><strong>Figure 10.71. A tensor factorization and a product state are different choices.</strong> Choose the mathematical carrier C²⊗C³ with its specified product basis. The left coefficient matrix has every entry 1/√6 and rank one, so the state is a product. The right matrix has entries 1/√2 at (0,0) and (1,1), rank two, and reduced A density I₂/2. Both are normalized pure states on the same tensor carrier. Their different reduced purities show that a factorization of the carrier does not require a product state. Conversely, a graph, a closure label or the word locality does not supply this tensor decomposition, its observables or a physical interpretation of the factors. The source’s proposed pre-organizational-to-local-factor map, horizon factorization and continuum limit remain separately typed obligations. The example does not construct an ER-to-locality or ER-to-Q functor. <span class="figure-conditions">Conditions: Chosen C²⊗C³ carrier and orthonormal product basis; dimensionless normalized amplitudes; Pure product and entangled states are separate comparisons, not a dynamical trajectory; No native factorization map, continuum limit, spacetime locality or ER handoff is assigned.</span> <span class="figure-status">Calculated finite tensor and reduced-state comparison.</span> <a class="figure-section" href="#section-10-111">§10.111</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V10-0067 -->

## 10.112 Recursive drift and synchronization {#section-10-112}

The constructions Definition of Recursive Drift and Recursive Harmonics and Layer Synchronization suggest two failure modes of a closure candidate: unresolved drift across depth and loss of inter-layer synchronization. A diagnostic pair may be written

$$\Delta_{\mathrm{drift}}(d,d+1),
\qquad
\Delta_{\mathrm{sync}}(d,d+1). \tag{10.187}$$

No norm, threshold or dynamics is assigned to these symbols without a defining equation.

## 10.113 Inputs and tests for persistence closure {#section-10-113}

The first pair gives the domain and codomain needed for $\mathrm{HistClose}$. The next entries ask for the type of the result $\mathrm{CloseState}_c$, the closure test $\mathcal C_\Phi$, the type of the remaining factor $C$ and the rule for combining the two factors. Stability and uniqueness each require a separate argument.

For a given realization, CloseTypes records the input types, CloseStable concerns stability of its trajectories and CloseUnique concerns uniqueness. A single admissible witness establishes existence alone.

The historical notation groups these tests as

$$\mathfrak{O}_{\mathrm{closure}}
=
(\operatorname{Dom}\mathrm{HistClose},
\operatorname{Cod}\mathrm{HistClose},
\operatorname{CloseTypes}\mathrm{CloseState}_c,
\mathcal{C}_{\Phi},
\operatorname{CloseTypes}C,
\operatorname{CloseTypes}\otimes,
\operatorname{CloseStable},
\operatorname{CloseUnique}). \tag{10.188}$$

For example, the least admitted class in §10.23 is unique by mutual inclusion of any two least classes. That proof requires admission of the total intersection with its witnesses. It does not give a contraction estimate or define a product of the historical factors.

## 10.114 Consequences and domain {#section-10-114}

The historical records distinguish the expression for a closure state from the operation that would produce it. Their mathematical content here is

$$\boxed{\text{a closure signature does not specify a closure law}}. \tag{10.189}$$

The following sections place this construction in the historical regime ladder while preserving the historical difference between the visual and text-native ladders.

## 10.115 Natural-domain ladder {#section-10-115}

Sections 10.115–10.120 preserve the historical closure ladder and its two recorded serializations. Their truncated T index is not the full formation sequence. The current eight T regions followed by eight R regions are presented in [Nature — The T0–R7 Corridors](#chapter-N), where all intermediate stages and the distinct current retained-core construction are kept explicit.

The persistence sources organize Time Shell emergence as a natural-domain ladder, not a software pipeline. The recovered text-native document states that T0-T4 form a chirality-dominant structuring regime, T5 marks persistence closure, and a downstream R-regime carries stable inheritance and localized ordering. A publication index is

$$\mathcal{T}=\{T_0,T_1,T_2,T_3,T_4,T_5\},
\qquad
\mathcal{R}=\{R_0,\ldots,R_7\}. \tag{10.190}$$

Equation (10.190) is a proposed formulation indexing exact source labels. It does not impose a metric, equal spacing, or a time parameter on the regimes.

## 10.116 T0-T4: chirality-dominant organization {#section-10-116}

The text-native source gives the ordered wording:

- Regime: T0; Exact recovered label: Maximum Chirality Freedom.
- Regime: T1; Exact recovered label: Very High Freedom.
- Regime: T2; Exact recovered label: High Freedom.
- Regime: T3; Exact recovered label: Moderate Freedom.
- Regime: T4; Exact recovered label: Near Closure.

The validated visual source summarizes the same interval as "Chirality-Dominant Regime," "Freedom \> 0," "Persistence Closure = FALSE," and "No Time Shell." Its logical content can be recorded as

$$T_k\in\{T_0,\ldots,T_4\}
\Longrightarrow
\mathrm{CloseFlag}_c(T_k)=\mathrm{false}
\quad\text{in the recovered candidate model}. \tag{10.191}$$

It does not prove that every possible Time Shell model must use a binary closure state.



<!-- ATLAS-BEGIN AERA-V10-0069 -->
<figure class="atlas-figure" id="figure-10-72" data-atlas-id="AERA-V10-0069">
<img src="../assets/derived/23dd9cea7dd9d02407becd6f0b9aa5bbdffd0d62ca04d7c9b86b0547f6191bd7.svg" style="width:100%" alt="The historical regime ladder supplies order and status labels" />
<figcaption><strong>Figure 10.72. The historical regime ladder supplies order and status labels.</strong> The source’s historical text orders T0 through T4 as maximum, very high, high and moderate chirality freedom followed by near closure. In that historical candidate ladder the closure predicate is false before T5. The text continuation is R0–R7, whereas the visual serialization is T5–R7. Both spellings are retained; the source does not establish whether the visual T5 is an overlap or a distinct start convention. Positions and equal spacing in this diagram are editorial layout only. They assign no time, metric, threshold, control parameter, reversibility or transition law. The organizational-depth index, occupancy, stabilization, inheritance and an unspecified recursive harmonic functional remain separate data. These historical labels do not deny the current native T4 lock or replace the source-scoped T5 formation construction. <span class="figure-conditions">Conditions: Exact historical label order; colors group source roles and do not quantify chirality freedom; Two source serializations are displayed separately and are not asserted equivalent; No metric, time coordinate, dynamical law or universal regime definition is inferred.</span> <span class="figure-status">Source historical ordinal diagram with explicit variant labels.</span> <a class="figure-section" href="#section-10-116">§10.116</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V10-0069 -->

## 10.117 T5: persistence closure {#section-10-117}

The exact text-native label is "T5 - Persistence Closure (Matter & Time Shell Admissible)." The visual source separately states "Persistence Closure Event," "Matter Admissible," and "Time Shell Admissible." The shared candidate transition is

$$T_5:
\quad
\mathrm{CloseFlag}_c=1,
\qquad
\operatorname{MatterTest}_{M}=\mathrm{true},
\qquad
\operatorname{ShellAdmit}=\mathrm{true}. \tag{10.192}$$

In this historical notation all three entries are required together. None is inferred from a stage label. In the current bounded construction, start with an admitted locked core and a history for which propagation, redistribution and closure are defined in that order. The adopted formation rule preserves a recoverable core, a bounded shell distinct from the core and recoverability of the complete state. The shell term in the mass account is then the final mass less the locked mass. These are hypotheses on formation and an accounting identity, with no selection of a unique shell geometry by the lock alone.

These T-labels belong to the historical visual/text ladder. The selected current native version-3 mass formulation separately admits a T4 locked core $K$ and a T5 formation $Y=\operatorname{Form}_5(K)$ that retains that core. Its source accounting is $\mathrm{MinPers}\,\mathrm{HistIncrement}(K\to Y)=\mathrm{FullMass}(Y)-\mathrm{LockMass}(K)$. The historical statement "T4: near closure" cannot therefore be imposed as a denial of the current source's T4 lock. Their shared labels do not establish an identity of regime definitions or state predicates. The current T4/T5 construction governs its admitted mass histories; the earlier ladder remains explicitly historical.



<!-- ATLAS-BEGIN AERA-V10-0070 -->
<figure class="atlas-figure" id="figure-10-73" data-atlas-id="AERA-V10-0070">
<img src="../assets/derived/3f50d7c04bcb62d3993a568dc9f2c840122abbf8c6fcce216d2cfb13ef1bcbe4.svg" style="width:100%" alt="Current retained-core formation has its own admitted state history" />
<figcaption><strong>Figure 10.73. Current retained-core formation has its own admitted state history.</strong> The earlier ladder associates T5 with persistence closure and candidate matter/Time-Shell admissibility. Its self-maintenance implication does not define a threshold or prove necessity and sufficiency. The current selected native mass formulation separately admits a locked T4 core HeldCore and T5 formation CoreShell=ShellBuild(HeldCore) retaining that core. Here Pc is the historical closure flag. On the right HeldCore, ShellBuild and CoreShell denote K, Form₅ and Y respectively. The mass accounting with the positive normalization MinPers is MinPers times HistIncrement(HeldCore→CoreShell)=FullMass(CoreShell)−LockMass(HeldCore). The nested HeldCore label records retention of the same admitted core; it is not a physical picture of a shell or an assigned mass value. The shared T4/T5 labels do not establish equivalence between the two regime schemes. In particular, historical near-closure wording cannot erase the current T4 lock, and the current construction does not prove that every persistent ER knot produces a Time Shell. <span class="figure-conditions">Conditions: The current construction applies to its admitted HeldCore and CoreShell states and source history accounting; No numerical mass, geometry, universal closure threshold or identity of regime schemes is assigned; Historical Pc, its operator HistClose and current persistence/mass quantities retain their distinct roles.</span> <span class="figure-status">Source-scoped historical closure and current retained-core formation diagram.</span> <a class="figure-section" href="#section-10-117">§10.117</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V10-0070 -->

## 10.118 The self-maintenance hypothesis {#section-10-118}

Self-maintenance occurs here as a condition on a system. The displayed implication needs an interpretation of this predicate before the condition can be evaluated.


Under the proposal, the self-maintenance condition SelfSustain would lead to a T5 closure event CloseEvent.

The text-native core thesis says that T5 is the point at which persistent recursive topology becomes self-maintaining and Time Shells become admissible. The candidate transition condition is therefore

$$\operatorname{SelfSustain}(\mathcal{R}_{\mathrm{top}})
\Longrightarrow
\operatorname{CloseEvent}(T_5). \tag{10.193}$$

As a historical proposal, (10.193) does not enter the retained-core inference. Without a linking axiom one can assign self-maintenance to a state and deny a closure event there. The two predicates alone therefore do not entail the implication, a threshold or a transition rate.

## 10.119 The downstream R-regime {#section-10-119}

PostData records persistent recursive topology, stable inheritance, localized ordering and a Time Shell realization after the proposed transition.

The text-native source uses "R0-R7 - Stable Inheritance & Localized Ordering." The visual source instead uses "T5-R7" and includes "Persistent Recursive Topology," "Stable Inheritance," "Localized Ordering," and "Observable Time Shell." The common downstream content is

$$\mathrm{PostData}_{\mathrm{post}}
=
(\text{persistent recursive topology},
\text{stable inheritance},
\text{localized ordering},
\text{Time Shell realization}). \tag{10.194}$$

The difference between R0-R7 and T5-R7 is preserved as a HISTORICAL_VARIANT rather than silently harmonized.

## 10.120 Two exact regime serializations {#section-10-120}

The two source serializations remain distinct:

$$\mathcal{S}_{\mathrm{text}}=(T_0\!:\!T_5)\mathbin{+}(R_0\!:\!R_7),
\qquad
\mathcal{S}_{\mathrm{visual}}=(T_0\!:\!T_5)\mathbin{+}(T_5\!:\!R_7). \tag{10.195}$$

It records notation, not equivalence. No source establishes whether the second serialization treats T5 as an overlap, an initial post-closure state, or a graphical label spanning the transition.

## 10.121 Recursive depth {#section-10-121}

An organizational-depth index may be taken on the admitted finite range

$$d\in\{0,1,\ldots,D\},\qquad G_{\mathrm{org}}=\sum_{d=0}^{D}\mathrm{CloseRes}_d \mathrm{CloseBand}_d \mathrm{CloseOcc}_d. \tag{10.196}$$

The depth range is a proposed indexing convention; the aggregate retains the declared Resolution, Bandwidth and occupancy factors. The regime labels are not thereby identified with depth labels.

## 10.122 Occupancy and stabilization {#section-10-122}

DepthStab would pass from one recursive depth to the next under stabilization.

Recursive occupancy provides the source construction for $O_d$, while recursive stabilization is a source description with one equation unit and a small vertical neighborhood. Their candidate roles can be kept separate:

$$O_d\in\mathcal{O}_d,
\qquad
\operatorname{DepthStab}:\mathcal{R}_d\dashrightarrow\mathcal{R}_{d+1}. \tag{10.197}$$

The dashed arrow marks an uncompleted cross-depth stabilization map. Its domain, rule and stabilization criterion must be supplied. A norm and analytic convergence theorem are required only if a norm-convergence claim is intended; an algebraic closure certificate is a distinct possibility.

**Finite algebraic stabilization certificate.** The recovered persistence construction also permits a non-metric test. Let $V$ be a finite declared state carrier, let $\operatorname{AdmitNext}_B(x)\subseteq V$ be its actual admitted successor relation, and let $\sim_{\mathrm{Id}}$ be its declared identity equivalence. Starting at $x$, set



$$
S_0=\{x\},\qquad
S_{n+1}=S_n\cup\bigcup_{z\in S_n}\operatorname{AdmitNext}_B(z). \tag{10.197a}
$$



Every strict step adds at least one of finitely many states, so the sequence stabilizes. Its limit $S_*$ is exactly the finite-path reachable set: induction identifies each $S_n$ with states reachable in at most $n$ steps; any reachable state occurs at some finite stage. It is the least successor-closed set containing $x$, since every such set contains all stages by induction.

If $S_*\subseteq[x]_{\mathrm{Id}}$, every admitted path beginning at $x$ remains in that identity class. Conversely, if some reachable state lies outside the class, its predecessor chain is an explicit identity-breaking path. For a persistence certificate the admitted edges must carry the required witnesses, their compositions must satisfy the source contracts, and witness closure must be checked separately. The state-set calculation does not manufacture those witnesses.

This proves a finite algebraic stabilization test without choosing a norm or an analytic contraction. It is a sufficient declared realization of the Atlas identity-stability role, not an identification of its closure with the historical $\Phi$, a norm convergence result, or a construction of the cross-depth map $\operatorname{DepthStab}$. Bounded transfer capacity and alternate recovery paths remain part of the source's actual Bandwidth model; stabilization by name alone does not choose that model.

## 10.123 Global inheritance {#section-10-123}

In the regime model its descriptive role is

$$\mathcal{I}_{\mathrm{global}}:
\mathcal{R}_{\mathrm{persistent}}
\dashrightarrow
\mathcal{R}_{\mathrm{inherited}}. \tag{10.198}$$

The source supports inheritance as downstream regime language, but it does not supply the typed morphism needed to turn the dashed arrow into a theorem.

## 10.124 Continuation-inheritance compatibility {#section-10-124}

The historical source declares both Continuation--Inheritance Compatibility and Lemma L1 --- Continuation--Inheritance Compatibility, whose title is "Lemma L1 - Continuation-Inheritance Compatibility." A proposed compatibility square is

$$\mathcal{I}\circ\mathcal{C}_{\mathrm{cont}}
\overset{?}{=}
\mathcal{C}_{\mathrm{cont}}\circ\mathcal{I}. \tag{10.199}$$

The symbols in the historical test (10.199) would require two composable routes on the same inputs. In the bundle construction continuation acts on the base and inheritance on the total space. Their direct composites are ill-typed. Projection instead gives the following precise statement.

The current authoritative continuation–inheritance lemma is fully supplied. Its objects are $\mathrm{TimeProj}:E\to\mathrm{TimeCarrier}$, $I:E\to E$, and $C:\mathrm{TimeCarrier}\to\mathrm{TimeCarrier}$. Axiom A1 states that $I$ is a bundle morphism covering $C$, so


$$
\mathrm{TimeProj}\circ I=C\circ\mathrm{TimeProj},\qquad \mathrm{TimeProj}(I(\xi))=C(\mathrm{TimeProj}(\xi))\quad(\xi\in E). \tag{10.199a}
$$


The second equality follows by evaluating the covering identity at $\xi$. For iterates, induction gives $\mathrm{TimeProj} I^n=C^n\mathrm{TimeProj}$: the induction step substitutes $\mathrm{TimeProj} I=C\mathrm{TimeProj}$ once and then the previous case. This is the recovered L1 proof under A1, not a new equality $IC=CI$ between maps on different carriers. It establishes inherited-state continuation compatibility; it does not instantiate the separate historical recursive harmonic functional or an unspecified localization action.

## 10.125 Recursive harmonic functional {#section-10-125}

A recursive harmonic functional could measure cross-layer coherence. Its defining equation is not fixed here; a diagnostic placeholder is

$$\mathrm{RecHarm}_{\mathrm{rec}}[\{R_d,B_d,O_d\}_{d=0}^{D}]. \tag{10.200}$$

Equation (10.200) is a proposed formulation and intentionally defines no functional form. It prevents a title-level construction from being misreported as recovered dynamics.

## 10.126 Boundary of the regime model {#section-10-126}

The ordering RegimeTags specifies which labels follow one another. Establishing the transition rule StepDyn and proving its stability, StableProof, require separate arguments.

The historical regime model specifies an ordering of stages rather than a dynamical law:

$$\operatorname{RegimeTags}
\neq
\operatorname{StepDyn}
\neq
\operatorname{StableProof}. \tag{10.201}$$

For a numerical dynamical realization of that older model, the control parameter, threshold, topology on the state space, transition rate, reversibility rule and observational discriminator remain unspecified.

The current Nature construction supplies the ordered partial roles of all sixteen corridors and their inherited admission constraints. In particular, T0–T3 permit organizational change, T4 supplies conditional stabilization and native-Higgs-conditioned lock selection, and the admitted T5–R7 sector retains its declared local geometry while internal activity and interactions continue. An abstract partial operator family does not need a numerical rate merely to be defined. Conversely, the supplied role ordering is not by itself a calibrated continuous-time evolution or a theorem that every initial state reaches the retained sector.

## 10.127 Consequences and domain {#section-10-127}

The historical candidate sequence is

$$\boxed{
T_0\!:\!T_4\ \text{chirality-dominant}
\longrightarrow
T_5\ \text{persistence closure}
\longrightarrow
R_0\!:\!R_7\ \text{stable inheritance and localized ordering}
}. \tag{10.202}$$

Equation (10.202) is a proposed formulation adjacent to exact source wording. It is the preserved historical candidate organization, not a replacement for the current source-scoped T4/T5 formulation or a proved universal transition law. Chapter 10 next isolates the chirality-coupled localization step within this sequence.

## 10.128 The recovered coupling {#section-10-128}

The clearest exact relation between persistence closure, chirality, and localized Time Shell emergence is

$$\mathrm{ClosureShell}_s=\mathrm{CloseState}_c\otimes \mathrm{ChirFactor}. \tag{10.203}$$

The source establishes that chirality participates in the candidate construction. It does not define the domain or codomain of $\mathrm{ChirFactor}$, the type of $\mathrm{CloseState}_c$, or the mathematical operation denoted by $\otimes$.

## 10.129 Candidate localization chain {#section-10-129}

The frozen Time Shell candidate preserves the narrower emergence chain

$$G_{\mathrm{org}}
\xrightarrow{\ \mathrm{HistClose}\ }
\mathrm{CloseState}_c
\xrightarrow{\ \otimes \mathrm{ChirFactor}\ }
T_s^{\mathrm{loc}}. \tag{10.204}$$

Equation (10.204) is an adopted notation convention with $T_s^{\mathrm{loc}}$ marking localized realization in this chapter. The superscript is publication notation. It prevents the localized construction from being mistaken for the whole Planck-horizon translation-domain identity.

## 10.130 Identity guardrail {#section-10-130}

The localized instance belongs to the family ShellCases of shell realizations. The identity of the Time Shell must be distinguished from a single ER foam knot FoamKnot.

The localization claim is constrained by

$$T_s^{\mathrm{loc}}
\in
\operatorname{ShellCases}(\mathfrak{T}_{\mathrm{S}}),
\qquad
\operatorname{ShellId}(\mathfrak{T}_{\mathrm{S}})
\neq
\operatorname{FoamKnot}. \tag{10.205}$$

Equation (10.205) is a proposed formulation carrying the Genesis scope ruling. The first relation places a localized realization in its realization family; it does not assert a strict subset or a recovered classification theorem. The second is the operative identity guardrail.

## 10.131 Chirality as orientation carrier {#section-10-131}

The proposed map OrientMap assigns an oriented configuration to chirality data.

The 06D translation-law matrix classifies chirality-to-orientation collectively as a candidate formulation. The candidate role is

$$\mathcal{X}_{\chi}
\dashrightarrow
\mathcal{X}_{\mathrm{oriented}},
\qquad
C\mapsto\operatorname{OrientMap}(C). \tag{10.206}$$

The dashed arrow records that a general typed translation law, proof, and uniqueness result have not been recovered. The relation is not final canon.



<!-- ATLAS-BEGIN AERA-V10-0074 -->
<figure class="atlas-figure" id="figure-10-74" data-atlas-id="AERA-V10-0074">
<img src="../assets/repaired/AERA-V10-0074-r11.svg" style="width:100%" alt="An orientation readout requires an action and a reference convention" />
<figcaption><strong>Figure 10.74. An orientation readout requires an action and a reference convention.</strong> Choose an oriented Euclidean R³ and a positively oriented ordered orthonormal frame B. Proper rotations $R_\theta$ have determinant one; the selected reflection J=diag(−1,1,1) has determinant minus one. The picture displays $R_\theta B$ and $R_\theta JB$ at one angle, while the curves show that their orientation signs stay opposite under a full proper rotation. This is a completely specified conventional orientation readout. It illustrates why a native chirality-to-orientation claim must supply its carrier, action and convention. It does not define the source C, identify chirality with a determinant, choose $\mathcal U_{\chi,d}$, or supply the separate chirality/occupancy upgrade. The four translation-law candidates remain individually typed obligations rather than consequences of this frame calculation. <span class="figure-conditions">Conditions: Oriented Euclidean R³, ordered frames and the chosen reflection J; Proper rotations act on the left; determinant sign is the displayed invariant; No native chirality carrier, recursive evolution or occupancy translation is selected.</span> <span class="figure-status">Calculated conventional orientation action with source-role qualification.</span> <a class="figure-section" href="#section-10-131">§10.131</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V10-0074 -->

## 10.132 Recursive chirality evolution {#section-10-132}

The proposed update combines the current chirality ChirDepth with the depth factors to obtain the chirality at the next depth.

A possible recursive chirality evolution is denoted

$$\mathrm{ChirDepth}_{d+1}=\mathcal{U}_{\chi,d}(\mathrm{ChirDepth}_d;R_d,B_d,O_d). \tag{10.207}$$

This introduces a candidate map with the stated inputs. It does not determine the function $\mathcal U_{\chi,d}$ or claim that this exact law has been derived from the native construction.

## 10.133 Occupancy upgrade {#section-10-133}

Write C with subscript d for ChirDepth at depth d and O with subscript d for Occupancy at that depth. Their possible joint effect on the next Occupancy is represented by the historical signature

$$\mathcal{U}_{\chi O}:
(C_d,O_d)\dashrightarrow O_{d+1}. \tag{10.208}$$

It is neither a recovered map nor a new law.

## 10.134 Persistent recursive topology {#section-10-134}

The candidate localization domain is

$$\mathcal{K}_{\mathrm{pers}}
\in
\mathcal{T}_{\mathrm{recursive}},
\qquad
\operatorname{Persist}(\mathcal{K}_{\mathrm{pers}})=\mathrm{true}. \tag{10.209}$$

It captures the source role of persistent topology but does not define a knot invariant or persistence predicate.



<!-- ATLAS-BEGIN AERA-V10-0076 -->
<figure class="atlas-figure" id="figure-10-75" data-atlas-id="AERA-V10-0076">
<img src="../assets/derived/d7c8738d89e4713c2e8b2704a2d6cee3ab3536a3bede62cd885532f7a4db60df.svg" style="width:100%" alt="A declared deformation can preserve topology without supplying persistence" />
<figcaption><strong>Figure 10.75. A declared deformation can preserve topology without supplying persistence.</strong> Choose the smooth closed (2,3) torus curve c₀(t)=((2+cos 3t)cos 2t,(2+cos 3t)sin 2t,sin 3t). The displayed family is cₛ=Aₛc₀ with Aₛ=diag(1+s,1,(1+s)⁻¹), 0≤s≤1. Each Aₛ is an invertible ambient linear map, varies continuously from the identity and has determinant one. It therefore gives a specified ambient isotopy of this chosen curve; lengths and its displayed shape can change while its knot type is preserved. This mathematical witness is not a native persistence predicate, admitted physical evolution, collapse process or universal knot-to-shell map. The source’s persistent-topology label and its proposed recursive-expansion/collapse/localization arrows retain their own domains and unprovided operators. Current admitted locked-core formation remains valid in its separately specified scope. <span class="figure-conditions">Conditions: Selected smooth closed curve in R³ and 0≤s≤1; s is a deformation parameter, not time; The ambient maps are invertible and continuous from the identity; Curve geometry does not select native topology, persistence, dynamics or shell realization.</span> <span class="figure-status">Calculated ambient isotopy with separate native persistence requirements.</span> <a class="figure-section" href="#section-10-134">§10.134</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V10-0076 -->

## 10.135 Formation from an admitted locked core {#section-10-135}

The historical 07D question asks whether every persistent knot admits a localized shell realization. Its proposed signature is

$$\mathcal{L}_{K\to S}:
\mathcal{X}_{K}
\longrightarrow
\mathcal{X}_{T_s^{\mathrm{loc}}}. \tag{10.210}$$

Equation (10.210) specifies neither a choice among possible shells nor existence for every knot. In the retained-core sector, the given admissible history supplies a particular shell by the composition in §10.117. A knot without such data lies outside this inference.

This historical universal knot-to-shell question is broader than the current admitted T4-core-to-T5 formation. The latter retains its actual source predicates and history; it does not prove that every persistent ER knot is a Time Shell, nor identify the whole Time Shell with one knot.

## 10.136 Inheritance morphism {#section-10-136}

The bundle identity in (10.199a) concerns projection to the temporal base. For localization, the proposed comparison instead needs inheritance between knot carriers and a corresponding inheritance between shell carriers. Read the localization symbol below at the appropriate depth on each side. Both composites would have to be defined on the same admitted inputs and give the same shell output:

$$\mathcal{I}:\mathcal{X}_d\dashrightarrow\mathcal{X}_{d+1},
\qquad
\mathcal{L}_{K\to S}\circ\mathcal{I}
\overset{?}{=}
\mathcal{I}_{S}\circ\mathcal{L}_{K\to S}. \tag{10.211}$$

For each admitted knot compare the realization of its inherited state with the inheritance of its realized shell. Equality on the common domain establishes the square there. A claim about equality as partial maps also requires the same domains. On equivalence classes each map must respect the corresponding equivalence, or the choice of representative can change the outcome.

## 10.137 Recursive inheritance and continuity {#section-10-137}

Recursive continuity and persistence must be defined under the same identity and admissibility conditions before they can support an inheritance claim. Their conjunction alone is not a proof of stability. A stable inheritance result requires the evolution law and a proof that the relevant invariants survive its admitted steps.

## 10.138 Compositional and oriented inheritance {#section-10-138}

The historical source declares Axiom A5 --- Compositional Inheritance as "Axiom A5 - Compositional Inheritance" and Primitive P5 --- Oriented Inheritance as "Primitive P5 - Oriented Inheritance." Their title-level organization suggests

$$\mathcal{I}_{\mathrm{oriented}}
=
\mathcal{O}_{C}\circ\mathcal{I}_{\mathrm{comp}}. \tag{10.212}$$

Equation (10.212) is a proposed formulation, not the content of a recovered axiom. In the prime construction, §34.188 permits compatible dependencies to compose, while §34.164 selects an orientation for reading inheritance. Neither specifies an orientation action on the outputs of a composite map as required here.

## 10.139 Recursive expansion and collapse regions {#section-10-139}

The localization model must therefore keep expansion and collapse propagation as distinct historical signatures

$$\mathcal{E}_{\mathrm{rec}}
\dashrightarrow
\mathcal{P}_{\mathrm{collapse}}
\dashrightarrow
T_s^{\mathrm{loc}}. \tag{10.213}$$

Neither arrow is a recovered map.

## 10.140 Localization tests {#section-10-140}

The two occurrences of LocTypes ask for the type of the chirality datum and the signature of the operation combining it with the closure state. LocAdm tests admission and LocUnique asks whether the result is unique. LocStable concerns stability of the localization, while LocCompat asks whether it respects inheritance.

The historical list of tests is

$$\mathfrak{O}_{\mathrm{loc}}
=
(\operatorname{LocTypes}C,
\operatorname{LocTypes}\otimes,
\mathcal{L}_{K\to S},
\operatorname{LocAdm}_{S},
\operatorname{LocUnique},
\operatorname{LocStable},
\operatorname{LocCompat}). \tag{10.214}$$

An admitted history gives a witness for that input. Independence of its choice requires equivalent shell outputs for every pair of histories on that input. Stability under perturbations and commutation with inheritance each need a separate comparison.

## 10.141 Consequences and domain {#section-10-141}

The comparison of (10.210) with the retained-core construction gives the following distinction.

$$\boxed{\text{formation on an admitted history}\;\not\Rightarrow\;\text{formation on every knot}}. \tag{10.215}$$

The historical Phi-and-tensor-C localization candidate is not a proved universal law; this typing boundary does not negate the current native locked-core, formation or gravity-readout constructions. Chapter 10 next examines the Planck-horizon interface without converting a representation alias into typed identity.

## 10.142 Interface and identity {#section-10-142}

A Planck-horizon interface and a Time Shell need not be identical objects.

Translation, restriction and correspondence describe possible relations between them. A typed identity or equivalence does not follow from those roles.

## 10.143 Exact horizon pullback {#section-10-143}

The horizon restriction is

$$\mathrm{HorPhase}(y)=\tau(x(y)). \tag{10.216}$$

It expresses a bulk quantity $\tau$ evaluated along the embedding or coordinate assignment $x(y)$ to obtain horizon data $\mathrm{HorPhase}$.

## 10.144 Exact bulk-horizon correspondence {#section-10-144}

The bulk and horizon quantities are related by the declared correspondence

$$\{\tau,\chi,W\}_{\mathrm{bulk}}
\longleftrightarrow
\{\mathrm{HorPhase},\mathrm{HorChir},W_H\}_{\mathrm{horizon}}. \tag{10.217}$$

It preserves a correspondence among the temporal or phase quantity $\tau$, chirality $\chi$, and the source quantity $W$. The double arrow does not specify bijectivity, invertibility, or dynamics.

## 10.145 Restriction interpretation {#section-10-145}

Equations (10.216) and (10.217) support a restriction picture

$$\operatorname{HorRestr}:
(\tau,\chi,W)_{\mathrm{bulk}}
\dashrightarrow
(\mathrm{HorPhase},\mathrm{HorChir},W_H). \tag{10.218}$$

The dashed arrow marks incomplete typing: the source does not provide the bulk space, horizon space, regularity class, or proof that all three fields share one restriction operator.

In the horizon record, HorPhaseSet contains the restricted phase functions, HorChirSet the restricted chirality functions and HorSlotDom the functions representing the third field.

**Componentwise restriction on a declared carrier.** Suppose the realization supplies sets $\mathrm{PlanckDom},X$, a map $j:\mathrm{PlanckDom}\to X$, and fields $\tau:X\to E_\tau$, $\chi:X\to E_\chi$, $W:X\to E_W$. In (10.218a) the superscript H marks functions on the stated horizon domain. The subscripts distinguish their three value types in the order just given. There is then a uniquely specified componentwise pullback



$$
j^*(\tau,\chi,W)=(\tau\circ j,\chi\circ j,W\circ j)
\in \mathrm{HorPhaseSet}_\tau^H\times \mathrm{HorChirSet}_\chi^H\times \mathrm{HorSlotDom}_W^H. \tag{10.218a}
$$



Here $E^X$ denotes functions from $X$ to $E$. No identification or addition of the three value types is made. Evaluation at each $y\in \mathrm{PlanckDom}$ proves the formula, so the temporal component is precisely $\mathrm{HorPhase}(y)=\tau(j(y))$. If a component is instead a section of a bundle, its pullback is a section of the corresponding pullback bundle, not automatically of the original bundle. On a smooth scalar branch with $j$ and the fields of class $C^k$, composition supplies the same regularity.

Two field triples have the same pullback exactly when their components agree on $j(\mathrm{PlanckDom})$. Thus boundary data cannot determine values away from that image unless a further extension or field-equation theorem applies. Even if $j$ is an embedding, a pullback is not whole-object identity. This construction resolves the restriction algebra when its stated carriers are supplied; it does not infer those carriers, a horizon topology, or a common physical interpretation of $\tau,\chi,W$ from the double arrow alone.

## 10.146 Interface rather than identity {#section-10-146}

The proposed correspondence pairs the horizon sector ShellHoriz of the Time Shell with the Planck interface PlanckFace.

The evidence supports the scoped relation

$$\mathfrak{T}_{\mathrm{S}}
\supset
\mathrm{ShellHoriz}_{H},
\qquad
\mathrm{ShellHoriz}_{H}
\sim
\operatorname{PlanckFace}, \tag{10.219}$$

where $\mathrm{ShellHoriz}_{H}$ denotes the candidate horizon-facing sector of the Time Shell. Neither inclusion nor similarity is claimed as a recovered set-theoretic or categorical theorem.

## 10.147 Horizon readability {#section-10-147}

The broader Genesis ruling places the Time Shell at the boundary through which Planck-Landscape organization becomes readable. A type-neutral publication decomposition is

$$\mathcal{O}_{\mathrm{PL}}
\xrightarrow{\ \operatorname{HorRestr}\ }
\mathcal{O}_{H}
\dashrightarrow
\mathcal{O}_{\mathrm{readable}}. \tag{10.220}$$

The first arrow is motivated by exact restriction evidence; the second remains the broader candidate translation problem.

## 10.148 Proto-locality at the interface {#section-10-148}

A localization by factors would associate upstream data with locally readable sectors. Its proposed type is

$$\mathrm{HorFactor}:
\mathcal{O}_{H}
\dashrightarrow
\bigotimes_{i}\mathcal{O}_{H,i}. \tag{10.221}$$

No factorization theorem is inferred from the object title.

## 10.149 Continuum locality {#section-10-149}

The candidate downstream limit is

$$\bigotimes_i\mathcal{O}_{H,i}
\dashrightarrow
\mathcal{O}_{\mathrm{continuum\ local}}. \tag{10.222}$$

A limiting statement requires a scaled family in a common topology with proven convergence. The displayed signature alone yields no limiting field.

## 10.150 Inheritance across the interface {#section-10-150}

The following test asks whether inheritance commutes with restriction on a common domain.

$$\operatorname{HorRestr}\circ\mathcal{I}_{\mathrm{bulk}}
\overset{?}{=}
\mathrm{HorInherit}\circ\operatorname{HorRestr}. \tag{10.223}$$

For scalar pullback, §10.152 proves equality under an explicit condition on the underlying maps. Other fields need restriction and inheritance rules of their own.

## 10.151 Oriented inheritance {#section-10-151}

An orientation-sensitive interface may be modeled by

$$\mathrm{OrientInherit}_{H}^{\mathrm{oriented}}=\mathrm{HorOrient}_{\chi,H}\circ\mathrm{HorInherit}. \tag{10.224}$$

This is a proposed composition. The orientation action and inheritance map need compatible domains; the existence of the two separate relation roles does not derive this exact formula.

## 10.152 Scalar pullback and separation of points {#section-10-152}

HorDuties begins with the type InterfaceType required of the Planck interface and the domain and codomain of restriction. It separates factorization, a continuum limit, inheritance compatibility and typed identity.

The scalar test below uses only restriction and the specified inheritance actions from this historical list.

$$\mathrm{HorDuties}
=
(\operatorname{InterfaceType}\mathrm{PlanckDom},
\operatorname{Dom}\operatorname{HorRestr},
\operatorname{Cod}\operatorname{HorRestr},
\mathrm{HorFactor},
\operatorname{Continuum\,Limit},
\operatorname{Inheritance\,Compatibility},
\operatorname{Typed\,Identity}). \tag{10.225}$$

No identity between the whole Time Shell and a horizon is assumed.

**A precise inheritance compatibility test.** On the scalar pullback branch, suppose bulk inheritance is precomposition by $c_X:X\to X$, and horizon inheritance is precomposition by $\mathrm{HorCompatMap}:\mathrm{PlanckDom}\to \mathrm{PlanckDom}$. If



$$
j\circ \mathrm{HorCompatMap}=c_X\circ j, \tag{10.225a}
$$



then for every admitted scalar function $f$ in a class admitting these compositions,



$$
j^*(f\circ c_X)=(j^*f)\circ \mathrm{HorCompatMap}. \tag{10.225b}
$$



Indeed the two sides at $y$ are $f(c_X(j(y)))$ and $f(j(\mathrm{HorCompatMap}(y)))$. The base-map equality makes them equal. Conversely, if the equality holds for a function class separating points of $X$, those two base points must coincide for every $y$; otherwise a separating function contradicts the claimed equality. It suffices to separate the pairs reached by the two composites. Without this property the converse gives only indistinguishability. Constant functions take the same value even at distinct base points. This establishes the exact hypothesis required in this pullback realization of the proposed commutation square. It does not assert that the historical inheritance operators are these precomposition operators, nor prove factorization, a continuum limit or typed identity of the horizon with the whole Time Shell.

## 10.153 Consequences and domain {#section-10-153}

The evidence-aware interface is

$$\boxed{
(\tau,\chi,W)_{\mathrm{bulk}}
\longleftrightarrow
(\mathrm{HorPhase},\mathrm{HorChir},W_H)_{\mathrm{horizon}}
\quad\text{without recovered whole-object identity}
}. \tag{10.226}$$

Equation (10.226) is a proposed formulation anchored to exact equations (10.216) and (10.217). Chapter 10 next examines the projection and intertwining requirements that would be needed to turn interface data into a dynamical bridge.

## 10.154 A test for dynamical compatibility {#section-10-154}

The recovered Time Shell record contains several projections, restrictions, and dependency arrows. None of those forms, by itself, establishes the dynamical compatibility demanded by an intertwining theorem. For supplied update and projection maps the exact test is

$$\mathrm{BridgeProj}\,\mathrm{OrgEvol}=\mathrm{QuantumEvol}\,\mathrm{BridgeProj}. \tag{10.227}$$

Equation (10.227) compares states reached by two routes. In Figure 10.76 the two products agree column by column, so linearity proves agreement on every admitted input. The Hydrogen example in §10.27 instead compares histories at a fixed quantum anchor. Agreement there does not imply this relation for general evolution.



<!-- ATLAS-BEGIN AERA-V10-0086 -->
<figure class="atlas-figure" id="figure-10-76" data-atlas-id="AERA-V10-0086">
<img src="../assets/derived/c235f96958b5cfb7c121e31982a6519ad3a9affbd584a2c95e8dd822f0d73af1.svg" style="width:100%" alt="A projection intertwines evolution only when its fibers are respected" />
<figcaption><strong>Figure 10.76. A projection intertwines evolution only when its fibers are respected.</strong> Use column probability vectors, the displayed stochastic matrix M and the group-sum projection P for {0,1} and {2,3}. The chosen coarse matrix C satisfies PM=CP exactly, so induction gives PMⁿ=CⁿP. Moving probability 0.12 in column zero from fine output zero to output two preserves stochasticity but breaks the fiber condition: P M̃(e₀−e₁) is nonzero although P(e₀−e₁)=0. Thus no deterministic coarse update can reproduce every fine state in that fiber. The plotted initial distribution is (0.55,0.15,0.20,0.10). This example explains the source’s commutation and inheritance obligations without assigning those native operators. In $\mathrm{UPO}(\Psi)=X(\Psi\otimes T)\circ\mathrm{Rc}$ the right factor $\mathrm{Rc}$ acts first. Here UPO is the historical label for OrgEvol. X and Rc in this illustration stand for the two factors written with capital chi and subscripted R in (10.229). Their domains and compatibility still need specification. The unrestricted Time-Shell quantum intertwiner, localization/inheritance compatibility and canonical Q handoff remain separate targets; the supplied gravity readout and sector inverse retain their established narrower domains. <span class="figure-conditions">Conditions: Column-stochastic finite transfer with explicit M, P, C and initial distribution; Step n is a comparison iteration count; no native physical time or quantum channel is assigned; The native source maps retain their separate domains and equality conventions.</span> <span class="figure-status">Calculated finite intertwining and broken-fiber comparison.</span> <a class="figure-section" href="#section-10-154">§10.154</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V10-0086 -->

## 10.155 The two paths that must agree {#section-10-155}

The requirement compares two orders of operation. One evolves an upstream Planck-organizational state and then projects it into a readable quantum description; the other projects first and evolves inside the quantum description. Their intended comparison can be displayed as

$$\begin{aligned}
\mathcal{S}_{\mathrm{PO}}&\xrightarrow{\ \mathrm{OrgEvol}\ }\mathcal{S}_{\mathrm{PO}},\\
\mathrm{BridgeProj}\downarrow\quad&\qquad\quad\downarrow\mathrm{BridgeProj},\\
\mathcal{S}_{\mathrm{QM}}&\xrightarrow{\ \mathrm{QuantumEvol}\ }\mathcal{S}_{\mathrm{QM}}.
\end{aligned} \tag{10.228}$$

Equation (10.228) specifies the two typed paths to compare. Once actual maps are given, equality on generators suffices for linear maps on their span, and extends to its closure if the maps are continuous. A diagram without those data gives no such conclusion.

## 10.156 Historical order of the upstream operations {#section-10-156}

The historical expression specifies the order of the factors in OrgEvol. It does not give their action on general inputs. Compare its composition order with (34.186) only after specifying the actions on the same inputs.

$$\mathrm{OrgEvol}(\Psi)=\Chi(\Psi\otimes T)\circ R_c. \tag{10.229}$$

It names an action involving a state $\Psi$, a Time-Shell-related object $T$, a composition with $R_c$, and a map $\Chi$. Its recovery does not settle whether $T$ is the entire Time Shell, a representation, or a state parameter. Nor does it type $\Chi$, $R_c$, or the tensor product for the physical class required by (10.227).

## 10.157 The minimum typing contract {#section-10-157}

For the discrete, repeatable update in (10.228) on invariant domains, the required types are

$$\mathrm{OrgEvol}:\mathcal{D}_{\mathrm{PO}}\to\mathcal{D}_{\mathrm{PO}},\qquad
\mathrm{BridgeProj}:\mathcal{D}_{\mathrm{PO}}\to\mathcal{D}_{\mathrm{QM}},\qquad
\mathrm{QuantumEvol}:\mathcal{D}_{\mathrm{QM}}\to\mathcal{D}_{\mathrm{QM}}. \tag{10.230}$$

Equation (10.230) gives the type pattern for this realization. For a single comparison on a restricted domain, only the two composites on the tested inputs need be defined. It does not identify the spaces with Hilbert spaces, algebras, bundles, or state manifolds. Those choices remain source-dependent. The equality in (10.227) also needs a declared sense of equality: pointwise, operator, weak, distributional, approximate, or equivalence modulo a gauge relation.

## 10.158 Projection admissibility {#section-10-158}

Projection requires a specified admissible domain, codomain and rule; a downstream quantity alone does not define the map. Let $\mathrm{BridgeDom}$ denote, provisionally, the class on which a Time-Shell projection is admissible. Then the admissibility guard is

$$\Psi\in\mathrm{BridgeDom}\Longrightarrow \mathrm{BridgeProj}(\Psi)\ \mathrm{is\ defined}. \tag{10.231}$$

The corpus has not supplied the complete predicate defining $\mathrm{BridgeDom}$. Persistence closure, chirality coupling, inheritance compatibility, and boundary readability are candidate ingredients, but their conjunction is not a recovered theorem.



<!-- ATLAS-BEGIN AERA-V10-0089 -->
<figure class="atlas-figure" id="figure-10-77" data-atlas-id="AERA-V10-0089">
<img src="../assets/derived/99144abecfb500a0ad72e0a21dd22e4851f34e9b34c31b42faeb95472302e9ab.svg" style="width:100%" alt="A readable image does not determine a projection domain or inverse" />
<figcaption><strong>Figure 10.77. A readable image does not determine a projection domain or inverse.</strong> Declare P:R² minus {0}→S¹ by radial normalization. Every positive ray is an inverse-image family, so output direction alone does not recover radius. The map is undefined at the origin and has differential DP=(I−uuᵀ)/r with operator norm 1/r. Its sensitivity therefore diverges toward the excluded point, even though every admitted output lies on a smooth circle. P acts idempotently after including S¹ in its punctured-plane domain; this nonlinear retraction is not a linear projector. The example separates domain, rule, fibers and regularity. The source’s Time-Shell admissibility predicate for BridgeDom and proposed occupancy projection R→O need their own definitions; neither is completed by choosing this conventional comparison or by reading a downstream quantity. <span class="figure-conditions">Conditions: Euclidean punctured plane with r&gt;0 and the chosen unit-circle codomain; The plotted interval is a display window; the actual domain excludes only the origin; No native Time-Shell admissibility predicate, recursive occupancy map or physical scale is assigned.</span> <span class="figure-status">Calculated partial-map domain, fibers and sensitivity.</span> <a class="figure-section" href="#section-10-158">§10.158</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V10-0089 -->

## 10.159 Recursive occupancy projection {#section-10-159}

Its title motivates a provisional signature,

$$\Pi_{\mathrm{occ}}:\mathcal{R}\to\mathcal{O}, \tag{10.232}$$

where $\mathcal{R}$ is recursively organized input and $\mathcal{O}$ is occupancy data. Equation (10.232) is a proposed formulation, not a recovered representation declaration. The missing domain, codomain, invariants, and relationship to $\mathrm{BridgeProj}$ prevent the construction from completing the bridge.

## 10.160 Inheritance through projection {#section-10-160}

A projection compatible with inheritance would need a relation of the form

$$\mathrm{BridgeProj}\circ I_{\mathrm{PO}}
=I_{\mathrm{QM}}\circ\mathrm{BridgeProj}, \tag{10.233}$$

where $I_{\mathrm{PO}}$ and $I_{\mathrm{QM}}$ are typed inheritance operations. It names the compatibility test without asserting that either operation has been recovered. The earlier horizon chapter posed the analogous restriction question; here the obligation is extended from data preservation to dynamical inheritance.

## 10.161 The exact downstream projection equation {#section-10-161}

A separate recovered gravity path contains

$$\mathrm{MetricProj}_T(\delta C)=h_{\mu\nu}. \tag{10.234}$$

Equation (10.234) holds with its original proof boundary retained. It maps a continuity perturbation to a weak-field metric perturbation in the recovered path. It does not identify $\mathrm{MetricProj}_T$ with $\mathrm{BridgeProj}$ in (10.227), and it does not prove their equivalence. The distinction between a source-specific perturbation projection and a universal Time-Shell-to-quantum projection is essential.

The current GR construction specifies its admitted continuity fixed point separately from the universal target (10.227):

$$q_* = \mathrm{CtyRedis}_C[\delta C_m+\mathrm{GravCorr}(q_*)],
\qquad g=\bar g+\mathrm{MetricProj}_T(q_*). \tag{10.235}$$

This is the native feedback/readout composition. Assume an admitted fixed-point branch already exists and is differentiable in the varied input. Where the actual maps are differentiable, hold their other parameters fixed and define $B=D\mathrm{CtyRedis}_C|_{\delta C_m+\mathrm{GravCorr}(q_*)}$, $A=B\,D\mathrm{GravCorr}|_{q_*}$. The chain rule gives $\delta q_*=B\delta(\delta C_m)+A\delta q_*$. If $I-A$ is invertible on the admitted variation space,

$$\delta q_*=(I-A)^{-1}B\delta(\delta C_m),\qquad
\delta g=D\mathrm{MetricProj}_T|_{q_*}(I-A)^{-1}B\delta(\delta C_m). \tag{10.236}$$

Additional explicit parameter dependencies contribute their own variation terms. This local response formula is not a proof of fixed-point existence or global convergence. The decoded packet preserves the independently supplied stress tensor and boundary/gauge/unit data; the finite typed round-trip proof in Chapter 12 applies on its matched smooth domain.

The optional Hilbert-sector representation supplies a different precise inverse. The source contract is $T_g=\mathrm{MetricProj}_TP_{\mathrm{TT}}$, $T_g^\dagger T_g=\mathrm{GravFamProj}$. Restricting to the native gravitational sector gives an isometry $\mathrm{GravIsom}$ with

$$\mathrm{GravIsom}^\dagger \mathrm{GravIsom}=I,\qquad \mathcal Y_g=\operatorname{im}\mathrm{GravIsom},
\qquad \mathrm{GravIsom}^{-1}|_{\mathcal Y_g}=\mathrm{GravIsom}^\dagger|_{\mathcal Y_g},
\qquad Q_g=\mathrm{GravIsom}\,\mathrm{GravIsom}^\dagger. \tag{10.237}$$

For $y=\mathrm{GravIsom}\,x$, $\mathrm{GravIsom}^\dagger y=x$, proving the stated inverse. Also $Q_g^2=\mathrm{GravIsom}(\mathrm{GravIsom}^\dagger \mathrm{GravIsom})\mathrm{GravIsom}^\dagger=Q_g$, and $Q_g^\dagger=Q_g$. Thus $Q_g$ is the orthogonal projector onto the image, not the identity on an arbitrary larger target space. For a domain-compatible operator $A_g$, its represented action is $\widetilde A_g=\mathrm{GravIsom}\,A_g\mathrm{GravIsom}^\dagger$, and $\widetilde A_g\mathrm{GravIsom}\,x=\mathrm{GravIsom}\,A_gx$. A product obeys $\widetilde A_g\widetilde B_g=\mathrm{GravIsom} A_gB_g\mathrm{GravIsom}^\dagger$ on the common admitted domain.

These identities prove operation transport for this sector. They neither invert a trace-out quantum channel nor identify a quantum state with a classical metric. Transverse-traceless selection belongs to the radiative sector; the complete static/source metric is not replaced by its TT part. Consequently this concrete correspondence preserves the native readable spin-2 construction while leaving the unrestricted physical intertwiner (10.227) a separate question.

An inverse for the retained representation context must not be applied after discarding that context. The supplied endpoint calculation makes this concrete for the separate component readout $g=g_0+\alpha\,d\tau\otimes d\tau+g_\chi+\mathrm{AdjGain}\Xi W\Xi^T$. At fixed background and couplings its full differential is

$$\delta g=\alpha\bigl[d(\delta\tau)\otimes d\tau+d\tau\otimes d(\delta\tau)\bigr]
+\delta g_\chi+\mathrm{AdjGain}\Xi(\delta W)\Xi^T
+\mathrm{AdjGain}(\delta\Xi)W\Xi^T+\mathrm{AdjGain}\Xi W(\delta\Xi)^T. \tag{10.238}$$

Holding the covectors fixed makes both final terms vanish. Even if a covector varies, its change can lie in a direction of zero weight. Retain both terms unless their combined contribution is proved zero. Include the variations of background and coupling data whenever they change. This formula is a differential of the supplied readout, not an added microscopic selection law. A full-action comparison additionally retains the explicit ER-action derivative. Thus a fixed-context matrix inverse, the mode-image inverse (10.237), and a complete native dynamical equivalence are three distinct claims. The admitted packet/readout proof remains valid on its stated domain. The chapters "Time-Shell Metric Projection," "Gravity-Matter Closure" and "Dark Matter as Relational Geometry" give the differential cancellation example, the full variational chain rule and the metric-factorization/graph-spectrum comparison, respectively.



<!-- ATLAS-BEGIN AERA-V10-0119 -->
<figure class="atlas-figure" id="figure-10-78" data-atlas-id="AERA-V10-0119">
<img src="../assets/repaired/AERA-V10-0119-r11.svg" style="width:100%" alt="The admitted fixed-point branch has a precise local response" />
<figcaption><strong>Figure 10.78. The admitted fixed-point branch has a precise local response.</strong> The native fixed point satisfies $q_*=\mathrm{CtyRedis}_C[\delta C_m+\mathrm{GravCorr}(q_*)]$. The readout is $g=\bar g+\mathrm{MetricProj}_T(q_*)$. On an existing differentiable admitted branch, the chain rule gives $(I-A)\delta q_*=B\delta(\delta C_m)$. When $I-A$ is invertible on the admitted variation space, $\delta q_*=(I-A)^{-1}B\delta(\delta C_m)$. To compare existence with convergence, take $q_*=Aq_*+Bm$ with input $m$ and example matrices $A=\begin{pmatrix}a&0.55\\0&0.3\end{pmatrix}$ and $B=\mathrm{diag}(1,0.7)$. The example readout $\Pi(q)=(q_1,0.25q_1+q_2)$ is distinct in scope from the admitted $\mathrm{MetricProj}_T$. The surface fixes $m_2=0.25$. The right panel takes $m=(0.4,0.25)$ and plots the Euclidean distance $\lVert q^{(n)}-q_*\rVert_2$ for $q^{(0)}=(0,0)$ and $q^{(n+1)}=Aq^{(n)}+Bm$. Both choices have unique fixed points. From this seed the iteration converges for $a=0.6$ and diverges for $a=1.2$. The finite matrices are illustrative and do not specify the native $\mathrm{CtyRedis}_C$ or $\mathrm{GravCorr}$. The actual gravity packet retains the supplied source tensor, boundary, gauge and unit data. Additional explicitly varied parameters add their own derivative terms; this source-scoped readout does not become the unrestricted quantum intertwiner. <span class="figure-conditions">Conditions: Finite two-component linear fixture with explicit $A$, $B$ and readout $\Pi$; Existing differentiable branch and invertible I−A; the surface excludes a=1; Other parameters are held fixed; the numerical maps are not assigned native dynamics.</span> <span class="figure-status">Calculated explicit comparison for the supplied local fixed-point response.</span> <a class="figure-section" href="#section-10-161">§10.161</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V10-0119 -->



<!-- ATLAS-BEGIN AERA-V10-0120 -->
<figure class="atlas-figure" id="figure-10-79" data-atlas-id="AERA-V10-0120">
<img src="../assets/derived/a85f45e36b573064380ce19aad1b90b0301aca7d472037b8f3ef704989acb877.svg" style="width:100%" alt="A sector isometry is invertible on its image and transports operations" />
<figcaption><strong>Figure 10.79. A sector isometry is invertible on its image and transports operations.</strong> The source optional Hilbert-sector contract gives an isometry GravIsom after restriction to the native gravitational sector. It proves <span style="white-space:nowrap">GravIsom† GravIsom</span> = I, inverse GravIsom† on its image, and an orthogonal range projector. Here S is a 3 × 2 example of GravIsom. The projector Q = SS† acts on the target and projects onto the image of S. The columns of S are (1,0,1)/√2 and (0,1,0), viewed also as a real slice of a complex isometry. The orange point adds a normal component to an image point; S† followed by S removes that component rather than recovering an arbitrary target vector. For operators A and B on the two-dimensional source, define the transported operators Â = SAS† and B̂ = SBS†. Then ÂS = SA and Â B̂ = SABS†. These are represented-sector operation identities. The source TT selection concerns its radiative sector and does not replace the complete static/source metric by its TT part. No trace-out channel is inverted, no quantum state is identified with a classical metric, and the unrestricted Time-Shell intertwiner remains distinct. <span class="figure-conditions">Conditions: Explicit 3×2 isometry and its two-dimensional image in a larger three-dimensional target; All comparison operators are bounded finite matrices with compatible domains; The source image inverse is sector-restricted and retains its radiative/static distinction.</span> <span class="figure-status">Calculated isometric image inverse and finite operation transport.</span> <a class="figure-section" href="#section-10-161">§10.161</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V10-0120 -->



<!-- ATLAS-BEGIN AERA-V10-0121 -->
<figure class="atlas-figure" id="figure-10-80" data-atlas-id="AERA-V10-0121">
<img src="../assets/derived/0f78d7ff28485d08f1ad3153a3ffb1a034eeb5a2b5996ced4e82c40b8fba3db0.svg" style="width:100%" alt="The derivative has five contributions. The two terms from varying the covectors have a combined Frobenius norm of about 0.02775 in this example. They may cancel for other variations." />
<figcaption><strong>Figure 10.80. The complete metric-readout differential retains moving covectors.</strong> Inputs and calculations appear in the Figure Companion, entry 10.80. The supplied component readout is g = g₀ + α dτ⊗dτ + $g_\chi$ + AdjGain · Ξ W Ξᵀ. The complete differential includes both moving-covector terms. Their sum vanishes for fixed covectors and can also vanish by cancellation when δΞ ≠ 0. The declared finite fixture uses α=0.8, AdjGain=0.6, g₀=diag(−3,2,1,1), a two-component active dτ and a 4×2 covector matrix, with all values retained in the reproducible script. Its baseline metric is Lorentzian and the two unused spatial directions are spectators. Direct symmetric finite variations of the full expression agree with all five derivative contributions. For this variation the sum of the two covector terms has Frobenius norm approximately 0.02775. Omitting them gives the plotted limiting error. The source result is a local differential at fixed background and couplings; varying those adds their own terms. A full-action comparison also retains the explicit ER-action derivative. Neither this calculation nor a fixed-context inverse establishes complete native dynamical equivalence. <span class="figure-conditions">Conditions: Explicit four-dimensional Lorentzian component fixture with two active directions; α, AdjGain and g₀ fixed; dτ, $g_\chi$, W and Ξ vary along the specified comparison direction; The readout identity is distinct from the full action variation and microscopic selection.</span> <span class="figure-status">Calculated complete local metric-readout variation.</span> <a class="figure-section" href="#section-10-161">§10.161</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V10-0121 -->

## 10.162 ER geometry and locality {#section-10-162}

The construction supports a conceptual placement of ER geometry near the locality problem but not a complete functor from ER adjacency to local observables. A conservative requirement is

$$\Pi_{\mathrm{loc}}:\mathcal{G}_{\mathrm{ER}}^{\mathrm{adm}}
\to\mathcal{L}_{\mathrm{readable}}, \tag{10.239}$$

with preservation conditions stated separately. Neither the admissible ER class nor the readable-locality codomain is recovered as a complete typed object in the assigned evidence.

## 10.163 Recursive engines and collective coherence {#section-10-163}

Their titles may suggest applications of recursive projection at other scales, but they cannot establish the Time-Shell bridge. The evidence boundary is

$$\mathrm{construction\ association}\not\Rightarrow\mathrm{typed\ projection}. \tag{10.240}$$

It prevents chapter-assigned application objects from inflating mathematical completeness.

## 10.164 Data for the evolution test {#section-10-164}

EvolType must specify the operator types on both sides of the proposed correspondence.

For one realization, collect the domains, types, comparison and supporting argument in the record

$$\mathrm{IntertwineData}_{46}=
\{\mathcal{D}_{\mathrm{PO}},\mathcal{D}_{\mathrm{QM}},
\operatorname{Dom}\,\mathrm{BridgeProj},\operatorname{Cod}\,\mathrm{BridgeProj},
\operatorname{EvolType}\,\mathrm{OrgEvol},\operatorname{EvolType}\,\mathrm{QuantumEvol},
\mathrm{Equality\,Sense},\mathrm{Intertwining\,Proof}\}. \tag{10.241}$$

The two EvolType entries specify the types on which the organizational and quantum evolutions act. A compatible pair of types alone does not prove intertwining.

Fix the physical state class, normalization, regularity and gauge. For a quotient comparison, representatives of the same input must have equivalent outputs and the two routes must land in one output class. Weak agreement requires the stated pairings, and approximate agreement requires a specified tolerance and bound. Neither implies equality of representatives in general.

## 10.165 Consequences and domain {#section-10-165}

On invariant domains with a surjective readout, apply the criterion in §10.67. The update descends precisely when the projected update is constant on each fiber. For a prescribed downstream evolution the additional exact test is

$$\boxed{\mathrm{BridgeProj}\,\mathrm{OrgEvol}=\mathrm{QuantumEvol}\,\mathrm{BridgeProj}}
. \tag{10.242}$$

When the descended update agrees with the prescribed one at every output, substitution proves the equality. Conversely, evaluating the equality at one preimage of each output forces that agreement. For a readout onto a proper image this comparison requires invariance of the image and says nothing about dynamics outside it.

## 10.166 The exact handoff object {#section-10-166}

The adopted source definition specifies the Canonical Quantum-Field Handoff Object required at the quantum-field interface; the current COMPLETE authority preserves this interface contract without making every upstream realization a completed instance:

$$\mathrm{QuantumPass}=(M,F,\pi_F,h,\nabla,R_{\nabla},\Gamma,\mathcal{A},\mathbb{P},\mathcal{S}). \tag{10.243}$$

Here $M$ is the projective target manifold, $F$ a finite-rank complex vector bundle over $M$, $\pi_F$ its projection, $h$ a Hermitian metric, $\nabla$ a compatible connection, $R_{\nabla}$ its curvature, $\Gamma$ a field section, $\mathcal{A}$ an observable algebra, $\mathbb{P}$ a spectral projection family, and $\mathcal{S}$ a quantum action functional. The tuple specifies an interface. In the sphere example below, let $p$ be a point of the unit sphere and let $z(p)=\cos\theta$ be its height at polar angle $\theta$. On each line fiber take $\mathcal A_p=\mathbb C I$ and $O_p=z(p)I$. For a Borel set $\Delta\subseteq\mathbb R$ the projection is $P_p(\Delta)=\mathbf 1_\Delta(z(p))I$. For any real scalar observable $bI$ on the line, replace the height by its eigenvalue $b$.

Acting fiber by fiber on square-integrable sections gives multiplication by $z$ and by $\mathbf 1_\Delta(z)$, respectively. For a bounded real Borel function of height the same construction uses that function in place of the height. This gives the corresponding observables of the global algebra in Figure 10.81 up to equality almost everywhere. Each height level has area zero, so the global projection of any singleton is zero even though the fiber projection at its own eigenvalue is the identity. Point values come from the chosen representatives.



<!-- ATLAS-BEGIN AERA-V10-0122 -->
<figure class="atlas-figure" id="figure-10-81" data-atlas-id="AERA-V10-0122">
<img src="../assets/repaired/AERA-V10-0122-r13.svg" style="width:100%" alt="Off-shell components on the unit sphere" />
<figcaption><strong>Figure 10.81. Off-shell components on the unit sphere.</strong> The exact source handoff object lists M,F,πF,h,∇,R∇,Γ,A,P and S with compatibility requirements. This conventional fixture chooses the unit round sphere S²≅CP¹, the trivial complex line with its standard Hermitian metric, connection d and zero curvature, and the individual section $\Gamma=\sqrt{3/(4\pi)}\cos\theta$. Here $\Gamma$ stands for the chosen section, whereas $\Gamma(F)$ in the field interface denotes a space of sections. On L²(S²), Mz is bounded self-adjoint multiplication by z=cosθ; take the von Neumann algebra W*(Mz), containing its spectral projectors P(Δ) given by multiplication by 1{z∈Δ}. The chosen Euclidean quadratic scalar action has no half factor: S[ψ]=∫(|dψ|²+m²|ψ|²)dΩ, with real dimensionless m and quadratic-form domain H¹(S²). The Borel spectral projectors act on L²; sharp caps need not preserve that H¹ form domain or finite action. Direct sphere integration gives unit section norm, gradient integral two and S[Γ]=2+m². These off-shell data illustrate the component types. The variation through $(1+t)\Gamma$ at fixed connection has action $(1+t)^2(2+m^2)$ and derivative $2(2+m^2)$ at zero. Normalizing the chosen section does not constrain the variations. The section fails stationarity under this admissible scaling. The example does not establish the canonical Time-Shell morphism qTS, equate a gravity metric packet with a quantum-field state, or select a native QFT model. <span class="figure-conditions">Conditions: Unit round S²≅CP¹, trivial rank-one complex bundle and global flat unitary connection; A=W*(Mz), with Borel spectral cap projectors on L²(S²); Euclidean dimensionless quadratic action on H¹(S²), without 1/2; real m; sharp cap projectors need not preserve its form domain; The form domain permits free scaling. No native Time-Shell origin, stationary input or selected QFT model is claimed.</span> <span class="figure-status">Off-shell example of the bundle, spectral measure and action.</span> <a class="figure-section" href="#section-10-166">§10.166</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V10-0122 -->

## 10.167 Membership in the input class {#section-10-167}

The exact source separately defines a Quantum-Field Input Class $\mathrm{QFieldInput}$. Membership requires the tuple's constituents and their compatibility conditions:

$$\mathrm{QuantumPass}\in\mathrm{QFieldInput}. \tag{10.244}$$

Membership in (10.244) is a condition on the handoff. The bundle, metric, connection, curvature, observable, spectral and action requirements must all be checked. Where the argument invokes the action principle A14 of (3.20), the first variation must vanish on the admitted variations of (3.224). A finite action value alone does not show this. Figures 10.81 and 10.85 illustrate the components before imposing that principle.

## 10.168 Boundary projection {#section-10-168}

The recovered construction begins with a persistent boundary $\partial\mathrm{PersLocus}$ and an exact boundary projection

$$\Pi:\partial\mathrm{PersLocus}\longrightarrow M. \tag{10.245}$$

It gives the boundary and target types for this specific construction. It does not, merely by notation, identify $\Pi$ with the still-untyped universal $\mathrm{BridgeProj}$ from Chapter 10.

## 10.169 The target manifold {#section-10-169}

With $G_{\Pi}$ the admissible projection-symmetry group, the exact source defines

$$M=\partial\mathrm{PersLocus}/G_{\Pi},\qquad \Pi(x)=[x]. \tag{10.246}$$

The quotient distinguishes persistent organizational structure from its projected geometric representation. The source further states conditional local projective models for real or complex residue fibres and adopts the complex projective case at the quantum-field interface.

A quotient set is not automatically a smooth manifold. In the usual smooth group-action setting, a free proper action gives the relevant smooth quotient; other actions can produce singular or stratified spaces and require separate treatment. Equation (10.246) therefore retains the source's admissibility hypotheses rather than using quotient notation as a smoothness proof.



<!-- ATLAS-BEGIN AERA-V10-0094 -->
<figure class="atlas-figure" id="figure-10-82" data-atlas-id="AERA-V10-0094">
<img src="../assets/derived/d905a0ed9d1952fdf35a63900c6155474123d152e6974d607304e88542cd7566.svg" style="width:100%" alt="A free circle action gives an explicit smooth boundary quotient" />
<figcaption><strong>Figure 10.82. A free circle action gives an explicit smooth boundary quotient.</strong> For this conventional instance choose the boundary of a solid torus, parametrized by two circle coordinates (u,v). The compact group U(1) acts by v↦v+α. The action is smooth, free and proper, and Π(u,v)=e<sup>iu</sup> identifies exactly its orbit fibers. The quotient is a smooth base circle. The translucent surface exposes three black orbit curves; each underlying surface color matches its receiving base point. This explicitly realizes the distinction between a boundary, its projection-symmetry orbit and the quotient point. It is not the source Time-Shell topology or its adopted quantum target: the source separately admits conditional projective models and selects the complex projective case at the field interface. General quotient notation alone does not prove smoothness, and Π here is not identified with the universal ΠTS. <span class="figure-conditions">Conditions: Chosen solid-torus boundary T², circle action on its second coordinate and base S¹; The action is free and proper; the ambient R³ embedding is a display choice; No global native boundary topology, quantum target or universal Time-Shell map is selected.</span> <span class="figure-status">Calculated conventional smooth boundary quotient with free proper action.</span> <a class="figure-section" href="#section-10-169">§10.169</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V10-0094 -->

## 10.170 Invariant residue {#section-10-170}

For $p\in M$, the fibre over $p$ is $\Pi^{-1}(p)$. The organizational content preserved by admissible projection is

$$F_p=\operatorname{FibreInv}\!\left(\Pi^{-1}(p)\right). \tag{10.247}$$

The word residue here means invariant organizational information, not leftover matter or energy. This distinction makes $F_p$ a candidate fibre for the subsequent quantum-field bundle without treating the whole boundary as a local field state.



<!-- ATLAS-BEGIN AERA-V10-0095 -->
<figure class="atlas-figure" id="figure-10-83" data-atlas-id="AERA-V10-0095">
<img src="../assets/derived/4fc7dd69bef5c911d516d58357815ffc8df600ccb500a2cefb5b449dd1bb6fcf.svg" style="width:100%" alt="An invariant residue retains the part unchanged along an orbit" />
<figcaption><strong>Figure 10.83. An invariant residue retains the part unchanged along an orbit.</strong> Use the same explicitly chosen torus boundary and U(1) orbit action, now acting by translations on smooth complex functions of the fiber angle v. Its invariant functions are the constants, a complex one-dimensional space. Haar averaging P₀ is the orthogonal projection onto that invariant subspace in the stated L² convention. For the real display f(u,v)=cos u+0.45cos(2v−u), the nonzero fiber harmonics average to zero and P₀f=cos u. The two surfaces use the same color scale and geometric embedding. In this conventional instance the invariant fibers assemble as a trivial complex line over the base circle. The source’s Fp=Inv(Π⁻¹(p)) still requires the actual chosen symmetry representation and compatibility data in a native application; this comparison does not identify an arbitrary orbit set with a vector space or assign physical energy to its residue. <span class="figure-conditions">Conditions: Smooth complex fiber functions with U(1) translations and normalized Haar measure dv/(2π); The displayed real function and torus embedding are explicitly chosen comparisons; The invariant subspace is C in this representation; native residue typing remains source dependent.</span> <span class="figure-status">Calculated invariant subspace and haar-average comparison.</span> <a class="figure-section" href="#section-10-170">§10.170</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V10-0095 -->

## 10.171 From fibres to a bundle {#section-10-171}

The local residues assemble under the source's bundle requirements as

$$\pi_F:F\longrightarrow M,\qquad F_p=\pi_F^{-1}(p). \tag{10.248}$$

Equation (10.248) specifies the bundle projection and its fibers for the handoff record $\mathrm{QuantumPass}$. A rigorous construction still needs transition functions, regularity, rank, and compatibility with $h$, $\nabla$, and $R_{\nabla}$. The handoff definition states the required completed structure; it does not make every boundary projection automatically produce it.



<!-- ATLAS-BEGIN AERA-V10-0096 -->
<figure class="atlas-figure" id="figure-10-84" data-atlas-id="AERA-V10-0096">
<img src="../assets/derived/f72f5d79fcd3ac8820233faaf6b6da74290abc91c3e0f07a2adecfc56e66b1dc.svg" style="width:100%" alt="Bundle assembly requires compatible fibers and local frame changes" />
<figcaption><strong>Figure 10.84. Bundle assembly requires compatible fibers and local frame changes.</strong> Choose the trivial complex line $F=S^1\times\mathbb{C}$ with standard Hermitian norm and unitary connection $D=\partial_u+ia$, a=0.3. The section coefficient is γ(u)=0.35exp(2iu). Small radial/vertical planes display truncated fiber coordinates; they do not embed the entire unbounded total space. Under the smooth periodic frame change g(u)=exp(iu), γ′=g⁻¹γ and $D'=\partial_u+i(a+1)$, giving D′γ′=g⁻¹Dγ and equal norms. Both connections have zero curvature and the same circle holonomy exp(−2πia). These explicit compatibility data show what fiber assembly adds beyond a list of residues. The source’s later $\Gamma=\Pi_\chi(H[\chi])$ is retained as a separate working correspondence: its operator typing and identification with the canonical section must be established, not supplied by choosing this γ. <span class="figure-conditions">Conditions: Trivial complex line over S¹, standard Hermitian norm and real a=0.3; Smooth periodic g(u)=exp(iu), coefficient convention γ′=g⁻¹γ; The example does not define native $H[\chi]$, $\Pi_\chi$ or its canonical field identification.</span> <span class="figure-status">Calculated compatible complex-line section and frame change.</span> <a class="figure-section" href="#section-10-171">§10.171</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V10-0096 -->

## 10.172 The structured-time pipeline {#section-10-172}

The source defines a structure-preserving organization map from the Structured Temporal Manifold into the input class:

$$\mathrm{OrgMap}:\mathrm{TimeManifold}\longrightarrow \mathrm{QFieldInput}. \tag{10.249}$$

The source explicitly says that $\mathrm{OrgMap}$ is not a physical time-evolution operator. It maps admissible structured temporal organization into input form and does not, by itself, select the distinguished object $\mathrm{QuantumPass}$.



In Figure 10.85 the arrow marked Hcmp denotes CompareOrg, the example map from a parameter pair (a,m) to the tuple Q(a,m).

<!-- ATLAS-BEGIN AERA-V10-0123 -->
<figure class="atlas-figure" id="figure-10-85" data-atlas-id="AERA-V10-0123">
<img src="../assets/repaired/AERA-V10-0123-r13.svg" style="width:100%" alt="An off-shell family of sphere data" />
<figcaption><strong>Figure 10.85. An off-shell family of sphere data.</strong> The source defines OrgMap from TimeManifold to QFieldInput in (10.249). It preserves structure and supplies no time evolution. As a declared conventional comparison, take parameter pairs (a,m)∈R² and assign the preceding geometric/spectral tuple with section $a\Gamma_0$ and quadratic action $S_m$. Here $\Gamma_0$ is the normalized cosine section of the sphere example. Its displayed value is Sₘ[aΓ₀]=a²(2+m²). The static assignment gives off-shell data. Along the allowed path $(a+t)\Gamma_0$ with the connection and mass parameter fixed, the derivative of the action at zero is $2a(2+m^2)$. It vanishes only at zero amplitude, where the quadratic action has zero first variation in every section direction. The family therefore does not supply stationary inputs for all parameters. Re-evaluating it does not define a recurrence, state update or stability theorem. Equation (10.255) requires the image of the admitted inputs under OrgMap to lie in QFieldInput. The proposed local-state ordering and collapse-gradient/echo interfaces still need their actual spaces, rules and interpretation. Neither a suggestive title nor this action surface supplies a Time-Shell mechanism. <span class="figure-conditions">Conditions: Parameter comparison R² with section amplitude a and real dimensionless action parameter m; The bundle, connection and observable data of Figure 10.81 are fixed and the form domain allows free scaling. No time coordinate, native recursion, selected source OrgMap or dynamical stability is assigned.</span> <span class="figure-status">Static comparison of off-shell component data.</span> <a class="figure-section" href="#section-10-172">§10.172</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V10-0123 -->

## 10.173 A later working field construction {#section-10-173}

A later field construction uses

$$\Gamma=\Pi_{\chi}\!\left(H[\chi]\right). \tag{10.250}$$

Equation (10.250) holds in a later working correspondence. It relates a chirality-dependent Helicon quantity to a projected field section. The formula is relevant to the handoff bundle, but its operator typing and its identification with the canonical $\Gamma$ component remain source-dependent.

## 10.174 Admission of a shell realization {#section-10-174}

The tuple $\mathrm{QuantumPass}$ has the type specified in (10.243). To test a proposed Time-Shell-to-$\mathrm{QuantumPass}$ assignment, use the following signature on its declared domain of admissible outputs.

$$\mathrm{ShellToQ}:\mathrm{ShellOut}_{\mathrm{TS}}\longrightarrow\mathrm{QFieldInput}, \tag{10.251}$$

The required morphism must map admissible Time-Shell outputs into the complete input class of $\mathrm{QuantumPass}$. For each input, obtain one smooth base and a finite-rank complex bundle over it with its projection, Hermitian metric, compatible connection and the curvature of that connection. The field section must belong to this bundle. Verify the observable algebra, spectral projections and action on compatible domains for the same state, with the required constraints and gauge. These checks give membership by definition. For a canonical assignment, equivalent inputs and auxiliary choices must also give the same output, or the same class under a specified equivalence.

The current gravity-specific smooth translator and the optional gravitational mode-image inverse do not, by themselves, fill every component of the general quantum-field input tuple. They solve the declared gravity correspondence on their admitted domains, without equating a metric packet with a quantum field state or creating the unrestricted canonical Time-Shell-to-Q morphism.

## 10.175 Scope of the field handoff {#section-10-175}

Exact evidence includes the definition of $\mathrm{QuantumPass}$, the boundary quotient, invariant residue, a navigation path, and later projection or bundle constructions. The structured-time handoff gives input-class membership under the hypotheses of (12.299a). To apply it to shells one must first realize each shell output as an admitted structured-time input or supply a separate rule satisfying (10.251).

## 10.176 Genesis inheritance and the dependency spine {#section-10-176}

The inheritance and recursive dependency records motivate a compatibility test for the handoff:

$$\mathrm{ShellToQ}(I\xi)
\sim I_Q\!\left(\mathrm{ShellToQ}(\xi)\right). \tag{10.252}$$

Equation (10.252) tests inheritance on the selected classes. The equivalence relation, both inheritance operations, and their compatibility with $\mathrm{QuantumPass}$ require explicit types.

## 10.177 Observer-relative locality {#section-10-177}

The number of recorded dependencies for observer-relative locality supplies no local coordinates. A handoff must declare how an observer sector $o$ reads a projected state:

$$\rho_o:Q\longrightarrow Q_o. \tag{10.253}$$

In (10.253) $Q$ denotes the proposed domain of projected states. Its relation to QuantumPass requires a separate specification. The construction does not, by itself, decide whether observer-relative locality changes the object, its representation, or only its accessible observables.



<!-- ATLAS-BEGIN AERA-V10-0124 -->
<figure class="atlas-figure" id="figure-10-86" data-atlas-id="AERA-V10-0124">
<img src="../assets/derived/d32ffffa0fce0e22bae95f77729ce1568d47080d7240306c7755d398354d7506.svg" style="width:100%" alt="Two inputs with opposite coherence signs reduce to the same block diagonal state under the readout." />
<figcaption><strong>Figure 10.86. An observer-sector readout can discard coherence and retain normalization.</strong> Choose $\mathbb C^3$ and the block observable algebra $M_2(\mathbb C)\oplus\mathbb C$. Its trace-preserving conditional expectation is $E(\rho)=P_A\rho P_A+P_B\rho P_B$ for orthogonal block projectors $P_A=\operatorname{diag}(1,1,0)$ and $P_B=\operatorname{diag}(0,0,1)$. The two normalized states (|0⟩±|2⟩)/√2 have different off-block coherences but the same restricted matrix diag(1/2,0,1/2). Complete positivity follows from these two Kraus operators; their squared sum is the identity. The readout preserves positivity and trace while reducing the displayed purity from one to one-half. It is noninjective and cannot recover the discarded sign. This explicit finite model illustrates why the source observer-sector proposal $\rho_o\colon Q\to Q_o$ must state whether it changes the object, representation or accessible observables. It neither defines that native map nor contradicts an inverse that retains its required representation context. <span class="figure-conditions">Conditions: Chosen finite Hilbert space $\mathbb C^3$ and block algebra $M_2(\mathbb C)\oplus\mathbb C$; Two normalized pure input states and the specified completely positive conditional expectation; No native observer locality or universal Q-sector projection is selected.</span> <span class="figure-status">Calculated trace-preserving observer-block expectation.</span> <a class="figure-section" href="#section-10-177">§10.177</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V10-0124 -->

## 10.178 ER networks and locality {#section-10-178}

Their titles locate ER connectivity and entanglement near the locality problem, but they cannot be used as a derivation of the handoff:

$$\mathrm{ER\ graph\ relevance}\not\Rightarrow \mathrm{QuantumPass}\ \mathrm{construction}. \tag{10.254}$$

A valid bridge would need an admissible ER state class, a boundary projection, an invariant-residue rule, and bundle compatibility.

## 10.179 Recursive drift and echo {#section-10-179}

Their assigned role is diagnostic: drift asks whether recursive evolution leaves the admissible mathematical manifold, while echo suggests information returned or reiterated through recursion. Let $T_{\mathrm{adm}}\subseteq\mathrm{TimeManifold}$ denote the supplied set of admitted temporal inputs. For each $t\in T_{\mathrm{adm}}$, (10.249) gives $\mathrm{OrgMap}(t)\in\mathrm{QFieldInput}$. The direct image therefore satisfies

$$\{\mathrm{OrgMap}(t)\mid t\in T_{\mathrm{adm}}\}\subseteq\mathrm{QFieldInput}. \tag{10.255}$$

Equation (10.255) follows from the declared domain and codomain of the source map. It makes no membership assertion about the comparison family of Figure 10.85. Iteration needs a rule returning admissible inputs for the next step. The type of a single step implies no stability under iteration.

## 10.180 Existence and choice of a field input {#section-10-180}

The historical handoff record distinguishes the following tests.

$$\mathrm{HandoffReqs}_{47}=
\{\operatorname{Dom}\,\mathrm{ShellToQ},
\operatorname{Cod}\,\mathrm{ShellToQ},
\mathrm{PassAdm},\mathrm{Bundle\,Assembly},
\mathrm{Inheritance\,Compatibility},\mathrm{PassUnique},\mathrm{PassProof}\}. \tag{10.256}$$

PassUnique tests uniqueness. If two admissible rules agree on every input, they define the same map. On a quotient, equality of the output classes on every input gives uniqueness only there.

The definition of $\mathrm{QuantumPass}$ determines the required output data. It does not select a rule that evaluates them.

## 10.181 Consequences and domain {#section-10-181}

Equation (10.243) specifies a field input. Equation (10.251) gives the type against which an assignment from shell data can be checked.

The models below distinguish a shell, its representations and what a selected observer can recover from them.

## 10.182 One object, several scoped models {#section-10-182}

ShellModels lists horizon, closure, ER, fluid, gravity and quantum descriptions of the Time Shell without identifying them.

The recovered Time Shell corpus does not reduce to one diagram. It contains a Planck-horizon interface model, a persistence-closure emergence construction, boundary and bubble analogies, ER-foam and persistent-knot realizations, historical phase-field and superfluid or vortex representations, a gravity-projection path, and a quantum-field handoff construction. Their scope relation is

$$\mathrm{ShellModels}=
\{\mathfrak{M}_{\mathrm{horizon}},\mathfrak{M}_{\mathrm{closure}},
\mathfrak{M}_{\mathrm{ER}},\mathfrak{M}_{\mathrm{fluid}},
\mathfrak{M}_{\mathrm{gravity}},\mathfrak{M}_{Q}\}. \tag{10.257}$$

The set is a model register, not a claim that all members are equivalent. Historical versions and current candidates remain distinct until a typed correspondence is recovered.

## 10.183 Mathematical authority {#section-10-183}

The operative equations and their derivations govern the construction on their stated domains. An inherited formulation is not retained as a simultaneous law when it has been superseded. The optional shell comparisons supply no additional premise to the spin-two and action-derived scalar-sector results.

## 10.184 The broader identity and the localized realization {#section-10-184}

The operative Genesis ruling describes the Time Shell as the Planck-horizon boundary and translation domain through which upstream Planck-Landscape organization becomes readable as quantum fields, locality, orientation, field intensity, and spacetime geometry. The identity guardrail is

$$\text{Time Shell}\neq
\mathrm{one\ persistent\ ER\!-\!foam\ knot}. \tag{10.258}$$

Equation (10.258) is an adopted definition. A narrower candidate relation is retained:

$$\mathrm{persistent\ ER\!-\!foam\ knot}
\longrightarrow
\mathrm{localized\ Time\ Shell\ realization}. \tag{10.259}$$

Equation (10.259) is a candidate formulation. It must not be promoted into whole-object identity.

## 10.185 Persistence-closure model {#section-10-185}

The historical formula retains C as the label for the proposed chirality input ChirFactor. No specific product law is used here.

$$\mathrm{CloseState}_c=\mathrm{HistClose}\!\left(\sum_{d=0}^{D}\mathrm{CloseRes}_d\mathrm{CloseBand}_d\mathrm{CloseOcc}_d\right),\qquad
\mathrm{ClosureShell}_s=\mathrm{CloseState}_c\otimes C. \tag{10.260}$$

The Genesis notation ruling separates the roles

$$G_{\mathrm{org}}\xrightarrow{\ \mathrm{HistClose}\ }\mathrm{CloseState}_c
\xrightarrow{\ \otimes \mathrm{ChirFactor}\ }\mathrm{ClosureShell}_s,\qquad \mathrm{HistClose}\neq \mathrm{CloseState}_c. \tag{10.261}$$

Equation (10.261) is an adopted notation convention. $G_{\mathrm{org}}$ is curator notation; historical $P$, $\mathcal{P}$, $\mathrm{HistClose}$, and $\mathrm{CloseState}_c$ remain distinct.

## 10.186 The T5 transition {#section-10-186}

The recovered visual and text-native evidence supports a candidate regime transition. T0-T4 remain chirality-dominant without self-sustaining persistence closure; T5 marks the persistence transition; the downstream regime carries stable inheritance and localized ordering. The status-normalized sequence is

$$\mathrm{T0\!-\!T4}\longrightarrow
\mathrm{T5\ closure}\longrightarrow
\mathrm{persistent\ downstream\ regime}. \tag{10.262}$$

Matter admissibility, Time-Shell admissibility, localization and the inheritance connection require fully typed predicates and their necessity or sufficiency arguments; the regime sequence alone does not supply them.

This is the historical ladder retained in Chapter 10. The current selected mass formulation separately admits T4 locking and T5 formation with a retained core. The historical T4 label is not allowed to override that current construction; an equivalence of the two regime schemes has not been established.

## 10.187 Bubble and boundary analogies {#section-10-187}

The bubble analogy separates interior, boundary, and exterior. The boundary can encode or translate organization from an upstream interior into a readable exterior description:

$$\mathrm{interior\ organization}
\longrightarrow
\mathrm{boundary\ encoding}
\longrightarrow
\mathrm{exterior\ readability}. \tag{10.263}$$

Equation (10.263) is a visual analogy and a proposed formulation. It is useful for distinguishing bulk data from horizon data, but it is not an identity theorem, a proof of holography, or a derivation of physical spacetime.

## 10.188 Exact horizon evidence {#section-10-188}

The horizon model has exact source mathematics,

$$\mathrm{HorPhase}(y)=\tau(x(y)),\qquad
\{\tau,\chi,W\}_{\mathrm{bulk}}
\longleftrightarrow
\{\mathrm{HorPhase},\mathrm{HorChir},W^{(\mathcal{H})}\}_{\mathrm{horizon}}. \tag{10.264}$$

It defines restriction and states a bulk-horizon correspondence. It does not establish a typed identity between a Planck Horizon and the Time Shell.

## 10.189 Gravity projection model {#section-10-189}

In the gravity sequence (12.11), a continuity perturbation links the gravitational mode to the Time-Shell projection. The sequence records dependencies drawn from several sources. The projection and metric steps have the exact forms

$$\mathrm{MetricProj}_T(\delta C)=h_{\mu\nu},\qquad
g_{\mu\nu}=\bar g_{\mu\nu}+h_{\mu\nu}. \tag{10.265}$$

Equation (10.265) holds with original proof boundaries retained.

The current native feedback/readout, finite smooth packet translation and gravitational mode-image inverse are derived in the chapters "Translation into Conventional Mathematics" and "Projection and Intertwining Requirements". These are source-scoped mathematical constructions beyond the old graph route. They retain the independent source tensor and the native spin-2 sector while leaving universal microscopic and quantum-field-interface questions separately qualified.

## 10.190 Four historical translation signatures {#section-10-190}

A later semantic-recovery source states four translations:

$$\mathrm{phase}\to\mathrm{space},\quad
\mathrm{recursion}\to\mathrm{locality},\quad
\mathrm{chirality}\to\mathrm{orientation},\quad
\mathrm{basin}\to\mathrm{field\ intensity}. \tag{10.266}$$

The four labels in (10.266) describe separate comparisons. For example, an orientation readout needs a reference convention and an action, as in Figure 10.74. An intensity readout would instead need a normalized field assignment. Specifying either rule neither chooses the other nor makes them composable.

## 10.191 Descent and comparison with a prescribed evolution {#section-10-191}

Take a surjective projection on a forward-invariant domain. By (12.10a,b), the projected update defines a unique evolution on the output precisely when it agrees on each fiber. Indeed, evaluate the projected update on any preimage. Fiber constancy makes this independent of choice, and every descended map must take that value. To identify it with an independently specified evolution, test the equality on every admitted state.

$$\mathrm{BridgeProj}\,\mathrm{OrgEvol}=\mathrm{QuantumEvol}\,\mathrm{BridgeProj}
. \tag{10.267}$$

For example, let the three states project in order to zero, zero and one. Of the 27 updates, 15 descend. The first two images can both project to zero in four ways or both to one in one way, and the third image has three choices. Swapping the second and third states fails the test on the first fiber. The identity descends but disagrees with a prescribed bit flip. Applying this test to the quantum handoff presupposes an assignment from the admitted shell data to $\mathrm{QuantumPass}$. The object $\mathrm{QuantumPass}$, the boundary projection, the quotient manifold and the invariant residue are specified exactly. Their specification alone evaluates neither composite.

## 10.192 Recursive ordering and local state {#section-10-192}

The separate historical ordering proposal has the signature

$$\mathcal{O}_{\mathrm{rec}}:
\mathcal{S}_{\mathrm{local}}\to\mathcal{S}_{\mathrm{ordered}}. \tag{10.268}$$

An application would have to specify both carriers, the order, its assignment and any stability criterion. The T5 inference in §10.117 uses the given history and requires no ordering from this signature.

## 10.193 Collapse gradients and recursive echoes {#section-10-193}

These titles suggest stability, return, and inheritance questions, but their evidence boundary is

$$\mathrm{assigned\ thematic\ construction}
\not\Rightarrow
\mathrm{Time\ Shell\ mechanism}. \tag{10.269}$$

No unsupported universe-lineage or recursive-echo claim is imported into the operative Time Shell model.

## 10.194 Domain and compatibility conditions {#section-10-194}

The admitted locked core and its history give the restricted formation result. Localization uses the stated admissibility and identity witnesses. An assignment to field data is tested by (10.251) and evolution by (10.267), independently. A well-defined record can fail the latter test, as the bit flip shows.
