# Chapter 10 --- The Transduction Framework {#chapter-10}

The physical constructions in the preceding parts require more than a list of shared names. They require source and target domains, actual maps, preserved structure, admitted histories and explicit failure conditions. This part develops the native Genesis framework and its supporting mathematics in that order. The complete source editions of Genesis, Astraeus and Vera are incorporated as the mathematical corpus in the complete mathematical corpus, with source-local identifiers and statement anchors. Their definitions, proofs and exceptions remain mathematical content; their source-version status labels do not automatically establish a physical claim. Current COMPLETE GR/QMO governs the gravitational constructions.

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

An observational congruence $K_R$ and quotient $q_R$ determine readout when a realization exists: $\operatorname{Read}_R=\operatorname{Realize}_R\circ q_R$. Resolutions need not form a total order.

P10: Scope.

$\operatorname{Denote}(s,c)=x_c$ is context-indexed. The same glyph in distinct contexts does not establish equality of its denotations.

P11: Aspect.

The distinct labels $\{\mathrm{ma},\mathrm{ru},
\mathrm{ta},\mathrm{nai}\}$ record potential, ongoing, completed and failed/absent aspects. No primitive total time order or lattice operation on these labels is assumed.

The source minimality test is local: removing a primitive must prevent an intended distinction from being expressed without stronger assumptions. Admission by this test is not proof that every mathematical model needs these exact primitives, or that nature realizes them.

## 10.2 The complete relation and realization vocabulary {#section-10-2}

The following preserves all 35 source definition roles. Every displayed record is meaningful only where its entries are typed in the active scope. The mathematical operation is distinct from an English gloss.

D1--D3: Roots and compounds.

A root $\rho\in\mathrm{Root}$ has a partial contextual role $\operatorname{Role}(\rho,c)$. Its family $\operatorname{Fam}(\rho)\subseteq\mathrm{Root/Word}$ records ancestry, not identity. A structural compound is an ordered word $\operatorname{Compound}(\rho_1,\ldots,\rho_n)$, $n\in\{2,3\}$, retaining its boundaries and root order.

D4--D5: Phrase and relation.

A phrase $p=(u_1,\ldots,u_k;r,a,c)$ retains role, aspect and context. The central relation record is

$$g=(x@b_s,r,y@b_t;c,a,R,h,p,\sigma), \tag{10.1}$$

with addressed endpoints, scope, aspect, Resolution, history, provenance and status. The local provenance slot $p$ is distinct from the phrase tuple just named.

D6--D8: Signature, instance and composition.

$\operatorname{Sig}(\omega,c)=(A,B,\mathrm{Hyp},\mathrm{Status})$ permits $\omega_c:A\rightharpoonup B$ only where its hypotheses pass. An instance $(\omega,x,y,c,a,h,w)$ retains its witness $w$. $g_2\circ_Gg_1$ exists only under $\operatorname{AdmComp}(g_2,g_1)$, not from endpoint labels alone.

D9--D10: Path and history.

A finite path $\gamma=g_n\cdots g_1$ has source $s(g_1)$ and target $t(g_n)$. Its retained history is the ordered word $[g_1,\ldots,g_n]$ before any declared history quotient.

D11--D12: Two identities.

$x\equiv_Fy$ means a model-authorized witness chain closes. $x\equiv_Ry$ means $q_R(x)=q_R(y)$. The latter equality need not imply the former.

D13--D15: Reference, possession and quality.

The reference classification $\operatorname{Dem}_{S,L}(x)$ has labels KA, SA, A and DO relative to speaker and listener boundaries, and may be set-valued under ambiguous geometry. $\operatorname{Poss}(x,y):=\mathrm{DA}(y,B_x)$ is boundary inclusion at the language layer. $\operatorname{Qual}(x,q)$ records a typed relation, not $x=q$.

D16--D18: Resolution and Bandwidth.

$q_R:X\to X/K_R$ realizes the Resolution congruence. A declared $\operatorname{Realize}_R$ gives the two-stage readout. An available transformation family or algebra $\mathcal A_B$ supplies Bandwidth admissibility. Availability is not observational equivalence.

D19--D21: Persistence and closure.

$W_\gamma=\iota_n\cdots\iota_1$ is the retained identity-witness chain. $\operatorname{Persist}(x,\gamma)$ holds when it remains valid under the stated invariants. A partial $\operatorname{Close}_c:X\rightharpoonup Y$ changes aspect only by an admitted transition rule.

D22--D24: Realization and descent.

A witness $\eta_\Lambda:X\Rightarrow Y$ records preserved and lost structure, scope and authority. A realization is the pair $\Lambda=(f,\eta_f):X\rightharpoonup Y$. A descent witness $\delta_f$ certifies quotient factorization or the appropriate associated-bundle equivariance.

D25--D26: Transport and defect.

$\eta_T:\Lambda\circ T_X\Rightarrow T_Y\circ\Lambda$ declares whether the comparison is equality, an isomorphism or another admitted equivalence. Otherwise the defect is

$$\operatorname{Def}_{\Lambda,T}(x)
 =\operatorname{Cmp}(\Lambda T_Xx,T_Y\Lambda x) \tag{10.2}$$

in an explicitly supplied comparison structure.

D27--D28: Gluing.

A finite diagram $(V,E,\{I_e\},\{W_e\})$ retains its boundary interfaces and witnesses. Its history-decorated colimit $(Q_G,W_G,h,\operatorname{Inv}_G,R,B,\ldots)$ retains carrier, seam and history separately; the ellipsis permits only declared supplementary data.

D29--D30: Layer and failure records.

The partial layer witness $\tau_{L_i\to L_j}$ distinguishes syntax, semantics, mathematics and physical interpretation. A no-go record $(\mathrm{claim},\mathrm{hypotheses},\mathrm{witness},\mathrm{status},
\mathrm{rollback})$ retains the failed claim and its reason.

D31--D34: Systems and models.

$\mathfrak G=(\mathrm{Occ},\mathrm{Rel},\mathrm{Comp},\mathrm{Hist},
\mathrm{Res},\mathrm{Scope},\mathrm{Asp},\mathrm{Inv})$ collects a scoped system. A partial-category presentation requires identities and associative composition on its admitted domain. A double presentation $\mathfrak D_G=(\mathrm{Obj},H,V,\mathrm{Sq})$ distinguishes horizontal relation arrows, vertical histories and square witnesses; it is a model, not Genesis by definition. Semantic denotation $[\![\cdot]\!]_c:\mathrm{Expr}_c\rightharpoonup\mathcal M_c$ need not be globally unique.

D35: Source-derived structure.

Claiming $\operatorname{SourceDerived}(P,Y)$ requires an explicit realization chain carrying the information needed to establish $P$. Target-specific structure cannot be attributed to the source merely by inserting it in the target representation.

## 10.3 The nineteen source axioms {#section-10-3}

These are assumptions of the supplied formalization, not observations of nature. A0 admits the Prime structural seed. A1 distinguishes addresses while allowing shared identity. A2 requires typed endpoints and scope for relationships. A3 forbids identifying cross-scope denotations from their surface glyph alone. A4 requires an explicit identity rule or witness. A5 interprets possession first as boundary occupancy. A6 preserves distinct aspects absent an explicit transition. A7 preserves ordered root ancestry through normalization. A8 requires a contextual operator signature before a glyph acts mathematically. A9 admits composition only after endpoint, scope, status and witness compatibility close.

A10 retains history in a history-sensitive construction until a declared history equivalence identifies it. A11 permits readout to merge distinctions but forbids crediting it with source distinctions not in the source or an explicitly declared realization input. A12 permits reduced Bandwidth to remove available transformations without rewriting history or creating transformations. A13 separates syntactic, semantic, mathematical, physical and empirical layers. A14 requires representative independence or the appropriate equivariant descent. A15 requires a gluing interface and witness beyond the carrier quotient. A16 retains parents, operations, scope, status and source receipts. A17 requires an actual transport comparison; an approximate claim needs a comparison and tolerance. A18 prohibits attributing target structure to a source unless the source and declared realization witness determine it up to the specified equivalence. A proposed application must identify which of these assumptions it actually satisfies.

## 10.4 The twenty-two source lemmas with their arguments {#section-10-4}

**Lemma.**

Equal printed symbols do not identify denotations in unrelated scopes.

**Proof.**

A3 explicitly withholds that inference, while A4 requires an identity witness. Without the witness the identification is not admitted. ◻

**Lemma.**

Admitted $g_1:A\to B$ and $g_2:B\to C$ with $\operatorname{AdmComp}(g_2,g_1)$ compose as $A\to C$.

**Proof.**

A2 supplies endpoint types. A9 checks the additional scope, aspect and witness compatibility at the common boundary. The composite retains the source of $g_1$ and target of $g_2$ on that admitted domain. ◻

**Lemma.**

Reachability alone proves neither identity, causation nor realization.

**Proof.**

A graph path only lists relationships. A2, A4, A9 and A13 require distinct typed rules for each stronger conclusion. The list supplies none of them. ◻

**Lemma.**

An English "is" in a gloss is not a mathematical identity rule.

**Proof.**

D15 records a quality as a relation. Other glosses may record inheritance, closure or persistence. A4 separately requires identity evidence, so the gloss cannot replace it. ◻

**Lemma.**

The language-level possession phrase first records $\mathrm{DA}(y,B_x)$.

**Proof.**

This is A5 and D14. An ownership interpretation is a further semantic realization and needs its A13 layer witness. ◻

**Lemma.**

The four source aspects cannot be silently interchanged.

**Proof.**

A6 distinguishes their labels until an admitted transition rule applies. No such transition is a consequence of a shared carrier or phrase. ◻

**Lemma.**

Common root-family membership does not identify its members.

**Proof.**

D2 defines ancestry membership; A4 independently demands identity evidence. Membership does not discharge that requirement. ◻

**Lemma.**

A noninjective readout merges some formally distinct presentations; the underlying formal distinction may remain retained.

**Proof.**

Noninjectivity gives $x\ne y$ with $q_R(x)=q_R(y)$. D12 makes these observationally identical at $R$. The original carrier still contains both presentations; taking a quotient does not retrospectively remove them from that carrier. A11 records this separation of source and readout. ◻

**Lemma.**

A formal feature can be unreadable, and a readable state can lack an available new transformation.

**Proof.**

The first possibility is the noninjective quotient of G-L8. The second is a restriction of $\mathcal A_B$ leaving $q_R$ fixed. A11 constrains distinctions and A12 constrains availability; neither identifies the two. ◻

**Lemma.**

Equal endpoints need not identify histories. Admitted history words concatenate associatively at compatible seams.

**Proof.**

D10 and A10 retain the ordered word unless a history quotient is declared. For example, two different admitted loops can share source and target without sharing their word. For words $h_1,h_2,h_3$, both parenthesizations of concatenation contain the same ordered entries. A9 is still needed at each seam; this proves word associativity only where those seams close. ◻

**Lemma.**

A composable identity-witness chain preserves the stated formal identity.

**Proof.**

D19 supplies each witness. Their model-authorized compositions give an endpoint witness preserving the declared invariants. D20 is precisely the corresponding persistence predicate. No composition rule is inferred for a witness type that has not supplied one. ◻

**Lemma.**

For $q:X\to X/{\sim}$, a unique $\bar f$ with $f=\bar f\circ q$ exists exactly when $f$ is constant on equivalence classes.

**Proof.**

Factorization forces equality of $f$ on a fiber. Conversely define $\bar f([x])=f(x)$. Class constancy makes it well defined; surjectivity of $q$ forces uniqueness. This is set-level descent. Additional smooth, continuous or measurable structures require their own descent hypotheses. ◻

**Lemma.**

For symmetry quotients, target covariance can replace literal equality when the target is the declared associated object.

**Proof.**

For example let a group act on a source $X$ and target $V$, with $f(gx)=g f(x)$. The pair $(x,f(x))$ changes to $(gx,gf(x))$, which is the same diagonal-orbit class in $(X\times V)/G$. Thus it defines a class over $[x]$ whenever that associated construction has the required bundle or quotient structure. It need not define a literal $V$-valued function on $X/G$. This is the target-equivalence distinction of A14. ◻

**Lemma.**

Well-formed language alone supplies no mathematical operator.

**Proof.**

A13 requires a layer witness; A8 separately requires a signature. Grammatical success supplies neither its domain nor its mathematical laws. ◻

**Lemma.**

A compatible finite gluing diagram can have a unique colimit carrier up to canonical isomorphism while retaining different seam witnesses and execution histories.

**Proof.**

Two colimits of the same diagram receive unique comparison maps by their universal properties. The composites are identity because they agree on every diagram leg, proving canonical isomorphism. Neither universal property identifies external seam/provenance records or the ordered construction words. A15 stores those separately and A10 retains them. The Fusion source establishes the admitted diagrams for which the carrier colimits exist; existence is not inferred for arbitrary ambient categories from this uniqueness argument. ◻

**Lemma.**

A demonstrative label may change while formal identity is preserved.

**Proof.**

D13 indexes the classification by speaker/listener boundaries. Changing that context changes its value without modifying an independent A4 identity witness. Label constancy is therefore not an identity invariant unless the model separately requires it. ◻

**Lemma.**

A failed branch remains an addressed mathematical record.

**Proof.**

A6 retains its failed aspect; A16 retains parents and provenance. Erasing the record would violate these retained fields rather than resolve the failed claim. ◻

**Lemma.**

A successful realization need not exhaust whole-object identity.

**Proof.**

A4 distinguishes identity from representation, and A13 establishes only the layer justified by the witness. Neither assumption asserts an injective and surjective whole-object map. A projection retaining only one component already illustrates the missing inverse information. ◻

**Lemma.**

A target requiring distinctions undetermined by the source and declared witness cannot be certified as source-derived by this framework.

**Proof.**

A11 does not authorize readout to create the required source information; A18 does not authorize attribution of inserted target structure to the source. Without an additional declared input the required certification therefore lacks its premise. ◻

## 10.5 The thirteen Genesis realization theorems {#section-10-5}

**Theorem.**

An expression enters the mathematical layer only after parsing, typing, scope, provenance, status and required operator signatures close.

**Proof.**

A2, A3, A6, A8 and A16 specify the individual records. A13 blocks promotion if a required layer witness is absent. When these obligations pass, D5 supplies a relation record admitted for evaluation by its specified semantic model. This is admissibility, not a guarantee of a unique conventional realization or of empirical truth. ◻

**Theorem.**

An admitted assertion can be represented by typed relations between addressed occurrences without an untyped universal copula.

**Proof.**

D5 retains endpoints, role, boundary, aspect and scope. G-L4 prevents a gloss from forcing equality. Where identity is intended, A4 supplies its specific witness as that relation's evidence. ◻

**Theorem.**

A composable invariant-preserving witness chain carries formal identity through changes of address, representation or readout.

**Proof.**

G-L13 composes to an endpoint witness. P3 and P9 distinguish address and Resolution from identity. A10 retains the actual path; changing its presentation does not invalidate a witness whose stated invariants hold. ◻

**Theorem.**

A readout cannot establish a source-derived distinction absent from both the source and the declared realization structure.

**Proof.**

G-L8--L9 permit merging distinctions while retaining them upstream. They do not create new determining data. A11 and A18, applied as in G-L22, require any additional target distinction to have a declared source or realization input. Otherwise the source-derived claim fails. ◻

**Theorem.**

A quotient-level realization requires class constancy or the proper equivariant descent. Once supplied, representatives of one class have equal quotient images or images equivalent in the specified target sense.

**Proof.**

G-L14 proves necessary and sufficient ordinary factorization. G-L15 constructs the associated target class in the equivariant case. A14 requires the appropriate one. Representatives of the same quotient point then evaluate the same descended object by its definition. A failure of either criterion leaves a representative-dependent construction. ◻

**Theorem.**

Structural confluence can coexist with distinct retained histories.

**Proof.**

G-L17--L18 give the canonical carrier isomorphism for a fixed admitted Fusion diagram, while A10 keeps distinct words unless a history equivalence identifies them. The full decorated record therefore retains more than the common carrier. ◻

**Theorem.**

The supplied finite compatible Fusion colimit construction is a lawful Genesis gluing model on the intersection of their admitted domains.

**Proof.**

The Fusion construction supplies carrier existence and its seam/history record. A9 checks typing, scope and status; A15 requires the separate interface witness. Retaining both sets of conditions gives a Genesis instance. This argument does not extend Fusion to a universal operation on all Genesis carriers. ◻

**Theorem.**

A realization's transport compatibility is exactly the equality, equivalence or measured defect supplied by its witness.

**Proof.**

Compare $\Lambda T_X$ and $T_Y\Lambda$ on their common domain. D25 records the permitted comparison; D26 records a nonzero defect where it exists. A17 prohibits replacing an unresolved or approximate comparison by exact commutation. ◻

**Theorem.**

A chain of realizations composes on the domain where adjacent typing, scope, history, status, descent and required Bandwidth conditions close.

**Proof.**

G-L2 supplies each typed seam. A12 can remove operational availability; A14 can prevent quotient descent; A17 can leave a required transport comparison unresolved. Intersecting the admitted domains preserves all these requirements and supplies the composite there. A merely drawn chain does not establish that this intersection is nonempty. ◻

**Theorem.**

If a property needs structural distinctions absent from both the source and any declared non-source input, it is not certified as emergent from that source.

**Proof.**

Suppose such certification were supplied. Its proof would have to obtain those distinctions, contradicting A11's readout restriction and A18's source-attribution rule. The missing input must instead be declared or the claim left open. This is a proof-accounting theorem under the framework's assumptions, not a prohibition on defining new models. ◻

**Theorem.**

A subsystem with horizontal and vertical categories, identity cells, square compositions and their interchange law admits a double-category presentation.

**Proof.**

Use the specified objects and horizontal/vertical arrows; use the declared comparison squares as cells. The given source/target, unit, associativity and interchange laws are exactly the required double composition laws. Thus these data form that presentation. If the laws have not been supplied, D33 remains a proposed model, not a theorem that all Genesis is a double category. ◻

**Theorem.**

Prime occurrence cells with admitted orientation, recursive expansion and quotient identification can encode finite directed multigraph dependency skeletons.

**Proof.**

For each edge create its boundary-separated source and target occurrences. Orient the admitted dependency and retain its edge tag. Identify endpoint occurrences belonging to the same declared vertex; retain isolated vertex occurrences where needed. The quotient has exactly the selected finite vertices and tagged arrows, including parallel arrows and loops when admitted. Additional semantic roles, composition and physical interpretation remain separate requirements. This is the supplied Prime dependency realization, not creation of ontology by a numerical interpretation of zero. ◻

## 10.6 Authority and reusable mathematical scope {#section-10-6}

The above reconstructs all P0--P11, D1--D35, A0--A18, L1--L22 and T1--T13 of the supplied Genesis formal core. Source identifiers are local to that core: its L14 quotient theorem is not a missing L14 in the distinct QFT handoff source. No theorem is supplied across packages merely by matching its number. Complete motivation, source anchors, nonclaims, supporting counterexamples and exact text are retained in the integrated Genesis edition in the complete mathematical corpus. The continuation develops the actual supporting Resolution, Fusion, Holonomy, Identity and Bandwidth constructions rather than inferring them from this dependency list.

## 10.7 Current Genesis geometry and its realization boundary {#section-10-7}

The current mathematics-only Genesis manuscript's source Chapters 39--56 give additional definitions beyond the earlier formal core. They are reconstructed here at their stated abstract scope. The source's assumption that Energy is universal remains an assumption; it does not identify all energy quantities, impose one unit system, or derive a physical field.

## 10.8 The ordered Cradle and domain-relative existence {#section-10-8}

The roles are Prime Zero $0:=\mathrm{DNE}$, the ordered boundary glyph $|$, and the Cradle $\mathfrak C=0|0$. Prime Zero is the non-existence role in this definition, not an equation replacing all numerical zeros. The two sides have different addresses; reversal $A|B\mapsto B|A$ is not identity unless the admitted symmetry says so. The chirality seed is the minimal ordered orientation under address-preserving recursive self-inheritance. This is the construction used in the chirality-fabric discussion, before any physical helicity or spin representation is selected.

For a bounded closed recursive/fractal domain $D$, the source writes $\operatorname{Ex}_D(x)$ for the existence status admitted by its boundary, occupancy, inheritance, persistence and witness structure. No binary codomain is imposed. Different domain structures can admit different statuses for the same abstract candidate. In particular an unconstructed domain gives an undefined question, not the answer DNE. Theorem40.3 is this scope requirement: an unqualified existence statement omits the domain data on which its predicate depends.

## 10.9 Rainbow basins, carrier readouts and reversible orientation {#section-10-9}

Definition41.1 assigns the native structural rainbow the spiral symbol whose exact character is U+1F300. Its source glyph is retained in the complete source edition. The six visible basin addresses have order $R\to O\to Y\to G\to B\to V$. They are structural accessibility addresses, not six specified photon energies and not necessarily the entire carrier. A later physical realization must supply its own map.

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

## 10.10 Witnessed identity and recoverable self-return {#section-10-10}

The witnessed object is

$$\begin{equation}
 X^w=(X,H_X,W_X,I_X),
\end{equation} \tag{10.5}$$

with ordered History, recovery/provenance witness and identity contract. If a quotient $Q$ is noninjective, distinct histories can have equal readout. This follows directly from the definition of noninjectivity. Required provenance must therefore remain in the witness or be declared lost; it is not recovered merely by retaining the last state.

Genesis, native §45's native persistence under admitted change $r:x\to y$ means there exists an admitted recovery path $h:y\to x'$ with $x'\sim_I x$ and required provenance intact. It is recoverability, not coordinate immobility. A recovery-saturated domain makes every internal change required by its closure contract recoverable to the relevant class. This use of persistence is explicitly separated from Book4's stronger every-prefix persistence: the source uses different predicates, and their names do not prove equivalence.

Under Bandwidth $B$, let $\operatorname{Gen}_B(x)$ be the structurally admissible generators currently available at $x$. Recovery is directed reachability of the target identity class in this restricted graph. For a finite graph, begin at $S_0=\{y\}$ and define

$$\begin{equation}
 S_{n+1}=S_n\cup\{v:\exists u\in S_n,\ u\to v
                                      \text{ is available under }B\}.
\end{equation} \tag{10.6}$$

Induction shows $S_n$ contains exactly the vertices reachable in at most $n$ steps. Each strict enlargement adds a vertex, so the process stabilizes after finitely many enlargements and its intersection with $[x]_I$ decides this finite reachability question. The proof does not decide arbitrary infinite graphs or supply an identity oracle. Restricting edges can remove reachability but cannot add a path; expanding within the admitted grammar may restore one. Capacity is a filter, not an undisclosed preference among surviving paths.

The domain-restricted Rainbow Road is $\mathsf{RR}_{D,B}=\operatorname{Path}(\operatorname{Gen}_D(B))$. Its payload semantics are independent of its path typing. A route $a_n\cdots a_1$ retains $H(\gamma)=(a_1,\ldots,a_n)$ even if another word has the same endpoint. Different downstream physical or computational payloads can use that transport mathematics only with their actual representations; payload independence is not automatic physical equivalence.

## 10.11 Resolution depth, tori and finite invariants {#section-10-11}

Genesis, native §48 records a recursive Resolution-relation network $G_R^{(d)}=(V_R,E_R,\rho_d,H_d)$. Its edges carry distinguishability and ordered-update data. A pure refinement changes readout with the underlying relational state fixed, so it does not move that state. A finer equivalence can distinguish previously merged states by the quotient proof in Section 10.16. Distinguishing two possible lifts does not select one. Consequently Resolution depth is neither relational distance nor an event-selection law.

Two cyclic readout coordinates give $T^2=S^1_A\times S^1_B$. Six coarse sectors on each factor give $36$ ordered cells by the product rule for finite sets. Returning to one angular coordinate permits different winding histories; even the winding pair $(m,n)\in\mathbb Z^2$ does not retain a full route word. A path with a forward/backward excursion and the constant path have equal winding, while their recorded words differ before a chosen equivalence removes the excursion. The source does not identify this torus with a physical projection fiber.

If $q:H\to F$ maps more than $|F|$ distinguishable histories to a finite set, two have the same image: an injective assignment would require at least $|H|$ image elements. This proves Theorem50.1 and its corollary for finite residues, finite symmetry values and finite holonomy records. An infinite invariant may also lose information, but that conclusion requires its own analysis; the finite-cardinality proof is not silently extended.

## 10.12 Projection, lift selection and completion gates {#section-10-12}

For a declared projection profile $\Pi:X\rightsquigarrow Y$, a readable seed $y$ has compatible preimage family $\Pi^{-1}(y)$. When the profile is a relation this is its inverse image relation, not an inverse function. Under the stated Resolution, capacity and History constraints,

$$\begin{equation}
 \mathsf{AdmLift}_R(y)\subseteq\Pi^{-1}(y).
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

## 10.14 Bandwidth, Resolution and witnessed realization {#section-10-14}

The five Astraeus books distinguish transformation capacity, readable distinction, ordered History and identity witnesses. This chapter develops their algebraic contracts. The source labels BA, RR, RL and UTO are local to those books; they are not new persistent QMO identifiers. The historical name Bandwidth Algebra does not by itself assert a ring, a vector space or a physical frequency interval.

## 10.15 Typed capacity and ordered words {#section-10-15}

Let the admitted organizational states be the objects of a typed path structure. A generator $a:x\to y$ is available only with its declared admissibility witness. The native structure of Astraeus Book2 is

$$\begin{equation}
 \mathcal A_B=\operatorname{Cl}_{\rm comp}
       (\operatorname{Gen}(B)\cup\{1_x\}).
\end{equation} \tag{10.9}$$

Here closure uses typed admissible composition and identities. A word $c=a_n\cdots a_1:x\to y$ exists only when every consecutive target and source match and its composite is admitted. Associativity is stipulated where the composites exist. If the scope is a category, all composites of matching arrows exist; a more restricted partial structure must state its associativity domain. Neither linear combinations nor subtraction are native consequences of this definition.

The empty word is $1_x$. A word and its evaluated endpoint operator have different types. A quotient relation may identify two evaluated operators while a History record retains both ordered words. Conversely, a History equivalence must be declared before different words can be identified. This separation is the content of BA-D3 and BA-D4 and of the S33 History contract, not an extra conservation law.

**Proposition.**

For a pure inclusion $i:\mathcal A_{B'}\hookrightarrow\mathcal A_B$ preserving types and witnesses, every corridor of $B'$ is a corridor of $B$. A corridor from $x$ to $y$ exists precisely when the admitted structure contains a composable word with these endpoints.

**Proof.**

Each generator and identity of $B'$ has its admitted image in $B$. Preservation of composition sends each finite word to the same typed composite in $B$. This proves the first assertion by induction on word length. The second is the definition of the composition closure: a word gives a corridor; every member of the generated closure is obtained by finitely many such compositions. If additional completion operations are allowed, their new elements require separate corridor definitions. ◻

This gives BA-L1 and BA-T6 without assuming a universal scalar capacity. For two substructures of a fixed typed ambient structure, the intersection is their greatest common substructure. Their join is the admitted composition closure of their union, when that closure exists in the ambient scope. Intersection is contained in each operand; every common substructure is contained in the intersection. Every substructure containing both operands contains their generated closure. These two observations prove the meet and join properties of BA-D7. They do not construct a join between unrelated carriers.

Let $\operatorname{Free}_B(x)$ be the available nonidentity moves at $x$. The saturation definition is

$$\begin{equation}
 \operatorname{Sat}_B(x)\ \Longleftrightarrow\
 \operatorname{Free}_B(x)=\varnothing.
\end{equation} \tag{10.10}$$

The identity may remain available, so saturation does not destroy the state. This proves BA-T3 directly. A modifier $M:\mathcal A_B\to\mathcal A_{B'}$ must be classified as restriction, expansion, redirection or mixed; persistence can remove incompatible generators and stabilize other composites. Without an inclusion and a specified valuation, no inequality between scalar "before" and "after" capacities follows. This is BA-T5.

A scalar valuation $\beta$ is additional data: it vanishes on the declared zero-capacity object, is monotone under pure inclusion and invariant under the declared structural isomorphisms. In a finite scope Book2 offers

$$\begin{equation}
 \beta_R(B,x)=\log\bigl(1+|\rho_R(\operatorname{Free}_B(x))|\bigr).
\end{equation} \tag{10.11}$$

It is a candidate count readout, not the definition of $B$. At fixed compatible readout, inclusion makes the finite image set no smaller and the increasing logarithm proves monotonicity. Different readouts, infinite sets or different meanings of "free" require new hypotheses. The historical scalar $B_d$ can denote a declared $\beta_d(\mathcal A_B,d)$; it cannot silently replace the entire typed operator structure.

## 10.16 Readout congruences and the refinement proofs {#section-10-16}

The S33--S34 contract supplies a composition-preserving readout $\rho_R:\mathcal A_B\to\mathcal A_B^R$. Its kernel is the typed *relation*

$$\begin{equation}
 K_R=\{(a,b):a,b\text{ are comparable and }\rho_R(a)=\rho_R(b)\}.
\end{equation} \tag{10.12}$$

Equality is reflexive, symmetric and transitive, so $K_R$ is an equivalence on each comparable class. If readout respects composition, equal images of composable pairs give equal images of their composites. Thus the relation is a congruence on the stipulated structure. A schematic source expression $a-_{\rm formal}b\in K_R$ is read as $(a,b)\in K_R$; subtraction is not available in the general typed case. This is the scoped interpretation already required by the source, not an added ring.

The quotient has classes $[a]_R$ and product $[b]_R[a]_R=[ba]_R$ on the admitted domain. Congruence makes this product independent of representatives: replacing $a,b$ by equivalent ones leaves the output in the same class. The map $[a]_R\mapsto\rho_R(a)$ is well-defined, injective onto the image and surjective onto that image. This proves the represented quotient description of D61--D62. If the chosen target contains objects outside the image, they are not obtained from the quotient by this argument.

**Theorem.**

Suppose $R_i\preceq R_j$ means that $R_j$ is finer and $K_{R_j}\subseteq K_{R_i}$. Then

$$\begin{equation}
 q_{ji}:\mathcal A_B/K_{R_j}\longrightarrow\mathcal A_B/K_{R_i},
 \qquad q_{ji}([a]_{R_j})=[a]_{R_i}
\end{equation} \tag{10.13}$$

is well-defined and preserves admitted composition. For $R_i\preceq R_j\preceq R_k$, $q_{ji}q_{kj}=q_{ki}$. A distinction visible at $R_i$ remains visible at $R_j$.

**Proof.**

If $[a]_{R_j}=[b]_{R_j}$, then $(a,b)\in K_{R_j}\subseteq K_{R_i}$, so the proposed images are equal. Products descend by the preceding congruence argument. Both sides of the composition identity send $[a]_{R_k}$ to $[a]_{R_i}$. If $[a]_{R_i}\ne[b]_{R_i}$ but their fine classes were equal, applying $q_{ji}$ would make the coarse classes equal, a contradiction. ◻

This proves L31--L32, the algebraic part of T8, RR-T3 and RL-L2. It does not treat nonmonotone sensors as a filtration. Such systems require the source's more general Resolution graph and explicitly supplied maps.

The blind core is also a relation:

$$\begin{equation}
 K_\infty=\operatorname{BlindRel}(B)=\bigcap_R K_R.
\end{equation} \tag{10.14}$$

A pair lies in it exactly when every modeled readout identifies the pair. If $K_\infty$ is the diagonal, the family jointly separates all comparable distinct elements. If it contains a nondiagonal pair, that pair is invisible throughout the modeled family. These statements follow by expanding membership in an intersection; they prove L33 and T9. A single element $h$ is called invisible only relative to a declared comparison element, for example $(h,1_x)\in K_R$ for a loop at $x$. Writing $h\in K_R$ without that comparator would mix an element and a relation. The manuscript keeps this distinction explicit.

For a pair $(a,b)$ define its visibility profile

$$\begin{equation}
 \mathsf{Vis}(a,b)=\{R:[a]_R\ne[b]_R\}.
\end{equation} \tag{10.15}$$

In a filtration it is upward closed by the theorem. It is empty precisely for a blind-core pair. A first visibility Resolution is defined only if the profile has a least element; an infimum alone need not belong to the profile. For example the upper set $\{r\in\mathbb R:r>0\}$ has infimum zero but no first element. This implements RL5--RL7 without silently assuming a discrete or complete Resolution index.

## 10.17 Formal identity, sections and geometric realization {#section-10-17}

A noninjective $\operatorname{Obs}_R$ places different formal identities in one observational class. Refinement can separate those classes without changing the formal identities. Indeed equal coarse images impose only membership in $K_{R_i}$; a pair outside $K_{R_j}$ has unequal fine images. This proves BA-L2, BA-T2, RR-T2, RR-T5 and RL-T2 with the declared domains. Readout of identical formal elements cannot distinguish them because a function has one value at each input. That is RR-T1, not a physical law that observations never involve interactions.

Every quotient in Equation (10.13) points back to the same $\mathcal A_B$. The equality $\rho_{R_i}=q_{ji}\rho_{R_j}$ proves the shared-origin part of BA-T1, S33 BA-T1 and RR-T4. It establishes origin in one formal structure; it does not imply a unique original element. A compatible family

$$\begin{equation}
 s=(s_R)_R,\qquad q_{ji}(s_{R_j})=s_{R_i}
\end{equation} \tag{10.16}$$

is an inverse-system section. A particular element $a$ supplies such a section $s_R=[a]_R$. The converse needs a lifting/completeness hypothesis; compatibility alone is not proof of an original-element witness. If two elements produce the same section, their pair lies in $K_\infty$, so uniqueness requires joint separation. Thus the source's "recoverable formal provenance chain" is retained as a recorded witness requirement, not inferred as a unique preimage from compatibility alone.

The source geometric notation is

$$\begin{equation}
 \mathsf{Geo}_R(B)=\operatorname{Spec}_{\!T}(\mathcal A_B/K_R).
\end{equation} \tag{10.17}$$

S34 explicitly leaves the generalized spectrum species braced. A typed partial operator structure is not automatically a commutative ring, so ordinary affine $\operatorname{Spec}$ cannot be installed by notation. Even after choosing a geometric realization, its variance must be stated: ordinary ring spectra reverse ring homomorphisms. The algebraic coarsening arrows therefore do not by themselves prove identically directed geometry arrows. The Resolution Landscape includes actual realization/transition witnesses when geometric sections are used. The algebraic filtration proofs above remain valid independently of this open geometric implementation.

Changing $R$ with $\mathcal A_B$ fixed changes readout, not the generator closure. Changing $B$ may add an admitted generator while keeping the readout rule fixed. These two independent constructions prove BA-T4 and RR-T6. Neither claims that every physical intervention leaves all other variables fixed. For the candidate valuation in Equation (10.11), a coarser readout can count fewer distinct moves without removing a formal move; this is the explicit reason a count alone cannot diagnose formal capacity loss.

## 10.18 The realization firewall and quotient descent {#section-10-18}

Genesis, native §15 supplies a typed partial realization $\Lambda:X\rightharpoonup Y$ with a witness $\eta_\Lambda$. The witness records source-determined target structure, forgotten structure, the chosen equivalence and any external target inputs. Its domain matters. For an ordinary quotient $q:X\to X/{\sim}$ and a total map $f:X\to Y$, the factorization criterion is

$$\begin{equation}
 f=\bar f\circ q\quad\Longleftrightarrow\quad
 x\sim x'\ \Longrightarrow\ f(x)=f(x').
\end{equation} \tag{10.18}$$

If a factorization exists, equivalent inputs have the same class and therefore the same image. Conversely define $\bar f([x])=f(x)$; constancy makes it well-defined, and surjectivity of $q$ gives uniqueness. For a partial map, first require its domain to be saturated under the chosen equivalence or explicitly restrict the quotient domain. This proof does not identify outputs merely because a diagram was drawn.

For a target with its own admitted equivalence, a class-valued map can descend when equivalent inputs have equivalent outputs; a selected representative-valued map still needs a representative choice or equivariance law. Associated-bundle descent uses equivariance, with the group actions and quotient supplied. It is not literal constancy unless those actions make it so.

Source and target transports require an intertwining witness:

$$\begin{equation}
 \Lambda\circ T_X=T_Y\circ\Lambda
\end{equation} \tag{10.19}$$

on a common admitted domain. Equality, a specified natural isomorphism, gauge equivalence, unitary equivalence and a nonzero defect are different claims. If the equality holds for each compatible step, substitution proves it for a finite composed path. Without it, matching endpoint names cannot provide the missing relation. No complete quantum or gravitational target structure can be declared source-derived simply by placing it in the codomain of $\Lambda$. Each required target distinction must be supported by the source witness; external choices remain explicit.

## 10.19 Unified Transduction Object and its mathematical interface {#section-10-19}

S36 collects the preceding data in the braced tuple

$$\begin{align}
 \mathsf{UTO}=(&X,\mathsf D,\mathsf F,\mathsf{Chi},\mathsf{Adm},
                  \mathcal A_B,\mathsf L_R,\mathsf H,\mathsf I,\notag\\
              &\mathsf{Conn},\mathsf{Hol},\mathsf{Glue},
                  \mathsf{Prov},\mathsf{Trust}).
\end{align} \tag{10.20}$$

$X$ is the formal object/realization class; $\mathsf D$ is dependency structure; $\mathsf F$ assigns state fibers; $\mathsf{Chi}$ and $\mathsf{Adm}$ record organization and admitted lift families; $\mathcal A_B$ and $\mathsf L_R$ provide capacity and readout; $\mathsf H$ and $\mathsf I$ provide ordered histories and identity witnesses; connection, holonomy and gluing carry their actual maps and witnesses; provenance and trust retain derivation, source and circularity status. Naming these fields does not construct their contents.

An address contains a handle, Resolution, Bandwidth, History, optional local domain and classifier scope. The operative view first restricts admitted capacity, then applies the declared readout, then reports the History-conditioned state with its formal-identity pointer. This order is an interface contract; arbitrary restriction and quotient operations are not assumed to commute.

A successful view must retain the formal-object handle, capacity structure, active congruence, History and classifier. Reading such records need not mutate formal identity. Transport instead validates admissibility, executes the permitted lift, appends its path, updates the relevant holonomy record, preserves or explicitly revises the identity-witness status, and retains provenance. An incomplete witness is reported as incomplete rather than manufactured.

UTO-L1--L3 and UTO-T1 are therefore conditional guarantees of an implementation satisfying those contracts. Multiple compatible views have one recorded formal origin even if their observable classes differ. UTO-T2 distinguishes presentation variation, persistence, observational conflation and hidden identity-breaking holonomy only when the required witness and holonomy data exist. A database returning a row is not itself a proof of the row's mathematical claims.

## 10.20 Source boundaries carried into later constructions {#section-10-20}

The full Bandwidth and Resolution results above support the language, History, gluing and transport constructions that follow. They leave separate obligations for a generalized spectrum, geometric arrow variance, inverse-family lifting, global realization, numerical capacity calibration and physical readout. These local qualifications do not erase the proven quotient, refinement, corridor and descent statements. In particular the current native Genesis spin-2 and sector stress-energy constructions are retained at their own source-defined domains; this generic realization chapter neither proves an unrelated universal bridge nor reopens those supplied closures.

## 10.21 History, identity witnesses and transport {#section-10-21}

History is an ordered admissible path, not a clock coordinate and not merely its endpoint. Astraeus Books4 and5 make this distinction load-bearing. Their algebraic connection is separate from the smooth Hermitian connection of the current quantum-field handoff. This chapter retains both structures and the unconstructed interface between them.

## 10.22 Paths, prefixes and persistence {#section-10-22}

Let $X$ be a typed state domain with admitted directed transitions $E_H$. A finite History is

$$\begin{equation}
 h=e_n\cdots e_1:x_0\longrightarrow x_n,
 \qquad h|_k=e_k\cdots e_1.
\end{equation} \tag{10.21}$$

The empty path is $1_x$. Concatenation is defined when endpoint types match. Ordered concatenation is associative, but no inverse transition is assumed. Thus the native path structure is not automatically a groupoid. Replacing an actual word by its endpoint pair loses the ordered sequence.

An identity witness $W_{\rm Id}(x,y;h)$ certifies membership in the same declared formal identity class under a specified invariant contract. Equal names, coordinates or images do not constitute such a witness. Witness transport $T_{\rm Id}(h)$ is distinct from state transport and obeys, on its stipulated domain,

$$\begin{equation}
 T_{\rm Id}(h_2h_1)=T_{\rm Id}(h_2)T_{\rm Id}(h_1).
\end{equation} \tag{10.22}$$

**Theorem.**

If each segment transports a valid identity-preserving witness and that witness class is closed under composition, the full finite path transports an identity-preserving witness.

**Proof.**

The first segment has the property by hypothesis. Composing a certified prefix with the next certified segment remains in the class by closure. Induction proves the property for every prefix and for the full path. EquationEquation (10.22) identifies the resulting transport with the ordered product of the segment transports. ◻

This is Book4's theoremA. It needs the witness closure law; admissible state transitions alone do not prove it.

Endpoint recovery requires a witness from $x_0$ to $x_n$. Strong History persistence requires one for every prefix:

$$\begin{equation}
 \mathsf{Pers}_{\rm Id}(h)=1\ \Longrightarrow\
 \mathsf{Rec}_{\rm Id}(h)=1.
\end{equation} \tag{10.23}$$

The last prefix proves the implication. Its converse is false without extra assumptions: a sequence of identity labels $A,B,A$ has endpoint recovery but fails persistence at its middle prefix when $A\ne B$ under the chosen classifier. The labels illustrate the logic; they are not unprovided physical states. The reported T0--T7--T0 correlation $0.9631099269$ is evidence for the supplied experiment's recovery diagnostic, not exact equality at every intermediate stage and not a universal physical coefficient.

For a Helicon quotient descriptor $\pi_H(x)=H_\alpha$, mode persistence requires $\pi_H(x_k)=H_\alpha$ at each declared stage together with the selected invariant-residue witness. Equality of the terminal descriptor alone again tests recovery only. Presentation changes can preserve formal identity when the global realization class, invariant witnesses and admissible History remain fixed. This is the conditional content of the recovered T4; it does not declare identity independent of every possible change in capacity or History.

## 10.23 Persistence closure and its existence condition {#section-10-23}

Book4 retains the historical display $P_c=\Phi(\sum_dR_dB_dO_d)$ and the phrase "chirality freedom tends to a local minimum" as historical witnesses. Their product, map and limit were not fully typed. Its subsequent algebraic construction instead keeps the depth record

$$\begin{equation}
 \mathsf{OrgState}_D=((R_0,\mathcal A_{B_0},O_0),\ldots,
                         (R_D,\mathcal A_{B_D},O_D)).
\end{equation} \tag{10.24}$$

For an admitted closed regime, $\operatorname{Succ}_B(x)$ lists the available successors. An identity-stable class permits only successors identity-equivalent to the starting state within that regime. The candidate $\operatorname{Cl}_P(x)$ is the least declared witness-closed, identity-stable class containing $x$, *when it exists*.

An ordinary least-closure construction is justified if the family of admitted classes containing $x$ is nonempty and closed under intersection. The intersection then contains $x$, belongs to the family and lies in every other member; this proves minimality. If the source's witness conditions do not survive intersection, this proof cannot be used. Existence is therefore not supplied by naming $\operatorname{Cl}_P$. The identity-stability condition is

$$\begin{equation}
 y\in\operatorname{Succ}_B(x),\quad x\in C
 \quad\Longrightarrow\quad y\sim_{\rm Id}x
\end{equation} \tag{10.25}$$

for successors remaining in the declared regime. The persistent locus collects states with such a closure and a valid persistent witness chain. Its boundary additionally requires a specified topology. This Atlas typing is not asserted to recover the exact historical $\Phi$ or to prove convergence of an unspecified minimization process.

The proposed localization action has type

$$\begin{equation}
 \Lambda_\chi:\mathcal P_{\rm cl}\times\mathcal C_{\rm adm}
                       \rightharpoonup\mathsf{TS}_{\rm loc}.
\end{equation} \tag{10.26}$$

It must preserve the declared invariant residue, realize admitted chirality consistently and have support associated with the selected persistent boundary. Its historical tensor-like glyph is not presumed to be an ordinary tensor product. Current native Mass supplies its specific bounded selector; current gravity supplies its own readable map. Neither makes every instance ofEquation (10.26) exist by analogy.

Book4's conditional Time-Shell persistence theorem follows as follows. Suppose the global realization class is unchanged, identity witnesses survive, chirality transport is identity-preserving or compensated, and $\Lambda_\chi$ respects those witnesses. Applying the last property to each pair of witnessed inputs makes their localized outputs equivalent. Composition of the output witness chain proves one formal localized-shell identity class through the path. This proves theoremC precisely with its four source hypotheses; it does not construct the missing localization action.

Book4's working shell and its addressed occurrence retain different fields:

$$\begin{align}
 \mathsf{TS}&=(\partial\Xi,\Lambda_\chi,\Pi_{\rm TS},
              \operatorname{Read}_R,\operatorname{Ord},\operatorname{Inv}),\notag\\
 \mathsf{TSAddress}&=(\Sigma_p,b,[h]_{\rm Id},\chi,
                       \operatorname{Inv},R,B,O).
\end{align} \tag{10.27}$$

The first record contains the persistent boundary, localization action, projection into a local readable presentation, Resolution readout, History-order labeling and invariant residue. In the second, $b$ lies on that boundary and $[h]_{\rm Id}$ is the relevant identity-through-History class; $\Sigma_p$ retains its source address-field role, whose further type and realization are not inferred from its symbol. Chirality, invariant residue, Resolution, Bandwidth and the ordering field remain separate. These are the Atlas working interface records of Book4, not recovered whole-object identities or a proof that all their maps are instantiated.

## 10.24 Ordering labels and fixed-address refinement {#section-10-24}

For persistent History classes $\mathcal H_P$, a readout supplies $O_R:\mathcal H_P\to\mathsf{Labels}_R$. A displayed clock label is an output, not the underlying path. For a selected label $o_*$, the source defines

$$\begin{equation}
 \mathsf{TS}_{o_*}=\{b\in\partial\Xi:O_R([h_b])=o_*\},
 \qquad D_R(o_*)=\operatorname{Read}_R(\mathsf{TS}_{o_*}).
\end{equation} \tag{10.28}$$

At a common fixed source subset and nested readout congruences, the forgetting map $[b]_{R_2}\mapsto[b]_{R_1}$ is well-defined and surjective: every coarse image has its representative $b$ and hence a fine image. This proves Book4 theoremB. Comparing different label maps additionally requires an explicit common-address identification; the proof does not assume that independently chosen labels select the same subset.

If $\mathcal H_P$ has a consistent partial order and $O_R$ is order-preserving, $h\preceq h'$ implies $O_R(h)\preceq O_R(h')$. Transitivity of the target order makes the readable ordering consistent. This is propositionD, a sufficient labeling condition. It does not derive a clock rate, duration, smooth metric or access to additional physical dimensions. Source labels S3 and S2 name continuity/readout domains; they are not silently read as topological spheres. If a later model independently types components as Time-Space directions, the source candidate $\operatorname{Acc}_R(o_*)$ is the set of those directions not annihilated by the Resolution quotient at that address. This does not identify the established readout domain $D_R(o_*)$ with literal access to extra physical dimensions; the direction realization and its projection are additional requirements.

## 10.25 Admissible lifts and connection selection {#section-10-25}

For a dependency arrow $f:U\to V$ and fibers $F(U),F(V)$, define

$$\begin{equation}
 \mathsf{Adm}_f\subseteq F(U)\times F(V),\qquad
 \mathsf{Lift}_f(x)=\{y:\mathsf{Adm}_f(x,y)\},\qquad
 \mathsf{Lift}_f^B(x)\subseteq\mathsf{Lift}_f(x).
\end{equation} \tag{10.29}$$

Typed admissibility, identity admissibility, compositional closure, gluing compatibility and transition-cocycle coherence are the recovered contracts A0--A4. They do not assert universal lift existence, uniqueness or invertibility. A connection selector

$$\begin{equation}
 \mathsf{Conn}(f,x\mid R,B,h,E,\chi)
\end{equation} \tag{10.30}$$

may select a horizontal lift in the restricted family. The source's selection policy preserves ancestry, transported chirality, invariant residue, typing and contextual admissibility before minimizing unsupported additional structure. This is a constraint order, not an algorithm that guarantees a unique minimizer. Hidden tie-breakers are not allowed.

The outcomes distinguish no lift, unique lift, multiple lifts, type mismatch, admissibility failure, composition failure and unresolved selection. Multiplicity is branching data, not automatically curvature. Once selections are supplied along a path $\gamma=f_n\cdots f_1$, its state transport is the ordered composite on the common domain. Under the declared composition coherence,

$$\begin{equation}
 P^{\mathsf{Conn}}_{\gamma_2\gamma_1}
   =P^{\mathsf{Conn}}_{\gamma_2}P^{\mathsf{Conn}}_{\gamma_1}.
\end{equation} \tag{10.31}$$

Induction on the path length proves HC-T1. If a selected lift becomes unavailable under capacity restriction, the path ceases to be executable in that regime while its already recorded History remains provenance. This proves HC-T4 without deleting the earlier event.

## 10.26 Same-endpoint defects and holonomy {#section-10-26}

For two same-endpoint paths and an admitted initial state, the native comparison is

$$\begin{equation}
 K_{\mathsf{Conn}}(\gamma_1,\gamma_2;x)=
 \mathsf{Def}\bigl(P^{\mathsf{Conn}}_{\gamma_1}x,
                   P^{\mathsf{Conn}}_{\gamma_2}x\bigr).
\end{equation} \tag{10.32}$$

$\mathsf{Def}$ is a declared same-type comparison; its zero notation can mean equality or an explicitly chosen equivalence, not necessarily a real norm. A flat scope has zero defect for every admitted same-endpoint pair. Base endpoint equality alone does not force lifted equality: two maps into the same fiber may take $x$ to different points. That is HC-T2. For a square, compare $P_{hf}x$ with $P_{kg}x$. Inverse transport is unnecessary for this comparison and is not fabricated to close a loop.

If a returned state differs only in a distinction killed by the active readout, then $\operatorname{Read}_R(P_\gamma x)=\operatorname{Read}_R(x)$ even with nontrivial formal return action. This is HC-T3 and the recovered T6. For example a two-point fiber exchanged by a loop and a readout constant on that fiber supplies a finite countermodel to "readable closure implies formal return." It is a logical witness, not a claimed physical loop.

Identity holonomy is instead the returned action on identity-witness data, modulo the declared witness equivalence. A hidden identity-breaking loop has a closed readable endpoint but a witness action not equivalent to identity. The same two-point construction, when the points are distinct identity classes, demonstrates the possible T5 behavior. Different paths may also preserve identity; History and identity are therefore neither equal nor interchangeable.

For component actions $A_1,\ldots,A_n$ the total action is

$$\begin{equation}
 A_{\rm tot}=A_n\cdots A_1.
\end{equation} \tag{10.33}$$

If this product is identity-equivalent, total identity holonomy is trivial even when individual factors are not. This proves HC-T5. In a group, $A$ followed by $A^{-1}$ is a simple instance; inverses are used only in that declared example. No additive cancellation is assumed in a general composition structure.

The chirality-to-identity action remains braced. The source predicate $\mathsf{Sens}_{\rm Id}(\mathsf{Def}_\chi,I)$ identifies the invariants on which a chirality defect acts. Recovered T7 requires a nontrivial chirality action on the chosen identity witness and absence of a compensating total action. With these hypotheses, the total witness action is nontrivial by the stated action/compensation criterion. A nonzero chirality label alone is not a proof: its identity action could be trivial or could be compensated. No universal missing action is installed by this conditional theorem.

## 10.27 Finite Resolution squares and route memory {#section-10-27}

The Hydrogen scaffold holds its fresh and "Distinction, Information, and Structural Reality"-conditioned quantum anchor fixed and adds four contextual fields: chirality, adjacency, corridor and persistent memory. At the access-set level, refinement is set union. For a base set $S$ and two features $a,b$,

$$\begin{equation}
 (S\cup\{a\})\cup\{b\}=(S\cup\{b\})\cup\{a\}.
\end{equation} \tag{10.34}$$

Associativity and commutativity prove zero base defect in each pairwise square, HC-T6. There are $\binom42=6$ direction pairs and $4!=24$ orders adding all four features. These numbers count base access paths; they do not compute the six state-lift defects.

For any nonzero state defect with this fixed zero base defect, the nontriviality lies in the selected lifted transport rather than in set union. This is HC-T7. The six lift families have not been instantiated by the source; they remain the same explicit limitation as in Dark Matter. A hidden route can matter physically only if a completed gravitational readout distinguishes states identified by the relevant quantum/readout map. The required response is not supplied by a history label or by the number of paths.

For conditions $\theta$, the route family $\mathcal F_{\rm route}(x)=\bigcup_\theta\Gamma_\theta(x)$ can differ between states with the same visible endpoint. Invariant residue is a constraint on a route, not the route word itself. Thus equal residue and equal endpoints do not imply path equivalence. If the selected connection is nonflat on two such paths, their transported states differ under the chosen comparator. This proves HC-T8 with its nonflatness hypothesis.

## 10.28 Möbius, differential and pipeline interfaces {#section-10-28}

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

The residue bundle in Quantum Gravity has its supplied Hermitian connection $\nabla$ and curvature $R^F=\nabla^2$. A representation $\Phi$ relating algebraic selected transport to smooth parallel transport would require

$$\begin{equation}
 \Phi(P_\gamma^{\mathsf{Conn}}x)
       \sim\operatorname{PT}_{\nabla}(\gamma)\Phi(x)
\end{equation} \tag{10.37}$$

with typed source, target and comparison. The source marks this interface open. Until it is provided, the native path defect is not identified with the differential curvature tensor. Similarly a product of gauge transition matrices around a loop is a representation-level example, not the definition of every transduction connection.

Pipeline1's T0--T7 environment and Pipeline2's relational readouts supply admissibility context, not a universal holonomy operator. T0--T4 are explicitly time-independent in the supplied source; T5 is a persistence-thickening threshold, not automatically a conventional time-dependent differential equation. Pipeline2 can read inherited chirality but cannot manufacture or erase its ancestry. The native Mass and gravity parts state the source-supported physical handoffs. Neither a connection defect nor a historical Helicon recurrence is automatically the native graviton constructed in the graviton construction.

## 10.29 Typed language, identity and mathematical transport {#section-10-29}

The following interfaces state when a relation, representation or construction is mathematically meaningful. The current definitions govern each construction; matching names do not identify objects or supply missing maps.

### 10.30 Names, occurrences, records and persistent objects {#section-10-30}

A mathematical description distinguishes a name from an occurrence, an address from an object, and an object from a displayed representation. These distinctions require separate sets. Let $N$ be names, $O$ persistent object identities, $U$ source occurrences, $A$ source addresses, and $R$ records. An occurrence has a source address and a witnessed spelling; a record describes an object in a specified source version. The native intent is represented by typed relations

$$\mathcal N\subseteq N\times O,\qquad
 \mathcal U\subseteq U\times O,\qquad
 \operatorname{addr}:U\longrightarrow A. \tag{10.38}$$

The name relation is deliberately not presumed injective, total, or even single-valued. An overloaded word can name distinct objects in distinct scopes, while several aliases can name the same object. A persistent handle identifies an object; it does not establish that every source assertion about that handle is true. The meaning of each occurrence depends on its declared semantic scope.

Two records can have the same bytes without having the same provenance. Conversely, two displays can denote one mathematical object without having the same bytes. SHA-256 identity supports a content-reference relationship, not a theorem of semantic equivalence. The two occurrences remain distinct even when their contents agree.

**Proposition.**

Suppose a finite alias graph gives each nonterminal node exactly one outgoing alias edge and has no directed cycle. Every alias resolves to a unique terminal node.

**Proof.**

Follow the unique outgoing edge whenever one exists. An infinite walk in a finite graph repeats a node, producing a directed cycle, so the walk terminates. At every step there is at most one continuation. Its terminal node is therefore unique. If either acyclicity or single-valuedness is removed, this proof fails: a cycle need not terminate, and a fork can reach different terminals. ◻

This result gives a terminating, single-valued interpretation for the stated finite alias relation. It is not an assertion that every naming convention satisfies those hypotheses.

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

The thirteen addressed compound witnesses retain both structural meaning and their declared ordinary-language gloss:

Compound. Recovered gloss.

AELRIN. Persistent topology; mountain.

DARIN. Persistent occupancy; village.

GENKOR. Genesis collapse.

GENKOREN. Genesis collapse identity; ELDRIS.

GENVEL. Genesis Field.

KAI-AR-EN-RIN. Bound inherited persistent identity.

KAISHA. Configuration boundary; binding circle.

KOREN. Collapse identity; realized identity.

RELRIN. Persistent relationship; friend.

SHARIN. Persistent boundary; home.

SHATOR. Closed or controlled boundary; gate.

TALRIN. Stabilized persistence; strength.

VERIN. Persistent propagation path; road.

These glosses occur both in historical Section22.7 and the current GR/QMO canonical language registry; they are not inferred by mechanically concatenating English meanings. The five phrase records likewise retain their actual readings:

Phrase. Recovered gloss.

EN AR EN. Identity inherits identity; remain yourself.

GEN KOR EN. Genesis collapses into identity.

RIN TAL AEL. Persistence stabilizes topology.

SHA DA REL. Boundary occupancy relationship.

VEL VE TOR. Field propagation closure.

The four aspect records are MA (potential or unresolved), NAI (failed, absent, broken or negated), RU (ongoing or propagating), and TA (completed, resolved or closed). These are source resolution-state roles, not confidence levels or empirical truth values. A completed construction need not be a proved theorem.

Architect, Flow and Borrowed are the three registered script layers. Their alphabets, operators, parser, renderer and provenance remain script-specific. Common, Scholar, Architect and Poetic are the four registered presentation registers. The historical rendering contract uses accessible glosses, explicit definitions and qualifications, construction/operator detail, and metaphor or cadence, respectively. It preserves persistent handles, evidence class and mathematical status across registers. A poetic rendering supplies no additional theorem, and a script transcription supplies no missing grammar rule. These finite values are verified against the current retained language records; their historical synthesis schemas remain source-scoped. The complete native records accompany the complete mathematical corpus. The finite witness set supports a grammar interface; it is not evidence that arbitrary root concatenation has a defined mathematical meaning.

### 10.32 Syntax, typing and meaning-preserving script conversion {#section-10-32}

Let $\Sigma^*$ be finite strings over an explicitly chosen alphabet. A lexer is a partial map to a tagged token sequence. Tags distinguish roots, operators, aspects, boundaries and literals even when their visible characters coincide. A parser is a partial map from token sequences to ordered syntax trees. The grammar must state which compounds and scope attachments are admitted; a list of examples does not define every production. Historical Chapters 12, 16, 22 and 23 provide native components and examples, but do not warrant filling an unprovided production rule.

For a context $\Gamma$, typed application has the familiar conditional form

$$\frac{\Gamma\vdash f:A\to B\qquad\Gamma\vdash x:A}
      {\Gamma\vdash f(x):B}. \tag{10.39}$$

An operator word needs a supplied domain and codomain before this rule can be used. An aspect attaches to its declared subtree, not indiscriminately to every word in a phrase. Boundary pronouns and source-dependent scope rules remain explicit where the native grammar does not select one parse.

Let $\operatorname{parse}_s$ denote the parser for script $s$. A translation $T_{st}$ is meaning-preserving on an admitted set only when there is a specified correspondence of trees and interpretations such that

$$[\![\operatorname{parse}_t(T_{st}w)]\!]
 =[\![\operatorname{parse}_s(w)]\!]. \tag{10.40}$$

The brackets here mean interpretation of a typed tree. Equal visible spellings are neither necessary nor sufficient for this equality. A reversible script conversion also needs a round-trip condition on the admitted strings or their explicitly declared equivalence classes. Original spellings and source status accompany converted displays, so translation cannot silently turn a provisional native claim into a proved mathematical statement.

### 10.33 Equivalence, proximity and quotient constructions {#section-10-33}

The equivalence proposals in Original Tome, source sections 11, 12 and 21 need a chosen invariant map $I:X\to Z$. Define

$$x\sim_I y\quad\Longleftrightarrow\quad I(x)=I(y). \tag{10.41}$$

Reflexivity, symmetry and transitivity follow respectively from those properties of equality in $Z$. Thus $X/{\sim_I}$ is defined. A function $f:X\to Y$ descends to that quotient exactly when it is constant on every class: if $x\sim_I y$, then $f(x)=f(y)$. Necessity follows by evaluating the putative quotient function at $[x]=[y]$; sufficiency follows by setting $\bar f([x])=f(x)$ and using the condition to remove representative choice. For a partial $f$, its domain must also be a union of complete classes.

**Qualification.**

The proximity rule proposed in historical §21.15 cannot automatically define quotient classes. For $\varepsilon>0$ in the real line, the points $0$, $3\varepsilon/4$, and $3\varepsilon/2$ have successive distances below $\varepsilon$, but the first and third do not. Hence $d(x,y)<\varepsilon$ is not transitive. One must specify a clustering rule, an actual equivalence invariant, or retain proximity as a relation. None of those alternatives is selected merely by calling a tolerance an equivalence.

Likewise, equivalence of observational readouts is relative to an admitted observation family. It does not imply equality of hidden states, source histories, or all possible future responses. This is the same distinction used in the resolution-fiber constructions above.

### 10.34 Projections and the Genesis domain restriction {#section-10-34}

For a linear endomorphism $P:V\to V$, algebraic projection means $P^2=P$. Every $v$ decomposes as

$$v=Pv+(v-Pv),\qquad Pv\in\operatorname{im}P,
 \quad P(v-Pv)=0. \tag{10.42}$$

If $w\in\operatorname{im}P\cap\ker P$, write $w=Pu$; then $w=P^2u=Pw=0$. Therefore $V=\operatorname{im}P\oplus\ker P$. The complementary projection $I-P$ satisfies $(I-P)^2=I-P$ and $P(I-P)=(I-P)P=0$. Orthogonality is an additional condition: for a bounded self-adjoint $P$ on a Hilbert space, $\langle Pu,v-Pv\rangle=\langle u,P(v-Pv)\rangle=0$. Idempotence alone does not make an oblique projection orthogonal.

Historical Chapters 12, 15 and 20 use several projection interfaces. A projection of mathematical state, a display projection, and a graph edge labelled as a projection are different types. A commuting diagram $P_Y f=fP_X$ requires the displayed domains $f:X\to Y$ and projections on $X,Y$; it is not established by the word "projection" on two records. Trace formulas additionally require a finite-dimensional setting or the appropriate trace-class products. These conditions are retained in the current quantum chapter.

The native Genesis creation and annihilation maps are a concrete example where domain discipline changes an asserted identity. With

$$|s\rangle=\frac{|+\rangle+|-\rangle}{\sqrt2},\qquad
 |a\rangle=\frac{|+\rangle-|-\rangle}{\sqrt2}, \tag{10.43}$$

the verified composition is $G^\dagger G=|s\rangle\langle s|$, while $GG^\dagger=I$ on the vacuum subspace. Thus the first composition fixes $|s\rangle$, annihilates $|a\rangle$, and sends each chirality basis vector to $(|+\rangle+|-\rangle)/2$. It is not the identity on the complete two-dimensional mote space. The derivation and downstream qualification are given in the gravity reconstruction. The separate White-State Core typing question is not settled by this projection correction.

### 10.35 Recursion, inheritance and closure {#section-10-35}

The recursive proposals in Original Tome, source sections 11, 15 and 16 become typed chains

$$X_0\xrightarrow{F_0}X_1\xrightarrow{F_1}X_2\longrightarrow\cdots. \tag{10.44}$$

They are iterations of one endomorphism only if the state spaces and maps are identified in the prescribed way. If invariants $I_n:X_n\to Z$ satisfy $I_{n+1}F_n=I_n$, then induction gives $I_n(F_{n-1}\cdots F_0x)=I_0(x)$ for every admitted finite chain. The base case is the assumed one-step identity; substituting it after the induction hypothesis proves the next step. This establishes finite transport of the chosen invariant, not convergence of an infinite recursion.

A fixed point solves $F(x)=x$. Its existence and uniqueness require additional hypotheses. For example, contraction on a complete metric space supplies those hypotheses; a native use of the word "stabilize" does not supply them. The identity map has every point fixed and a translation $x\mapsto x+1$ on $\mathbb R$ has none. The source's recursive and stabilization intentions therefore remain distinct from a general fixed-point theorem.

Where a closure operator on subsets is explicitly intended, its contract is extensivity $S\subseteq C(S)$, monotonicity, and idempotence $C(C(S))=C(S)$. These are additional axioms, not consequences of naming a native operator Closure. A normalized protofactorization similarly needs a nonzero vector, a chosen norm and a specified selection rule before division by that norm is meaningful. The current mass selector and native Genesis operators keep their supplied definitions rather than inheriting an arbitrary historical normalization rule.

### 10.36 Information measures and what they prove {#section-10-36}

Historical Chapters 12 and 19 introduce informational comparisons used by later interfaces. For a finite probability distribution, with $0\log0=0$,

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

### 10.37 Relations, translations and dependency preservation {#section-10-37}

Original Tome, source sections 17, 20 and 21 distinguish equality, equivalence, dependence, realization, projection, containment and causal assertions. Their endpoints and directions are part of the relation. A graph map $(f_V,f_E)$ preserves incidence only when

$$s'f_E=f_Vs,\qquad t'f_E=f_Vt, \tag{10.49}$$

and a typed map must preserve the declared edge type as well. A causal claim requires its own mathematical and empirical support; it cannot be manufactured by relabelling a dependency arrow.

For an algebraic translation, a homomorphism must preserve the specified operations. For a categorical translation, a functor must preserve identities and composition. If $F(gf)=F(g)F(f)$ and $F(I_X)=I_{F(X)}$, then equivalent decompositions of the same source arrow have the same image. This does not imply that $F$ is faithful, full, invertible, or physically realized. Each additional claim needs its own hypothesis. Translation between a native structural object and a field-theoretic model therefore records the actual map and retained invariants, not merely corresponding names. Current quantum and gravitational constructions supersede the historical placeholders wherever their maps have actually been supplied.

For a finite dependency graph, the reachable dependency set from $S_0$ is obtained by $S_{n+1}=S_n\cup\operatorname{next}(S_n)$. Every strict step adds a vertex, so after at most the number of vertices it stabilizes. Induction shows that $S_n$ contains exactly the vertices reachable by a walk of at most $n$ steps, including $S_0$. The stabilized set is therefore the least successor-closed superset of $S_0$. This finite closure procedure supports provenance traversal; it is not a proof of the endpoint claims.

**Qualification.**

Historical §12.16 proposes monotone evidential accumulation. Appending a source record preserves the earlier record, but a later contradiction can require withdrawing an active claim. Similarly, correcting the meaning of an unchanged QMO identifier can retire an edge rather than extend the old graph. The current publication preserves the historical evidence and the change ledger while selecting current supported relationships. It does not impose monotonic inclusion of superseded API 4.3 edges.

Thus an interpretation, an implementation check, a mathematical proof and an empirical validation remain separate evidence classes. This typed discipline makes the linguistic and computational interfaces usable without turning their historical assertions into unsupported physics.

### 10.38 Scoped information, restriction and spectral selection {#section-10-38}

For a specified information family, a view $v=P\rho(x)$ may discard distinctions. The inclusion $\mathcal I(v)\subseteq\mathcal I(\rho(x))\subseteq\mathcal I(x)$ in (12.210) is an admitted information-accounting contract, not a theorem for every transformation called a view. Likewise the dotted union in (12.221) records carried and residual information; it is not a universal additive entropy law. The exact linear residue $I-P$ was proved above. For a general map, fibers or an independently specified residue bundle replace that algebraic complement. Invariant preservation with changed representations is $I_Y(\Pi x)=T_\Pi(I_Xx)$ on the admitted constraint domain. Equality without $T_\Pi$ is a special case, not a type-free rule.

For an inclusion $j:\partial X\hookrightarrow X$, with $X$ including its boundary and a function $u$ defined on $X$, restriction is

$$j^*u=u\circ j=u|_{\partial X}. \tag{10.50}$$

Composition proves $(j\circ k)^*=k^*j^*$ wherever the maps are defined. For continuous functions on a compact closure, the sup norm obeys $\|u|_{\partial X}\|_\infty\leq\|u\|_\infty$. This proves a bounded restriction in that setting, not a Sobolev trace theorem for arbitrary classes. Changing the function space requires the corresponding trace existence and boundary-regularity hypotheses. The bulk object, its trace and a boundary realization remain different types.

For a self-adjoint operator $A$, the spectral theorem invoked by (12.227) supplies a projection-valued measure $E$ and

$$A=\int_{\mathbb R}\lambda\,dE(\lambda),\qquad
 E(\Delta)E(\Lambda)=E(\Delta\cap\Lambda),\qquad
 E(\Delta)^*=E(\Delta). \tag{10.51}$$

For an unbounded $A$ its domain is the set of vectors with finite $\int\lambda^2\,d\langle\psi,E(\lambda)\psi\rangle$; the integral is not an everywhere-defined bounded matrix. In finite dimension, $A=\sum_j\lambda_jP_j$ with orthogonal eigenspace projectors, and $E(\Delta)=\sum_{\lambda_j\in\Delta}P_j$. Multiplication and $P_iP_j=\delta_{ij}P_j$ prove the displayed projector identities. The actual current finite-fiber construction and its proof are in Equation (3.24). This comparison does not supply an unspecified native measurement, nor does every selector become a spectral projector.

### 10.39 Weighted recursion, continuation and localization {#section-10-39}

The source aggregate and translated functional have the distinct forms

$$G_D^{\rm hist}=\sum_{d=0}^{D}R_dB_dO_d,\qquad
 \mathcal R_{\rm hist}[x]=\sum_{d=0}^{D}w_dE_d[x]. \tag{10.52}$$

They are the conditional synthesis examples (12.258) and (12.313), not a new formula for the current Genesis field, native mass or the open Vera update $\mathcal G_D$. The first needs compatible products and common output units; the second needs an actual configuration space, weights and scalar functionals. For finite $D$, constant weights and differentiable $E_d$, linearity gives $D\mathcal R_{\rm hist}[x](v)=\sum_dw_dDE_d[x](v)$. If weights depend on $x$, the product terms $\sum_dDw_d[x](v)E_d[x]$ must be included. An infinite depth sum requires convergence and justified differentiation; a word such as harmonic does not provide either.

The source closure example is the predicate

$$\operatorname{Closed}_\Theta(x)=\mathbf1_{\{K(x)\leq\Theta\}}. \tag{10.53}$$

It requires a specified real criterion and threshold and does not imply that native closure is universally binary. Topological closure, fixed-point closure and a decreasing-chirality criterion remain distinct. For a topological invariant, inheritance requires $[F_dx]_{\rm top}=\tau_d([x]_{\rm top})$; it is an extra compatibility condition, not a consequence of chronological order. If stage invariant codomains vary, the finite-chain proof above generalizes to $J_{d+1}F_d=T_dJ_d$, with the composite $T_{n-1}\cdots T_0J_0$. If instead $\mathcal I_a,\mathcal I_b$ are endomorphisms of their stage spaces, (12.308) reads $\mathcal I_b\iota_{ab}=\iota_{ab}\mathcal I_a$. These two signatures cannot be interchanged without defining their maps.

The continuation set in (12.290) is

$$\operatorname{Cont}(x)=
 \{y:\exists\gamma:x\rightsquigarrow y,\ \mathcal K(\gamma)=1\}. \tag{10.54}$$

It is not automatically an equivalence class. Empty paths give reflexivity only if admitted; concatenation gives transitivity only if the coherence criterion is preserved; reversal gives symmetry only if reverse paths are admitted and coherent. A directed chain $x\to y$ without a return path already defeats symmetry. Therefore it remains directed continuation until those stronger obligations are proved.

The proto-locality example $\mathcal A\approx\mathcal A_U\otimes\mathcal A_V$ with $\varepsilon_{UV}=\|\Delta_{UV}\|$ needs an actual comparison map, normed carrier for its defect and an error regime. An algebra cannot be subtracted from another algebra without such representation data. Conventional microcausality instead asserts commuting bosonic observables at spacelike separation, $[\mathcal O(x),\mathcal O(y)]=0$ in its distributional/smeared setting. Neither assertion constructs the unprovided localization map $\Lambda_{\rm loc}$ or a native distance. The local record $(U_d,x_d,\partial U_d,\mathcal I_d)$ keeps these requirements visible. A localized knot's realization arrow remains distinct from equality with the whole realized object.

### 10.40 Physical correspondence without historical reactivation {#section-10-40}

Original Tome, source sections 20's comparison equations have explicit current destinations. Its Einstein equation is the admitted smooth GR comparison of Chapter (146); its weak expansion, trace reversal and gauge conditions are derived in Section 2.31. The transverse-traceless projector is Equation (2.103). The source shorthand $\bar\Box\bar h_{\mu\nu}=0$ is used only in the specified flat/vacuum linear regime, not on an arbitrary curved background where curvature and matter variations occur. The old named dependency chain remains a typed historical graph, not an additional derivation alongside the current native Graviton construction.

The historical $\delta C=\mathfrak K_H[H]$ and $\Pi_T(\delta C)=h_{\mu\nu}$ are source signatures. Their role is now fulfilled at the explicitly admitted current scope by the supplied continuity/Time-Shell/metric constructions in the graviton construction and the unified-gravity treatment; they do not license a new universal $\mathfrak K_H$. A mode, its projection and a particle interpretation remain different roles. The quantum handoff tuple, spectral family and remaining interface hypotheses are given in Equation (3.10) and Section 3.14, including the independent quantum-domain obligations. The conventional curvature-coupled comparison below extends the minimal scalar example of Equation (3.104), in signature $(-+++)$ and $c=\hbar=1$:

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

#### 10.42 What a commuting representation actually asserts. {#section-10-42}

For operations $\star$ and $\star'$ of the stated types, the historical homomorphism condition and commuting-triangle condition are respectively

$$\begin{equation}
 f(x\star y)=f(x)\star'f(y),\qquad
 f=h\circ g\quad(g:A\to C,\ h:C\to B,\ f:A\to B).
\end{equation} \tag{10.60}$$

They are independently testable equations on their declared domains. Associativity of map composition follows pointwise: $[h\circ(g\circ f)](x)=h(g(f(x)))=[(h\circ g)\circ f](x)$. It does not create any of the maps. Similarly, equality of graph incidence data is weaker than such an operator equation. To retain parallel occurrences, use an edge carrier $E$ with source and target maps $s,t:E\to V_0$ and a type map $\ell:E\to L$. Distinct $e_1,e_2\in E$ can have the same triple $(s(e_i),\ell(e_i),t(e_i))$ without being the same occurrence. The triple-only shorthand in historical §18.5 is therefore a substantive relation encoding, not by itself an injective encoding of multigraph occurrences. The incidence-preserving maps above operate on this explicit edge carrier; the original occurrence records remain separate.

The historical chirality interpretation is likewise only the record $\chi:X\to\mathcal C_h$, $o=\mathfrak T_\chi(\chi)$: it asks for a specified chirality carrier and a specified translation to an orientation datum. Binary handedness, a continuous bias and a topological orientation are not thereby equated. The current chirality chapter supplies its own admitted constructions; this notation does not fill an unspecified universal $\mathfrak T_\chi$. Dimensional checks in the translation layer have the conditional forms $[A+B]=[A]=[B]$ for an admitted sum and $[AB]=[A][B]$ for an admitted product. They cannot infer absent scale, tensor or domain data from a familiar symbol.

#### 10.43 The specific obligations that a record cannot prove. {#section-10-43}

Historical §18.13's append-only lineage preserves parents and revision history. It is not alone a proof that each change is applied exactly once: that assertion also requires a specified transaction or event identity and a rule that rejects a repeated application. No unprovided runtime guarantee is inferred here. Likewise, membership $x\in F$ is classification rather than whole-family identity in the typed lexicon. For the ordinary well-founded set interpretation $x\ne F$ follows from the no-self-membership property; for a typed record it follows from distinct member/family roles. It is not claimed as an unrestricted law for every conceivable membership formalism.

The validity records in §19.18, §21.18 and §23.18 are conjunctions of obligations, with different domains:

$$\begin{align}
 \operatorname{ValidTrans}(T)
 &=\operatorname{Typed}(T)\wedge\operatorname{Traceable}(T)\notag\\
 &\quad\wedge\operatorname{StructurePreserving}(T)
   \wedge\neg\operatorname{IdentityCollapse}(T),
   \\
 \operatorname{Admissible}(e)
 &=\operatorname{Parsed}(e)\wedge\operatorname{Typed}(e)\notag\\
 &\quad\wedge\operatorname{Scoped}(e)\wedge\operatorname{Provenanced}(e)
   \wedge\operatorname{StatusConsistent}(e),
   \\
 \operatorname{WF}(e)
 &=\operatorname{ScriptResolved}(e)\wedge\operatorname{Lexed}(e)\notag\\
 &\quad\wedge\operatorname{Parsed}(e)\wedge\operatorname{Typed}(e)\notag\\
 &\quad\wedge\operatorname{HandleResolved}(e)\wedge\operatorname{Provenanced}(e).
\end{align} \tag{10.61}$$

Writing such a conjunction supplies a specification; a proof must establish each conjunct for the actual instance. In particular, well-formedness is not soundness of an unspecified interpretation, and a sound interpretation would still not prove empirical adequacy. The complete native production inventory, unresolved operator signatures and discourse-reference instances therefore remain source-qualified obligations.

## 10.44 Admissible coupling, conservation and stability {#section-10-44}

This section reconstructs the actual mathematical interfaces in historical Chapters 28--30, 73--77, 79 and 80. Their conventional mathematical constructions are given with the hypotheses needed to use them. The native gravitational, spin-2 and sector stress-energy constructions are those established in the current GR/QMO chapters; generic examples below do not redefine them.

### 10.45 Partial composition and universal properties {#section-10-45}

A partial binary operation is $\mu:D_\mu\to X$, where $D_\mu\subseteq X\times X$. Closure of $S\subseteq X$ means $\mu(D_\mu\cap(S\times S))\subseteq S$; if the operation is required to be total on $S$, one must also establish $S\times S\subseteq D_\mu$. This distinguishes operation closure from topological, persistence, constraint and dependency closures. For partial maps $f:X\rightharpoonup Y$ and $g:Y\rightharpoonup Z$,

$$D(gf)=\{x\in D(f):f(x)\in D(g)\},\qquad (gf)(x)=g(f(x)). \tag{10.62}$$

A graph path supplies a potential composition, not this domain inclusion.

Historical §28.1 records a composition datum consisting of its two objects, operation, governing relations, provenance and status. Its admissibility predicate is relative to an evidence bundle; an unknown judgment is not coerced into true. A derivation rule $D_\rho(A_1,\ldots,A_n;E)=B$ carries the actual premises, rule, source version and conflict dispositions. Its prerequisites include the inputs, the rule and their used dependencies. A representation $\rho:A\to\operatorname{End}(V)$ retains separate source and representation identities even if faithful. Quotients use the equivalence and descent proofs in Section 10.33.

For $f:X\to Y$ and a scalar function $u:Y\to K$, the pullback is $f^*u=u\circ f$. Pullback reverses composition: $(gf)^*u=f^*(g^*u)$ by associativity of evaluation. Tensor and form pullbacks need their respective smoothness and tensor types; this scalar formula does not establish every bulk-to-boundary construction.

The product of sets has projections $\pi_A:A\times B\to A$ and $\pi_B:A\times B\to B$. Given $f:X\to A,g:X\to B$, define $\langle f,g\rangle(x)=(f(x),g(x))$. It satisfies both projection identities, and any other map satisfying them has the same ordered pair at each $x$, proving uniqueness. More generally the compatible pairs for $f:X\to Z,g:Y\to Z$ form

$$X\times_ZY=\{(x,y)\in X\times Y:f(x)=g(y)\}. \tag{10.63}$$

If $a:T\to X,b:T\to Y$ satisfy $fa=gb$, then $t\mapsto(a(t),b(t))$ lands in this set and is the unique map with those projections. These universal properties supply the maps and uniqueness absent from a bare product or compatibility name.

### 10.46 Substitution, typed graphs and reachability {#section-10-46}

Substitution, specialization and approximation are different mathematical operations. Capture-avoiding, well-typed substitution $F(x)[x:=a]=F(a)$ preserves its declared free-variable interface. An approximation instead states a limiting regime and controls its discarded terms. A reversible change of representation specifies an inverse on its image. Equality of dimensions is necessary where dimensions apply, but is not a proof of equality.

Let a typed directed multigraph have vertex and edge sets, source and target maps and an edge-type map. A mathematical interface adds an actual domain, codomain, map and conditions. Parallel edges can carry different relations. A commuting square asserts equality of two typed composites on a common domain; a common source $Q_i\leftarrow L\to Q_j$ alone does not identify the projections.

For an untyped finite graph with $n$ vertices and Boolean adjacency $A$, the ordinary integer product $(A^k)_{ij}$ counts length-$k$ walks. Every reachable off-diagonal pair admits a simple path of length at most $n-1$: successively remove repeated-vertex loops. Therefore reflexive reachability is

$$R_{\rm reflexive}=\mathbf1\!\left(I+\sum_{k=1}^{n-1}A^k>0\right). \tag{10.64}$$

For positive-length reachability, a diagonal cycle may require powers through $n$: a cycle visiting every vertex supplies the limiting example. Reachability is neither object identity nor a proof that two mathematical witnesses compose. Those properties require the corresponding typed maps and hypotheses.

### 10.47 Admissible inputs, constraints and domains {#section-10-47}

For equality and inequality constraints, a raw space $X$ has admissible subset

$$X_{\rm adm}=\{x:C_a(x)=0,\ I_b(x)\geq0\}. \tag{10.65}$$

Individually admissible inputs need not form an admissible pair. A coupling may be defined only on $\Gamma_{XY}=\{(x,y)\in X_{\rm adm}\times Y_{\rm adm}:K(x,y)=0\}$. Its formula, existence, target membership, symmetry quotient and units remain separate requirements. For a differential operator, a possible domain is a subspace of $H^k(\Omega)$ with specified boundary conditions, mapping to $L^2(\Omega)$. Coefficient regularity and trace existence must be established; a pointwise expression is not enough. Changing a boundary condition can change the spectrum, kernel and generated evolution.

An energy lower bound is a further, distinct requirement,

$$E[x]\ge E_0\qquad(x\in X_{\rm adm}). \tag{10.66}$$

It does not by itself imply dynamical stability: $E(z)=z^2$ is bounded below, while the independently chosen flow $\dot z=z$ moves away from its zero equilibrium. A stability conclusion needs the actual evolution and its relation to the energy.

For an evolution $\dot u=\mathcal E[u]$, assume the constraint vector $c(t)=C[u(t)]$ satisfies $\dot c=A(t)c$ and the zero-initial-value problem has a unique solution. The identically zero function is a solution, so $c(0)=0$ implies $c(t)=0$. This is the precise conditional propagation argument intended by historical §75.7; its malformed comma-separated display is retained in the source edition, not silently treated as a native operator definition. Initial constraint satisfaction without this propagation condition is insufficient.

If a group acts on the admissible set, a scalar-valued map descends to $X_{\rm adm}/G$ when constant on every orbit. An equivariant map to a nontrivially transforming codomain instead descends to an appropriate codomain quotient; it does not automatically define a function on input orbits with values in the original codomain. Constraint surfaces, equivalence classes and the claimed image must all remain typed.

For densely defined linear operators between Hilbert spaces, the adjoint satisfies $\langle C\psi,\phi\rangle=\langle\psi,C^\dagger\phi\rangle$ on its defining domains. A bounded map on a dense subspace extends uniquely by continuity: if $x_n\to x$, then $\|Cx_n-Cx_m\|\leq M\|x_n-x_m\|$ makes the images Cauchy; the limit is independent of the approximating sequence by the same inequality. Without density, uniqueness of an extension to the entire Hilbert space does not follow. Self-adjointness requires equality of the operator and adjoint domains as well as their actions. Formal integration-by-parts symmetry on test functions is insufficient.

For a measurable integral kernel with $\int\!\int|K(y,x)|^2\,d\mu_Xd\mu_Y<\infty$, the map $C\psi(y)=\int K(y,x)\psi(x)\,d\mu_X$ satisfies, by Cauchy--Schwarz and integration,

$$\|C\psi\|_2^2\leq\|K\|_2^2\|\psi\|_2^2. \tag{10.67}$$

This supplies one sufficient boundedness condition for §76.6, not a native coupling kernel. Commutators $AB-BA$ require the common composition domain; intertwiners require $CU_X(g)=U_Y(g)C$ on the stated domains. Isometry $V^\dagger V=I_X$ preserves norms, but only surjectivity makes $VV^\dagger=I_Y$. The projection and Genesis-specific domain distinction are established in Section 10.34.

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

For a differentiable normalized nondegenerate eigenpair $H(g)|n(g)\rangle=E_n(g)|n(g)\rangle$, $H(g)=H_0+gV$, differentiating and left multiplying by $\langle n|$ cancels the derivatives of the eigenvector and gives $E_n'(0)=\langle n|V|n\rangle$. A twice differentiable branch with bounded second derivative locally yields the stated $O(g^2)$ remainder. Degeneracies require a different perturbation construction; formal series, convergent series and controlled asymptotic truncations are not interchangeable.

A finite-dimensional completely positive trace-preserving map has the Kraus form

$$\mathcal E(\rho)=\sum_aK_a\rho K_a^\dagger,
 \qquad\sum_aK_a^\dagger K_a=I. \tag{10.75}$$

Positivity after an arbitrary auxiliary extension follows by replacing $K_a$ with $I\otimes K_a$ and summing positive congruences. Cyclicity of the trace and the second identity prove trace preservation. This is a channel, not a Hamiltonian, projection or graph edge. For an encoding isometry $V$, the properly typed density-matrix encoding is $\mathcal V(\rho)=V\rho V^\dagger$. Exact correction is $\mathcal R\mathcal N\mathcal V=\mathcal V$ when the output is physical, or the identity logical channel when recovery decodes. This makes the state-vector/channel mixture of historical §74.12 explicit. It supplies no native White-Core code or noise model absent from the sources.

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

### 10.50 Creation, number and energy: comparison versus native maps {#section-10-50}

The native mote Hilbert space and Genesis operators retain their current definitions. Historical §73.9 instead presents a *bosonic comparison* with $[a_s,a_t^\dagger]=\delta_{st}$ and commuting creation operators and annihilation operators. On a common invariant domain, the product commutator rule gives

$$[N,a_t^\dagger]=a_t^\dagger,
 \qquad N=\sum_s a_s^\dagger a_s, \tag{10.78}$$

provided the sum is defined there. This is not the native finite mote algebra. A graded-space creation map $\mathcal H_N\to\mathcal H_{N+1}$ also needs its actual construction; the type does not supply a creation energy.

For a normalized state $|\Psi\rangle\in D(H)$ with nonzero $a_s^\dagger|\Psi\rangle\in D(H)$, normalization of the created state gives

$$\Delta E_s=
 \frac{\langle\Psi|a_sHa_s^\dagger|\Psi\rangle}
      {\langle\Psi|a_sa_s^\dagger|\Psi\rangle}
 -\langle\Psi|H|\Psi\rangle. \tag{10.79}$$

The numerator is the quadratic pairing $\langle a_s^\dagger\Psi,H a_s^\dagger\Psi\rangle$. The displayed $a_sHa_s^\dagger$ is its form notation, not a claim that $Ha_s^\dagger\Psi$ belongs to $D(a_s)$ for a literal operator product. The denominator is its squared norm; if zero, the formula is undefined. This derives the conditional energy comparison without assigning a numerical native calibration. For a time-independent self-adjoint Hamiltonian, $U(t)=e^{-itH/\hbar}$ is unitary. On states where the derivative is justified, $d\langle H\rangle/dt=(i/\hbar)\langle[H,H]\rangle=0$. Time-dependent Hamiltonians instead contribute $\langle\partial_tH\rangle$. Object definition, creation event, creation operator, stress construction and transport remain distinct parts of the contract.

### 10.51 Stability certificates and their exact limits {#section-10-51}

Let $F(z_*;\gamma_*)=0$ in a finite-dimensional autonomous system. If $F$ is differentiable, writing $w=z-z_*$ gives $\dot w=Aw+o(\|w\|)$, $A=D_zF(z_*;\gamma_*)$. A locally bounded second derivative strengthens the remainder to $O(\|w\|^2)$. For the linear system, negative real parts of all eigenvalues imply exponential decay: each Jordan block contributes a polynomial in $t$ multiplying an exponentially decaying factor. Thus for some $M,c>0$, $\|e^{At}\|\leq Me^{-ct}$ for $t\geq0$.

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

For a contraction $\mathcal C$ on a complete invariant metric space with constant $q<1$, iterates satisfy $d(z_{n+1},z_n)\leq q^n d(z_1,z_0)$. The geometric tail makes them Cauchy; completeness gives $z_*$, continuity gives $\mathcal C z_*=z_*$, and $d(z_*,w_*)\leq qd(z_*,w_*)$ proves uniqueness. A derivative bound implies the Lipschitz bound on an appropriate convex normed neighborhood, not every disconnected set. For compatible differentiable compositions, the chain rule gives $\|D(\mathcal C_2\mathcal C_1)\|\leq\|D\mathcal C_2\|\|D\mathcal C_1\|$ at the relevant points. Neither source provides a universal native contraction merely by naming stabilization.

A crossing $\operatorname{Re}\lambda(\gamma_c)=0$ with nonzero derivative is a linear diagnostic; nonlinear coefficients determine any resulting branch. The set $\{\gamma:\alpha(A(\gamma))<0\}$ records the stable linear region once the actual generator is known. Its boundary can be multiple or empty. A proposed infimum threshold needs a parameter domain and does not establish a unique physical transition.

### 10.52 Response, identifiability and the remaining native frontier {#section-10-52}

The decoupled generator $\bigoplus_a\mathcal L_a$ and a deformation $\sum_{a<b}\lambda_{ab}\mathcal I_{ab}$ require compatible domains. An observable series in $\lambda$ requires its own convergence or asymptotic error statement. A causal linear response

$$\delta y(t)=\int_{-\infty}^{t}K(t-s)\delta x(s)\,ds \tag{10.83}$$

requires integrability, units and a specified preparation protocol. The derivative $\partial_g\langle O\rangle|_{g=0}$ is a response definition, not measured evidence. Renormalization notation $\mu\,d\lambda_i/d\mu=\beta_i(\lambda)$ supplies no native beta function unless the model provides it.

For a continuously differentiable observable map $Y:\mathbb R^p\to
\mathbb R^m$, a rank-$p$ Jacobian at a point is sufficient for local identifiability: select $p$ output components with nonsingular square Jacobian and apply the inverse function theorem to that submap. It is *not necessary* for local injectivity. The map $x\mapsto x^3$ is injective near zero despite zero derivative there. Thus historical §80.12 is retained as a regular first-order identifiability criterion, not a universal necessity claim. Residuals $Y_{\rm obs}-Y_{\rm model}(\lambda)$ become an empirical test only with actual observations, error models and a stated fitting protocol.

The native frontier is tracked by exact required obligations minus those actually established, not by giving every older open label permanent authority. Current gravity-matter action, spin-2 and stress constructions remain closed at their supplied scope. Universal coupling, an unspecified first-coupling stability law, the White-State Core dynamical correspondence, native threshold values and unprovided response protocols remain qualified where no authoritative construction selects them. Evidence dimensions remain separate: addressability, typing, derivation, implementation verification and experimental validation. Coherent architecture is a necessary aid to those tasks, not their substitute.

### 10.53 Dependencies of a mathematical construction {#section-10-53}

A derivation depends on the premises and rules actually used. If $B=D_\rho(A_1,\ldots,A_n;E)$, recording its prerequisite closure includes the dependencies used from each $A_i$, the premises themselves and the rule $\rho$. Taking every neighboring assertion as a premise would instead change the theorem. Chronological order alone is not logical implication, and the addition of evidence may require a conclusion to be weakened rather than strengthened.

The sector-based stress construction illustrates the difference between a dependency and a mathematical map. Its Hamiltonian, state and coupling data must suffice to construct $T^{\mu\nu}$, after which a declared symmetry or observer may define an energy current and balance law. Naming these stages does not supply a missing functional. Likewise, an admissible quotient $X_{\rm adm}/G$ admits a map to a target only when it is constant on the relevant equivalence classes. The quotient and stress proofs above establish their stated cases.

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

## 10.55 Time-Shell source variants and current mathematical authority {#section-10-55}

The historical foundational manuscript, Chapters 41--43, 45 and 48, preserves several different Time-Shell constructions. They must all be accounted for without allowing an old recovery-status label to override the current native Genesis mathematics or COMPLETE GR/QMO. The current graviton and gravity parts give the supplied native construction and readable-metric handoff; the quantum-gravity part gives the inherited state bundle, boundary projection, target object, residue and conditional field construction. This section retains the exact historical variants and identifies which broader claims they do and do not establish.

### 10.56 Whole object, local realization and source strata {#section-10-56}

The preserved Genesis ruling describes the Time Shell as the Planck-horizon boundary and translation domain through which upstream Planck-Landscape organization becomes readable as quantum fields, locality, orientation, field intensity and spacetime geometry. In its historical setting this is a curatorial identity ruling, not one recovered operator realizing all five outputs. A persistent ER-foam knot can participate in a localized realization; it does not exhaust the broader object. Similarly, an object, a projection map and the graph recording that map are distinct mathematical types.

The source's organizational decomposition into horizon interface, translation domain, projection role and localized-realization sector is a decomposition of roles. No set union of formally constructed subsets follows from that wording. "Planck horizon translator" is an alias witness, not a proof that the Planck Horizon and Time Shell are identical objects. Bubble, boundary, fluid, vortex and persistent-knot pictures retain their model-specific meanings; a visual analogy is not a proof of holography, material-shell identity or physical spacetime emergence.

Exact source expressions, deterministic database evidence, notation rulings and explanatory synthesis retain separate provenance strata. An exact source equation can still lack a proof or be mathematically ambiguous. Conversely, a supplied current construction can resolve a gap that an older audit accurately reported at its own date. The mathematical scope is determined by the particular current definition and its hypotheses.

### 10.57 The complete persistence-closure witness family {#section-10-57}

Within this subsection only, the original symbols below are preserved as *historical source notation*. They are not interchangeable with current canonical operators sharing a similar glyph. The source labels $R_d,B_d,O_d$ mean Resolution, Bandwidth and Occupancy at recursive depth $d$. The curatorial aggregate and two visible working equations are

$$G_{\rm org}=\sum_{d=0}^{D}R_dB_dO_d,\qquad
 P_c=\Phi\!\left(\sum_{d=0}^{D}R_dB_dO_d\right),\qquad
 T_s=P_c\otimes C. \tag{10.86}$$

The screenshot record names $\Phi$ Closure Operator. It does not supply the multiplication law, carrier spaces or units of the aggregate, nor the domain, codomain, threshold, idempotence or continuity of $\Phi$. The displayed $\otimes C$ is untyped and is not automatically the ordinary tensor product with chirality. Substitution gives the recorded expanded variant

$$T_s=\Phi\!\left(\sum_{d=0}^{D}R_dB_dO_d\right)\otimes C. \tag{10.87}$$

The source also preserves two calligraphic-$P$ variants,

$$T_s=\mathcal P\!\left(\sum_{d=0}^{D}R_d\cdot B_d\cdot O_d\right)
       \otimes C,
 \qquad T_s=\mathcal P(G)\otimes C,
 \quad G=\sum_{d=0}^{D}R_dB_dO_d. \tag{10.88}$$

These are exact visible candidate formulas, not identities between $\mathcal P$, bare $P$, $\Phi$ and the output $P_c$. The text-native wording "Pc = lim(Chirality Freedom -\> Local Minimum)" is a further closure criterion witness. It does not define a limit variable, topology, functional or operator. It cannot be used as a proved limiting formula.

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

The first line is a proposed signature and criterion; neither defines $\mathcal C_\Phi$. The second cannot equate a potentially structured closure output with a Boolean until its type is specified. The dashed factorization requires a construction, index family and tensor-product category; the last line merely names diagnostics. These are the actual unresolved mathematical obligations of historical42.9--42.12, not extra native axioms. The current resolution algebra and history-lift constructions earlier in this part are independently typed; they do not silently supply these historical missing identifications.

### 10.58 Regime labels and the absence of an inferred time law {#section-10-58}

The text-native regime ordering is T0 maximum chirality freedom, T1 very high freedom, T2 high freedom, T3 moderate freedom, T4 near closure and T5 persistence closure. In that candidate model T0--T4 have closure false and no Time Shell; T5 labels matter and Time Shell admissibility. These are source status statements, not a derived binary observable or a necessary-and-sufficient physical threshold. The source's self-maintaining recursive-topology description supplies no unique control parameter or transition rate.

The downstream text serialization is R0--R7, "stable inheritance and localized ordering". The visual serialization instead spans T5--R7. Both are retained, with no guessed identification of the overlapping T5 label. Neither an equal spacing, a metric, a time parameter nor an identity between regime labels and recursive-depth indices is supplied. The common intended downstream content is persistent recursive topology, stable inheritance, localized ordering and observable localized Time-Shell realization. Reversibility, transition topology and observational discriminators are additional requirements.

Historical titles for continuation-inheritance compatibility and a recursive harmonic functional were once reported without proof bodies. The current inherited-state construction does supply the scoped bundle compatibility axiom and lemma. It is used in the quantum-gravity chapter; the older title-level gap is not reinstated. That theorem does not select a numerical harmonic functional for the separate historical regime model. The remaining historical signatures are

$$\begin{align}
 &O_d\in\mathcal O_d,\qquad
   \operatorname{Stab}:\mathcal R_d\dashrightarrow\mathcal R_{d+1},\\
 &\mathcal I_{\rm global}:\mathcal R_{\rm persistent}
                     \dashrightarrow\mathcal R_{\rm inherited},\\
 &\mathcal I\circ\mathcal C_{\rm cont}
          \overset{?}{=}\mathcal C_{\rm cont}\circ\mathcal I,\qquad
   \mathcal H_{\rm rec}[\{R_d,B_d,O_d\}_{d=0}^{D}].
\end{align} \tag{10.90}$$

Here $O_d$ is historical Occupancy, not a supplied probability density. The proposed stabilization and inheritance arrows do not give their values. The queried commutation is not the current bundle identity $\pi_E\circ I=C\circ\pi_E$: they even involve different compositions until a crosswalk is supplied. The bracketed harmonic expression names an argument family, but specifies no numerical functional or extremum. The current proof is retained without silently filling those gaps.

### 10.59 Horizon restriction and the precise current handoffs {#section-10-59}

The exact historical horizon witness is

$$\tau_H(y)=\tau(x(y)),\qquad
 \{\tau,\chi,W\}_{\rm bulk}
 \longleftrightarrow\{\tau_H,\chi_H,W_H\}_{\rm horizon}. \tag{10.91}$$

The first is scalar pullback along the specified embedding or coordinate assignment when those objects are defined. The second records a correspondence, not bijectivity, inverse evolution or a common restriction operator on three untyped fields. A putative inheritance square $\operatorname{res}_H\mathcal I_{\rm bulk}
=\mathcal I_H\operatorname{res}_H$ needs its own domains and proof. The title "oriented inheritance" alone does not prove a factorization of that map into an orientation operator and another inheritance map. In full, the additional proposed factorization chain is

$$\begin{align}
 &\operatorname{res}_H:(\tau,\chi,W)_{\rm bulk}
             \dashrightarrow(\tau_H,\chi_H,W_H),\\
 &\mathcal F_H:\mathcal O_H\dashrightarrow
                      \bigotimes_i\mathcal O_{H,i},\qquad
   \bigotimes_i\mathcal O_{H,i}\dashrightarrow
                      \mathcal O_{\rm continuum\ local},\\
 &\mathcal I_H^{\rm oriented}
             =\mathcal O_{\chi,H}\circ\mathcal I_H.
\end{align} \tag{10.92}$$

Only the separately specified scalar pullback is established here. The three-field restriction, factorization, continuum transition and orientation action require their own carriers and maps. The last identity is a source-proposed decomposition to test, not a conclusion from the word oriented.

Current COMPLETE GR/QMO supplies P3, the Inherited State Bundle; P4, Inheritance; A1, its bundle-projection compatibility; L1, the continuation-inheritance proof; P10, Boundary Projection; P11, the target object; and P12, its invariant residue. The T1 quantum-field construction and T3/T4 pipeline are reconstructed with their actual hypotheses in the quantum-gravity treatment. These current source sections replace the historical claim that only a title was available. Their scope does not imply the separate Hilbert-evolution intertwining target

$$\Pi_{\rm TS}U_{\rm PO}=U_{\rm QM}\Pi_{\rm TS} \tag{10.93}$$

for all proposed preobservable and quantum evolutions. The source-specific typing and convergence qualifications remain in the quantum chapter.

The supplied graviton/Time-Shell handoff checkpoint and current GR integration specification establish the native construction used in the extended graviton and unified-gravity treatments. The preserved relationship is time shell projection REALIZES Metric Perturbation, with the documented direction and conditions. The readable metric expression $g=\bar g+h$ and the specified projection of native perturbation are used there. A historical traversal from ER foam through helicon, graviton, continuity perturbation and projection to readable spacetime is provenance for that earlier graph; it is not imported wholesale as active edges or treated as one theorem.

The four broad historical translation candidates---phase to space, recursion to locality, chirality to orientation, and basin to field intensity---must be assessed at the level of their actual maps. A supplied current scoped construction is retained; no universal operator is invented for the remainder. Recursive engines, collective-coherence applications, local recursive ordering, collapse-gradient titles and recursive echoes do not add a Time-Shell mechanism merely by association. The source's original obligations remain recoverable in the complete mathematical corpus, while the current dependency ledger records which have a present construction and which remain localized questions.

### 10.60 Closure, horizon restriction and dynamical compatibility {#section-10-60}

The historical persistence closure and the current gravitational readout pose distinct questions. A closure map needs a domain, codomain and criterion for its output; chirality and any product operation must be typed on those carriers. Existence does not imply uniqueness, and uniqueness does not imply dynamical stability. A horizon restriction additionally needs its own factorization and compatibility with inherited states.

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

These are typed construction objectives, not a universal operator whose existence follows from the arrows. The pre-geometric, transduction and physical-readout levels distinguish the source from its carrier and from an observation. Logical priority is not automatically coordinate-time priority. The complete current Genesis definitions and proofs in Sections (10.1)--Section (10.6) replace the earlier introductory placeholders wherever their exact domains apply; they do not make every historical schematic arrow a realized physical map.

The historical chain from a gravitational Helicon mode through Graviton, continuity perturbation, Time-Shell readout, metric and curvature has its actual current construction in the graviton construction and the unified-gravity treatment. In particular,

$$\begin{equation}
 \delta C\xrightarrow{\Pi_T}h_{\mu\nu},\qquad
 g_{\mu\nu}=\bar g_{\mu\nu}+h_{\mu\nu}
\end{equation} \tag{10.95}$$

does not equate a Helicon, its selected mode, the Graviton and its metric image. The historical assertion that independent native spin--2 input had not been recovered is superseded in that current admitted construction. The same applies to the supplied sector stress closure. Neither correction supplies the separate Hilbert-space intertwiner, all physical realizations, or empirical evidence. The current QFT handoff, its complete tuple and conditional theorems are constructed in Chapter (147); the earlier introductory ten-field tuple is not a competing current specification.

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

### 10.63 Statistical information after a carrier is specified {#section-10-63}

Given probabilities $p_i\ge0$, $\sum_i p_i=1$, conventional entropy and relative entropy are

$$\begin{equation}
 H[p]=-\sum_i p_i\log p_i,\qquad
 D(p\Vert q)=\sum_{i:p_i>0}p_i\log\frac{p_i}{q_i}.
\end{equation} \tag{10.99}$$

The convention is $0\log0=0$; $D=+\infty$ when $p_i>0=q_i$. For compatible positive support, $-\log u\ge1-u$ gives

$$\begin{equation}
 D(p\Vert q)\ge\sum_{p_i>0}(p_i-q_i)\ge0.
\end{equation} \tag{10.100}$$

Equality requires $p=q$, including no unrepresented positive $q$ mass. This proves a comparison property of admitted distributions; it does not produce probabilities from an ontological distinction alone. For a differentiable normalized family with differentiation and integration justified, the classical Fisher form is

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

The historical schematic recursion is

$$\begin{equation}
 X_{d+1}=\mathcal R_d(X_d;\Omega_d),
\end{equation} \tag{10.103}$$

where $\Omega_d$ holds the declared environment and constraints. Depth can mean construction, refinement or dependency order; physical time requires a separate interpretation. For one autonomous self-map, definition by iteration proves by induction

$$\begin{equation}
 X_d=\mathcal R^dX_0,\qquad
 \mathcal R^{d+e}=\mathcal R^d\circ\mathcal R^e.
\end{equation} \tag{10.104}$$

An admitted equivalence on histories has the actual class construction

$$[h]_A=\{h'\in\mathcal H:h'\sim_A h\}. \tag{10.105}$$

The subscript $A$ records the chosen admissibility context. A map on these classes requires $h\sim_A h'\Rightarrow F(h)\sim_B F(h')$; only then does $[h]_A\mapsto[F(h)]_B$ define a representative-independent map. It supplies no preferred history in the class.

For nonautonomous maps $R_{j,i}:X_i\to X_j$, the law $R_{k,i}=R_{k,j}R_{j,i}$ is instead a compatibility requirement or a definition of the longer propagator. With partial maps it holds only on the common composition domain. Associativity of genuine function composition is not a proof that an unrelated source product is associative. A partial order and a directed acyclic dependency graph also do not determine temporal causation.

Typed inheritance maps $I_{j,i}:\mathfrak X_i\to\mathfrak X_j$ preserve a selected quantity exactly if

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

A fixed point can be unstable; an invariant can be constant along a moving orbit; survival of a homology class need not fix that orbit. These are not automatic definitions of native scalar persistence, visibility profiles, recovery persistence or the older potential. Their current scoped constructions appear in Sections 10.22 and Section (10.23).

For a candidate potential $V$, $V(X_{d+1})\le V(X_d)$ alone does not prove convergence or identify the invariant set. In finite-dimensional local dynamics a more concrete source criterion has a proof. Suppose $\mathcal R$ is $C^1$ near a fixed point and $\rho(D\mathcal R(X_*))<1$. Choose an equivalent norm with operator norm less than some $q<1$ for that derivative; continuity gives a smaller convex neighborhood with derivative norm at most $q'<1$. The mean-value integral then yields

$$\begin{equation}
 \|\mathcal R(X)-X_*\|\le q'\|X-X_*\|.
\end{equation} \tag{10.109}$$

A sufficiently small closed ball maps into itself, and induction gives $\|X_d-X_*\|\le(q')^d\|X_0-X_*\|$. This is a local attraction proof under its stated smooth finite-dimensional hypotheses, not a global native theorem or a spectral-only criterion for an arbitrary infinite-dimensional nonlinear problem.

### 10.65 Closure formulas and comparison dynamics {#section-10-65}

The older displayed family is retained with role labels:

$$\begin{equation}
 G_{\mathrm{org}}=\sum_{d=0}^DR_dB_dO_d,\qquad
 P_c=\Phi(G_{\mathrm{org}}),\qquad T_s=P_c\otimes C.
\end{equation} \tag{10.110}$$

The literal historical wording

$$\begin{equation}
 P_c=\lim(\text{Chirality Freedom}\to\text{Local Minimum})
\end{equation} \tag{10.111}$$

does not specify a topological limit or its variable. It remains a historical criterion phrase; the admitted current closure conditions are in Section 10.23. No unqualified equality of the closure operator, its state and its localized realization is introduced, and a localized persistent knot is not the entire Time Shell.

A conventional coupled-phase comparison is

$$\begin{equation}
 \dot\theta_i=\omega_i+\sum_jK_{ij}\sin(\theta_j-\theta_i).
\end{equation} \tag{10.112}$$

It is not the exact law of every source which mentions synchronization. Unitary quantum evolution instead obeys $\rho(t)=U(t)\rho(0)U(t)^\dagger$, $U^\dagger U=I$; cyclicity of trace proves normalization preservation. Invariance of a chosen subspace additionally requires its projector to commute with $U$. Vacuum regularity, tunneling amplitudes and stable post-transition topology remain separate conditions. Climatic, civilizational and narrative analogies introduce no further dynamics here.

## 10.66 A conditional route from incidence to geometry {#section-10-66}

The historical Planck Landscape scaffold records states, relations, admissibility and observables as

$$\begin{equation}
 \mathcal L_P=(\mathcal S,\mathcal R,\mathcal A,\mathcal O),\qquad
 \ell_P=\sqrt{\hbar G_N/c^3},\qquad\varepsilon=\ell_P/L.
\end{equation} \tag{10.113}$$

The tuple is a comparison record; the Planck unit does not prove a rigid lattice spacing or a continuum theorem. Current native substrate definitions and the finite Mote algebra retain their own source types. In particular, no catalog entry alone equates the landscape, a smooth manifold, a horizon and a Time Shell.

For a conventional complex order parameter $\Psi=R e^{i\theta}$, a locally defined phase gives $a_\theta=d\theta$. On a loop where $\Psi$ is nonzero and its normalized phase is a continuous map to $U(1)$,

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

For a fixed Euclidean measure, real coefficients, formal adjoint $D^*$ and boundary terms suppressed by the declared data, independent variation gives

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

Pairing the $(i,j)$ and $(j,i)$ summands proves the equality. Constants on each connected component form the kernel. Negative or directed weights need different assertions. With strictly positive lengths,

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

The boundary identity guarantees the denominator lies in the numerator. An inclusion or chain map induces homology maps because it preserves cycles and sends boundaries to boundaries. A native topology-induction rule $\mathfrak T:\mathcal S\to\mathbf{Comp}$ still needs its own construction and invariance under admitted presentation changes.

For an admitted four-dimensional Euclidean piecewise-flat simplicial model in $c=1$ units, the comparison Regge action is

$$\begin{equation}
 S_R=\frac1{8\pi G_N}\sum_h A_h\delta_h.
\end{equation} \tag{10.121}$$

Its signed Lorentzian or boundary version requires additional conventions. It is not the unique native microscopic action. A proposed continuum handoff $C_\varepsilon(\mathcal L_P)\to(M,g,\nabla,\ldots)$ requires a topology of convergence and control of observables; spectral, probabilistic and metric convergence are different claims. An ensemble may yield fluctuations rather than a single geometry.

For an admitted smooth manifold, compatible charts obey the transition map rule

$$\varphi_\beta\circ\varphi_\alpha^{-1}:
 \varphi_\alpha(U_\alpha\cap U_\beta)
 \longrightarrow\varphi_\beta(U_\alpha\cap U_\beta). \tag{10.122}$$

The inverse transition is $\varphi_\alpha\varphi_\beta^{-1}$, and on triple overlaps $\varphi_\gamma\varphi_\beta^{-1}
\varphi_\beta\varphi_\alpha^{-1}=\varphi_\gamma\varphi_\alpha^{-1}$. These identities follow by inverse composition on the overlap; the smoothness requirements belong to the atlas, not to graph adjacency.

The historical product statement $M\simeq\mathbb R\times\Sigma$ requires a global spacetime hypothesis, for example the smooth globally hyperbolic setting with a Cauchy temporal splitting. A local ADM chart does not by itself prove that global topology. In that declared setting one may label slices by $t\in\mathbb R$; no physical native time function is manufactured merely by writing a product.

The conventional target's charts, transition functions, geodesics, ADM decomposition, Bianchi identities and signed Gauss--Codazzi relations are derived in Chapter (146). In particular, the earlier universally printed plus sign in the extrinsic-curvature Gauss term is not used without the chosen normal norm and curvature convention. A smooth bulk is an assumption of those identities, not proof that every upstream state already is its hypersurface. Angular reduction $\mathcal R_\Omega:X_{\mathrm{up}}\to X_{\mathrm{red}}$ and an anchor $a:\mathcal S_{\mathrm{adm}}\to\mathcal M$ are similarly typed obligations until their maps and preserved invariants are supplied. The intended arrow repairs a typographic break in historical6.20; it supplies no previously missing map.

## 10.67 Projection, transduction and controlled inverse information {#section-10-67}

Let $\pi:X_{\mathrm{adm}}\to Y$. Its fibers and induced equivalence are

$$\begin{equation}
 \pi^{-1}(y)=\{x:\pi(x)=y\},\qquad
 x\sim_\pi x'\ \Longleftrightarrow\ \pi(x)=\pi(x').
\end{equation} \tag{10.123}$$

Equality in $Y$ directly proves reflexivity, symmetry and transitivity. The induced map $X_{\mathrm{adm}}/\!\sim_\pi\ \to\operatorname{im}\pi$ is a bijection: each class has one image, each image has a preimage, and equal images mean the same class. This identifies readable content, not a preferred representative in every fiber. Section 10.12 retains the current lift-selection conditions.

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

For discrete iterates, induction gives $TU_X^n=U_Y^nT$ on all common domains. This proves the consequence if the single-step identity is known; it does not prove that identity. In particular, $\Pi_{TS}U_{PO}=U_{QM}\Pi_{TS}$ remains a distinct quantum-domain obligation; the current classical/native Time-Shell metric construction does not complete it by an overloaded $\Pi$.

For a smooth $f:M\to N$, the tangent map and covector pullback are

$$\begin{equation}
 df_p:T_pM\to T_{f(p)}N,\qquad
 f_p^*:T^*_{f(p)}N\to T_p^*M,
 \qquad (f^*\omega)_p(v)=\omega_{f(p)}(df_pv).
\end{equation} \tag{10.127}$$

For forms the same evaluation on every argument gives $f^*:\Omega^k(N)\to\Omega^k(M)$. Composition satisfies $(g\circ f)^*=f^*g^*$ by substitution. Bulk-to-boundary restriction $\tau_H(y)=\tau(x(y))$ is such a scalar pullback; it is not the whole-object equality of a horizon and a Time Shell.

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

Because $P\hat k=0$, $P^2=P$ and $\operatorname{tr}P=2$, $\hat k^is^{TT}_{ij}=0$ and $\delta^{ij}s^{TT}_{ij}=0$. Conversely any symmetric transverse traceless tensor is fixed, proving idempotence on that space. The coefficient uses screen dimension two; it is not dimension independent. This conventional check complements the actual current native spin--2 proof in the graviton construction; it does not reopen its closure or manufacture a new upstream generator.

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

### 10.70 Approximate composition and sector preservation {#section-10-70}

For a metric $d_{Z_{k+1}}$, define the step discrepancy

$$\begin{equation}
 \delta_k(x)=d_{Z_{k+1}}(I_{k+1}T_kx,c_kI_kx).
\end{equation} \tag{10.135}$$

If $\delta_k\le\epsilon_k$ on the trajectory and $c_k$ is Lipschitz with constant $L_k$, the total comparison error satisfies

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

## 10.71 Evidence-preserving representation and the unresolved interfaces {#section-10-71}

The source realization graph records vertex types, edge types and status, schematically $\mathcal G_R=(V,E,\tau_V,\tau_E,\sigma)$. Its paths organize dependencies. They imply a composed mathematical map only where the relation algebra and domains authorize it; DEPENDS_ON, MODE_OF, REALIZES, REPRESENTS and an alias remain distinct. Similarly, a dependency closure is reachability through admitted edges, not a proof-producing operation merely by its name.

For recovery/representation maps $q_X,q_Y$, fidelity of an operation requires the actual square

$$\begin{equation}
 q_YF=\bar Fq_X.
\end{equation} \tag{10.138}$$

A transformation of evidence records may satisfy $R(x_*)=x_*$ at a fixed point or $R^2=R$ when idempotent on its admitted domain. Preservation of occurrence identities and their supporting witnesses is a property of that transformation, not proof that the assertions carried by those records are physically true.

Genesis language preserves identity, relation, inheritance, propagation, stabilization and aspect as distinct roles. The historical phrases GEN KOR EN, RIN TAL AEL, SHA DA REL, VEL VE TOR and EN AR EN retain their source glosses and grammatical scope; they are not substituted for the operators they describe. The native language treatment elsewhere in this part supplies the exact source contracts. A shared graph structure does not identify its mathematical realization with a physical ontology.

The remaining source questions are precise: the selected tests for a universal structural-zero claim; realization of each unsupplied coherence functional; topology-induction and continuum-limit maps; physical calibration and normalizations; the distinct quantum intertwiner and complete instance dynamics; and quantitative errors where only schematic inequalities are given. They do not negate the current native spin--2, sector stress, witnessed recovery, or the bounded corrected Mote/Fisher constructions already proved in their scopes. Conversely those constructions do not eliminate these separate questions.

### 10.72 An explicit norm for the discrete stability argument {#section-10-72}

The equivalent norm used in the reconstruction of "Recursion, Inheritance, and Persistence" (source §4.10) can itself be constructed. For a finite matrix $A$ with spectral radius less than one, choose $\rho(A)<r<q<1$. Jordan form bounds $\|A^n\|$ by a constant times a finite polynomial in $n$ times the largest eigenvalue modulus to the corresponding power; nilpotent blocks vanish after finitely many powers. Exponential decay absorbs each polynomial. Thus there is a finite $M$ with $\|A^n\|\le Mr^n$ for all $n\ge0$. Define

$$\|x\|_*:=\sum_{n=0}^{\infty}q^{-n}\|A^nx\|. \tag{10.139}$$

The bound proves convergence and $\|x\|\le\|x\|_*\le M(1-r/q)^{-1}\|x\|$. Homogeneity and the triangle inequality follow termwise, and the zeroth term gives positive definiteness. Reindexing gives

$$\|Ax\|_*=q\sum_{n=1}^{\infty}q^{-n}\|A^nx\|
            =q(\|x\|_*-\|x\|)\le q\|x\|_*. \tag{10.140}$$

Continuity of the derivative of the stated $C^1$ nonlinear map then gives a small neighborhood with derivative norm at most $q'<1$. Integrating its derivative on line segments gives the contraction estimate and invariant ball already used above. This supplies the missing norm construction without assuming that the original Euclidean operator norm is below one. It also explains why a nonnormal transient in the original norm need not contradict eventual attraction.

### 10.73 Scope of foundational realization {#section-10-73}

The distinction, inheritance and projection constructions have different domains. A rule for distinguishing two states requires separating observations; a recursive depth is not automatically a physical time. Persistence may mean invariance, recoverability or stability, and the selected meaning determines the theorem needed. A quotient requires compatibility with its equivalence relation, whereas a perturbation estimate requires a norm and a dynamics.

Recovering geometry from an incidence structure additionally requires a presentation-invariant construction, scale and limiting family. Dimension, signature, causal order and local Lorentz structure do not follow merely from the existence of a graph. A phase-to-metric or connection map must preserve the structures claimed for it. A native physical calibration and a controlled continuum theorem are extra requirements where a particular realization needs them.

These qualifications leave the proved Genesis readout, inherited history lifts, persistence constructions, finite mote partial isometry and supplied gravitational sector intact. Their hypotheses identify their scope. They neither instantiate every possible schematic arrow nor convert an algebraic construction into empirical evidence.

## 10.74 Vera: witnessed continuity and recovery {#section-10-74}

Vera studies a mathematical distinction that is easy to lose in an implementation: equal visible results need not be interchangeable occurrences. Its nine books organize provenance, dependency and closure, chronology, causal order, continuity protocols, recovery, anomalies, supersession and audit. Their cumulative edition preserves hypotheses, failed proposals and philosophical motivation as well as formal claims. An ethical commitment or an evocative diagram is not converted here into a mathematical theorem.

The numbered chapters of these books instantiate a common decorated-state argument. The extended treatises instantiate a common question-relative information argument. We prove those arguments with their complete hypotheses before using them in the distinct branches. A treatise entitled "Least Fixed Points", for example, supplies a preservation and no-erasure contract for that question; its title does not supply a fixed-point existence theorem. Every numbered occurrence remains separately linked to its full source in the source edition.

## 10.75 Decorated occurrences and the no-erasure proof {#section-10-75}

On a declared domain let an occurrence have the record

$$\begin{equation}
 \widetilde x=(x,H_x,W_x,A_x;P_x).
\end{equation} \tag{10.141}$$

The carrier is $x$, the retained History is $H_x$, the witness data are $W_x$, and $A_x$ records authority and context. The extended schema adds the persistence or closure contract $P_x$; the semicolon marks this extension of the four-field chapter schema. None of the fields is silently inferred from the carrier. A transition $\widetilde x\xrightarrow{f,w_f}\widetilde y$ may be partial. It is admitted only when source and target are typed, the required premises are available under the active authority, the invariant contract is preserved, an adequate witness exists or is reconstructible, and the output remains in the declared closure domain.

These conditions distinguish an available possibility, an admitted event and an event that actually occurred. In particular, a successful type check does not establish that a proposed witness exists. Composition requires that the output obligations of the first event discharge the input obligations of the second. For partial maps, its carrier domain is

$$\begin{equation}
 \operatorname{Dom}(g\circ f)
 =\{u\in\operatorname{Dom}f:f(u)\in\operatorname{Dom}g\},
\end{equation} \tag{10.142}$$

further restricted by the witness, authority and invariant conditions. The composite certificate retains both event certificates and the interface certificate. Equal endpoints alone do not discharge that interface.

Let $\sim_F$ denote the declared formal equivalence and $\sim_K$ a carrier equivalence. With compatible forgetful and readout maps the source records the implications

$$\begin{equation}
 \widetilde x\sim_F\widetilde y
 \ \Longrightarrow\ x\sim_K y
 \ \Longrightarrow\ \rho_R(x)=\rho_R(y).
\end{equation} \tag{10.143}$$

Compatibility is a hypothesis: an arbitrary readout need not respect an arbitrary chosen carrier relation. The reverse implications require separate information. Two histories may produce the same carrier while a later map is allowed after one history and forbidden after the other. The carrier is then insufficient for that continuation question.

**Theorem.**

Let $q:X\to Q$ be a map and let $x_1,x_2$ be distinct required antecedents with $q(x_1)=q(x_2)$. No function $r:Q\to X$ satisfies $r(q(x_i))=x_i$ for both $i=1,2$.

**Proof.**

Write $z=q(x_1)=q(x_2)$. A function assigns one value to $z$. The two required equalities would imply $x_1=r(z)=x_2$, contrary to the hypothesis. If recovery is required only up to an equivalence, the same argument applies when the two antecedents belong to distinct required equivalence classes. No contradiction arises if the recovery contract intentionally identifies those classes. ◻

This is the full argument behind the separation proposition and no-erasure theorem in every numbered Vera chapter. It is an information statement, not a claim that every physical transformation is irreversible. An external witness may distinguish the antecedents, but then the input to recovery is richer than $q(x)$ alone.

For example, $1+1$, $3-1$ and $0+2$ evaluate to the same number. Their decorated outputs $(2,H_{1+1})$, $(2,H_{3-1})$ and $(2,H_{0+2})$ need not be identical occurrences. Arithmetic does not decide whether their derivations are relevant to the active question. If all admitted future questions ignore the derivation, the quotient can be appropriate; if one continuation depends on it, that quotient is too coarse.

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

### 10.79 Chronology and causal order {#section-10-79}

Chronology retains occurrence order. Chronology and Causal Order separately asks which ordering relations are actually licensed. The History append law

$$\begin{equation}
 H_{n+1}=H_n\cdot E_n
\end{equation} \tag{10.148}$$

requires an admitted event $E_n$ and an earned composition law. Its index is compositional succession, not automatically clock time. In a finite acyclic precedence model, a serialization is obtained by repeatedly removing a minimal remaining event. Such an event exists: otherwise following predecessors in a finite set would repeat a vertex and form a cycle. Removing it preserves acyclicity, so induction constructs a linear extension. Different choices of unrelated minimal events can give different serializations; neither becomes a unique physical time order without more structure. A timestamp list does not by itself establish causal dependence.

Recurrence of $\rho(X_n)$ does not imply recurrence of the full occurrence. In a path model two loops can return to one carrier with different words or windings. Chronology records the actual occurrence; causal-order analysis tests the admitted dependence. The books' proposal that History can precede a temporal reading is kept as a typed research question, not resolved by renaming an index "time".

### 10.80 Continuity protocols and recovery {#section-10-80}

A handoff must preserve the information needed for the receiving contract. If the next admissible family is $\mathcal A(\widetilde x)$, then restoring only $x$ is insufficient whenever two possible decorations over $x$ give different admissible families. This follows from the no-erasure theorem applied to the future-admissibility question. It does not require that every historical detail always remain active.

Recovery must name its equivalence. Exact recovery requires a left inverse on the admitted inputs. Recovery up to $\sim$ requires only $r(q(x))\sim x$, together with preservation of any future contract being claimed. A checksum and a readable file can certify part of an implementation's recovery record, but not a missing mathematical selector or lost witness. A valid reconstruction certificate records source identities, dependencies, relevant order, invariants, authority, equivalence, integrity checks and the final verification predicate.

### 10.81 Anomalies, supersession and audit {#section-10-81}

Anomaly Reports distinguishes a rejected claim from an unavailable test, an unresolved witness and a type failure. Historical aliasing occurs when different histories share one readout and are then treated as the same state for a history-sensitive operation. The counterexample is structural: take two decorated states with one carrier, and permit the next event only after the first history. The projected states agree while the admissibility answers differ.

Supersession and Reconciliation changes which record is authoritative without rewriting which record occurred. Reconciliation at a readout level is weaker than reconciliation of formal identity. If $q(x)=q(y)$ but $x\not\sim_F y$, declaring the two reconciled without naming the quotient discards a live distinction. A new authority assignment must therefore identify its scope and dependent claims; it is not a deletion of the earlier path.

Audit Logs records the first failed obligation and the evidence for that classification. Type failure, missing premise, insufficient witness, authority mismatch, closure escape, History loss, Resolution collapse, alias collision and silent reconciliation are different results. The audit must also test whether an asserted next-state rule drops History despite its domain's demonstrated path dependence. Repeated copies of one source are not independent support merely because they have separate paths. These are obligations on an auditable construction; a populated log is not a theorem that every logged claim is correct.

## 10.82 Open continuity families and History-dependent updates {#section-10-82}

The v4 correction explicitly withdraws an exhaustive two-way continuity taxonomy. The recorded family is denoted

$$\begin{equation}
 \mathfrak C_{\mathrm{cont}}(X,H,\Gamma,D,R,P,\ldots).
\end{equation} \tag{10.149}$$

Its twenty listed candidates concern path, composition, History, identity, admissibility, domain, closure, provenance, witnesses, Resolution, readout, relations, structure, recursion, branches, orientation or chirality, information, causality, topology in its strict sense, and transformations of path-objects. This is a non-exhaustive list of question types. Even the lower-bound statement of twenty distinct relations presupposes witnesses distinguishing them; twenty names alone do not prove pairwise inequivalence.(All nine Vera masters, v4 "Continuity as an Open Family" and "Open-Landscape Doctrine". The canonical continuity-family display retains the subscript $\mathrm{cont}$, distinct from the Genesis Cradle. )

Continuity does not entail continuability. A permitted transition $X_0\to X_1$ may preserve its declared invariant while $\operatorname{Gen}(X_1)=\varnothing$. Nor does closure alone ensure indefinite succession: a closed domain can contain terminal states. To prove a nonterminating path requires additional hypotheses, such as an explicit admissible successor rule on all reached states. No such rule follows from the word "closure".

For a value $v$ the v4 presentation example supplies

$$\begin{align}
 \mathcal P_v&=\{p:\operatorname{eval}(p)=v\},\notag\\
 E_v&=\{(p,q):p\to q\text{ is admitted by the chosen rules}\}.
\end{align} \tag{10.150}$$

The transformations $3-1\to1+1\to2+0\to2$ require rules even though every presentation evaluates to two. Equality of evaluations does not create an edge. If paths themselves become objects, $\Gamma_0\Rightarrow\Gamma_1$ requires a new typed transformation and its own equivalence; the promotion is not automatic.

The v9 interface makes the remaining update question explicit:

$$\begin{align}
 X_n&=(C_n,\chi_n,\mathfrak h_n,\mathcal A_n),\notag\\
 X_{n+1}&=\mathcal G_D(X_n,H_n),\qquad
 H_{n+1}=H_n\cdot E_n.
\end{align} \tag{10.151}$$

The components are provisional configuration, chirality, inherited traversal and domain-admissibility data. In the supplied source $\mathcal G_D$ is *open and not yet earned*. It names the missing mechanism; it is not a finished equation of motion. The formal counterexamples above show why History may be needed, but they do not construct this generator. Likewise $\rho(X_i)=\rho(X_j)$ need not imply $H_i=H_j$. The philosophical commitments about guardianship, understanding and walkable History remain explicitly philosophical. They motivate questions and preservation choices without supplying physical laws or decision algorithms.

## 10.83 Time-Space realizations and inherited organization {#section-10-83}

## 10.84 Distinct constructions and their domains {#section-10-84}

The native $3+(1+1)$ organization is not five ordinary spatial coordinates. Local realization and global continuity can be modeled through a fibered Time-Space; inherited recursion can separately be modeled by a lift between unit spheres. These constructions have different maps and domains. Agreement of dimensions establishes neither their equivalence nor a physical identification.

The local/global architecture uses

$$S2\longrightarrow T5\xrightarrow{\pi}S3. \tag{10.152}$$

Here $S2$, $T5$ and $S3$ denote the declared domains. For $p\in S3$, a local projection is denoted $\Sigma_p\simeq S2$, with restricted chirality $\chi_p=\chi|_{\Sigma_p}$. Quantum fields, GR, ER foam and local chirality are represented within that local projection. The local readout relationships are

$$\rho_{Q,p}(\chi_p)\longrightarrow\mathrm{QFT}_p,
\qquad
\rho_{G,p}(\chi_p)\longrightarrow\mathrm{GR}_p,
\qquad
\rho_{ER,p}(\chi_p)\longrightarrow\mathrm{ER}_p. \tag{10.153}$$

Thus the proposed local correspondence is $\mathrm{QFT}_p\leftarrow\chi_p\rightarrow\mathrm{GR}_p$. It does not place ER foam or Helicon on a newly invented global vertical ladder. The inherited native gravitational construction continues to specify the gravitational modes and their readable metric within its admitted domain.

Global continuity is a separate question. For a path $\gamma$ in $S3$, the pullback is

$$W_\gamma=\gamma^*(T5). \tag{10.154}$$

On a locally trivial path neighborhood, the bundle construction gives $W_\gamma\simeq S2\times I$ and assigns the oriented boundary

$$\partial W_\gamma=\Sigma_\alpha\cup(-\Sigma_\beta). \tag{10.155}$$

These are the hypotheses under which this corridor description applies. They do not choose a global trivialization. The local Einstein compatibility target is

$$G_{\mu\nu}[\rho_{G,p}(\chi_p)]
=8\pi G\,T_{\mu\nu}[\rho_{Q,p}(\chi_p),\rho_{G,p}(\chi_p)]. \tag{10.156}$$

This is a compatibility target for two local representations. The displayed equality does not itself construct the maps or prove that every microscopic state realizes it. Horizontal continuity and sector intertwining remain separate conditions.

## 10.85 A conditional suspension lift {#section-10-85}

The sphere construction is explicitly a candidate formalization of inherited recursive organization. In this construction, $S^3$ and $S^4$ are unit spheres with their stated equations. Let $q=(x,y,z,w)\in S^3$ and $\nu\in[-1,1]$. Define the lift by

$$L_{34}(q,\nu)
=\big(\sqrt{1-\nu^2}\,x,
\sqrt{1-\nu^2}\,y,
\sqrt{1-\nu^2}\,z,
\sqrt{1-\nu^2}\,w,\nu\big). \tag{10.157}$$

Its norm identity is exact:

$$\|L_{34}(q,\nu)\|^2=(1-\nu^2)\|q\|^2+\nu^2=1. \tag{10.158}$$

At fixed $\nu$, the cross-section is a three-sphere of radius $\sqrt{1-\nu^2}$. At $\nu=\pm1$, that cross-section collapses to one pole. This is the suspension construction $S^4\simeq\Sigma S^3$, used to lift inherited structure rather than append an independently interpreted visible coordinate.

On the admitted angular branch, write $\nu=\sin\sigma$, with $-\pi/2\leq\sigma\leq\pi/2$, so $\cos\sigma\geq0$. Then

$$Q_4(q,\sigma)=(\cos\sigma\,q,\sin\sigma). \tag{10.159}$$

The equator at $\sigma=0$ recovers the original $S^3$ ordering object. The two endpoint values contract its cross-section to the corresponding organizational poles. The angular branch is specified because $\sqrt{1-\sin^2\sigma}=|\cos\sigma|$, not an unrestricted signed cosine.

## 10.86 The nested geometric law {#section-10-86}

Let $n=(n_x,n_y,n_z)\in S^2$, where $S^2$ here is the unit sphere, and let $\tau$ be its ordering angle. The first lift is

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

Consequently $X^2+Y^2+Z^2+W^2+V^2=1$. The inherited geometric sector is $(X,Y,Z)$; $W$ is the inherited ordering coordinate; $V$ records organization of that ordering. The letter $W$ is a coordinate in this construction, not the ER adjacency matrix. The coordinate $V$ is not identified with chirality itself. Chirality continues to constrain orientations, admissible paths and histories.

No particular chart on the unit two-sphere is required. For a stereographic chart,

$$D=1+u^2+v^2,
\qquad
n_x=\frac{2u}{D},\quad
n_y=\frac{2v}{D},\quad
n_z=\frac{u^2+v^2-1}{D}. \tag{10.162}$$

Substitution gives the corresponding local four-parameter sphere representation. A chart is a representation of the stated geometry; it does not establish an additional physical dimension or a physical clock.

## 10.87 Constraint weights and recovery {#section-10-87}

The nonnegative squared-coordinate weights $p_X=X^2,\ldots,p_V=V^2$ sum to one. Their grouped form is

$$G=X^2+Y^2+Z^2=\cos^2\sigma\cos^2\tau,
\quad O=W^2=\cos^2\sigma\sin^2\tau,
\quad C=V^2=\sin^2\sigma,
\qquad G+O+C=1. \tag{10.163}$$

These letters are local grouping labels. The weights are dimensionless constraints; an interpretation as probabilities, energy densities or masses would require an additional typed map. Normalization alone does not supply it.

Away from the poles, the recovery map is

$$\Pi_{43}(X,Y,Z,W,V)
=\frac{(X,Y,Z,W)}{\sqrt{1-V^2}},
\qquad |V|<1. \tag{10.164}$$

Direct substitution gives $\Pi_{43}(L_{34}(q,\nu))=q$. At $V=\pm1$, the denominator vanishes because the whole cross-section was collapsed. Coordinate-only recovery of $q$ is then impossible. A history-compatible realization must preserve ancestry through the pole event, declare an identity-changing event, or exclude exact pole traversal. The local inverse cannot silently be extended to those poles.

If $F_3$ is an admitted recursion on $S^3$ and $\mathcal G$ is the admitted organization update, the set-valued lift is

$$F_4(L_{34}(q,\nu))
=\{L_{34}(q',\nu'):q'\in F_3(q),\
\nu'\in\mathcal G(q,\nu,H)\}. \tag{10.165}$$

Here $\mathcal G$ is the organization update, distinct from the grouped coordinate weight $G$. Every listed output satisfies the sphere constraint. A well-defined recursion on the collapsed quotient must additionally respect the pole--History guard and the admitted representative data. Resolution, Bandwidth, History, Persistence, Chirality and topological admissibility remain independent filters. The sphere equation does not replace them, provide empirical validation, or identify the Time Shell with a Riemann sphere.

## 10.88 Further mathematical specializations {#section-10-88}

The following constructions retain their own carriers and hypotheses. They refine the preceding argument where the indicated realization applies; a comparison model does not become a native dynamical law by sharing its notation.

## 10.89 Operative identity {#section-10-89}

The current working Time Shell candidate is governed by the preserved Genesis ruling:

> The Time Shell is the Planck-horizon boundary and translation domain through which upstream Planck-Landscape organization becomes readable as quantum fields, locality, orientation, field intensity, and spacetime geometry.

This is a an adopted definition, not an exact recovered definition, a typed identity theorem, or a proved physical law. Its formal role in this volume is therefore a qualified candidate identity:

$$\mathfrak{T}_{\mathrm{S}}
:\quad
\mathcal{O}_{\mathrm{{PL}}}
\dashrightarrow
\{\mathcal{Q},\mathcal{L},\mathcal{R}_{\chi},\mathcal{I}_{F},\mathcal{G}\}. \tag{10.166}$$

Equation (10.166) is an adopted definition expressed as publication notation. The dashed arrow records incomplete typing. The five outputs denote quantum-field readability, locality, chirality-derived orientation, field-intensity organization, and readable geometry. No single operator realizing all five translations has been recovered.

## 10.90 Whole object versus localized realization {#section-10-90}

The frozen 07D review preserves the decisive guardrail

$$\operatorname{Identity}(\mathfrak{T}_{\mathrm{S}})
\neq
\operatorname{OnePersistentERFoamKnot}. \tag{10.167}$$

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

The representation alias Planck horizon translator and recovered bulk-to-horizon restrictions support an interface, translator role, and working correspondence. They do not establish the missing typed identity

The 06D target disposition is PARTIALLY_RECOVERED: the corpus contains exact association and restriction machinery, but no exact typed identity record. The broader Genesis ruling therefore remains a candidate ontological placement rather than a source-proved equivalence.

## 10.93 Translation-domain scope {#section-10-93}

The Time Shell is not merely a boundary surface. In the working candidate it is also the domain in which upstream variables become downstream readable structures. The scope can be partitioned as

$$\mathfrak{T}_{\mathrm{S}}
=
\mathfrak{B}_{\mathrm{H}}
\cup
\mathfrak{D}_{\mathrm{trans}}
\cup
\mathfrak{P}_{\mathrm{proj}}
\cup
\mathfrak{R}_{\mathrm{loc}}, \tag{10.169}$$

where the terms denote horizon interface, translation domain, projection role, and localized-realization sector. Equation (10.169) is a proposed formulation: it is an organizational decomposition, not a claim that these subsets or their union have been formally constructed.

## 10.94 Projection is a role, not yet one complete operator {#section-10-94}

The source corpus distinguishes Time Shell, time shell projection, and Time-Shell Projection Operator. Their neighborhoods overlap heavily, but construction overlap and dependency overlap do not prove equality:

$$\mathfrak{T}_{\mathrm{S}}
\neq
\Pi_{\mathrm{TS}}
\neq
\operatorname{Graph}(\Pi_{\mathrm{TS}}). \tag{10.170}$$

Equation (10.170) is a proposed formulation enforcing representation-versus-identity distinctions. The Time Shell is the object under review; a projection operator is a map associated with it; a projection graph records relations involving that map. The still-missing intertwining law and operator typing are treated separately in Chapter 10.

The current COMPLETE gravity construction has a narrower, defined role: the admitted continuity solution is read by the Time Shell into a metric/source packet, and the smooth translator preserves that packet. Chapter 10 develops its fixed-point response and optional mode-image inverse. This retains the whole-object distinction and does not turn the gravity readout into the unrestricted quantum intertwiner (10.227).

## 10.95 Exact localized working construction {#section-10-95}

The recovered screenshot evidence preserves the working equation

$$P_c=\Phi\!\left(\sum_{d=0}^{D}R_d B_d O_d\right). \tag{10.171}$$

It is also historical screenshot-only evidence. The source visibly names $\Phi$ as Closure Operator, but gives no domain, codomain, threshold behavior, or proof.

## 10.96 Exact shell-realization equation {#section-10-96}

The companion source gives

$$T_s=P_c\otimes C. \tag{10.172}$$

It supplies an exact visible persistence-closure-to-shell construction. It does not supply a typed persistent-knot-to-shell map, and the mathematical meaning of $\otimes C$ remains unresolved.

## 10.97 Role separation {#section-10-97}

The Genesis notation ruling organizes the candidate roles as

$$G_{\mathrm{org}}
\xrightarrow{\ \Phi\ }
P_c
\xrightarrow{\ \otimes C\ }
T_s,
\qquad
\Phi\neq P_c. \tag{10.173}$$

Equation (10.173) is an adopted notation convention. $G_{\mathrm{org}}$ is curator notation for the organizational aggregate, not exact source notation and not the complete Genesis Field. Bare $P$, calligraphic $\mathcal{P}$, $\Phi$, and $P_c$ remain version-specific and must not be silently identified.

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

The first term is governed by a Genesis identity ruling, the second by recovered working equations with incomplete typing, and the third by deterministic representation structure plus unresolved operator mathematics. The next chapters recover persistence closure, regime structure, chirality-coupled localization, horizon restriction, projection requirements, and the quantum-field handoff without erasing those distinctions.

## 10.101 Organizational aggregate {#section-10-101}

The recovered persistence construction begins with recursive organization across depth. The 07C notation ruling introduces a curator symbol that keeps this aggregate distinct from the complete Genesis Field:

$$G_{\mathrm{org}}=\sum_{d=0}^{D}R_d B_d O_d. \tag{10.177}$$

Equation (10.177) is an adopted notation convention. $R_d$, $B_d$, and $O_d$ are source labels for Resolution, Bandwidth, and Occupancy at recursive depth $d$. The source record does not yet supply carrier spaces, units, or a multiplication law for their juxtaposition.

## 10.102 Closure-operator formulation {#section-10-102}

The first exact visible working equation is

$$P_c=\Phi\!\left(\sum_{d=0}^{D}R_d B_d O_d\right). \tag{10.178}$$

The screenshot explicitly names $\Phi$ as Closure Operator. It does not define the domain, codomain, threshold rule, continuity, idempotence, or fixed-point behavior of $\Phi$.

## 10.103 Closure-to-shell formulation {#section-10-103}

The companion source gives

$$T_s=P_c\otimes C. \tag{10.179}$$

It assigns chirality $C$ an explicit role in producing a localized Time Shell realization from persistence closure. The operation $\otimes$ is not typed and must not be presumed to be an ordinary tensor product.

## 10.104 Expanded closure variant {#section-10-104}

One historical screenshot combines the preceding relations:

The same relation is displayed in equation (10.87).

Its substitution is structurally natural once (10.178) and (10.179) are read together, but the source does not prove that all terms share compatible mathematical types.

## 10.105 Calligraphic-P candidate {#section-10-105}

The strongest candidate identified in another screenshot is

$$T_s=\mathcal{P}\!\left(\sum_{d=0}^{D}R_d\cdot B_d\cdot O_d\right)\otimes C. \tag{10.180}$$

The source calls it a candidate rather than a theorem. Calligraphic $\mathcal{P}$ is retained exactly and is not silently identified with $\Phi$, bare $P$, or the closure result $P_c$.

## 10.106 Reduced historical form {#section-10-106}

The recovered reduced form is

$$T_s=\mathcal{P}(G)\otimes C,
\qquad
G=\sum_{d=0}^{D}R_d B_d O_d. \tag{10.181}$$

The text-native ladder supplies a convergent $P(G)$ version. That convergence is evidence of shared organization, not proof that the operator symbols have identical types.

## 10.107 Chirality-freedom criterion {#section-10-107}

The text-native supporting document preserves a distinct limit statement:

$$P_c=\lim\!\left(\mathrm{Chirality\ Freedom}\to\mathrm{Local\ Minimum}\right). \tag{10.182}$$

Equation (10.182) is a candidate rendering of the persistence-closure criterion. The exact source wording is "Pc = lim(Chirality Freedom -\> Local Minimum)." It remains a candidate closure criterion rather than the definition of $\Phi$.

## 10.108 Candidate role separation {#section-10-108}

The operative notation ruling is

$$G_{\mathrm{org}}
\xrightarrow{\ \Phi\ }
P_c
\xrightarrow{\ \otimes C\ }
T_s,
\qquad
\Phi\neq P_c. \tag{10.183}$$

Equation (10.183) is an adopted notation convention. $\Phi$ occupies the candidate operator role, $P_c$ the candidate output or state role, and $T_s$ the localized realization role. Bare $P$, calligraphic $\mathcal{P}$, $\Phi$, and $P_c$ remain distinct until source typing establishes a relationship.

## 10.109 What closure would require mathematically {#section-10-109}

A typed closure operator would normally require a carrier $\mathcal{X}_{\mathrm{org}}$, a target $\mathcal{X}_{P}$, and a declared criterion:

$$\Phi:\mathcal{X}_{\mathrm{org}}\to\mathcal{X}_{P},
\qquad
\operatorname{Closed}(G)
\Longleftrightarrow
\mathcal{C}_{\Phi}(G)=\mathrm{true}. \tag{10.184}$$

Equation (10.184) is a proposed formulation naming missing obligations. No domain, codomain, predicate, threshold, fixed point, or stability theorem is invented. The equation makes the absence explicit.

The later native persistence scalar is not a retroactive definition of this screenshot operator. The current selected source uses $\operatorname{PersScalar}$, a T4 lock operation and a stated vacuum subtraction to define mass and history energy, as set out in Chapter 12. A scalar persistence value, the earlier closure state $P_c$, and the operator $\Phi$ have different source roles. No equality between them follows from the shared word persistence, and the old chirality-dependent closure expression is not overwritten by the later scalar construction.

## 10.110 Closure and admissibility {#section-10-110}

The recovered T5 evidence visibly states that closure makes matter and Time Shells admissible. The minimal evidence boundary is

$$P_c=1
\Longrightarrow
\bigl(\operatorname{Adm}_{M},\operatorname{Adm}_{\mathrm{TS}}\bigr)
\quad\text{candidate only}. \tag{10.185}$$

Neither admissibility predicate is typed, and necessity, sufficiency, uniqueness, and stability remain unproved.

## 10.111 Closure and proto-locality {#section-10-111}

The selected constructions Proto-Locality: The First Signs of Division, Locality as an Entanglement Pattern, and Locality Reinterpreted: Factorization Through the Lattice place locality consequences near the closure problem. A qualified factorization picture is

$$\mathcal{X}_{\mathrm{pre}}
\xrightarrow{\ \Phi\ }
\mathcal{X}_{\mathrm{persistent}}
\dashrightarrow
\bigotimes_{i}\mathcal{X}_{i}^{\mathrm{local}}. \tag{10.186}$$

The dashed arrow records that no exact localization operator or factorization theorem was recovered from these assigned identifiers. representation titles are navigation evidence, not mathematical proof.

## 10.112 Recursive drift and synchronization {#section-10-112}

The constructions Definition of Recursive Drift and Recursive Harmonics and Layer Synchronization suggest two failure modes of a closure candidate: unresolved drift across depth and loss of inter-layer synchronization. A diagnostic pair may be written

$$\Delta_{\mathrm{drift}}(d,d+1),
\qquad
\Delta_{\mathrm{sync}}(d,d+1). \tag{10.187}$$

No norm, threshold or dynamics is assigned to these symbols without a defining equation.

## 10.113 Closure obligations {#section-10-113}

The unresolved mathematical package is

$$\mathfrak{O}_{\mathrm{closure}}
=
(\operatorname{Dom}\Phi,
\operatorname{Cod}\Phi,
\operatorname{Type}P_c,
\mathcal{C}_{\Phi},
\operatorname{Type}C,
\operatorname{Type}\otimes,
\operatorname{Stability},
\operatorname{Uniqueness}). \tag{10.188}$$

Equation (10.188) is a proposed formulation preserving the frozen unresolved ledger. Elegance or convergence among source variants does not close any of these obligations.

## 10.114 Consequences and domain {#section-10-114}

Persistence closure is recovered as a coherent candidate construction with exact historical equations, but not as a completed operator theory:

$$\boxed{
\text{exact working variants}
+\text{candidate role separation}
+\text{unresolved typing and proof}
}. \tag{10.189}$$

The next chapter places this construction inside the T0-T7 and R0-R7 natural regimes while preserving the historical difference between the visual and text-native ladders.

## 10.115 Natural-domain ladder {#section-10-115}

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
P_c(T_k)=\mathrm{false}
\quad\text{in the recovered candidate model}. \tag{10.191}$$

It does not prove that every possible Time Shell model must use a binary closure state.

## 10.117 T5: persistence closure {#section-10-117}

The exact text-native label is "T5 - Persistence Closure (Matter & Time Shell Admissible)." The visual source separately states "Persistence Closure Event," "Matter Admissible," and "Time Shell Admissible." The shared candidate transition is

$$T_5:
\quad
P_c=1,
\qquad
\operatorname{Adm}_{M}=\mathrm{true},
\qquad
\operatorname{Adm}_{\mathrm{TS}}=\mathrm{true}. \tag{10.192}$$

The predicates are not typed, and the source supplies neither a threshold proof nor necessity and sufficiency conditions.

These T-labels belong to the historical visual/text ladder. The selected current native version-3 mass formulation separately admits a T4 locked core $K$ and a T5 formation $Y=\operatorname{Form}_5(K)$ that retains that core. Its source accounting is $\varepsilon_P E_{\mathrm{hist}}(K\to Y)=M_5(Y)-M_4(K)$. The historical statement "T4: near closure" cannot therefore be imposed as a denial of the current source's T4 lock. Their shared labels do not establish an identity of regime definitions or state predicates. The current T4/T5 construction governs its admitted mass histories; the earlier ladder remains explicitly historical.

## 10.118 Self-sustaining transition {#section-10-118}

The text-native core thesis says that T5 is the point at which persistent recursive topology becomes self-maintaining and Time Shells become admissible. The candidate transition condition is therefore

$$\operatorname{SelfMaintain}(\mathcal{R}_{\mathrm{top}})
\Longrightarrow
\operatorname{ClosureEvent}(T_5). \tag{10.193}$$

Equation (10.193) is a proposed formulation constrained by exact source wording. It does not define SelfMaintain, prove the implication, or identify a unique control parameter.

## 10.119 The downstream R-regime {#section-10-119}

The text-native source uses "R0-R7 - Stable Inheritance & Localized Ordering." The visual source instead uses "T5-R7" and includes "Persistent Recursive Topology," "Stable Inheritance," "Localized Ordering," and "Observable Time Shell." The common downstream content is

$$\mathcal{R}_{\mathrm{post}}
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

$$d\in\{0,1,\ldots,D\},\qquad G_{\mathrm{org}}=\sum_{d=0}^{D}R_d B_d O_d. \tag{10.196}$$

The depth range is a proposed indexing convention; the aggregate retains the declared Resolution, Bandwidth and occupancy factors. The regime labels are not thereby identified with depth labels.

## 10.122 Occupancy and stabilization {#section-10-122}

Recursive occupancy provides the source construction for $O_d$, while recursive stabilization is a source description with one equation unit and a small vertical neighborhood. Their candidate roles can be kept separate:

$$O_d\in\mathcal{O}_d,
\qquad
\operatorname{Stab}:\mathcal{R}_d\dashrightarrow\mathcal{R}_{d+1}. \tag{10.197}$$

The dashed arrow marks an uncompleted stabilization map: its norm and convergence theorem must be supplied.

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

Equation (10.199) is a proposed formulation naming a possible proof obligation. The word "Lemma" in a canonical title is not evidence that hypotheses and proof have been recovered.

## 10.125 Recursive harmonic functional {#section-10-125}

A recursive harmonic functional could measure cross-layer coherence. Its defining equation is not fixed here; a diagnostic placeholder is

$$\mathcal{H}_{\mathrm{rec}}[\{R_d,B_d,O_d\}_{d=0}^{D}]. \tag{10.200}$$

Equation (10.200) is a proposed formulation and intentionally defines no functional form. It prevents a title-level construction from being misreported as recovered dynamics.

## 10.126 Boundary of the regime model {#section-10-126}

The regime model recovers ordering and status language, but not a dynamical law:

$$\operatorname{RecoveredRegimeLabels}
\neq
\operatorname{TransitionDynamics}
\neq
\operatorname{StabilityProof}. \tag{10.201}$$

Missing elements include a control parameter, threshold, topology on the state space, transition rate, reversibility rule, and observational discriminator.

## 10.127 Consequences and domain {#section-10-127}

The validated working sequence is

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

$$T_s=P_c\otimes C. \tag{10.203}$$

The source establishes that chirality participates in the candidate construction. It does not define the domain or codomain of $C$, the type of $P_c$, or the mathematical operation denoted by $\otimes$.

## 10.129 Candidate localization chain {#section-10-129}

The frozen Time Shell candidate preserves the narrower emergence chain

$$G_{\mathrm{org}}
\xrightarrow{\ \Phi\ }
P_c
\xrightarrow{\ \otimes C\ }
T_s^{\mathrm{loc}}. \tag{10.204}$$

Equation (10.204) is an adopted notation convention with $T_s^{\mathrm{loc}}$ marking localized realization in this chapter. The superscript is publication notation. It prevents the localized construction from being mistaken for the whole Planck-horizon translation-domain identity.

## 10.130 Identity guardrail {#section-10-130}

The localization claim is constrained by

$$T_s^{\mathrm{loc}}
\in
\operatorname{Realizations}(\mathfrak{T}_{\mathrm{S}}),
\qquad
\operatorname{Identity}(\mathfrak{T}_{\mathrm{S}})
\neq
\operatorname{OneERFoamKnot}. \tag{10.205}$$

Equation (10.205) is a proposed formulation carrying the Genesis scope ruling. The first relation places a localized realization in its realization family; it does not assert a strict subset or a recovered classification theorem. The second is the operative identity guardrail.

## 10.131 Chirality as orientation carrier {#section-10-131}

The 06D translation-law matrix classifies chirality-to-orientation collectively as a candidate formulation. The candidate role is

$$\mathcal{X}_{\chi}
\dashrightarrow
\mathcal{X}_{\mathrm{oriented}},
\qquad
C\mapsto\operatorname{Orient}(C). \tag{10.206}$$

The dashed arrow records that a general typed translation law, proof, and uniqueness result have not been recovered. The relation is not final canon.

## 10.132 Recursive chirality evolution {#section-10-132}

A possible recursive chirality evolution is denoted

$$C_{d+1}=\mathcal{U}_{\chi,d}(C_d;R_d,B_d,O_d). \tag{10.207}$$

This introduces a candidate map with the stated inputs. It does not determine the function $\mathcal U_{\chi,d}$ or claim that this exact law has been derived from the native construction.

## 10.133 Occupancy upgrade {#section-10-133}

Its potential role is therefore recorded only as an open interface:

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

## 10.135 The missing knot-to-shell map {#section-10-135}

The 07D evidence disposition remains STILL_UNRESOLVED for a typed persistence-knot-to-shell realization map. The missing object is

$$\mathcal{L}_{K\to S}:
\mathcal{X}_{K}
\longrightarrow
\mathcal{X}_{T_s^{\mathrm{loc}}}. \tag{10.210}$$

Equation (10.210) is a proposed formulation naming the exact gap. No source supplies its formula, domains, codomains, admissibility rules, or proof that every persistent knot realizes a Time Shell.

This historical universal knot-to-shell question is broader than the current admitted T4-core-to-T5 formation. The latter retains its actual source predicates and history; it does not prove that every persistent ER knot is a Time Shell, nor identify the whole Time Shell with one knot.

## 10.136 Inheritance morphism {#section-10-136}

It supports inheritance as a substantial upstream structure, but the formal relation to localization remains absent:

$$\mathcal{I}:\mathcal{X}_d\dashrightarrow\mathcal{X}_{d+1},
\qquad
\mathcal{L}_{K\to S}\circ\mathcal{I}
\overset{?}{=}
\mathcal{I}_{S}\circ\mathcal{L}_{K\to S}. \tag{10.211}$$

It identifies an inheritance-compatibility obligation rather than claiming a commuting square has been proved.

## 10.137 Recursive inheritance and continuity {#section-10-137}

Recursive continuity and persistence must be defined under the same identity and admissibility conditions before they can support an inheritance claim. Their conjunction alone is not a proof of stability. A stable inheritance result requires the evolution law and a proof that the relevant invariants survive its admitted steps.

## 10.138 Compositional and oriented inheritance {#section-10-138}

The historical source declares Axiom A5 --- Compositional Inheritance as "Axiom A5 - Compositional Inheritance" and Primitive P5 --- Oriented Inheritance as "Primitive P5 - Oriented Inheritance." Their title-level organization suggests

$$\mathcal{I}_{\mathrm{oriented}}
=
\mathcal{O}_{C}\circ\mathcal{I}_{\mathrm{comp}}. \tag{10.212}$$

Equation (10.212) is a proposed formulation, not the content of a recovered axiom. Canonical titles must not be mistaken for formal statements.

## 10.139 Recursive expansion and collapse regions {#section-10-139}

The localization model must therefore keep expansion and collapse propagation as adjacent but unclosed interfaces:

$$\mathcal{E}_{\mathrm{rec}}
\dashrightarrow
\mathcal{P}_{\mathrm{collapse}}
\dashrightarrow
T_s^{\mathrm{loc}}. \tag{10.213}$$

Neither arrow is a recovered map.

## 10.140 Localization obligations {#section-10-140}

The unresolved package is

$$\mathfrak{O}_{\mathrm{loc}}
=
(\operatorname{Type}C,
\operatorname{Type}\otimes,
\mathcal{L}_{K\to S},
\operatorname{Adm}_{S},
\operatorname{Uniqueness},
\operatorname{Stability},
\operatorname{InheritanceCompatibility}). \tag{10.214}$$

No missing type, operator, predicate, or proof is filled by inference.

## 10.141 Consequences and domain {#section-10-141}

The strongest evidence-aware conclusion is

$$\boxed{
\text{chirality participates exactly in the working shell construction}
\quad+\quad
\text{the localization map remains untyped}
}. \tag{10.215}$$

The historical Phi-and-tensor-C localization candidate is not a proved universal law; this typing boundary does not negate the current native locked-core, formation or gravity-readout constructions. Chapter 10 next examines the Planck-horizon interface without converting a representation alias into typed identity.

## 10.142 Missing typed identity {#section-10-142}

A Planck-horizon interface and a Time Shell need not be identical objects.

Translation, restriction and correspondence describe possible relations between them. A typed identity or equivalence does not follow from those roles.

## 10.143 Exact horizon pullback {#section-10-143}

The horizon restriction is

$$\tau_H(y)=\tau(x(y)). \tag{10.216}$$

It expresses a bulk quantity $\tau$ evaluated along the embedding or coordinate assignment $x(y)$ to obtain horizon data $\tau_H$.

## 10.144 Exact bulk-horizon correspondence {#section-10-144}

The bulk and horizon quantities are related by the declared correspondence

$$\{\tau,\chi,W\}_{\mathrm{bulk}}
\longleftrightarrow
\{\tau_H,\chi_H,W_H\}_{\mathrm{horizon}}. \tag{10.217}$$

It preserves a correspondence among the temporal or phase quantity $\tau$, chirality $\chi$, and the source quantity $W$. The double arrow does not specify bijectivity, invertibility, or dynamics.

## 10.145 Restriction interpretation {#section-10-145}

Equations (10.216) and (10.217) support a restriction picture

$$\operatorname{res}_{H}:
(\tau,\chi,W)_{\mathrm{bulk}}
\dashrightarrow
(\tau_H,\chi_H,W_H). \tag{10.218}$$

The dashed arrow marks incomplete typing: the source does not provide the bulk space, horizon space, regularity class, or proof that all three fields share one restriction operator.

## 10.146 Interface rather than identity {#section-10-146}

The evidence supports the scoped relation

$$\mathfrak{T}_{\mathrm{S}}
\supset
\mathfrak{I}_{H},
\qquad
\mathfrak{I}_{H}
\sim
\operatorname{PlanckHorizonInterface}, \tag{10.219}$$

where $\mathfrak{I}_{H}$ denotes the candidate horizon-facing sector of the Time Shell. Neither inclusion nor similarity is claimed as a recovered set-theoretic or categorical theorem.

## 10.147 Horizon readability {#section-10-147}

The broader Genesis ruling places the Time Shell at the boundary through which Planck-Landscape organization becomes readable. A type-neutral publication decomposition is

$$\mathcal{O}_{\mathrm{PL}}
\xrightarrow{\ \operatorname{res}_{H}\ }
\mathcal{O}_{H}
\dashrightarrow
\mathcal{O}_{\mathrm{readable}}. \tag{10.220}$$

The first arrow is motivated by exact restriction evidence; the second remains the broader candidate translation problem.

## 10.148 Proto-locality at the interface {#section-10-148}

It nevertheless names the exact conceptual issue at the horizon boundary: whether upstream organization factors into locally readable sectors. The missing map is

$$\mathcal{F}_{H}:
\mathcal{O}_{H}
\dashrightarrow
\bigotimes_{i}\mathcal{O}_{H,i}. \tag{10.221}$$

No factorization theorem is inferred from the object title.

## 10.149 Continuum locality {#section-10-149}

The candidate downstream limit is

$$\bigotimes_i\mathcal{O}_{H,i}
\dashrightarrow
\mathcal{O}_{\mathrm{continuum\ local}}. \tag{10.222}$$

A continuum limit, scaling law, topology, and convergence proof remain absent from the selected construction.

## 10.150 Inheritance across the interface {#section-10-150}

The interface problem asks whether inherited structure is preserved under restriction:

$$\operatorname{res}_{H}\circ\mathcal{I}_{\mathrm{bulk}}
\overset{?}{=}
\mathcal{I}_{H}\circ\operatorname{res}_{H}. \tag{10.223}$$

Equation (10.223) is a proposed formulation naming a commutation obligation. Its validity requires the stated domains and a proof of compatibility.

## 10.151 Oriented inheritance {#section-10-151}

An orientation-sensitive interface may be modeled by

$$\mathcal{I}_{H}^{\mathrm{oriented}}=\mathcal{O}_{\chi,H}\circ\mathcal{I}_{H}. \tag{10.224}$$

This is a proposed composition. The orientation action and inheritance map need compatible domains; the existence of the two separate relation roles does not derive this exact formula.

## 10.152 Interface obligations {#section-10-152}

The Planck-horizon interface remains incomplete in precisely delimited ways:

$$\mathfrak{O}_{H}
=
(\operatorname{Type}H,
\operatorname{Dom}\operatorname{res}_{H},
\operatorname{Cod}\operatorname{res}_{H},
\mathcal{F}_{H},
\operatorname{ContinuumLimit},
\operatorname{InheritanceCompatibility},
\operatorname{TypedIdentity}). \tag{10.225}$$

The final TypedIdentity entry remains missing and must not be backfilled from the alias.

## 10.153 Consequences and domain {#section-10-153}

The evidence-aware interface is

$$\boxed{
(\tau,\chi,W)_{\mathrm{bulk}}
\longleftrightarrow
(\tau_H,\chi_H,W_H)_{\mathrm{horizon}}
\quad\text{without recovered whole-object identity}
}. \tag{10.226}$$

Equation (10.226) is a proposed formulation anchored to exact equations (10.216) and (10.217). Chapter 10 next examines the projection and intertwining requirements that would be needed to turn interface data into a dynamical bridge.

## 10.154 Projection is not yet intertwining {#section-10-154}

The recovered Time Shell record contains several projections, restrictions, and dependency arrows. None of those forms, by itself, establishes the dynamical compatibility demanded by an intertwining theorem. The central open relation is

$$\Pi_{\mathrm{TS}}U_{\mathrm{PO}}=U_{\mathrm{QM}}\Pi_{\mathrm{TS}}. \tag{10.227}$$

Equation (10.227) is an intertwining target. A proof requires a fully specified physical state class and compatible operators. The general extension beyond the stated hydrogen construction remains unresolved.

## 10.155 The two paths that must agree {#section-10-155}

The requirement compares two orders of operation. One evolves an upstream Planck-organizational state and then projects it into a readable quantum description; the other projects first and evolves inside the quantum description. Their intended comparison can be displayed as

$$\begin{aligned}
\mathcal{S}_{\mathrm{PO}}&\xrightarrow{\ U_{\mathrm{PO}}\ }\mathcal{S}_{\mathrm{PO}},\\
\Pi_{\mathrm{TS}}\downarrow\quad&\qquad\quad\downarrow\Pi_{\mathrm{TS}},\\
\mathcal{S}_{\mathrm{QM}}&\xrightarrow{\ U_{\mathrm{QM}}\ }\mathcal{S}_{\mathrm{QM}}.
\end{aligned} \tag{10.228}$$

Equation (10.228) is a proposed formulation that exposes the typing obligations implicit in (10.227). The spaces and arrows are placeholders, not recovered definitions. A commutative diagram cannot be promoted from a desired equation until the domains, codomains, admissible states, and operator regularity are supplied.

## 10.156 The recovered upstream operator {#section-10-156}

The same targeted recovery retained an explicit upstream operator form,

$$U_{\mathrm{PO}}(\Psi)=\Chi(\Psi\otimes T)\circ R_c. \tag{10.229}$$

It names an action involving a state $\Psi$, a Time-Shell-related object $T$, a composition with $R_c$, and a map $\Chi$. Its recovery does not settle whether $T$ is the entire Time Shell, a representation, or a state parameter. Nor does it type $\Chi$, $R_c$, or the tensor product for the physical class required by (10.227).

## 10.157 The minimum typing contract {#section-10-157}

A mathematically meaningful intertwining claim requires at least

$$U_{\mathrm{PO}}:\mathcal{D}_{\mathrm{PO}}\to\mathcal{D}_{\mathrm{PO}},\qquad
\Pi_{\mathrm{TS}}:\mathcal{D}_{\mathrm{PO}}\to\mathcal{D}_{\mathrm{QM}},\qquad
U_{\mathrm{QM}}:\mathcal{D}_{\mathrm{QM}}\to\mathcal{D}_{\mathrm{QM}}. \tag{10.230}$$

Equation (10.230) is a proposed formulation stating a necessary type pattern. It does not identify the spaces with Hilbert spaces, algebras, bundles, or state manifolds. Those choices remain source-dependent. The equality in (10.227) also needs a declared sense of equality: pointwise, operator, weak, distributional, approximate, or equivalence modulo a gauge relation.

## 10.158 Projection admissibility {#section-10-158}

Projection requires a specified admissible domain, codomain and rule; a downstream quantity alone does not define the map. Let $\mathcal{A}_{\mathrm{TS}}$ denote, provisionally, the class on which a Time-Shell projection is admissible. Then the admissibility guard is

$$\Psi\in\mathcal{A}_{\mathrm{TS}}\Longrightarrow \Pi_{\mathrm{TS}}(\Psi)\ \mathrm{is\ defined}. \tag{10.231}$$

The corpus has not supplied the complete predicate defining $\mathcal{A}_{\mathrm{TS}}$. Persistence closure, chirality coupling, inheritance compatibility, and boundary readability are candidate ingredients, but their conjunction is not a recovered theorem.

## 10.159 Recursive occupancy projection {#section-10-159}

Its title motivates a provisional signature,

$$\Pi_{\mathrm{occ}}:\mathcal{R}\to\mathcal{O}, \tag{10.232}$$

where $\mathcal{R}$ is recursively organized input and $\mathcal{O}$ is occupancy data. Equation (10.232) is a proposed formulation, not a recovered representation declaration. The missing domain, codomain, invariants, and relationship to $\Pi_{\mathrm{TS}}$ prevent the construction from completing the bridge.

## 10.160 Inheritance through projection {#section-10-160}

A projection compatible with inheritance would need a relation of the form

$$\Pi_{\mathrm{TS}}\circ I_{\mathrm{PO}}
=I_{\mathrm{QM}}\circ\Pi_{\mathrm{TS}}, \tag{10.233}$$

where $I_{\mathrm{PO}}$ and $I_{\mathrm{QM}}$ are typed inheritance operations. It names the compatibility test without asserting that either operation has been recovered. The earlier horizon chapter posed the analogous restriction question; here the obligation is extended from data preservation to dynamical inheritance.

## 10.161 The exact downstream projection equation {#section-10-161}

A separate recovered gravity path contains

$$\Pi_T(\delta C)=h_{\mu\nu}. \tag{10.234}$$

Equation (10.234) holds with its original proof boundary retained. It maps a continuity perturbation to a weak-field metric perturbation in the recovered path. It does not identify $\Pi_T$ with $\Pi_{\mathrm{TS}}$ in (10.227), and it does not prove their equivalence. The distinction between a source-specific perturbation projection and a universal Time-Shell-to-quantum projection is essential.

The current GR construction specifies its admitted continuity fixed point separately from the universal target (10.227):

$$q_* = \mathcal R_C[\delta C_m+\mathcal F_g(q_*)],
\qquad g=\bar g+\Pi_T(q_*). \tag{10.235}$$

This is the native feedback/readout composition. Assume an admitted fixed-point branch already exists and is differentiable in the varied input. Where the actual maps are differentiable, hold their other parameters fixed and define $B=D\mathcal R_C|_{\delta C_m+\mathcal F_g(q_*)}$, $A=B\,D\mathcal F_g|_{q_*}$. The chain rule gives $\delta q_*=B\delta(\delta C_m)+A\delta q_*$. If $I-A$ is invertible on the admitted variation space,

$$\delta q_*=(I-A)^{-1}B\delta(\delta C_m),\qquad
\delta g=D\Pi_T|_{q_*}(I-A)^{-1}B\delta(\delta C_m). \tag{10.236}$$

Additional explicit parameter dependencies contribute their own variation terms. This local response formula is not a proof of fixed-point existence or global convergence. The decoded packet preserves the independently supplied stress tensor and boundary/gauge/unit data; the finite typed round-trip proof in Chapter 12 applies on its matched smooth domain.

The optional Hilbert-sector representation supplies a different precise inverse. The source contract is $T_g=\Pi_TP_{\mathrm{TT}}$, $T_g^\dagger T_g=P_g$. Restricting to the native gravitational sector gives an isometry $S$ with

$$S^\dagger S=I,\qquad \mathcal Y_g=\operatorname{im}S,
\qquad S^{-1}|_{\mathcal Y_g}=S^\dagger|_{\mathcal Y_g},
\qquad Q_g=SS^\dagger. \tag{10.237}$$

For $y=Sx$, $S^\dagger y=x$, proving the stated inverse. Also $Q_g^2=S(S^\dagger S)S^\dagger=Q_g$, and $Q_g^\dagger=Q_g$. Thus $Q_g$ is the orthogonal projector onto the image, not the identity on an arbitrary larger target space. For a domain-compatible operator $A_g$, its represented action is $\widetilde A_g=SA_gS^\dagger$, and $\widetilde A_gSx=SA_gx$. A product obeys $\widetilde A_g\widetilde B_g=S A_gB_gS^\dagger$ on the common admitted domain.

These identities prove operation transport for this sector. They neither invert a trace-out quantum channel nor identify a quantum state with a classical metric. Transverse-traceless selection belongs to the radiative sector; the complete static/source metric is not replaced by its TT part. Consequently this concrete correspondence preserves the native readable spin-2 construction while leaving the unrestricted physical intertwiner (10.227) a separate question.

An inverse for the retained representation context must not be applied after discarding that context. The supplied endpoint calculation makes this concrete for the separate component readout $g=g_0+\alpha\,d\tau\otimes d\tau+g_\chi+\lambda\Xi W\Xi^T$. At fixed background and couplings its full differential is

$$\delta g=\alpha\bigl[d(\delta\tau)\otimes d\tau+d\tau\otimes d(\delta\tau)\bigr]
+\delta g_\chi+\lambda\Xi(\delta W)\Xi^T
+\lambda(\delta\Xi)W\Xi^T+\lambda\Xi W(\delta\Xi)^T. \tag{10.238}$$

The last two terms vanish only when the covectors are fixed under that variation; context-dependent background/coupling terms must also be restored when varied. This formula is a differential of the supplied readout, not an added microscopic selection law. A full-action comparison additionally retains the explicit ER-action derivative. Thus a fixed-context matrix inverse, the mode-image inverse (10.237), and a complete native dynamical equivalence are three distinct claims. The admitted packet/readout proof remains valid on its stated domain. The chapters "Time-Shell Metric Projection," "Gravity-Matter Closure" and "Dark Matter as Relational Geometry" give the differential cancellation example, the full variational chain rule and the metric-factorization/graph-spectrum comparison, respectively.

## 10.162 ER geometry and locality {#section-10-162}

The construction supports a conceptual placement of ER geometry near the locality problem but not a complete functor from ER adjacency to local observables. A conservative requirement is

$$\Pi_{\mathrm{loc}}:\mathcal{G}_{\mathrm{ER}}^{\mathrm{adm}}
\to\mathcal{L}_{\mathrm{readable}}, \tag{10.239}$$

with preservation conditions stated separately. Neither the admissible ER class nor the readable-locality codomain is recovered as a complete typed object in the assigned evidence.

## 10.163 Recursive engines and collective coherence {#section-10-163}

Their titles may suggest applications of recursive projection at other scales, but they cannot establish the Time-Shell bridge. The evidence boundary is

$$\mathrm{construction\ association}\not\Rightarrow\mathrm{typed\ projection}. \tag{10.240}$$

It prevents chapter-assigned application objects from inflating mathematical completeness.

## 10.164 Proof obligations {#section-10-164}

The remaining contract can be collected without solving it:

$$\mathfrak{P}_{46}=
\{\mathcal{D}_{\mathrm{PO}},\mathcal{D}_{\mathrm{QM}},
\operatorname{Dom}\Pi_{\mathrm{TS}},\operatorname{Cod}\Pi_{\mathrm{TS}},
\operatorname{Type}U_{\mathrm{PO}},\operatorname{Type}U_{\mathrm{QM}},
\mathrm{EqualitySense},\mathrm{IntertwiningProof}\}. \tag{10.241}$$

Additional obligations include the physical state class, gauge behavior, extension beyond hydrogen, regularity, normalization, stability, and the relationship among the several recovered projection symbols.

## 10.165 Consequences and domain {#section-10-165}

The recovered evidence establishes an exact target equation, an exact upstream operator expression, a downstream perturbation projection, and typed recorded dependency placement. It does not close the bridge:

$$\boxed{\Pi_{\mathrm{TS}}U_{\mathrm{PO}}=U_{\mathrm{QM}}\Pi_{\mathrm{TS}}}
\quad\mathrm{remains\ a\ stated\ but\ unproved\ requirement}. \tag{10.242}$$

Chapter 10 therefore approaches the quantum-field handoff as a partially recovered construction, not as a consequence already proved here.

## 10.166 The exact handoff object {#section-10-166}

The adopted source definition specifies the Canonical Quantum-Field Handoff Object required at the quantum-field interface; the current COMPLETE authority preserves this interface contract without making every upstream realization a completed instance:

$$Q=(M,F,\pi_F,h,\nabla,R_{\nabla},\Gamma,\mathcal{A},\mathbb{P},\mathcal{S}). \tag{10.243}$$

Here $M$ is the projective target manifold, $F$ a finite-rank complex vector bundle over $M$, $\pi_F$ its projection, $h$ a Hermitian metric, $\nabla$ a compatible connection, $R_{\nabla}$ its curvature, $\Gamma$ a field section, $\mathcal{A}$ an observable algebra, $\mathbb{P}$ a spectral projection family, and $\mathcal{S}$ a quantum action functional. The tuple is an interface object, not a replacement for quantum field theory.

## 10.167 Membership in the input class {#section-10-167}

The exact source separately defines a Quantum-Field Input Class $\mathcal{Q}$. Membership requires the tuple's constituents and their compatibility conditions:

$$Q\in\mathcal{Q}. \tag{10.244}$$

It prevents a collection of similarly named fields from being called a handoff object without satisfying the bundle, metric, connection, curvature, observable, spectral, and action requirements.

## 10.168 Boundary projection {#section-10-168}

The recovered construction begins with a persistent boundary $\partial\Xi$ and an exact boundary projection

$$\Pi:\partial\Xi\longrightarrow M. \tag{10.245}$$

It gives the boundary and target types for this specific construction. It does not, merely by notation, identify $\Pi$ with the still-untyped universal $\Pi_{\mathrm{TS}}$ from Chapter 10.

## 10.169 The target manifold {#section-10-169}

With $G_{\Pi}$ the admissible projection-symmetry group, the exact source defines

$$M=\partial\Xi/G_{\Pi},\qquad \Pi(x)=[x]. \tag{10.246}$$

The quotient distinguishes persistent organizational structure from its projected geometric representation. The source further states conditional local projective models for real or complex residue fibres and adopts the complex projective case at the quantum-field interface.

A quotient set is not automatically a smooth manifold. In the usual smooth group-action setting, a free proper action gives the relevant smooth quotient; other actions can produce singular or stratified spaces and require separate treatment. Equation (10.246) therefore retains the source's admissibility hypotheses rather than using quotient notation as a smoothness proof.

## 10.170 Invariant residue {#section-10-170}

For $p\in M$, the fibre over $p$ is $\Pi^{-1}(p)$. The organizational content preserved by admissible projection is

$$F_p=\operatorname{Inv}\!\left(\Pi^{-1}(p)\right). \tag{10.247}$$

The word residue here means invariant organizational information, not leftover matter or energy. This distinction makes $F_p$ a candidate fibre for the subsequent quantum-field bundle without treating the whole boundary as a local field state.

## 10.171 From fibres to a bundle {#section-10-171}

The local residues assemble under the source's bundle requirements as

$$\pi_F:F\longrightarrow M,\qquad F_p=\pi_F^{-1}(p). \tag{10.248}$$

Equation (10.248) is the stated mathematical expression of the exact bundle role in $Q$. A rigorous construction still needs transition functions, regularity, rank, and compatibility with $h$, $\nabla$, and $R_{\nabla}$. The handoff definition states the required completed structure; it does not make every boundary projection automatically produce it.

## 10.172 The structured-time pipeline {#section-10-172}

The source defines a structure-preserving organization map from the Structured Temporal Manifold into the input class:

$$\mathcal{H}:T\longrightarrow\mathcal{Q}. \tag{10.249}$$

The source explicitly says that $\mathcal{H}$ is not a physical time-evolution operator. It maps admissible structured temporal organization into input form and does not, by itself, select the distinguished object $Q$.

## 10.173 A later working field construction {#section-10-173}

A later field construction uses

$$\Gamma=\Pi_{\chi}\!\left(H[\chi]\right). \tag{10.250}$$

Equation (10.250) holds in a later working correspondence. It relates a chirality-dependent Helicon quantity to a projected field section. The formula is relevant to the handoff bundle, but its operator typing and its identification with the canonical $\Gamma$ component remain source-dependent.

## 10.174 The missing Time-Shell morphism {#section-10-174}

The decisive evidence boundary is that $Q$ is exactly defined while the canonical Time-Shell-to-$Q$ morphism is not. The desired composition may be named provisionally as

$$\mathfrak{q}_{\mathrm{TS}}:\mathcal{D}_{\mathrm{TS}}\longrightarrow\mathcal{Q}, \tag{10.251}$$

The required morphism must map admissible Time-Shell outputs into the complete input class of $Q$. Neither that general map nor an identity between the boundary construction and the entire Time Shell is established by the displayed target.

The current gravity-specific smooth translator and the optional gravitational mode-image inverse do not, by themselves, fill every component of the general quantum-field input tuple. They solve the declared gravity correspondence on their admitted domains, without equating a metric packet with a quantum field state or creating the unrestricted canonical Time-Shell-to-Q morphism.

## 10.175 Scope of the field handoff {#section-10-175}

Exact evidence includes the definition of $Q$, the boundary quotient, invariant residue, a navigation path, and later projection or bundle constructions. The absent item is the fully typed canonical morphism with proof.

## 10.176 Genesis inheritance and the dependency spine {#section-10-176}

They support the organizational requirement that a handoff preserve recoverable dependency structure:

$$\mathfrak{q}_{\mathrm{TS}}(I\xi)
\sim I_Q\!\left(\mathfrak{q}_{\mathrm{TS}}(\xi)\right). \tag{10.252}$$

Equation (10.252) is a proposed formulation, not a recovered inheritance theorem. The equivalence relation, both inheritance operations, and their compatibility with $Q$ require explicit types.

## 10.177 Observer-relative locality {#section-10-177}

That graph density supports relevance to readable localization, but density is not a local-coordinate construction. A handoff must declare how an observer sector $o$ reads a projected state:

$$\rho_o:Q\longrightarrow Q_o. \tag{10.253}$$

The construction does not, by itself, decide whether observer-relative locality changes the object, its representation, or only its accessible observables.

## 10.178 ER networks and locality {#section-10-178}

Their titles locate ER connectivity and entanglement near the locality problem, but they cannot be used as a derivation of the handoff:

$$\mathrm{ER\ graph\ relevance}\not\Rightarrow Q\ \mathrm{construction}. \tag{10.254}$$

A valid bridge would need an admissible ER state class, a boundary projection, an invariant-residue rule, and bundle compatibility.

## 10.179 Recursive drift and echo {#section-10-179}

Their assigned role is diagnostic: drift asks whether recursive evolution leaves the admissible mathematical manifold, while echo suggests information returned or reiterated through recursion. The conservative closure test is

$$\mathcal{H}(T_{\mathrm{adm}})\subseteq\mathcal{Q}. \tag{10.255}$$

Stability under repeated action remains an additional, unproved requirement.

## 10.180 Handoff obligations {#section-10-180}

The missing contract is

$$\mathfrak{H}_{47}=
\{\operatorname{Dom}\mathfrak{q}_{\mathrm{TS}},
\operatorname{Cod}\mathfrak{q}_{\mathrm{TS}},
\mathrm{Admissibility},\mathrm{BundleAssembly},
\mathrm{InheritanceCompatibility},\mathrm{Uniqueness},\mathrm{Proof}\}. \tag{10.256}$$

It keeps the exact definition of $Q$ separate from the missing theorem that a Time-Shell state produces one.

## 10.181 Consequences and domain {#section-10-181}

The scientific boundary can be stated without weakening either side:

The final chapter of Volume V collects the Time Shell's models, recovered evidence, and open typing without promoting this incomplete handoff to a theorem.

## 10.182 One object, several scoped models {#section-10-182}

The recovered Time Shell corpus does not reduce to one diagram. It contains a Planck-horizon interface model, a persistence-closure emergence construction, boundary and bubble analogies, ER-foam and persistent-knot realizations, historical phase-field and superfluid or vortex representations, a gravity-projection path, and a quantum-field handoff construction. Their scope relation is

$$\mathfrak{M}_{\mathrm{TS}}=
\{\mathfrak{M}_{\mathrm{horizon}},\mathfrak{M}_{\mathrm{closure}},
\mathfrak{M}_{\mathrm{ER}},\mathfrak{M}_{\mathrm{fluid}},
\mathfrak{M}_{\mathrm{gravity}},\mathfrak{M}_{Q}\}. \tag{10.257}$$

The set is a model register, not a claim that all members are equivalent. Historical versions and current candidates remain distinct until a typed correspondence is recovered.

## 10.183 Mathematical authority {#section-10-183}

The operative equations and their derivations govern the construction on their stated domains. An inherited formulation is not retained as a simultaneous law when it has been superseded. The remaining Time-Shell operator questions are separate from the supplied native spin-two and action-derived scalar-sector results.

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

The lost but framework-generated screenshot artifact supplies the exact working construction

$$P_c=\Phi\!\left(\sum_{d=0}^{D}R_dB_dO_d\right),\qquad
T_s=P_c\otimes C. \tag{10.260}$$

The Genesis notation ruling separates the roles

$$G_{\mathrm{org}}\xrightarrow{\ \Phi\ }P_c
\xrightarrow{\ \otimes C\ }T_s,\qquad \Phi\neq P_c. \tag{10.261}$$

Equation (10.261) is an adopted notation convention. $G_{\mathrm{org}}$ is curator notation; historical $P$, $\mathcal{P}$, $\Phi$, and $P_c$ remain distinct.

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

$$\tau_{\mathcal{H}}(y)=\tau(x(y)),\qquad
\{\tau,\chi,W\}_{\mathrm{bulk}}
\longleftrightarrow
\{\tau_{\mathcal{H}},\chi_{\mathcal{H}},W^{(\mathcal{H})}\}_{\mathrm{horizon}}. \tag{10.264}$$

It defines restriction and states a bulk-horizon correspondence. It does not establish a typed identity between a Planck Horizon and the Time Shell.

## 10.189 Gravity projection model {#section-10-189}

The current recorded dependency route is recovered as

The continuity perturbation is an explicit intermediate node. The path is not one theorem or one source-level derivation. Its attached exact equations include

$$\Pi_T(\delta C)=h_{\mu\nu},\qquad
g_{\mu\nu}=\bar g_{\mu\nu}+h_{\mu\nu}. \tag{10.265}$$

Equation (10.265) holds with original proof boundaries retained.

The current native feedback/readout, finite smooth packet translation and gravitational mode-image inverse are derived in the chapters "Translation into Conventional Mathematics" and "Projection and Intertwining Requirements". These are source-scoped mathematical constructions beyond the old graph route. They retain the independent source tensor and the native spin-2 sector while leaving universal microscopic and quantum-field-interface questions separately qualified.

## 10.190 Translation-law candidates {#section-10-190}

A later semantic-recovery source states four translations:

$$\mathrm{phase}\to\mathrm{space},\quad
\mathrm{recursion}\to\mathrm{locality},\quad
\mathrm{chirality}\to\mathrm{orientation},\quad
\mathrm{basin}\to\mathrm{field\ intensity}. \tag{10.266}$$

Equation (10.266) is a candidate formulation. No four fully typed operators, domains, codomains, normalization conventions, compatibility conditions, or proofs were recovered. The four laws therefore remain candidates independently, even though they converge with the broader identity ruling.

## 10.191 Projection and quantum handoff {#section-10-191}

Two central limits remain:

$$\Pi_{\mathrm{TS}}U_{\mathrm{PO}}=U_{\mathrm{QM}}\Pi_{\mathrm{TS}}
\quad\mathrm{is\ unproved}, \tag{10.267}$$

And

The object $Q$, boundary projection, quotient manifold, and invariant residue are exact, but the canonical Time-Shell-to-$Q$ morphism remains absent.

## 10.192 Recursive ordering and local state {#section-10-192}

A conservative typed target is

$$\mathcal{O}_{\mathrm{rec}}:
\mathcal{S}_{\mathrm{local}}\to\mathcal{S}_{\mathrm{ordered}}. \tag{10.268}$$

The state spaces, ordering relation, stability criterion, and connection to the recovered T5 regime remain open.

## 10.193 Collapse gradients and recursive echoes {#section-10-193}

These titles suggest stability, return, and inheritance questions, but their evidence boundary is

$$\mathrm{assigned\ thematic\ construction}
\not\Rightarrow
\mathrm{Time\ Shell\ mechanism}. \tag{10.269}$$

No unsupported universe-lineage or recursive-echo claim is imported into the operative Time Shell model.

## 10.194 Domain and compatibility conditions {#section-10-194}

A complete Time-Shell realization requires its closure criterion, admissibility conditions and localization map. A knot-to-shell or shell-to-field map must specify its domain and prove the required intertwining relation. Existence of a proposed map does not establish its necessity, sufficiency, uniqueness, stability or physical realization.
