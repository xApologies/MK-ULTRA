# aera · ER197 · Technical derivations

30 December 2026 · Roadmap task 1 · Following ER196

The notation below states tests on already declared data. It does not introduce an operator into frozen r19. Numbered references point to the manuscript. The report and ER197_sources.tsv connect the arguments to the exact project passages.

## 1. Why the three equations alone cannot entail the desired read

Fix a decision context C containing one base arrow f, decorated state, occurrence versions, current prefix h, the active controls and the relevant authority. Let T be the target family in (31.11), L its Bandwidth subset and Γ a candidate arrow family if separately supplied. The endpoint map t on Γ takes values in L. Given targets without arrows, the inverse image over a target is unknown. It may be empty, a singleton or multiple.

For any two candidate restrictions at u require an interpretation on one common domain. If X and Y are different proposed effects on one parent, compare them on that parent. If they name different base arrows, a selector for one fixed f cannot simply be applied to their untyped union. A higher-level selector would need an admitted family of tagged alternatives. If they are two chart presentations of the same proposal, translating them on an overlap does not equate their nonshared operands.

**Non-implication by a two-member example.** Give two distinct formal targets the same source and prefix. Allow both. Let one alter X alone and the other Y alone. On two copies of this description choose the identity transition on states and families and the same selector on each. Use a constant TargetRead on these targets, with the identity map on its one-element image. The readout and family compatibility tests (34.2104, 34.2106) both hold, even with equality. Give the marked reader only the common source information before selection. Apply ordinary Resolution after selection. This satisfies the cited timing and equivalence rules but the two answers differ at identical reader input. The model tests those implications, without claiming to instantiate P1 or pass every other r19 admission rule.

**Conditional possibility.** A proposed arrow can already carry an authorized, evaluable action on the current state. If its two restrictions give the ordered changes, projection onto them suffices. Ordinary Resolution can remain after selection. A different construction uses Resolution itself earlier, but must independently satisfy the declared-information or admissibility exception of §34.1364. The two cases establish why no unconditional impossibility follows either.

Equation (34.2106) is a conditional compatibility requirement. It neither instantiates the action on families nor determines a read map, an element matching, a unique selector or the declared comparison. Even the stated counterexample to selector equivariance in §34.1551 needs no disagreement of target lists. Equation (34.2107) is undefined without its typing data. Setting its value to zero by default would add a premise.

## 2. Exact tests for a quotient and a same-candidate read

Given ρ on T, the function [y] ↦ ρ(y) is a bijection from L modulo equality of readouts to ρ(L). A pass/fail predicate for membership in L descends to ρ(T) if and only if L is the complete inverse image of ρ(L) inside T. This is stricter than being able to list ρ(L). The latter retains only the existence of at least one available representative. The same statement applies to subsets of arrows with ρ composed with t.

For each candidate γ let O(γ) consist of all information available at u before selection, including any permitted candidate binding. For a partial answer D, distinguish undefinedness from all defined outputs. A decoder exists on the attained observations exactly when D is constant on each fiber of O. On its defined domain this follows by assigning the unique common value to each observation, as in (17.6a–b). A total operational decoder also needs defined results on every required candidate, authority, and a way to evaluate them in time. If h alone is available, O is constant at a fixed source. No exact answer varying across proposals can then be recovered.

For separate observations whose common origin is uncertain, consider the set of all admitted matchings compatible with the evidence. Every matching must give the same answer for the queried occurrence. A particular match need not be named if independence has been proved. An empty matching set yields no realization, not an answer by vacuity. Unknown availability is a distinct case.

Apply (8.3) separately to h extended by each candidate. If a trial actually changes History, environment, Bandwidth or the state, it is no longer a comparison at C. The equivalence in (8.3) is the declared identity or symmetry relation on the available continuations. It is not defined by (31.13). Even a singleton under (8.4) needs the representative or independence evidence specified around (8.5).

## 3. Ordered changes from a common proposed action

Use slot order (s,t,b₀,b₁), upper X=(s,b₁) and Y=(b₀,t). A difference is meaningful here only in a declared additive comparison. Let

    k = Δs + Δb₁
    e = Δs + Δt + Δb₀ + Δb₁

Then, identically,

    ΔX = (Δs, k − Δs)
    ΔY = (e − k − Δt, Δt)
    Δ(b₀ − b₁) = e + Δs − Δt − 2k.

These identities also state the correction needed for an open four-slot subsystem. With e=0 a proposed A pair and k determine both ordered changes. Conversely ΔX determines k by addition. Thus, given A, recovering the full changes and recovering k from an authorized observation are equivalent questions. The factor two counts one contribution from each mixed pair.

For e=0 the two flags are ([Δs≠0] or [k≠0], [Δt≠0] or [k≠0]). If both A operands change, the extra bit is unnecessary. If either remains fixed, the corresponding flag reveals [k≠0]. Thus the zero test is exactly the extra question on that part of the domain. An effect test counts changed values only. History may refresh with unchanged values. If numerical comparison is unavailable, directly compare the ordered operands in their native types instead.

At a start with s higher than b₀, the ER196 directed amounts are p on A, r on B, x on X and y on Y. The flow order in proposal_tests.tsv is ABXY. The direction reverses together on the opposite starts. The resulting k is minus the signed sum of p and r. Nonnegative amounts with coherent directions imply that k is nonzero exactly when A or B carries positive transfer. Opposite signed contributions can cancel outside this scope. Deriving the cut from the action still requires its preselection availability to u. R16 proves the conservation used here for the declared internal transfer model. It does not require arbitrary P1 effects or the closure stages to have that form.

## 4. Reconstruction from three complete projections

For a fixed start orient all changes to the forward convention. The proposed change (a,b,c,d) has a+b+c+d=0. In the independent comparison with edge domains P, R, X₀ and Y₀ the unknown amount p must belong to

    P ∩ (−a − X₀) ∩ (b + Y₀) ∩ (c + b − R).

For X membership, a,d are fixed and c+b is inferred as −a−d. This certifies joint intersection of the first, second and fourth sets. For Y membership, b,c are fixed, which certifies joint intersection of the first, third and fourth. A membership fixes a,b and certifies joint intersection of the first three. Each pair of intervals therefore intersects. Their largest lower bound lies in every interval, and is integral for integer intervals. Substitution gives x=−a−p, y=p−b and r=c+b−p. The slot bounds hold since the individual entries came from actual projections. This proves necessity and sufficiency with independent bounded integer intervals and individual endpoint bounds only.

The proof builds an endpoint of the numerical comparison. It does not supply a portal, authorization, a permitted order, a state during re-resolution, or an identity transport. Hidden dependence between edges, a rule on intermediates or externally coupled support can invalidate the reverse implication. Projecting an actual admitted family and joining its projections always retains the true endpoints, but can add false ones.

The 30 starts come from the source comparison. Each binary edge domain has three nonempty interval choices, hence 30 × 3⁴ = 2,430 cases. The verifier checks exact endpoint equality and, for every reconstructed endpoint, equality of its support set with the independent enumeration. It includes empty outcome sets.

## 5. Coupled families and the amount of information lost

Consider Y fixed as a pair read. Toggling X on a binary support can alter s and b₁ only. Therefore the Y read cannot see that toggle. The same reasoning pairs X with Y and A with B. Holding the A amount at zero, toggling B, X or Y pairs the even and odd support subsets while preserving one of A, Y or X respectively. The three pairings are different. At (2,2,3,2) each subset contains four distinct endpoints and they are disjoint. Page 7 gives them explicitly. Holding A at one gives an analogous example without the zero support. The exact endpoint question is ambiguous there even though both flags are true on all eight proposals.

With all four edges varied, toggling the opposite edge proves equality of all four marginal lists with multiplicity per support. The kernel of the displayed incidence on the flow order ABXY is generated by (1,−1,−1,1), as follows immediately by setting the four changes to zero. The sum of the components is zero, so equal endpoints have equal total number of active edges in this binary comparison. Opposite parities cannot share an endpoint. Two balanced descriptions 0110 and 1001 in the even family reach the same endpoint. The resulting seven and eight distinct endpoints explain why this stronger four-list example needs multiplicities counted per support. The three-list example on page 7 has no such duplication.

For coherent nonnegative directed supports, unchanged Y forces p=r=y=0. Unchanged X forces p=r=x=0. Therefore the count of idle supports m subtracts from both unchanged counts to leave the two isolated counts. With one occurrence per support m is a bit. Without it the separate lists can be ambiguous. If distinct arrows have identical effects the count must use the same unit on both lists, and m can be larger. The zero support describes a numerical effect. Its presence is not the identity axiom on a general f.

The census treats each of 16 supports as either present or absent at one interior start. A chart observation is its exact ordered operand histogram. The census groups 65,536 subsets by tuples of these histograms. A group is mixed for isolated membership if its members disagree on which of the two isolated supports are included. A group is mixed for endpoint sets if the unions of actual endpoints differ. For A,X,Y, 255 of the 48,641 histogram tuples are mixed for isolated membership, and 507 are mixed for endpoint sets. With all four views, one tuple is mixed for either question. These counts include the empty subset and carry no sampling measure.

As an additional finite check, knowing membership of 0000, 0110 and 1001 splits every remaining A,X,Y support-subset ambiguity in this census. The largest group has six possibilities, so two binary answers could not always recover the whole subset. This is a limit for reconstructing that specific full subset. The single zero test on page 5 has a different input and question. No new record, bit, probability or preference is prescribed for the physical theory.

## 6. Identity across the actual realization

First require the same action to preserve the ordered A occurrences, B as a host and the mixed family in the lower incidence pattern. Then s identifies X, t identifies Y and intersection with B fixes the two receiving roles. The permutation check exhausts the 24 bijections of these four roles. It says nothing about admission of those bijections in the full theory.

Let a completion consist of the chosen arrow, the ordered internal stages of its transport, re-resolution, closure and the required History append. On each required partial segment, use the same marked source and receiver. For each i require that transporting the original wᵢ to that stage agrees with extracting the witness after transporting its state, and that this result agrees with the witness at the independently specified receiving role. Require invariant preservation as well. Equations (32.93–94) distinguish the two tests. Replacing the witness comparison by numerical invariant agreement would require joint separation on the relevant classes as in (32.148). Identity of a parent projection alone certifies the ordered pair of classes only where the latter factors through it, with coherent identifications across stages. Carrying the two original certificates is stronger.

Valid segments with matching intermediate fibers compose by (30.10). Include both event and interface evidence per (10.141–42), the B/Y and B/X agreements, and consistent marked roles and prefix positions at all required stages. An invocation of T4 in §27.105 needs the stated realization hypotheses and valid witness chains for all ordered pairs, including the reverse directions. Idempotence of closure alone gives no identity projection law under (34.1842–43).

For candidate γ, let E be its other-guard-compliant full realizations. Let Eᵢ be those retaining the ith original under the preceding conditions. Existence requires E₀ ∩ E₁ nonempty. A guarantee independent of choice requires E₀ ∩ E₁ = E and E nonempty. A preselection contract can filter by a certified operator type or previously proved preservation law. The realized successful append cannot serve as its own earlier certificate. A missing comparison remains unresolved.

The two-resident logical check models three stages with original names i,j and one spare name k. Six ordered distinct pairs are possible per stage, hence 216 traces. Of these 36 end with the original pair, eight preserve the unordered pair throughout and one keeps the original ordered pair throughout. This illustrates necessary distinctions only. A trace of names is weaker than the native witness test.
