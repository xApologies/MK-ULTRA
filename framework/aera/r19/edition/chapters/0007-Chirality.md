# Chapter 7 --- Chirality Fabric {#chapter-7}

Chirality occurs on several carriers. Genesis assigns a handedness to the mote layer, defines a seed through ordered boundary and inheritance, and equips organizational states with chirality transport. The Fabric collects local organization and compatible gluing data. These constructions have different domains: the shared word chirality does not identify a binary value, a smooth organizational space or an oriented geometric object. Chromatic scalar fields have their own action and are not the organizational Chirality Map.

## 7.1 Ordered seed, admissible composition and the Fabric {#section-7-1}

The label $\mathrm{PrimeAbsent}$ gives Prime Zero its non-existence role. The cradle $\mathrm{CradlePair}$ keeps both positions in the ordered construction.

The current Genesis mathematics-only core starts with the roles

$$\begin{equation}
 0:=\mathrm{PrimeAbsent},\qquad \mathrm{CradlePair}:=0|0.
\end{equation} \tag{7.1}$$

The boundary has ordered addresses. Thus $A|B$ and $B|A$ are not identified unless the declared symmetry or quotient admits reversal. The chirality seed is the minimal ordered orientation data induced by the Cradle under address-preserving recursive self-inheritance. This is ordered geometry; it asserts neither particle helicity nor a spinor field. The chain $0\to |\to\mathrm{CradlePair}\to\mathrm{SeedOrient}_{\rm seed}$ records those dependencies, not a numerical time evolution.

The oriented occupancy words are

$$\begin{equation}
 \texttt{RIGHT}=01101001,\qquad \texttt{LEFT}=10010110.
\end{equation} \tag{7.2}$$

They are complementary words, each of weight four: digitwise addition is the all-one word. Equal weight therefore does not distinguish their arrangements. These facts follow by inspecting the eight positions. No integer magnitude or spacetime tensor is assigned to the words. A bridge from a word to a particular bottom-layer diagonal requires its serialization order; the words alone do not settle provisional orientation names.

The subscript r denotes the relative placement $\mathrm{OrientEmb}$. The output $\mathrm{CellJoin}_c$ requires an admitted input pair and a rule for constructing the resulting cell.

For cells $C_a,C_b$ and a relative orientation embedding $\mathrm{OrientEmb}$, the recovered composition is partial:

$$\begin{equation}
 C_a\mathbin{\cdot_r}C_b=\mathrm{CellJoin}_c
 \quad\hbox{only when}\quad A(C_a,C_b,\mathrm{OrientEmb})=1.
\end{equation} \tag{7.3}$$

As in (31.20), the predicate equals one exactly when attachment is admissible. It must be evaluated on the actual cells and embedding. It does not follow from adjacency of their names. Associativity, identity elements and idempotence are not consequences of this notation. The current Genesis fusion interface explicitly retains its restricted domain and does not promote it to a universal monoid.

FabRecord begins with domain and carrier, then records the Fabric’s chirality FabChir, its admission of local configurations FabAdmit and the gluing data.

Astraeus writes the descriptive Fabric tuple

$$\begin{equation}
 \mathrm{FabRecord}_{\chi}=(D,F,\mathrm{FabChir},\mathrm{FabAdmit},\mathsf{Gluing\,Data}).
\end{equation} \tag{7.4}$$

This tuple separates the domain, carrier, chirality, admissibility and transition data. A local pattern can occur in different global Fabrics, so equal local readouts need not identify global History. A subsequent transformation may read inherited chirality and constrain occupancy, but it must respect the declared ancestry-preservation conditions.



<!-- ATLAS-BEGIN AERA-V07-0001 -->
<figure class="atlas-figure" id="figure-7-1" data-atlas-id="AERA-V07-0001">
<img src="../assets/derived/ec4e42ec697fe1c465c32556c2acb88a46e04baba0841fb0dc1c0e30f6e5d5f3.svg" style="width:100%" alt="Order is part of the seed" />
<figcaption><strong>Figure 7.1. Order is part of the seed.</strong> The source assigns RIGHT=01101001 and LEFT=10010110 as complementary ordered eight-address words. Both have Hamming weight four, and all eight addresses differ, so a weight readout loses their arrangement. The dependency chain from 0 through the ordered boundary and Cradle to the chirality seed is structural, not a physical clock. Cell composition is a partial operation admitted only by the predicate A(Ca,Cb,r)=1 on the actual cells and relative placement. Neither universal associativity nor an identity or idempotence is inferred. These words are not assigned integer magnitude, spacetime tensor type, or the mote-diagonal convention without a separately supplied serialization. The descriptive Fabric tuple retains domain, organization, chirality, admissibility and gluing data. <span class="figure-conditions">Conditions: The address indices 0–7 merely label the eight displayed positions; Color highlights the two word presentations and does not encode energy or physical handedness.</span> <span class="figure-status">Source-exact ordered words with a schematic dependency and partial-operation contract.</span> <a class="figure-section" href="#section-7-1">§7.1</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V07-0001 -->

### 7.2 A finite gluing carrier and its external witness {#section-7-2}

The two interface maps send $j$ in $\mathrm{GlueFace}$ to $\mathrm{GlueFirst}(j)$ in $\mathrm{GlueBase}$ and $\mathrm{GlueSecond}(j)$ in $\mathrm{GlueSet}$. In the quotient $\mathrm{GlueQuot}$ the canonical maps take each point to its class. A compatible pair $\mathrm{GlueLeft},\mathrm{GlueRight}$ into a common set $\mathrm{GlueTarget}$ therefore determines the map $\mathrm{GlueMap}$ below.

The current Genesis fusion interface distinguishes a pushout carrier from the full witnessed gluing record. In its ordinary finite-set realization, take a compatible span $\mathrm{GlueBase}\xleftarrow{\mathrm{GlueFirst}}\mathrm{GlueFace}\xrightarrow{\mathrm{GlueSecond}}\mathrm{GlueSet}$ and define

$$\begin{equation}
 \mathrm{GlueQuot}=(\mathrm{GlueBase}\sqcup \mathrm{GlueSet})/{\sim},\qquad \mathrm{GlueFirst}(j)\sim \mathrm{GlueSecond}(j)\quad(j\in \mathrm{GlueFace}),
\end{equation} \tag{7.5}$$

where $\sim$ is the smallest equivalence generated by these pairs. The canonical maps $j_A,j_{\mathrm{GlueSet}}$ obey $j_A\mathrm{GlueFirst}=j_{\mathrm{GlueSet}}\,\mathrm{GlueSecond}$. If $\mathrm{GlueLeft}:\mathrm{GlueBase}\to \mathrm{GlueTarget}$ and $\mathrm{GlueRight}:\mathrm{GlueSet}\to \mathrm{GlueTarget}$ agree on the interface, the assignment $[a]\mapsto \mathrm{GlueLeft}(a)$, $[b]\mapsto \mathrm{GlueRight}(b)$ is constant on each generating pair, hence on every equivalence class. It gives a unique $\mathrm{GlueMap}:\mathrm{GlueQuot}\to \mathrm{GlueTarget}$ with $\mathrm{GlueMap}\,j_A=\mathrm{GlueLeft}$ and $\mathrm{GlueMap}\,j_{\mathrm{GlueSet}}=\mathrm{GlueRight}$. This proves the pushout property in the declared set category. Additional labels and admissibility constraints must descend through the quotient before the construction represents a certified chirality interface. No injectivity of $j_A,j_{\mathrm{GlueSet}}$ is assumed for arbitrary spans.

The record begins with the quotient, both canonical maps and the interface. The witness $\mathrm{GlueWitness}$ and history $\mathrm{GlueHist}$ precede the invariant data, Resolution, Bandwidth and provenance. We write $\mathrm{GlueBand}_{\mathrm{bw}}$ for the ninth entry to distinguish it from the input set $\mathrm{GlueSet}$.

GlueInv identifies what a witnessed gluing preserves, GlueRes the Resolution at which it is made and GlueOrigin its provenance.

For a fixed compatible finite diagram, two iterated constructions satisfying the same colimit property admit unique comparison maps in both directions. Their composites are identity by uniqueness, proving canonical carrier isomorphism. This argument does not make different ordered construction histories equal, nor prove universal associativity for every possible partial Fusion input. Genesis retains a record such as

$$\begin{equation}
 (\mathrm{GlueQuot},j_A,j_{\mathrm{GlueSet}},\mathrm{GlueFace},\mathrm{GlueWitness},\mathrm{GlueHist},\mathrm{GlueInv},\mathrm{GlueRes},\mathrm{GlueBand}_{\mathrm{bw}},\mathrm{GlueOrigin})
\end{equation} \tag{7.6}$$

with external witness $\mathrm{GlueWitness}$, History $\mathrm{GlueHist}$, invariant, Resolution, Bandwidth and provenance data. The bare carrier forgets some of these entries unless a recovery theorem makes them redundant. Likewise local signs $+1,-1$ can have zero scalar balance while both local assignments remain present. Cancellation of a summary therefore need not destroy local chirality. Fusion, entanglement and quantum superposition remain distinct operations.



<!-- ATLAS-BEGIN AERA-V07-0002 -->
<figure class="atlas-figure" id="figure-7-2" data-atlas-id="AERA-V07-0002">
<img src="../assets/derived/722d31d78c59d6b4d78d445656958333b3338d86e303af88b44c82be44ce14ba.svg" style="width:100%" alt="A carrier is smaller than its gluing record" />
<figcaption><strong>Figure 7.2. A carrier is smaller than its gluing record.</strong> The input sets are $\mathrm{GlueBase}=\{a_0,a_1,a_2\}$ and $\mathrm{GlueSet}=\{b_0,b_1,b_2\}$. The interface $\mathrm{GlueFace}=\{j_0,j_1\}$ has maps $\mathrm{GlueFirst}(j_0)=a_1$, $\mathrm{GlueFirst}(j_1)=a_2$ and $\mathrm{GlueSecond}(j_0)=\mathrm{GlueSecond}(j_1)=b_0$. The generated equivalence relation gives the classes $\{a_0\}$, $\{a_1,a_2,b_0\}$, $\{b_1\}$ and $\{b_2\}$. Of the canonical maps $j_A,j_{\mathrm{GlueSet}}$ to the quotient $\mathrm{GlueQuot}$, the first is noninjective. The diagram abbreviates the inputs as A and B, their interface maps as f and g, the quotient as Q, and the compatible maps and their common factor as u, v and w respectively. In this order, $\mathrm{GlueLeft},\mathrm{GlueRight}$ are compatible maps on the input sets and $\mathrm{GlueMap}$ is their common factor through $\mathrm{GlueQuot}$. Exhaustive enumeration of all 64 maps from A disjoint-union GlueSet to a binary target finds exactly 16 compatible assignments; every one factors uniquely through the four quotient classes, illustrating the finite-set pushout property. The carrier does not itself recover the witness, interface record, History, invariant data, boundary data or provenance. A canonical isomorphism for the same finite colimit diagram does not assert universal associativity of partial native Fusion. Gluing, entanglement and superposition remain distinct constructions. <span class="figure-conditions">Conditions: The six named elements and two-element interface are a chosen finite realization; No label or chirality admissibility is certified merely by forming the bare quotient.</span> <span class="figure-status">Calculated finite-set pushout and exhaustive factorization check.</span> <a class="figure-section" href="#section-7-2">§7.2</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V07-0002 -->

## 7.3 Current organizational space, map and transport {#section-7-3}

The organizational map $\mathrm{OrgChir}$, written $\chi$ in (6.2) and Figure 7.3, assigns each input a state in the chirality space. The last equality tests compatibility with inheritance.

Current primitives P5--P7 and Axiom A2 supply a smooth admissibility space $\mathrm{ChirSpace}$, a smooth Chirality Map and a smooth transport:

$$\begin{equation}
 \mathrm{OrgChir}:E\to\mathrm{ChirSpace},\qquad \tau:\mathrm{ChirSpace}\to\mathrm{ChirSpace},
 \qquad \mathrm{OrgChir}\circ I=\tau\circ\mathrm{OrgChir}.
\end{equation} \tag{7.7}$$

Here $E$ is the inherited state bundle and $I:E\to E$ its inheritance morphism. The displayed $\mathrm{OrgChir}$ has the organizational role; it is not the binary mote value or a component of the chromatic field. The equality is the source compatibility axiom, not a theorem inferred from smoothness. No dimension, coordinates, invertibility of $\tau$, or universal sign projection is supplied by calling $\mathrm{ChirSpace}$ smooth.

**Proposition.**

For every admissible $X\in E$ and integer $n\geq0$,

$$\begin{equation}
 \mathrm{OrgChir}(I^nX)=\tau^n\mathrm{OrgChir}(X).
\end{equation} \tag{7.8}$$

**Proof.**

The assertion at zero is the identity and at one is Equation (7.7). If it holds at $n$, then $\mathrm{OrgChir}(I^{n+1}X)=\tau\mathrm{OrgChir}(I^nX)=\tau^{n+1}\mathrm{OrgChir}(X)$. Induction proves the statement on all admitted iterates. Negative iterates would require an inverse and its domain; they are not added to the result. ◻

This proves coherence of organizational transport. It does not assert that $\mathrm{OrgChir}(I^nX)=\mathrm{OrgChir}(X)$, and not that every readable handedness remains unchanged. If an additional readout $b:\mathrm{ChirSpace}\to\{-1,1\}$ is supplied, conservation of that readout needs $b\circ\tau=b$ on the relevant image. Without this extra equality the commuting square alone does not imply sign conservation.

Start with an admitted state $x$ on carrier $a$. The map $T_{a\to b}$ takes the state to carrier $b$. In the other order, $\chi_a$ first gives the source chirality and $\tau_{a\to b}$ transports that value into the target chirality space of $\chi_b$.

For a path of admitted carriers, the historical typed comparison becomes

$$\begin{equation}
 \chi_b(T_{a\to b}x)=\tau_{a\to b}(\chi_a(x)).
\end{equation} \tag{7.9}$$

The maps on the two sides must have the same final codomain. Composing two such squares gives $\chi_c(T_{b\to c}T_{a\to b}x)=
\tau_{b\to c}\tau_{a\to b}\chi_a(x)$ by substitution. Repeating gives the ordered transport product; no commutativity or unitarity follows. This extends the bookkeeping of the source axiom to a declared path model, not to an unprovided global connection.



<!-- ATLAS-BEGIN AERA-V07-0003 -->
<figure class="atlas-figure" id="figure-7-3" data-atlas-id="AERA-V07-0003">
<img src="../assets/derived/410c2a609bbbe193a4f9bced35f79521261670ab1f977aa1639a5bc2778e2d64.svg" style="width:100%" alt="Seven states in the left plot map to six positions on the circle. States 0 and 6 share the rightmost position." />
<figcaption><strong>Figure 7.3. Transport can change what a readout says.</strong> This declared smooth realization takes E=$\mathbb{R}^3$, ChirSpace=$\mathbb{R}^2$, χ(x,y,z)=(x,y), I(x,y,z)=(R(x,y),z+1) and τ=R, where R rotates by π/3. Starting at (1,0,0), seven shown states give χ(I<sup>n</sup>X)=τ<sup>n</sup>(χ X). The added binary readout b(x,y)=+1 for x≥0 and -1 otherwise takes the sequence +,+,-,-,-,+,+. Therefore compatibility does not imply conservation of organizational χ or of an arbitrary binary readout. A conserved binary readout would separately require b τ=b on the relevant image. The lift in z makes the final state distinct although its projected image returns. No physical time, universal dimensions, connection, commutativity or unitarity is assigned by this illustration. <span class="figure-conditions">Conditions: E=$\mathbb{R}^3$ and ChirSpace=$\mathbb{R}^2$ are illustrative carriers; R is rotation by π/3; z increases by one per displayed iteration; The half-plane binary readout is additional and discontinuous; it is not identified with native mote labels.</span> <span class="figure-status">Calculated smooth commuting maps with a separately specified binary readout.</span> <a class="figure-section" href="#section-7-3">§7.3</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V07-0003 -->

## 7.4 Mote handedness and distributions {#section-7-4}

The current Definition 13.1 assigns the bottom-layer label

$$\begin{equation}
 \chi_{\rm mote}=\begin{cases}
 +1,&(0,0)\leftrightarrow(1,1)\text{ is occupied},\\
 -1,&(0,1)\leftrightarrow(1,0)\text{ is occupied}.
 \end{cases}
\end{equation} \tag{7.10}$$

The layer convention imposes $\chi_{\rm top}=-\chi_{\rm bottom}$. These are the source layer conventions, with positive/right and negative/left names explicitly provisional. They do not define a handedness readout on every organizational state in $\mathrm{ChirSpace}$. The native two-dimensional mote and spin-2 construction in the earlier parts remain unchanged.

For a nonempty binary ensemble, let $p_++p_-=1$. Its mean label is

$$\begin{equation}
 b_\chi=p_+-p_-=2p_+-1,\quad
 p_\pm=\frac{1\pm b_\chi}{2},\quad -1\leq b_\chi\leq1.
\end{equation} \tag{7.11}$$

The bounds follow from positivity of the probabilities. For finite counts the empirical value is $(N_+-N_-)/(N_++N_-)$; the empty ensemble is outside that quotient. An exchange-invariant distribution has $p_+=p_-=1/2$ and zero mean. Conversely a zero binary mean gives equal probabilities, but does not determine spatial correlations or History. The symmetry assumption allows a later environmental bias to select an asymmetric distribution. The symmetry law alone does not predict an observed asymmetry without the ensemble and selection mechanism. Law-level symmetry and a particular asymmetric state are distinct.



<!-- ATLAS-BEGIN AERA-V07-0024 -->
<figure class="atlas-figure" id="figure-7-4" data-atlas-id="AERA-V07-0024">
<img src="../assets/derived/ee9e9da3760915768d7a87466132ee5efe6b223751bab833e3768b5a05665d22.svg" style="width:95%" alt="Equal chirality bias, different correlations" />
<figcaption><strong>Figure 7.4. Equal chirality bias, different correlations.</strong> The bottom-layer source convention assigns +1 to occupation of diagonal (0,0)↔(1,1) and -1 to occupation of diagonal (0,1)↔(1,0), with χ<sub>top</sub>=-χ<sub>bottom</sub>. The diagrams show these local labels without mapping an eight-bit word to them. Two declared periodic eight-site ensembles both contain four plus and four minus labels, hence p+=p-=1/2 and b<sub>χ</sub>=0. For the alternating sequence the adjacent correlation $C_1=(1/8)\sum_j s_j s_{j+1}$ is -1; for the sequence ++++---- it is +1/2. Equal binary mean fixes the two population probabilities but does not fix spatial correlation, ordered History, an action symmetry or a mechanism for observed asymmetry. The top/bottom and provisional handedness conventions do not supply a global binary readout on organizational ChirSpace. <span class="figure-conditions">Conditions: The two rings are arbitrary periodic eight-site comparison carriers; Each site receives equal statistical weight; No source byteword serialization or native spatial metric is assumed.</span> <span class="figure-status">Source-exact local diagonal convention and calculated finite ensemble correlations.</span> <a class="figure-section" href="#section-7-4">§7.4</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V07-0024 -->

## 7.5 Representations, histories and localization {#section-7-5}

### 7.6 Mirror equivalence and orientation {#section-7-6}

Let a group $G$ act on configurations and let $\mu$ be the declared mirror operation. The conventional criterion is

$$\begin{equation}
 \mu(x)\notin G\cdot x.
\end{equation} \tag{7.12}$$

Enlarging $G$ to include reflections can change this verdict. It is therefore a statement about an object, comparison and admitted equivalence together. For an invertible real frame transformation $A$, the determinant sign distinguishes the two orientation classes. Multiplicativity $\det(AB)=\det A\det B$ proves that the positive-determinant maps form a subgroup and that two reversals preserve orientation. For a top form $\omega$, $A^*\omega=(\det A)\omega$ in a fixed oriented frame. These facts describe orientation; they do not define the source's entire organizational chirality space.

For a $p$-form $\alpha$ and $q$-form $\beta$,

$$\begin{equation}
 \alpha\wedge\beta=(-1)^{pq}\beta\wedge\alpha.
\end{equation} \tag{7.13}$$

On decomposable forms this requires moving $p$ one-forms past $q$ others, giving $pq$ transpositions; linearity extends the identity. A pseudoscalar representation obeys $f(Ax)=\operatorname{sgn}(\det A)f(x)$ when that representation law is stipulated. It does not imply that all distinct objects with the same sign are equivalent.



<!-- ATLAS-BEGIN AERA-V07-0004 -->
<figure class="atlas-figure" id="figure-7-5" data-atlas-id="AERA-V07-0004">
<img src="../assets/derived/ffff89aac42fc5594e77380e8a5cebea6a8ed15efffd6892872a87ccd41f1cda.svg" style="width:100%" alt="Reflection depends on the admitted comparison group" />
<figcaption><strong>Figure 7.5. Reflection depends on the admitted comparison group.</strong> A declared ordered Euclidean tetrahedron has vertices $v_{0}$=(0,0,0), $v_{1}$=(1,0,0), $v_{2}$=(0.3,1.1,0), $v_{3}$=(0.2,0.35,1.3). Its signed volume is $\det[v_1-v_0,v_2-v_0,v_3-v_0]/6=1.43/6$. Reflection diag(-1,1,1) preserves every pairwise distance and reverses the volume sign. Applying diag(-1,-1,1) gives two reflections and is a proper π rotation around z, restoring orientation. Relative to label-preserving proper rigid motions G=SE(3), the one-reflection image lies outside the original orbit. Enlarging the comparison group to include that reflection changes the verdict. The exterior-product sign rule and top-form determinant law express orientation bookkeeping, not a classification of every same-sign object or a universal native chirality readout. <span class="figure-conditions">Conditions: The four vertices, Euclidean metric and fixed labels specify the comparison problem; Surface transparency and the chosen camera are display choices; The tetrahedron is not assigned a native physical geometry.</span> <span class="figure-status">Calculated labelled tetrahedron and orientation-preserving/reversing isometries.</span> <a class="figure-section" href="#section-7-6">§7.6</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V07-0004 -->

### 7.7 Involutions, projectors and complex structures {#section-7-7}

On a specified Hilbert space let the bounded involution $\mathrm{ChirFlip}$ satisfy $\mathrm{ChirFlip}^2=1$ and $\mathrm{ChirFlip}^\dagger=\mathrm{ChirFlip}$. Then

$$\begin{equation}
 P_\pm=\tfrac12(1\pm\mathrm{ChirFlip}),\quad
 P_\pm^2=P_\pm,\quad P_+P_-=0,\quad P_++P_-=1.
\end{equation} \tag{7.14}$$

Indeed $(1\pm\mathrm{ChirFlip})^2=2(1\pm\mathrm{ChirFlip})$ and $(1+\mathrm{ChirFlip})(1-\mathrm{ChirFlip})=0$. Self-adjointness makes these orthogonal projections and gives the orthogonal decomposition into their ranges. The usual spinor expressions $(1\mp\gamma^5)/2$ are an instance only in the appropriate Clifford representation. They do not turn the Cradle seed or the byte words into Weyl spinors.

On a domain invariant under the involution, an operator $A$ preserves both sectors if it commutes with $\mathrm{ChirFlip}$: $P_-AP_+=AP_-P_+=0$ and likewise for the other off-diagonal block. If $A\mathrm{ChirFlip}=-\mathrm{ChirFlip} A$, then $AP_\pm=P_\mp A$, so it maps each sector into the other, possibly to zero. General operators can mix them. A density operator $\rho$ of trace one gives

$$\begin{equation}
 \langle\mathrm{ChirFlip}\rangle_\rho=\operatorname{Tr}(\rho\mathrm{ChirFlip})
 =\operatorname{Tr}(\rho P_+)-\operatorname{Tr}(\rho P_-).
\end{equation} \tag{7.15}$$

Positivity and the projector partition put this expectation in $[-1,1]$. This is a represented statistical quantity, not an unprovided native probability measure.

A real endomorphism $J$ with $J^2=-1$ has a different algebra. After complexification,

$$\begin{equation}
 Q_{+i}=\tfrac12(1-iJ),\qquad Q_{-i}=\tfrac12(1+iJ)
\end{equation} \tag{7.16}$$

are complementary idempotents with $JQ_{\pm i}=\pm iQ_{\pm i}$. Expanding the products using $J^2=-1$ proves each claim. Orthogonality requires a compatible inner product; it does not follow from $J^2=-1$ alone. Neither this decomposition nor a frequency sign is silently identified with mote handedness.



<!-- ATLAS-BEGIN AERA-V07-0025 -->
<figure class="atlas-figure" id="figure-7-6" data-atlas-id="AERA-V07-0025">
<img src="../assets/derived/823e10e061fb19e00157d7946cb5c944062a90ef1a5a7c291486a7fae823f8ca.svg" style="width:100%" alt="Involutions split a representation into sectors" />
<figcaption><strong>Figure 7.6. Involutions split a representation into sectors.</strong> On the declared Hilbert space $\mathbb{C}^4$ with its standard inner product, Γ=diag(1,1,-1,-1) is a bounded self-adjoint involution. $P_+=(I+\Gamma)/2$ and $P_-=(I-\Gamma)/2$ are complementary orthogonal rank-two projectors. The displayed matrix A is block diagonal and commutes with Γ. The displayed matrix B is block off diagonal and anticommutes, so $BP_\pm=P_\mp B$. Their sum contains both kinds of block. With density matrix ρ=diag(0.4,0.3,0.2,0.1), the sector probabilities are 0.7 and 0.3 and the expectation Tr(ρ Γ)=0.4. These are representation statistics in an explicitly chosen Hilbert space, not a missing native probability law or a claim that bytewords are Weyl spinors. Orthogonality here uses self-adjointness as well as involution. <span class="figure-conditions">Conditions: The carrier is $\mathbb{C}^4$ with the standard Hermitian inner product; All three operators and the diagonal density matrix are declared comparison data; No physical spinor interpretation is assigned.</span> <span class="figure-status">Calculated finite-dimensional self-adjoint involution, projectors and density-matrix statistics.</span> <a class="figure-section" href="#section-7-7">§7.7</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V07-0025 -->



<!-- ATLAS-BEGIN AERA-V07-0026 -->
<figure class="atlas-figure" id="figure-7-7" data-atlas-id="AERA-V07-0026">
<img src="../assets/derived/f5d359df32e511df01ede6a07cc63ad87663d7c993ed90398453c8e02f436aed.svg" style="width:100%" alt="Complex structure and metric are separate choices" />
<figcaption><strong>Figure 7.7. Complex structure and metric are separate choices.</strong> The real matrix J=$\begin{bmatrix}0 & -2 \\ 1/2 & 0\end{bmatrix}$ satisfies $J^2=-I$. Its real orbit exp(tJ)(1,0) is the ellipse (cos t,sin t/2). After complexification, Q<sub>+i</sub>=(I-iJ)/2 and Q<sub>−i</sub>=(I+iJ)/2 are complementary idempotents that project onto the $+i$ and $-i$ eigenspaces of $J$, respectively. Each projector has spectrum $\{0,1\}$. Eigenspace representatives $v_+=(2i,1)$ and $v_-=(-2i,1)$ have normalized absolute standard-Hermitian overlap 3/5, so they are not orthogonal in that metric and Q<sub>+i</sub> is not Hermitian. The positive metric M=diag(1,4) satisfies J<sup>T</sup> M J=M and Q<sub>+i</sub><sup>†</sup> M=M Q<sub>+i</sub>; the same eigenvectors are then orthogonal. The angle icons show principal-angle magnitudes in the two metrics, not a literal planar embedding of complex two-space. This example demonstrates why $J^2=-I$ alone does not establish orthogonality. Neither eigenspace is silently identified with mote handedness or a frequency sign. <span class="figure-conditions">Conditions: The real carrier is $\mathbb{R}^2$ and its complexification is $\mathbb{C}^2$; J and the two inner products are declared comparison choices; The right-hand arrows encode principal angles rather than vectors in a real two-dimensional eigenspace.</span> <span class="figure-status">Calculated real complex structure, complex idempotents and compatible metric.</span> <a class="figure-section" href="#section-7-7">§7.7</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V07-0026 -->

### 7.8 Phase winding and ordered History {#section-7-8}

For a nonvanishing complex field on a closed curve, write locally $\psi=Ae^{i\theta}$. Continuation of the phase around the curve returns the same complex value, so the lifted phase changes by $2\pi n$:

$$\begin{equation}
 n=\frac1{2\pi}\oint d\theta\in\mathbb Z.
\end{equation} \tag{7.17}$$

A continuous nonvanishing field along the curve suffices for a continuous phase lift on the parameter interval. The integral denotes the net lifted increment, given by integrating the phase derivative for a piecewise smooth lift. A phase can fail to be defined at a zero, so the integral is not extended there without separate treatment. It is a conventional realization of organized orientation, not proof that every source chirality is winding.

The Resolution model uses two cyclic Resolution coordinates as the local model $T^2=S^1_A\times S^1_B$. Six coarse sectors on each factor give 36 ordered cells. This does not prove a torus fiber for a physical projection. Route words remain richer than winding: for example, a forward/backward excursion and the empty route have equal net winding, yet distinct recorded words before an equivalence removes the excursion.

**Proposition.**

If $\mathrm{ObsHistDom}$ has more distinct histories than the finite set $F$, no map $q:\mathrm{ObsHistDom}\to F$ is injective.

**Proof.**

If every image fiber had at most one element, $\mathrm{ObsHistDom}$ could have at most $|F|$ elements. This contradicts the hypothesis. The same argument applies to an unbounded family by choosing $|F|+1$ distinct histories. ◻

When the histories outnumber the available values, a residue, symmetry label or holonomy value cannot encode every ordered history. This does not say that the invariant is useless, or that histories cannot be intentionally identified under a declared coarse equivalence.

Selected lifts along a path carry state, witness, chirality and provenance. For two same-endpoint paths the current Genesis comparison is $\operatorname{LiftMismatch}(P_{\gamma_1}x,P_{\gamma_2}x)$, with the comparison type explicitly chosen. Equality of readable endpoints does not force equality upstairs. A History-word defect is not quantum phase; a chirality defect is not automatically failure of the identity witness. No concrete connection is chosen by writing the word "transport."



<!-- ATLAS-BEGIN AERA-V07-0005 -->
<figure class="atlas-figure" id="figure-7-8" data-atlas-id="AERA-V07-0005">
<img src="../assets/derived/d75f3d7a138219e6a31e18fd80821957064e84824c1630bfa84659c19aafbe24.svg" style="width:100%" alt="A local Resolution torus has 36 ordered cells" />
<figcaption><strong>Figure 7.8. A local Resolution torus has 36 ordered cells.</strong> Section 7.8 explicitly supplies a local Resolution display $T^2=S^1_A\times S^1_B$ with six coarse sectors on each factor. The standard embedding shown here has major radius 2.25 and minor radius 0.85; these are display parameters. The unwrapped fundamental square shows all 36 ordered pairs (i,j) with opposite edges identified. Colors distinguish the A address and have no energy or handedness role. Black curves show the two coordinate cycles. The recorded route A+ followed by A- is a two-symbol History, distinct from the empty recorded word before a declared equivalence, although both have winding (0,0). Winding and finite residues are useful readouts but cannot recover unrestricted recorded histories. The corresponding periodic 6×6 cell complex has V=36, E=72, F=36 and Euler characteristic zero. The source does not infer a universal physical torus fibre from this local display. <span class="figure-conditions">Conditions: The 6×6 sector structure is supplied by the source; The embedding radii, colors and camera are presentation choices; Ordered route words are compared before any cancellation or homotopy quotient.</span> <span class="figure-status">Source-local topology with an illustrative smooth embedding and exact periodic cell count.</span> <a class="figure-section" href="#section-7-8">§7.8</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V07-0005 -->



<!-- ATLAS-BEGIN AERA-V07-0027 -->
<figure class="atlas-figure" id="figure-7-9" data-atlas-id="AERA-V07-0027">
<img src="../assets/derived/f502489fc09744c465a39972312504e49ad3c84910498a429089ae78d31eecca.svg" style="width:100%" alt="Winding changes when the loop crosses a zero" />
<figcaption><strong>Figure 7.9. Winding changes when the loop crosses a zero.</strong> Consider the declared family ψ<sub>a</sub>(θ)=a+exp(i θ), θ in [0,2π]. For a=0.5 the image loop surrounds the origin without touching it, the continuous phase lift changes by 2π and n=1. For a=1.5 the image loop avoids the origin with zero phase-lift increment and n=0. At a=1, ψ(π)=0 on the chosen parameter loop, so phase is undefined there and no winding number is assigned. The lower panels show phase in turns; the middle panel has a gap at the zero rather than a claimed continuous lift. Numerical integration of Im(ψ prime/ψ) verifies the two well-defined integers. A continuous family cannot change its integer winding while the required nonvanishing-on-the-loop hypothesis holds. A zero inside a contour is not the same as a zero on it. This is a conventional phase-orientation realization and does not define all native chirality or equate recorded History with phase. <span class="figure-conditions">Conditions: The one-parameter complex field family is a declared comparison example; The chosen closed parameter curve is θ modulo 2π; The singular member is excluded from winding integration.</span> <span class="figure-status">Calculated family of nonvanishing and singular complex-field loops.</span> <a class="figure-section" href="#section-7-8">§7.8</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V07-0027 -->

### 7.9 Recursive occupancy and the localized-shell boundary {#section-7-9}

Before projection, OccCoeff scales the current occupancy subtracted at the vertex.

The recursive occupancy update is

$$\begin{equation}
 X^{\rm occ}_{n+1}(v)=\Pi_{\rm occ}\left(
 \sum_{w\in N(v)}a_wX^{\rm occ}_n(w)-\mathrm{OccCoeff} X^{\rm occ}_n(v)\right).
\end{equation} \tag{7.18}$$

The local display $X^{\rm occ}$ denotes the recursively structured occupancy object; $\Pi_{\rm occ}$ is its occupancy projection. These aliases do not replace organizational $\chi$ or its geometry. The sum, weights and subtraction need an actual carrier and operations for a concrete instance. The source expressly rejects treating this object as a flat occupancy scalar. No norm-contraction, stability, convergence or physical clock law follows before those operations and projection properties are supplied.

The older localized Time-Shell family is preserved as source comparison:

$$\begin{align}
 \mathrm{CloseState}_c&=\Phi_{\rm close}\left(\sum_{d=0}^{D}\mathrm{CloseRes}_d\mathrm{CloseBand}_d\mathrm{CloseOcc}_d\right),\\
 T_s^{\rm loc}&=\mathrm{CloseState}_c\otimes C_\chi.
\end{align} \tag{7.19}$$

The historical phrase "chirality freedom tends to a local minimum" does not specify a topology, objective or limiting procedure, so it is not a convergence theorem. Here the closure result, closure map, chirality coupling and localized output remain different roles. A typed tensor product is not inferred from the glyph $\otimes$.

Current Mass discussion supplies an actual bounded-lock selector and persistent locus; current gravity supplies its admitted readable projection. Neither by itself proves a universal map from every persistent knot to a localized Time Shell. Such a bridge must supply $\mathcal L_{K\to S}$, its domain, admissibility and uniqueness/stability hypotheses. Inheritance compatibility would additionally require the typed square

$$\begin{equation}
 \mathcal L_{K\to S}\circ I_K=I_S\circ\mathcal L_{K\to S}
\end{equation} \tag{7.20}$$

on a common admitted domain. This is an obligation, not an asserted identity. The global Time-Shell domain is not identified with one ER-foam knot. An evolution, occupancy upgrade or localization map still requires its own construction. This limitation does not negate the organizational transport and native spin-2 definitions already established.



<!-- ATLAS-BEGIN AERA-V07-0006 -->
<figure class="atlas-figure" id="figure-7-10" data-atlas-id="AERA-V07-0006">
<img src="../assets/derived/25e08d48f3c991d6d975e9c6e98d99ee3036cf42b275ed4fafec34e70c89a9f7.svg" style="width:100%" alt="Occupancy remains a structured object" />
<figcaption><strong>Figure 7.10. Occupancy remains a structured object.</strong> The example uses four ring vertices and a two-component real occupancy vector (α,β) at every vertex. The initial rows are (1,0), (0,1), (0.7,0.2), (0.1,0.8). Each neighbor has weight 0.4, the self-subtraction coefficient is 0.1, and Π<sub>occ</sub> is componentwise projection to the nonnegative orthant. Three computed updates preserve the two-channel structure and clip negative preprojection entries. This finite comparison declares the vector carrier and all operations, whereas the source generic recursive object is not flattened into a scalar or identified with organizational χ. The dashed localization arrow is an obligation: a specified domain, admissibility, uniqueness or chosen selection, stability and compatibility L I<sub>K</sub>=I<sub>S</sub> L are needed. Closure output, coupling, tensor product and shell remain separately typed. No convergence theorem for the native recursion, physical clock or universal localization map follows from the comparison. <span class="figure-conditions">Conditions: A four-node ring with real two-component vectors is a finite comparison carrier; Componentwise max(z,0) defines the example occupancy projection; The localization arrow is not implemented or asserted to exist universally.</span> <span class="figure-status">Calculated declared structured-vector recursion and schematic localization requirement.</span> <a class="figure-section" href="#section-7-9">§7.9</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V07-0006 -->

### 7.10 Geometric distinctions and readable encodings {#section-7-10}

In a coordinate basis the torsion of an affine connection is $T^\rho{}_{\mu\nu}=\Gamma^\rho{}_{\mu\nu}-\Gamma^\rho{}_{\nu\mu}$. It measures antisymmetry of the connection, not an equality to chirality. For the Levi-Civita connection, the Killing condition $\nabla_{(\mu}\xi_{\nu)}=0$ instead expresses infinitesimal metric symmetry: it is half the vanishing Lie derivative of the metric. Time orientation chooses a continuous future cone when possible, whereas spatial orientation chooses a frame-orientation class. No CPT theorem or universal chirality-to-orientation map follows from combining those names. The actual gravitational-wave and frame constructions are those developed in the unified-gravity treatment.

A byte encoder $\operatorname{ChirCode}:\mathcal C\to\{0,1\}^n$ represents the admitted carrier only where its decoder returns the same state, or a specified equivalence class, and rejects unsupported inputs. A binary left/right format does not represent continuous or unresolved organizational states unless its domain and decoding rules provide for them. A common label therefore supplies neither an encoding theorem nor an equality of carriers.



<!-- ATLAS-BEGIN AERA-V07-0031 -->
<figure class="atlas-figure" id="figure-7-11" data-atlas-id="AERA-V07-0031">
<img src="../assets/derived/39bbd1b96d19a79165cf7b72e8779d30a57e69c74096631934c30ad91cd36eee.svg" style="width:100%" alt="Faithful encoding needs a declared domain" />
<figcaption><strong>Figure 7.11. Faithful encoding needs a declared domain.</strong> For the declared finite carrier C={a,b,c}, enc(a)=000, enc(b)=011 and enc(c)=101. The decoder recovers each state exactly on those three supported words and explicitly rejects 001,010,100,110,111. Thus dec composed with enc is the identity on this carrier, while the decoder is not an unrestricted interpretation of every bit pattern. This is a faithful exact-state example; another application could instead declare and recover an equivalence class. The separate lower labels distinguish torsion of a connection, Killing symmetry of a metric, orientation of a spatial frame and time orientation of causal cones. A byte format establishes none of the maps between these geometric notions or organizational chirality. Finite fixed-length words also do not by themselves encode an unrestricted continuous state space. The example is independent of the source eight-address LEFT and RIGHT words. <span class="figure-conditions">Conditions: The carrier has exactly three states and the code length is three; Rejection is part of the decoder contract; The geometric labels describe distinct types without proposing inter-type maps.</span> <span class="figure-status">Calculated finite encoder/decoder with exact domain and explicit rejection.</span> <a class="figure-section" href="#section-7-10">§7.10</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V07-0031 -->

### 7.11 Parity and conditions for localization {#section-7-11}

For a separately specified action, a law-level parity test is $S[\mathcal P\psi]=S[\psi]$. This equality requires an actual field domain and an action of $\mathcal P$ on it; it does not follow from an ensemble having zero mean. Likewise the candidate mirror conditions $\mu^2=I$ and $\chi(\mu x)=-\chi(x)$ must be separately checked. A mirror may be antilinear or map into another carrier, in which case these formulas require the corresponding composition and codomain conventions. A general orientation bridge $\mathcal O_\chi:\mathcal C_{\rm adm}\to
\operatorname{Or}(M)$ acts only in a realization that supplies it. Its Helicon analogue $\chi_H\dashrightarrow\Omega_H$ likewise does not define a new map.

The current native mirror contract and its exact two-label involution are supplied in Section 3.118. The broader orientation bridge discussed here remains a separate construction; it is not evidence that the native mirror rule is missing.

The proposed test combines persistence under recursion, RecPers, with recursive continuity, RecCont. Its proposed consequence StableInh is stability of inheritance.

The following historical signatures and implications describe the proposed comparisons. In particular, the fourth line is a test of a stronger claim than continuity at a fixed state.

$$\begin{align}
 C_{d+1}&=\mathcal U_{\chi,d}(C_d;R_d,B_d,O_d),\\
 \mathcal U_{\chi O}&:(C_d,O_d)\dashrightarrow O_{d+1},\\
 \mathcal K_{\rm pers}&\in\mathcal T_{\rm recursive},
       \qquad \operatorname{RecPers}(\mathcal K_{\rm pers})=\mathrm{true},\\
 \operatorname{RecCont}_{\rm rec}(\mathcal I)\land
 \operatorname{RecPers}(\mathcal I)&\Longrightarrow
          \operatorname{StableInh},\\
 \mathcal I_{\rm oriented}&=\mathcal O_C\circ\mathcal I_{\rm comp},\\
 \mathcal E_{\rm rec}&\dashrightarrow\mathcal P_{\rm collapse}
                        \dashrightarrow T_s^{\rm loc}.
\end{align} \tag{7.21}$$

The first line does not specify $\mathcal U_{\chi,d}$; the second still needs a map on the specified chirality and occupancy pair. The structured occupancy update (7.18) acts on neighboring occupancy data and does not by itself give that map. The third does not define a topology or persistence predicate. The fourth lacks the hypotheses that could turn continuity and persistence into a stability theorem. The fifth is not a consequence of the current compositional inheritance axiom without a specified orientation map. The sixth supplies neither arrow. The notation does not resolve these missing definitions or hypotheses.

For example, doubling a real coordinate is continuous and preserves zero, yet repeated doubling carries arbitrarily small nonzero initial states outside the unit interval. A localization theorem must specify the chirality carrier, product and admissible domain and give the actual action on knots. Uniqueness, stability and compatibility with inheritance require separate hypotheses.

Organizational inheritance, recursive occupancy and bounded-lock Mass supply different constructions. None automatically defines the remaining localization arrows. In particular, organizational inclusion notation for a localized shell is not promoted to a proved strict set inclusion, and the whole Time Shell is not identified with a single knot.



<!-- ATLAS-BEGIN AERA-V07-0007 -->
<figure class="atlas-figure" id="figure-7-12" data-atlas-id="AERA-V07-0007">
<img src="../assets/derived/ac503d89cf18cd1daad46fdebe757526799871d28fb99175986062132e950c95.svg" style="width:100%" alt="Test parity on the action itself" />
<figcaption><strong>Figure 7.12. Test parity on the action itself.</strong> For $z=(x,y)\in\mathbb{R}^2$, define parity by $P(x,y)=(-x,y)$. The quadratic action $S_0(x,y)=x^2+y^2$ is invariant. The action $S_1(x,y)=x^2+y^2+0.6x$ breaks this symmetry since $S_1(Pz)-S_1(z)=-1.2x$. Curves show the slice y=0.35. A separately chosen equally weighted two-point ensemble at (+1,0) and (-1,0) has zero binary sign mean for both actions; this statistic cannot establish action-level symmetry. P is an involution in this example, but a native mirror operation, an odd chirality readout and localization maps require separately typed constructions. Equation 7.21 in the source collects schemas and obligations, not operative universal maps. The native field action is not replaced by either finite-dimensional illustration. <span class="figure-conditions">Conditions: $\mathbb{R}^2$, the reflection P and the two polynomial actions are declared examples; The same finite ensemble is used independently of either action; The action slice is not an empirical energy or source field potential.</span> <span class="figure-status">Calculated comparison of a parity-invariant action and a parity-breaking action.</span> <a class="figure-section" href="#section-7-11">§7.11</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V07-0007 -->

## 7.12 Chromatic field mathematics and response boundaries {#section-7-12}

### 7.13 An isolated action and its exact stress tensor {#section-7-13}

Let $\varphi_a$, $a=1,\ldots,7$, denote the real chromatic components printed $\mathrm{ChromField}_a$ in the current GR source. Write $\chi_a=\varphi_a$ locally, so $\boldsymbol\chi$ and $\varphi$ denote the same seven-component field. Let $K^{ab}(\varphi)=\mathrm{ChromMetric}^{ab}(\boldsymbol{\chi})$ be its symmetric field-space kinetic matrix, independent of the spacetime metric in the stated minimal coupling. Here $K^{ab}$ denotes only the chromatic block. The full matrix in (2.32) also includes the phase. Organizational chirality is a separate quantity. In signature $(-+++)$,

$$\begin{equation}
 \mathcal L_{\rm chr}=-\tfrac12K^{ab}g^{\mu\nu}
       \partial_\mu\varphi_a\partial_\nu\varphi_b-U(\varphi),
 \qquad S_{\rm chr}=\int\mathcal L_{\rm chr}\sqrt{-g}\,d^4x.
\end{equation} \tag{7.22}$$

At fixed fields, $\delta\sqrt{-g}=-\tfrac12\sqrt{-g}g_{\mu\nu}\delta g^{\mu\nu}$. Symmetry of $K$ gives

$$\begin{equation}
 \delta S_{\rm chr}=-\tfrac12\int\sqrt{-g}
 \left(K^{ab}\partial_\mu\varphi_a\partial_\nu\varphi_b
       +g_{\mu\nu}\mathcal L_{\rm chr}\right)\delta g^{\mu\nu}d^4x.
\end{equation} \tag{7.23}$$

The Hilbert definition therefore yields the approved current sign:

$$\begin{equation}
 T^{\rm chr}_{\mu\nu}=K^{ab}\partial_\mu\varphi_a\partial_\nu\varphi_b
                       +g_{\mu\nu}\mathcal L_{\rm chr}.
\end{equation} \tag{7.24}$$

The old isolated minus-sign expression is not reactivated. For a unit timelike observer $u$, split derivatives into time and orthogonal spatial parts using $q^{\mu\nu}=g^{\mu\nu}+u^\mu u^\nu$. Contraction gives

$$\begin{equation}
 \rho_{\rm chr}[u]=\tfrac12K^{ab}
 \left[(u^\mu\partial_\mu\varphi_a)(u^\nu\partial_\nu\varphi_b)
       +q^{\mu\nu}\partial_\mu\varphi_a\partial_\nu\varphi_b\right]+U.
\end{equation} \tag{7.25}$$

For a homogeneous comoving field this reduces exactly to $\rho_{\rm chr}=\tfrac12K^{ab}\dot\varphi_a\dot\varphi_b+U$, and $p_{\rm chr}=\tfrac12K^{ab}\dot\varphi_a\dot\varphi_b-U$. Positive semidefinite $K$ makes the kinetic terms nonnegative; nonnegative total density additionally needs an appropriate potential bound.

Varying the fields and discarding controlled boundary terms gives the isolated Euler derivative

$$\begin{equation}
 \nabla_\mu(K^{cb}\partial^\mu\varphi_b)
 -\tfrac12(\partial_cK^{ab})\partial_\mu\varphi_a\partial^\mu\varphi_b
 -\partial_cU=0.
\end{equation} \tag{7.26}$$

The second term is present when the field-space matrix varies. It comes from explicit field dependence of the kinetic term. This is the variation of Equation (7.22), not a silently substituted full phase--chromatic theory. On its isolated equations the usual diffeomorphism identity gives conserved stress with the stated geometry and boundary conditions. An interaction changes that sector balance.



<!-- ATLAS-BEGIN AERA-V07-0009 -->
<figure class="atlas-figure" id="figure-7-13" data-atlas-id="AERA-V07-0009">
<img src="../assets/derived/d48c6bb5678207569ece0f96e12bccf74c535c729501c10788764c4b65acc7a3.svg" style="width:100%" alt="An isolated action fixes every stress component" />
<figcaption><strong>Figure 7.13. An isolated action fixes every stress component.</strong> The isolated chromatic action (7.22) gives $T_{\mu\nu}=K^{ab}\partial_\mu(\varphi_a)\partial_\nu(\varphi_b)+g_{\mu\nu}\mathcal L_{\rm chr}$. The positive metric term follows from the variation. This calculation is independent of the organizational chirality map. In the component key, lower labels on $K$ specify the same array entries as $K^{ab}$ in the contraction. No matrix inversion is intended. On fixed Minkowski space with signature $(-,+,+,+)$ take constant $K$ with active block $\begin{bmatrix}1 & 0.25 \\ 0.25 & 1.4\end{bmatrix}$ and five identity spectator directions. Set $U=0.2$, $\varphi_1=\cos(x-t)$, $\varphi_2=0.65\sin(y-t)$ and $\varphi_3=\cdots=\varphi_7=0$. Both active d’Alembertians vanish and the constant potential has zero gradient. The translucent surfaces show scalar values at $t=0.4$. At $x=0.7$, $y=1.1$ the complete covariant stress appears at right. Independent finite metric variations reproduce its entries. The divergence vanishes for this isolated solution. <span class="figure-conditions">The metric varies independently in the Hilbert definition. The positive active block $\begin{bmatrix}1 & 0.25 \\ 0.25 & 1.4\end{bmatrix}$ and all fields use dimensionless comparison units. Surface height is a field value. The background is fixed and no coupled Einstein solution is asserted. The full interacting phase–chromatic action remains distinct.</span> <span class="figure-status">Calculated declared isolated on-shell chromatic scalar example.</span> <a class="figure-section" href="#section-7-13">§7.13</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V07-0009 -->

### 7.14 The complete interacting scalar action {#section-7-14}

The phase--chromatic interaction is governed by the complete action-derived equations and Hilbert stress tensor in Section 2.10, “The complete interacting scalar action.” Field-dependent coefficients, their product-rule terms and the selected phase potential are retained there. The isolated chromatic formulas in this chapter apply to their stated uncoupled restriction. A separate ER action and a specified background remain additional inputs.



MixColumn is the column obtained by applying the chromatic metric to the field vector. The scalar density CoupledLag subtracts the total potential from minus one half of the contracted kinetic term.

<!-- ATLAS-BEGIN AERA-V07-0010 -->
<figure class="atlas-figure" id="figure-7-14" data-atlas-id="AERA-V07-0010">
<img src="../assets/derived/c065986e80f7e29507aa7e04a40192a603c365ce22ef7bd7af5aaf0690892af5.svg" style="width:100%" alt="Eight coupled fields share one kinetic form" />
<figcaption><strong>Figure 7.14. Eight coupled fields share one kinetic form.</strong> The section through the kinetic ellipsoid shows how phase mixing splits two eigenvalues while six remain equal to one. The calculation below gives the spectrum and the condition for positivity. <span class="figure-conditions">Conditions: Supporting source is Chapter 2 section 2.10, equations 2.27–2.34; At the displayed point ChromMetric = I<sub>7</sub>, PhaseKin = 1, PhaseMix ChromField=(0.6,0,...,0); the matrix is not varied over a spacetime solution; The equal-energy ellipsoid is a three-direction slice of an eight-dimensional field-space quadratic form; Phase potential normalization is explicitly branch-dependent; no potential values or physical calibration are assigned; Kinetic positivity is not a proof of a potential minimum, global stability or empirical validity.</span> <span class="figure-status">Calculated fixed field-space evaluation of the retained complete scalar action.</span> <a class="figure-section" href="#section-7-14">§7.14</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V07-0010 -->


<p>Equations (2.27)–(2.34) in §2.10 give the complete phase–chromatic action. Write CoupledFields = (PhaseSlot, ChromField<sub>1</sub>, …, ChromField<sub>7</sub>) and MixColumn = ChromMetric · ChromField. On the displayed branch the potential is CoupledPot = PhasePot + ChromPot, with phase term V/2. The kinetic block and Lagrangian are<span style="display:block;text-align:center;margin:.35em 0;break-inside:avoid">FieldKin = <span style="display:inline-grid;grid-template-columns:auto auto;gap:.13em 1.1em;vertical-align:middle;padding:.22em .68em;margin:.1em .2em;border-left:1px solid;border-right:1px solid;background:linear-gradient(currentColor,currentColor) left top/.38em 1px no-repeat,linear-gradient(currentColor,currentColor) left bottom/.38em 1px no-repeat,linear-gradient(currentColor,currentColor) right top/.38em 1px no-repeat,linear-gradient(currentColor,currentColor) right bottom/.38em 1px no-repeat"><span>PhaseKin</span><span>PhaseMix MixColumn<sup>T</sup></span><span>PhaseMix MixColumn</span><span>ChromMetric</span></span>,</span><span style="display:block;text-align:center;margin:.35em 0;break-inside:avoid">CoupledLag = −½ FieldKin<sub>IJ</sub> ∂(CoupledFields<sup>I</sup>) · ∂(CoupledFields<sup>J</sup>) − CoupledPot.</span></p>
<p>The displayed Module 4 branch uses PhasePot = V/2. A separately selected −V branch uses PhasePot = V. The figure evaluates the source’s dimensionless diagnostic ChromMetric = I<sub>7</sub>, PhaseKin = 1 at z = |PhaseMix| ‖ChromField‖ = 0.6, with the first chromatic direction parallel to ChromField. Its spectrum is 0.4,1.6 and six eigenvalues equal to 1. The surface is v<sup>T</sup> FieldKin v = 1 restricted to the phase, parallel chromatic and one perpendicular chromatic velocity directions; the other five velocities are zero. It is field-space geometry, not a spatial embedding or trajectory.</p>
<p>The Schur complement σ = PhaseKin − PhaseMix² MixColumn<sup>T</sup> ChromMetric<sup>−1</sup> MixColumn is 0.64. FieldKin is positive definite precisely when ChromMetric is positive definite and σ &gt; 0; positive PhaseKin and ChromMetric separately are insufficient.</p>
<p>The full Hilbert tensor is T<sup>s</sup><sub>μν</sub> = FieldKin<sub>IJ</sub> ∂<sub>μ</sub>(CoupledFields<sup>I</sup>) ∂<sub>ν</sub>(CoupledFields<sup>J</sup>) + g<sub>μν</sub> CoupledLag and includes the mixed term once. Equation (2.32) retains div(FieldKin<sub>IJ</sub> ∂(CoupledFields<sup>J</sup>)), −½ ∂<sub>I</sub> FieldKin<sub>JL</sub> ∂(CoupledFields<sup>J</sup>) · ∂(CoupledFields<sup>L</sup>), and −∂<sub>I</sub> CoupledPot.</p>
<p>Its exact off-shell identity is div(T<sup>s</sup>)<sub>ν</sub> = EL<sub>I</sub> ∂<sub>ν</sub>(CoupledFields<sup>I</sup>), so all eight scalar residuals vanishing imply conservation of this isolated coupled sector; conservation alone need not imply all eight equations. An additional ER action, a background solution and stability analysis remain separate inputs.</p>

### 7.15 Perturbation and coupled-mode comparison {#section-7-15}

For a homogeneous background $\bar\varphi$ at fixed time/metric convention, the first variation of its density is

$$\begin{equation}
 \delta\rho=K^{ab}\dot{\bar\varphi}_a\delta\dot\varphi_b
 +\tfrac12\partial_cK^{ab}\dot{\bar\varphi}_a\dot{\bar\varphi}_b
                         \delta\varphi_c
 +\partial_cU\,\delta\varphi_c.
\end{equation} \tag{7.27}$$

Retaining just the first and last terms gives the exact first variation when the omitted contribution vanishes. Otherwise its magnitude must be controlled at the required accuracy, as Figure 7.15 illustrates. Metric/lapse perturbations require their own terms. To first order, the split $\rho=\bar\rho+\delta\rho$ is meaningful without declaring a universal density-wave law.

A historical linear comparison system is $K\ddot z+D\dot z+Mz=J$, with real vector $z$ and declared matrices. For symmetric constant $K,M$ and $J=0$,

$$\begin{equation}
 E_z=\tfrac12\dot z^{\mathsf T}K\dot z+\tfrac12z^{\mathsf T}Mz,
 \qquad \dot E_z=-\dot z^{\mathsf T}D\dot z.
\end{equation} \tag{7.28}$$

Differentiate and substitute the equation to obtain this identity. If $K>0$, $M\geq0$ and the symmetric part of $D$ is nonnegative, it is a nonincreasing nonnegative diagnostic energy. This does not select native coupling matrices. For one damped mode $\ddot q+2\Gamma\dot q+\omega_0^2q=0$, the characteristic roots are $-\Gamma\pm\sqrt{\Gamma^2-\omega_0^2}$; positivity assumptions decide decay or growth. No measured chromatic damping follows from the schema.

MixCoeff couples the two modes through the off-diagonal entry of the matrix.

For real fields $\Phi=(\phi,\zeta)^{\mathsf T}$ a quadratic comparison potential has symmetric matrix

$$\begin{equation}
 M=\begin{pmatrix}m_\phi^2&\mathrm{MixCoeff}\\\mathrm{MixCoeff}&m_\zeta^2\end{pmatrix},
 \quad m_\pm^2=\frac{m_\phi^2+m_\zeta^2}{2}
 \pm\frac{\sqrt{(m_\phi^2-m_\zeta^2)^2+4\mathrm{MixCoeff}^2}}{2}.
\end{equation} \tag{7.29}$$

The characteristic determinant gives these roots. Taking $R(\theta)=\left(\begin{smallmatrix}\cos\theta&-\sin\theta\\
\sin\theta&\cos\theta\end{smallmatrix}\right)$, the off-diagonal entry of $R^{\mathsf T}MR$ is $\mathrm{MixCoeff}\cos2\theta-\tfrac12(m_\phi^2-m_\zeta^2)\sin2\theta$. It vanishes for the corresponding two-argument angle; the ratio $\tan2\theta=2\mathrm{MixCoeff}/(m_\phi^2-m_\zeta^2)$ must not be used at a zero denominator without treating the degenerate case. Equal diagonal entries and zero coupling leave the basis arbitrary. Nonnegative eigenvalues require the appropriate trace and determinant inequalities. These are comparison parameters, not a recovered Higgs or native mixing law.

The other historical examples distinguish an algebraic term $-\eta\phi^2\zeta^2$ from a derivative term $-(\zeta_d/2)g^{\mu\nu}\partial_\mu\phi\partial_\nu\zeta$. For real scalar carriers with potential $V_{\rm int}=+\eta\phi^2\zeta^2$, the negative potential gradients are $-2\eta\phi\zeta^2$ and $-2\eta\phi^2\zeta$; the second interaction instead mixes principal derivative terms. Shared "coupling" vocabulary does not make their equations interchangeable. Neither example is installed as the interaction term of the complete coupled-scalar action.



<!-- ATLAS-BEGIN AERA-V07-0028 -->
<figure class="atlas-figure" id="figure-7-15" data-atlas-id="AERA-V07-0028">
<img src="../assets/derived/4ab51472aa0089310ae669c06e13c3a048a4b755777da6997e16a492731c73be.svg" style="width:100%" alt="A changing kinetic metric contributes to density" />
<figcaption><strong>Figure 7.15. A changing kinetic metric contributes to density.</strong> For a homogeneous isolated field at fixed time and fixed observer/metric, equation (7.27) differentiates ρ=1/2 v<sup>T</sup> K(φ) v+U(φ) with respect to both field values and velocities. Choose two active components with $\bar\phi$=(0.7,-0.4), $\bar v$=(0.8,0.55), δ φ=(0.6,-0.2), δ v=(-0.15,0.35), K(φ)=diag(exp(0.8 φ<sub>1</sub>),1+0.6 φ<sub>1</sub><sup>2</sup>), and U=1/2 φ<sup>T</sup> H φ where H=$\begin{bmatrix}1.1 & 0.1 \\ 0.1 & 0.7\end{bmatrix}$. Five inactive chromatic fields have unit spectator kinetic coefficients and zero values and velocities. The surface is ρ($\bar\phi$+s δ φ,$\bar v$+r δ v). Its diagonal s=r=ε is the actual one-parameter perturbation path, plotted in the right chart together with its complete tangent and a tangent that incorrectly freezes the field-space metric. The three slope contributions are 0.0390142999645 from velocity variation, 0.345133296045 from metric variation and 0.48 from the potential, giving δ ρ=0.864147596010. Independent centered differentiation verifies the complete slope. The figure makes the missing metric contribution visible without assigning a native perturbation law. Metric, lapse and observer changes are excluded here by assumption; they must be varied consistently in a general perturbation calculation. <span class="figure-conditions">Conditions: Fixed observer, spacetime metric, lapse and evaluation time; homogeneous field values are comparison data; K(φ)=diag(exp(0.8 φ<sub>1</sub>),1+0.6 φ<sub>1</sub><sup>2</sup>) on the active field plane, with five identity spectators; Quadratic U=0.5 φ<sup>T</sup> $\begin{bmatrix}1.1 & 0.1 \\ 0.1 & 0.7\end{bmatrix}$ φ; explicit background and variation vectors are recorded in the caption; The curves are a first-variation test, not an evolved density wave or physical calibration.</span> <span class="figure-status">Calculated declared homogeneous density and its exact first derivative.</span> <a class="figure-section" href="#section-7-15">§7.15</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V07-0028 -->



<!-- ATLAS-BEGIN AERA-V07-0029 -->
<figure class="atlas-figure" id="figure-7-16" data-atlas-id="AERA-V07-0029">
<img src="../assets/derived/e34f3470688d137e9f9bca09ef10f101b2783a0a9397d5a4539d1d2ed97ed5a9.svg" style="width:100%" alt="Mixing rotates the modes and separates their values" />
<figcaption><strong>Figure 7.16. Mixing rotates the modes and separates their values.</strong> Equation (7.29) diagonalizes a real symmetric two-field comparison M=<span style="display:inline-grid;grid-template-columns:auto auto;column-gap:.9em;vertical-align:middle;text-align:center;padding:.04em .45em;border-left:1px solid;border-right:1px solid;background:linear-gradient(currentColor,currentColor) top left/.35em 1px no-repeat,linear-gradient(currentColor,currentColor) top right/.35em 1px no-repeat,linear-gradient(currentColor,currentColor) bottom left/.35em 1px no-repeat,linear-gradient(currentColor,currentColor) bottom right/.35em 1px no-repeat"><span>$m_{\phi}^2$</span><span>MixCoeff</span><span>MixCoeff</span><span>$m_{\zeta}^2$</span></span>. Declare mean diagonal value 2, diagonal difference Δ=m<sub>φ</sub><sup>2</sup>-m<sub>ζ</sub><sup>2</sup>, and MixCoeff=0.45. The left potential V=1/2 Φ<sup>T</sup> M Φ uses Δ=1. The teal and purple sections follow the columns of R(θ)=$\begin{bmatrix}\cos \theta & -\sin \theta \\ \sin \theta & \cos \theta\end{bmatrix}$, with θ=1/2 atan2(2 MixCoeff,Δ)=20.99 degrees, so R<sup>T</sup> M R=diag(m<sub>+</sub><sup>2</sup>,m<sub>−</sub><sup>2</sup>). The orange curve is the V=0.5 contour. On the right Δ runs from -2.5 to 2.5: the eigenvalues follow the exact square-root formula, remain positive over the displayed interval and have minimum gap 2|MixCoeff|=0.9. Dotted lines show the uncoupled diagonal values. At MixCoeff=0 with equal diagonals, every orthonormal basis diagonalizes M; no unique angle is assigned. For a general symmetric 2x2 mass matrix, nonnegative eigenvalues require nonnegative trace and determinant, with semidefinite boundary cases handled explicitly. This is a declared real two-field mixing geometry and is distinct from the complete eight-scalar kinetic interaction in Figure 7.14. It introduces no native Higgs mass, native coupling or calibrated spectrum. <span class="figure-conditions">Conditions: Mean diagonal squared-mode value 2, MixCoeff=0.45 and Δ in [-2.5,2.5]; all values use comparison units; The potential geometry is evaluated at Δ=1; the spectral sweep varies only Δ; The atan2 convention removes division-by-zero ambiguity; at exact zero coupling and equal diagonals the basis is arbitrary; These algebraic comparison parameters are not identified with native physical mass parameters.</span> <span class="figure-status">Calculated declared two-field potential and symmetric mixing spectrum.</span> <a class="figure-section" href="#section-7-15">§7.15</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V07-0029 -->

### 7.16 Bands, thermal quantities and observable residuals {#section-7-16}

For a specified self-adjoint Hamiltonian and disjoint measurable spectral bands $B_a$, the spectral theorem gives

$$\begin{equation}
 P_a=\mathbf1_{B_a}(H),\qquad P_a^2=P_a,\qquad P_aP_b=0\ (a\ne b).
\end{equation} \tag{7.30}$$

The multiplication law of indicator functions proves the identities. Connected bands alone do not guarantee disjointness. A finite or countably infinite measurable partition covering the relevant spectrum gives an orthogonal Hilbert direct sum of the ranges by countable additivity of the spectral measure; no native spectrum or optical-color identification is supplied merely by naming the labels chromatic. Observer energy $E[u]=-p_\mu u^\mu$ and field density $T_{\mu\nu}u^\mu u^\nu$ also remain different types.

If a discrete canonical ensemble actually has energies $E_{n,a}$ and convergent partition function with justified termwise differentiation,

$$\begin{equation}
 Z(\beta)=\sum_{n,a}e^{-\beta E_{n,a}},\quad
 U=-\partial_\beta\log Z=\sum_{n,a}p_{n,a}E_{n,a},\quad
 \partial_\beta U=-\operatorname{Var}(E).
\end{equation} \tag{7.31}$$

Differentiate the normalized weights to get $\partial_\beta p_j=-(E_j-U)p_j$; summing $E_j$ times this identity proves the variance formula. An existing native variance record $T_c=\mathrm{ChirVar}_c\langle(\chi_c-\langle\chi_c\rangle)^2\rangle$ does not alone supply the energies, ensemble or physical temperature calibration required by this construction.

A normalized site profile $w_s\geq0$, $\sum_sw_s=1$ is a weight model. The state expectation $\langle\psi|H|\psi\rangle$ additionally requires a normalized state and an appropriate Hamiltonian form domain. Neither is an automatic measurement-collapse law or the missing multi-mote Hamiltonian. The approved native collapse algebra remains that of the earlier local reconstruction.

The source waveform and lensing records are decompositions until their response functions are supplied. At first order,

$$\begin{align}
 h(t)&=h_0(t)\left[1+\sum_a\epsilon_a m_a(t)\right],\\
 \widetilde h(f)&=\widetilde h_0(f)[1+\delta A(f)]e^{i\delta\phi(f)}
 =\widetilde h_0(f)[1+\delta A+i\delta\phi]+O(\delta^2),\\
 F(f)&=F_0(f)+\delta F_{\rm chr}(f),\qquad
 \theta(\omega)=\theta_{\rm GR}+\Delta\theta_{\rm chr}(\omega).
\end{align} \tag{7.32}$$

The expansion uses the exponential series and retains only first order. It does not infer nonzero coefficients. A test needs specified noise and responses: $r=d-h_0$ has hypotheses $r=n$ and $r=\delta h_{\rm chr}+n$. Without a noise distribution, calibrated response, nuisance treatment and frozen selection rule, it is not a detection or a quantitative exclusion.

A chromatic physical model requires an admitted state and Hamiltonian, a defined spectrum and label interpretation, compatible action and stress, the actual couplings, and a readable response. The isolated stress and organizational transport calculations establish their stated implications. A band spectrum, collapse dynamics, thermal ensemble, noise model or experimental validation still needs the corresponding independent input; it is not supplied by the formal decomposition alone.

## 7.17 Further mathematical specializations {#section-7-17}

The following constructions retain their own carriers and hypotheses. They refine the preceding argument where the indicated realization applies; a comparison model does not become a native dynamical law by sharing its notation.

## 7.18 Spectral meaning of an energy band {#section-7-18}

For a self-adjoint Hamiltonian $H$, an energy band is a connected subset $B_n$ of its spectrum,

$$B_n\subset\sigma(H)\subset\mathbb R. \tag{7.33}$$

The word "chromatic" does not determine the operator, state space, or spectral measure required for the recovered construction Chromatic Energy Band.

## 7.19 Band projectors {#section-7-19}

The spectral projector associated with a band is

$$P_n=\mathbf 1_{B_n}(H),
\qquad
P_n^2=P_n,
\qquad
P_nP_m=0\quad(n\ne m). \tag{7.34}$$

A color label may index projectors, but it must not be confused with visible color unless a measurement map establishes that interpretation.

Orthogonality requires disjoint measurable bands $B_n\cap B_m=\varnothing$, up to spectral-measure-zero overlap. Distinct labels alone do not imply this. The seven native field components are not automatically seven disjoint spectral intervals.



<!-- ATLAS-BEGIN AERA-V07-0011 -->
<figure class="atlas-figure" id="figure-7-17" data-atlas-id="AERA-V07-0011">
<img src="../assets/derived/389e6748b6eff38278f93d8f22f5577073670fe8d0b6c6cfa7c3dc08bec86307.svg" style="width:100%" alt="A spectral band has an operator and a projector" />
<figcaption><strong>Figure 7.17. A spectral band has an operator and a projector.</strong> Choose the self-adjoint operator H=U diag(0.2,0.2,1.5,1.5,3,3) U<sup>T</sup> on C<sup>6</sup>, where U is the product of real rotations through 0.58 radians in the coordinate planes (1,3), (2,5), and (4,6). The three bands are the pairwise disjoint singleton sets {0.2}, {1.5}, and {3}; each is a connected subset of this finite spectrum and its eigenspace has dimension two. Their spectral projectors are orthogonal, sum to the identity, and commute with H. The right matrix displays P<sub>1</sub> in the rotated working basis, so a spectral sector need not coincide with a set of coordinate axes. The narrow shading merely separates these singleton bands visually; its width carries no spectral meaning. The generic labelled direct sum in (7.35) acquires this spectral meaning only after H and its measurable sets are supplied. The seven native field components do not by themselves determine seven disjoint energy bands or optical colors. <span class="figure-conditions">Conditions: Hilbert space C<sup>6</sup> with its standard inner product; the full space is the operator domain; Three connected singleton bands have multiplicity two in this finite example; shading width is only a display choice; Colors index sectors and do not denote measured wavelengths or native field multiplicities.</span> <span class="figure-status">Calculated declared self-adjoint finite spectrum.</span> <a class="figure-section" href="#section-7-19">§7.19</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V07-0011 -->

## 7.20 Chromatic labels {#section-7-20}

Let $\mathcal K$ be a state space and $\mathcal A$ a finite label set. A labelled decomposition is

$$\mathcal K=\bigoplus_{a\in\mathcal A}\mathcal K_a,
\qquad
P_a:\mathcal K\to\mathcal K_a. \tag{7.35}$$

It supplies a generic organizational role for chromatic strata without asserting native dimensions, multiplicities, or physical observables.

## 7.21 Observer-dependent energy {#section-7-21}

For four-momentum $p^\mu$ and a unit timelike observer $u^\mu$, measured energy is

$$E[u]=-p_\mu u^\mu. \tag{7.36}$$

Equation (7.36) holds for the mostly-plus metric convention. Frame dependence alone does not create discrete chromatic bands.



<!-- ATLAS-BEGIN AERA-V07-0013 -->
<figure class="atlas-figure" id="figure-7-18" data-atlas-id="AERA-V07-0013">
<img src="../assets/derived/573f2e4a782d6a1c026bcb1a82b10c17e9b088e872e23e6d84170c4039ab12e9.svg" style="width:100%" alt="One momentum has a continuous family of energy readouts" />
<figcaption><strong>Figure 7.18. One momentum has a continuous family of energy readouts.</strong> In the signature (-,+,+,+), fix p=(1.25,0.75,0,0) in units c=1. Its rest mass is one because -p<sub>μ</sub> p<sup>μ</sup>=1. A future unit observer u=γ(1,v<sub>x</sub>,v<sub>y</sub>,0) measures E[u]=γ(1.25-0.75v<sub>x</sub>). The surface evaluates this scalar over the disk v<sub>x</sub><sup>2</sup>+v<sub>y</sub><sup>2</sup>≤0.8<sup>2</sup>, and the orange slice sets v<sub>y</sub>=0. The minimum on this slice is E=1 at v<sub>x</sub>=0.6, where the observer is comoving with the particle. The same momentum therefore gives continuously changing frame-dependent energies. No spectral band, color assignment, or quantization follows from this dependence. This single-particle contraction is distinct from the stress-tensor energy density T<sub>μν</sub> u<sup>μ</sup> u<sup>ν</sup> in Figure 7.19. <span class="figure-conditions">Conditions: Fixed Minkowski frame, signature (-,+,+,+), c=1, and p=(1.25,0.75,0,0); The displayed observer velocities have magnitude at most 0.8 and remain future timelike; The chosen numerical momentum sets illustration units and is not a native mass calibration.</span> <span class="figure-status">Calculated declared timelike four-momentum.</span> <a class="figure-section" href="#section-7-21">§7.21</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V07-0013 -->

## 7.22 Field energy density {#section-7-22}

For a chromatic candidate field $\Phi^a$ with a declared stress tensor,

$$\rho_{\mathrm{chr}}[u]
=T^{(\mathrm{chr})}_{\mu\nu}u^\mu u^\nu. \tag{7.37}$$

Equation (7.37) is an observer decomposition. For the adopted chromatic action, the stress tensor is given in (2.258).



<!-- ATLAS-BEGIN AERA-V07-0014 -->
<figure class="atlas-figure" id="figure-7-19" data-atlas-id="AERA-V07-0014">
<img src="../assets/derived/5c5f362fb434d4d740683e254bea35e317710d46d1036ef864a3036e8337330b.svg" style="width:100%" alt="Field energy is measured by a chosen observer" />
<figcaption><strong>Figure 7.19. Field energy is measured by a chosen observer.</strong> Figure 7.13 (source plate 0009) supplies the isolated field and fixed covariant stress at $t=0.4$, $x=0.7$, $y=1.1$. The component key in Figure 7.13 uses lower labels on $K$ for the entries of $K^{ab}$ in (7.25), without inversion. Future unit observers have $u=\gamma(1,v_x,v_y,0)$ with $c=1$ and $v_x^2+v_y^2<1$. The surface plots energy density $\rho[u]=T_{\mu\nu}u^\mu u^\nu$ over an observer-velocity disk of radius 0.8. For boosts along $x$, $u=(\cosh\eta,\sinh\eta,0,0)$ with rapidity $\eta$. Equation (7.25) splits the density into observer-time kinetic energy, the spatial-gradient term using $q^{\mu\nu}=g^{\mu\nu}+u^\mu u^\nu$ and the constant potential $U=0.2$. The black curve is an independent contraction and agrees with the stacked sum. <span class="figure-conditions">All observers refer to one event on fixed Minkowski space. Here $K$ is positive definite and $U$ is positive. In general positive-semidefinite $K$ makes the kinetic terms nonnegative. A separate bound on $U$ is needed for nonnegative total density. This illustration makes no particle-band assignment or empirical density prediction.</span> <span class="figure-status">Calculated declared observer family for one action-derived stress tensor.</span> <a class="figure-section" href="#section-7-22">§7.22</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V07-0014 -->

## 7.23 Homogeneous background and perturbation {#section-7-23}

A density may be split as

$$\rho_{\mathrm{chr}}(t,\mathbf x)
=\bar\rho_{\mathrm{chr}}(t)
+\delta\rho_{\mathrm{chr}}(t,\mathbf x). \tag{7.38}$$

The density split alone is not an evolution law, but the adopted interacting action does supply scalar evolution. On a prescribed smooth FLRW background in comoving coordinates with unit lapse, zero shift, signature $(-+++)$ and $c=1$, take a homogeneous field $\phi^I=(\tau,\chi_1,\ldots,\chi_7)$. Use the full field-dependent $K$ and $P=W_\tau+U$ of (2.32), with the same selected potential branch and constant couplings. Spatial homogeneity reduces that residual to

$$\begin{aligned}
F_I&=(\partial_t+3\mathrm{ExpRate})(K_{IJ}\dot\phi^J)
-\tfrac12(\partial_I K_{JL})\dot\phi^J\dot\phi^L+\partial_I P
=-\mathrm{EL}_I,\\
\rho_s&=\tfrac12K_{IJ}\dot\phi^I\dot\phi^J+P,\qquad
p_s=\tfrac12K_{IJ}\dot\phi^I\dot\phi^J-P .
\end{aligned}\tag{7.38a}$$

Here $\mathrm{ExpRate}=\dot a/a$ and every coefficient is evaluated on the homogeneous field. The factor $3\mathrm{ExpRate}$ follows from $a^{-3}\partial_t(a^3\,\cdot)$. Differentiating $\rho_s$, using the symmetry of $K$, and relabeling the contracted coefficient derivatives gives

$$\dot\rho_s+3\mathrm{ExpRate}(\rho_s+p_s)=\dot\phi^I F_I. \tag{7.38b}$$

Indeed the derivative of the kinetic energy contributes $K_{IJ}\dot\phi^I\ddot\phi^J+\tfrac12(\partial_LK_{IJ})\dot\phi^L\dot\phi^I\dot\phi^J$; the divergence and coefficient terms in $\dot\phi^IF_I$ combine into exactly this expression. Thus the homogeneous balance is derived from the supplied action, not a separately postulated density equation. When the scalar equations hold, the right-hand side of (7.38b) vanishes, giving the homogeneous energy balance for this complete coupled sector. Extra sectors that enter the scalar equations must be included before claiming total conservation.

The chromatic part need not be conserved separately. For fields satisfying the homogeneous chromatic equations, with the source coefficient $b^a=\mathrm{ChromMetric}^{ab}\mathrm{ChromField}_b$, equation (2.30) gives the exchange law

$$\begin{aligned}
B_c&=(\partial_t+3\mathrm{ExpRate})(b^c\dot\tau)
-(\partial_c b^a)\dot\tau\dot\chi_a,\\
\dot\rho_\chi+3\mathrm{ExpRate}(\rho_\chi+p_\chi)&=-\gamma\dot\chi_c B_c .
\end{aligned}\tag{7.38c}$$

To obtain this identity, multiply the homogeneous chromatic equation by $\dot\chi_c$ and use the same product-rule cancellation for $\mathrm{ChromMetric}^{ab}$ and $U$. The remaining mixed contribution is $\gamma\dot\chi_c B_c$. No exchange term is discarded or counted as an independent source. These results require the stated scalar action and regular fields; positive kinetic evolution additionally uses the admissible $K$ domain in (2.34). They do not choose initial data or prove that an arbitrary prescribed FLRW metric solves the full Einstein and ER equations.

The current action supplies $\bar\rho_\chi=\frac12\mathrm{ChromMetric}^{ab}(\bar\chi)\dot{\bar\chi}_a\dot{\bar\chi}_b+U(\bar\chi)$ and $\bar p_\chi=\frac12\mathrm{ChromMetric}^{ab}(\bar\chi)\dot{\bar\chi}_a\dot{\bar\chi}_b-U(\bar\chi)$, as obtained from the stress tensor in (2.258). Perturbing these quantities requires consistent variations of fields, field-space metric, potential and observer/metric. A color label alone supplies no density perturbation. The action and stress tensor determine the scalar equations above; spectral, waveform, lensing and thermal predictions additionally require solutions and measurement models.

## 7.24 Density waves {#section-7-24}

A generic linear perturbation mode may satisfy

$$\ddot{\delta\rho}_{\mathbf k}
+2\Gamma_{\mathbf k}\dot{\delta\rho}_{\mathbf k}
+\omega_{\mathbf k}^2\delta\rho_{\mathbf k}=0. \tag{7.39}$$

Equation (7.39) is a damped-density schema; its coefficients are not determined by naming a color channel. The adopted action does yield a precise conditional field-mode equation. For a constant stationary background $\phi_0$ satisfying $\partial_I P(\phi_0)=0$, on a prescribed spatially flat FLRW metric, let $K_0=K(\phi_0)\succ0$ and $M_{IJ}=\partial_I\partial_JP(\phi_0)$. Linearizing (7.38a) and restoring the spatial Laplacian gives

$$K_0\left(\ddot{\delta\phi}_{\mathbf k}
+3\mathrm{ExpRate}\dot{\delta\phi}_{\mathbf k}
+\frac{k^2}{a^2}\delta\phi_{\mathbf k}\right)
+M\delta\phi_{\mathbf k}=0. \tag{7.39a}$$

Background field gradients vanish, so variations of $K$ multiplying those gradients do not contribute at first order. For a generalized eigenvector $Mv=\mu K_0v$, substitution of $\delta\phi_{\mathbf k}=v q_{\mathbf k}$ gives

$$\ddot q_{\mathbf k}+3\mathrm{ExpRate}\dot q_{\mathbf k}
+\left(k^2/a^2+\mu\right)q_{\mathbf k}=0. \tag{7.39b}$$

Symmetry of $M$ and positivity of $K_0$ reduce this eigenproblem to the real symmetric matrix $K_0^{-1/2}MK_0^{-1/2}$. No particular stationary point, potential, eigenvalue or expansion history is selected here. This is a source-derived field perturbation family, not a proof that the intended cosmology realizes its hypotheses. At this stationary constant background, $\delta\rho_s=0$ at first order because both the background velocities and $\partial_IP$ vanish. Consequently these field amplitudes must not be relabeled as first-order total density waves. General evolving backgrounds use the complete variations in §9.99; neither this restricted reduction nor (7.39) establishes a native density dispersion relation.



<!-- ATLAS-BEGIN AERA-V07-0015 -->
<figure class="atlas-figure" id="figure-7-20" data-atlas-id="AERA-V07-0015">
<img src="../assets/derived/658def514c744e24d69800502afdbb8a7dae0062c5361f8ab4eab3ee10ab77be.svg" style="width:100%" alt="A declared density mode separates oscillation and damping" />
<figcaption><strong>Figure 7.20. A declared density mode separates oscillation and damping.</strong> The left surface is δ ρ=0.2 exp(-0.16t) cos(2x-Ω t), with ω<sub>0</sub>=1.3 and Ω=√(ω<sub>0</sub><sup>2</sup>-0.16<sup>2</sup>), on a periodic spatial coordinate x. Every point satisfies the displayed temporal damped-mode equation. It can be placed over a declared homogeneous density $\bar\rho$=1 so total density stays positive; no background evolution is derived. The right curves solve the same equation with q(0)=1 and q̇(0)=0 for Γ=0.16, 1.3, and 1.8, showing oscillatory, critical, and overdamped responses. These are different initial data from the travelling surface. The source does not specify a native dispersion relation ω(k), damping coefficient, or a reduction from the full field equations to this density-wave mode. Figure 7.15 separately retains the field-dependent metric term in the exact first density variation. <span class="figure-conditions">Conditions: Periodic spatial coordinate, illustrative k=2, ω<sub>0</sub>=1.3 and the stated damping constants; The surface has amplitude 0.2 and Γ=0.16; the comparison background $\bar\rho$=1 is held fixed; Right curves use initial amplitude one and zero initial derivative; no native dispersion or damping is asserted.</span> <span class="figure-status">Calculated declared damped scalar modes.</span> <a class="figure-section" href="#section-7-24">§7.24</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V07-0015 -->

## 7.25 Coupled chromatic dynamics {#section-7-25}

For component amplitudes $\Phi^a$, a generic linear coupled system is

$$K_{ab}\ddot\Phi^b
+D_{ab}\dot\Phi^b
+M_{ab}\Phi^b=J_a. \tag{7.40}$$

Equation (7.40) is a generic damped linear system. The adopted native scalar action supplies the full residuals in §2.10 and their background-dependent first variations in §9.99, “Chromatic-sector bridge.” A particular reduction to the matrices and forcing in (7.40) still requires a declared background, variables and approximation; those arbitrary coefficients are not thereby native predictions.



<!-- ATLAS-BEGIN AERA-V07-0016 -->
<figure class="atlas-figure" id="figure-7-21" data-atlas-id="AERA-V07-0016">
<img src="../assets/derived/5470ec18efa090a68cab7b0133de4f0c707e7e03e64904d197679eeffa7874a3.svg" style="width:100%" alt="Coupled modes exchange amplitude as energy decays" />
<figcaption><strong>Figure 7.21. Coupled modes exchange amplitude as energy decays.</strong> Equations (7.28) and (7.40) admit the diagnostic linear system K z̈+D ż+M z=0 when its coefficient matrices and initial data are declared. Choose K=$\begin{bmatrix}1 & 0.2 \\ 0.2 & 1.2\end{bmatrix}$, M=$\begin{bmatrix}2 & 0.5 \\ 0.5 & 1.3\end{bmatrix}$, D=0.12K+0.08M, J=0, z(0)=(1,-0.3), and ż(0)=(0,0.7). The solution is computed using the matrix exponential of the first-order state generator. The left curve shows (z<sub>1</sub>,z<sub>2</sub>,E/E(0)), colored by time from purple to yellow; its height above the quadratic potential z<sup>T</sup> M z/(2E(0)) is the kinetic fraction. The right chart divides both the remaining energy and the accumulated dissipation by E(0)=1.2025. The dissipation is computed independently as the time integral of ż<sup>T</sup> D ż from 0 to t. The two fractions sum to one. Since K and M are positive definite and D is positive definite, E is nonnegative and nonincreasing. This is a specified two-amplitude comparison. The chapter does not obtain these coefficients from the retained native scalar action; such a reduction requires a background, variables and approximation. The trajectory therefore does not establish a native chirality-fabric evolution or a physically calibrated damping rate. <span class="figure-conditions">Conditions: K=$\begin{bmatrix}1 & 0.2 \\ 0.2 & 1.2\end{bmatrix}$, M=$\begin{bmatrix}2 & 0.5 \\ 0.5 & 1.3\end{bmatrix}$, D=0.12K+0.08M, J=0; z(0)=(1,-0.3), ż(0)=(0,0.7), time interval [0,20] in declared units; K and M are symmetric constant positive matrices; D is symmetric positive; Amplitude-space and energy coordinates are not spatial or native geometric coordinates.</span> <span class="figure-status">Calculated declared two-amplitude damped linear comparison.</span> <a class="figure-section" href="#section-7-25">§7.25</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V07-0016 -->

## 7.26 Wave-amplitude modulation {#section-7-26}

If a carrier waveform $h_0(t)$ is modulated by a small chromatic response $m_a(t)$, then

$$h(t)=h_0(t)
\left[1+\sum_a\epsilon_a m_a(t)\right]. \tag{7.41}$$

Equation (7.41) is a perturbative signal model. It does not establish Chromatic Modulation of Wave Amplitudes or any nonzero coefficient.



<!-- ATLAS-BEGIN AERA-V07-0017 -->
<figure class="atlas-figure" id="figure-7-22" data-atlas-id="AERA-V07-0017">
<img src="../assets/derived/7996ec91dc2beccbc34cac44cf71d6c784078893fb483440256d707cc9dec025.svg" style="width:100%" alt="A small amplitude modulation leaves a resolved residual" />
<figcaption><strong>Figure 7.22. A small amplitude modulation leaves a resolved residual.</strong> Specify the carrier h<sub>0</sub>(t)=sin[2π(8t+3t<sup>2</sup>)] for t in [0,1] and the modulation m(t)=cos(3π t). With ε=0.08, the amplitude envelope 1+ε m remains positive and differs from one by at most eight percent. The lower trace resolves δ h=ε m h<sub>0</sub>, which would be obscured by plotting the two full waveforms alone. This is an exact evaluation of the stated multiplicative ansatz for one response component; the source supplies neither this time dependence nor a nonzero coefficient. A signal prediction requires deriving and calibrating those functions from an admitted realization. The frequency-domain amplitude/phase comparison in Figure 7.23 is a separate declared example, not the Fourier transform of this time-domain fixture. <span class="figure-conditions">Conditions: The carrier, slow cosine response, ε=0.08 and displayed time interval are specified illustration choices; The envelope is positive and bounded between 0.92 and 1.08; No data, detector noise, native response law or measured signal amplitude is introduced.</span> <span class="figure-status">Calculated declared time-domain signal ansatz.</span> <a class="figure-section" href="#section-7-26">§7.26</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V07-0017 -->

## 7.27 Corrected waveform {#section-7-27}

In the frequency domain, a generic small correction is

$$\widetilde h(f)
=\widetilde h_0(f)
\big[1+\delta A(f)\big]
e^{i\delta\varphi(f)}. \tag{7.42}$$

A chromatically corrected waveform becomes predictive only when $\delta A$ and $\delta\varphi$ are derived and bounded.



<!-- ATLAS-BEGIN AERA-V07-0018 -->
<figure class="atlas-figure" id="figure-7-23" data-atlas-id="AERA-V07-0018">
<img src="../assets/derived/958cb109b36584bbe65829e05aef31160f17dfeb8bba23934648ea2e40acdc6a.svg" style="width:100%" alt="Amplitude and phase corrections act in different directions" />
<figcaption><strong>Figure 7.23. Amplitude and phase corrections act in different directions.</strong> Where the reference waveform is nonzero, divide the frequency-domain ansatz by htilde<sub>0</sub>. A real amplitude change δ A moves the ratio radially, while a real phase change δ φ rotates it. The left plot uses δ A=0.08 and δ φ=0.14 radians; the exact ratio (1+δ A) exp(i δ φ) and the first-order point 1+δ A+i δ φ are both displayed. On the right both corrections are multiplied by s, and the magnitude of the complex remainder is compared with |i(0.08)(0.14)-(0.14)<sup>2</sup>/2| s<sup>2</sup>. The error approaches this quadratic reference as s tends to zero. The plot is a mathematical check of the perturbative expansion, not a derived chromatic correction. It is independent of the time-domain signal chosen for Figure 7.22. <span class="figure-conditions">Conditions: Reference frequency-domain waveform is nonzero at the illustrated frequency; Real amplitude correction 0.08s and real phase correction 0.14s radians, with 0&lt;s≤1; The source establishes the decomposition and expansion, not these coefficient values or a detector response.</span> <span class="figure-status">Calculated specified amplitude and phase expansion.</span> <a class="figure-section" href="#section-7-27">§7.27</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V07-0018 -->

## 7.28 Lensing correction {#section-7-28}

A perturbative correction to an amplification factor may be written

$$F(f)=F_0(f)+\delta F_{\mathrm{chr}}(f). \tag{7.43}$$

Equation (7.43) is a decomposition.



<!-- ATLAS-BEGIN AERA-V07-0019 -->
<figure class="atlas-figure" id="figure-7-24" data-atlas-id="AERA-V07-0019">
<img src="../assets/derived/87f651e254506450dc399ca6fd02aee57236db683142a4732a52a99f93dd9322.svg" style="width:100%" alt="An amplification correction interferes with the baseline" />
<figcaption><strong>Figure 7.24. An amplification correction interferes with the baseline.</strong> Specify the smooth comparison functions F<sub>0</sub>(f)=1+0.25 exp(2π i f) and δ F(f)=0.04 exp[-((f-1.5)/0.55)<sup>2</sup>] exp[i(0.7+1.3f)] on f in [0,3]. The left curve embeds complex amplification in (Re F, Im F, f) coordinates; orange links connect selected baseline and corrected values at the same frequency. Direct expansion gives the exact intensity change 2 Re(conj(F<sub>0</sub>) δ F)+|δ F|<sup>2</sup>. The right panel compares that change with its first-order interference term, whose sign depends on relative phase. This calculation shows why an additive amplitude decomposition alone does not predict a measured brightness correction. The chosen functions do not solve a lens model, specify a frequency calibration, or derive a nonzero chromatic response. <span class="figure-conditions">Conditions: Smooth comparison functions F<sub>0</sub> and δ F are explicitly supplied on f in [0,3]; Intensity is represented by the squared modulus of a coherent scalar amplification; Frequency units, lens geometry, source spectrum and detector response are not physically calibrated.</span> <span class="figure-status">Calculated declared complex amplification functions.</span> <a class="figure-section" href="#section-7-28">§7.28</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V07-0019 -->

## 7.29 Thermal contribution {#section-7-29}

For chromatic modes of energies $E_{n,a}$, a canonical partition function would be

$$Z(\beta)=\sum_{n,a}e^{-\beta E_{n,a}},
\qquad
U=-\frac{\partial}{\partial\beta}\ln Z. \tag{7.44}$$



<!-- ATLAS-BEGIN AERA-V07-0030 -->
<figure class="atlas-figure" id="figure-7-25" data-atlas-id="AERA-V07-0030">
<img src="../assets/derived/51caf856d114a720fb6fdf0158742a25c91b8e79d0d370a55f25e7e0d9189e3d.svg" style="width:100%" alt="A declared thermal ensemble ties mean energy to its variance" />
<figcaption><strong>Figure 7.25. A declared thermal ensemble ties mean energy to its variance.</strong> Declare four nondegenerate energy levels E=(0,0.6,1.4,2.5) and the canonical weights p<sub>n</sub>=exp(-β E<sub>n</sub>)/Z. This finite partition sum converges and can be differentiated term by term. The left bars show probabilities at β=0,1,3; the β=0 distribution is the infinite-temperature limit. The right curve evaluates U=sum p<sub>n</sub> E<sub>n</sub>, and its tangent at β=1 has slope -Var(E). Finite differences of log Z and U independently check both canonical identities. These choices illustrate how a supplied spectrum makes the thermal formulas quantitative. They do not identify organizational chirality variance, seven native field labels, or a normalized site profile with a canonical temperature or Hamiltonian. The native variance record described in the source needs additional energy and ensemble data before it can receive this interpretation. <span class="figure-conditions">Conditions: Four specified nondegenerate energies (0,0.6,1.4,2.5), k<sub>B</sub>=1 and illustrative energy units; Canonical equilibrium ensemble with β≥0; β=0 is the infinite-temperature limiting distribution; No native temperature calibration, many-mote Hamiltonian or thermal signal prediction is inferred.</span> <span class="figure-status">Calculated declared finite canonical ensemble.</span> <a class="figure-section" href="#section-7-29">§7.29</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V07-0030 -->

## 7.30 Mote collapse profile {#section-7-30}

Here $s$ labels a site. At fixed $t$ the weights $w_s(t)$ form a normalized profile over sites. This distribution alone specifies neither a state vector nor a physical clock.

A normalized profile $w_s(t)$ over mote sites may obey

$$w_s(t)\ge0,
\qquad
\sum_s w_s(t)=1. \tag{7.45}$$

"collapse" is not assigned a measurement, dynamical, or gravitational meaning without exact source typing.



<!-- ATLAS-BEGIN AERA-V07-0020 -->
<figure class="atlas-figure" id="figure-7-26" data-atlas-id="AERA-V07-0020">
<img src="../assets/derived/e3daadc3153d7bedc569db0c5aef1fac7cb06fddd7a89563aac3f0b9fb38e582.svg" style="width:100%" alt="A normalized site profile specifies weights, not a collapse law" />
<figcaption><strong>Figure 7.26. A normalized site profile specifies weights, not a collapse law.</strong> Take 25 sites with coordinates in {-2,-1,0,1,2} squared. The two profiles are normalized positive weights proportional to exp(-|x<sub>s</sub>-c|<sup>2</sup>/(2 σ<sup>2</sup>)). The broad profile uses σ=1.4 and c=(-0.25,0); the concentrated profile uses σ=0.65 and c=(0.6,0.2). Both sums equal one, while their spatial distributions differ. Site coordinates and bar heights only visualize a chosen finite carrier and its weights. These independent assignments satisfy the source constraints in (7.45), but they do not provide a transition between them, a measurement postulate, a dynamical collapse process, or a gravitational interpretation. A state energy expectation additionally needs a Hamiltonian and, in general, coherent amplitudes, as Figure 7.27 demonstrates. <span class="figure-conditions">Conditions: A 5 by 5 comparison lattice provides 25 labelled sites; lattice spacing has no native length calibration; Profiles use the explicit Gaussian-form weights, centres and widths in the caption; No temporal interpolation or particular interpretation of the historical word collapse is assigned.</span> <span class="figure-status">Calculated declared finite-site probability profiles.</span> <a class="figure-section" href="#section-7-30">§7.30</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V07-0020 -->

## 7.31 Mote-state expectation {#section-7-31}

For a mote state $|\psi\rangle$ and energy operator $\mathrm{MoteEnergy}$,

$$\langle E\rangle_\psi
=\langle\psi|\mathrm{MoteEnergy}|\psi\rangle. \tag{7.46}$$



<!-- ATLAS-BEGIN AERA-V07-0021 -->
<figure class="atlas-figure" id="figure-7-27" data-atlas-id="AERA-V07-0021">
<img src="../assets/derived/ab23a44bd45878870225e4f09b2a8caa0c3d2f1b0e403e14835054a950555ead.svg" style="width:100%" alt="Equal site weights can have different energy expectations" />
<figcaption><strong>Figure 7.27. Equal site weights can have different energy expectations.</strong> On C<sup>2</sup> choose MoteEnergy=$\begin{bmatrix}0 & 0.7 \\ 0.7 & 1.6\end{bmatrix}$ and the normalized family ψ(θ)=(√(0.6), exp(i θ) √(0.4)). Every state has the same two diagonal probabilities, but direct evaluation gives ⟨MoteEnergy⟩=0.64+1.4 √(0.24) cos(θ). The two highlighted states therefore have different energies despite identical site weights. The left Bloch circle is a family of states with fixed r<sub>z</sub>=0.2, colored by energy; it is not a spatial surface or a claimed time orbit of MoteEnergy. The fixed Hamiltonian is self-adjoint and bounded on the full finite-dimensional space, so all expectations are well-defined and lie within its spectral range. This example makes explicit what a normalized profile alone leaves unspecified: a state, its coherences, and the energy operator. The illustration does not supply a many-mote Hamiltonian or a collapse dynamics. <span class="figure-conditions">Conditions: Standard Hilbert space C<sup>2</sup>; MoteEnergy=$\begin{bmatrix}0 & 0.7 \\ 0.7 & 1.6\end{bmatrix}$ with full operator domain; Fixed diagonal probabilities (0.6,0.4), varying relative phase θ, and arbitrary energy units; The phase parameter labels independent states; it is not generated by the chosen Hamiltonian.</span> <span class="figure-status">Calculated declared finite-dimensional quantum state family.</span> <a class="figure-section" href="#section-7-31">§7.31</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V07-0021 -->

## 7.32 Testable residuals {#section-7-32}

A claimed chromatic signature requires a residual model

$$r=d-h_0,
\qquad
\mathcal H_0:r=n,
\qquad
\mathcal H_1:r=\delta h_{\mathrm{chr}}+n. \tag{7.47}$$

Equation (7.47) is a hypothesis-testing schema. Gravitational-radiation, lensing, density-wave, and thermal signatures remain proposals until $\delta h_{\mathrm{chr}}$, noise, and data analysis are specified.



<!-- ATLAS-BEGIN AERA-V07-0022 -->
<figure class="atlas-figure" id="figure-7-28" data-atlas-id="AERA-V07-0022">
<img src="../assets/derived/4e138be7cf8c068466c47371ad02e4c88089e7908b71f44a74a292994667e8a7.svg" style="width:100%" alt="A test becomes quantitative after its response and noise are fixed" />
<figcaption><strong>Figure 7.28. A test becomes quantitative after its response and noise are fixed.</strong> Take 256 samples with t<sub>j</sub>=j/256 and the known response shape s<sub>j</sub>=exp[-((t<sub>j</sub>-0.5)/0.2)<sup>2</sup>] cos(24π t<sub>j</sub>). Declare a perfectly fixed baseline, independent Gaussian noise with σ=0.25, and δ h=a s with a=3 σ/||s||. For the one-sided predeclared statistic z=s<sup>T</sup> r/(σ ||s||), H<sub>0</sub> gives N(0,1), and this specified alternative gives N(3,1). The threshold 2.326347874 yields a one-percent false-alarm probability; its power for this alternative is approximately 74.97 percent. The left panel uses a fixed random seed solely to display one synthetic realization. No template search or fitted nuisance parameter occurs here; either would require a different calibrated test. This is a complete statistical comparison demonstrating inputs missing from an uncalibrated residual decomposition, not observational evidence for a chromatic signal. <span class="figure-conditions">Conditions: Known fixed baseline, one preselected template, independent Gaussian noise of known σ=0.25; Positive alternative amplitude chosen so a||s||/σ=3; no multiple testing or fitted nuisance parameters; Synthetic trace generated with NumPy default_rng seed 70722; no measured data or empirical validation.</span> <span class="figure-status">Calculated specified Gaussian residual test with a synthetic sample.</span> <a class="figure-section" href="#section-7-32">§7.32</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V07-0022 -->

## 7.33 Typed chromatic-energy contract {#section-7-33}

The disciplined chain is

$$(\mathcal K,H,\{P_a\})
\longmapsto
\{B_a,E_{n,a}\}
\longmapsto
T^{(\mathrm{chr})}_{\mu\nu}
\longmapsto
\delta\mathcal O_{\mathrm{chr}}. \tag{7.48}$$

It separates state space, operator, spectral bands, stress-energy, and an observable residual.



<!-- ATLAS-BEGIN AERA-V07-0023 -->
<figure class="atlas-figure" id="figure-7-29" data-atlas-id="AERA-V07-0023">
<img src="../assets/derived/eb1f372bd72b9923b779653ffac84339a0101aa31ff1889802d5828073dc5a7d.svg" style="width:100%" alt="The chromatic-energy contract keeps each input visible" />
<figcaption><strong>Figure 7.29. The chromatic-energy contract keeps each input visible.</strong> Read the typed contract in (7.48) as a sequence of distinct obligations. A Hilbert space and self-adjoint Hamiltonian admit spectral projectors after measurable sets are specified. An action with its field realization, couplings, background and boundary data supplies stress by metric variation and dynamics by field variation. Spectral labels alone do not construct that action or its fields, so the compatibility link is shown dashed. Predicting the residual requires solved dynamics and an appropriate response map. Testing it against noisy data also requires a calibrated noise model. The chapter points to the already retained complete phase–chromatic action; Figure 7.14 renders its verified kinetic block. Specialized measured bands, many-mote coupling and derived waveform, lensing or thermal signals require their own additional realization data. This diagram preserves those dependencies without asserting that the comparison models in this atlas supply the missing native maps. <span class="figure-conditions">Conditions: The diagram describes domains and required constructions, not a numerical evolution; Spectral, action, stress and response objects retain separate types and explicit compatibility requirements; The complete retained scalar action is distinguished from unprovided specialized signal realizations.</span> <span class="figure-status">Source-based typed mathematical dependency diagram.</span> <a class="figure-section" href="#section-7-33">§7.33</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V07-0023 -->

## 7.34 Chromatic realizations {#section-7-34}

Equations (2.27)–(2.30) give the phase–chromatic action, scalar residuals and Hilbert stress for the stated derivative interaction. A spectral comparison additionally fixes an operator and domain, a coupling for any many-mote system and the measured bands. Predicting waveforms, lensing or thermal signals requires the corresponding solution and readout. A signal formula alone establishes no observational agreement.
