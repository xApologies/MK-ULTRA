# Primitive source assessment for the configuration admissibility lift

The actual primitive source has been recovered. Its definitions support a constrained family of native substrate states, compatibility relations and scalar transition arrays. They do not, by themselves, specify a unique induced Unit-String configuration kernel.

## Recovered original

The 23-page Phase I–III master is preserved at:

_inbox/_old/Clover-Live/EXTRACTED/TOP_LEVEL/MK43ULTRA/MK 43ULTRA/MK43U_AERA_Phase_I_II_III_Master_Copy_Full.pdf

The sibling “Full 2.pdf” is byte-identical. Both have SHA-256:

5478f6d94bd7cb49b08900c185db35da023e3bdcd3973b842dbc26277e92f87e

Actual PDF text on physical pages 9, 10, 15, 16, 17, 20 and 21 matches the preserved source text. This is targeted source verification, not a historical visual audit. Exact paths, hashes, full relevant sections, source-text line ranges and copies are recorded in PHASE_MASTER_RECOVERY.json.

## What the source defines

Phase II.1, page 9, defines

    A_ij = alpha_ij theta_ij gamma_ij.
    alpha_ij: continuity admissibility in [0,1].
    theta_ij: orientation admissibility.
    gamma_ij: topology admissibility in {0,1}.
    A_ij > 0: transition allowed.
    A_ij = 0: transition forbidden.
    A(P) = product_m A(e_m).
    sum_j A_ij = 1.

No scalar range or evaluation rule for theta_ij is supplied. No numerical matrix is selected. The subsequent orientation-group tuple contains a phase angle also named theta; it is not an identification of theta_ij with a complex phase or a particular angle function.

Phase III.1–III.3, pages 15–17, defines chirality-seed composition by a boolean compatibility predicate, and states

    s_i = (chi_i,rho_i,sigma_i,A_i),
    chi_i in C_0,
    rho_i in SO(3) or a later orientation embedding group,
    sigma_i in Z,
    A_i in {0,1}.
    Edge e_ij exists iff A(s_i,s_j,rho_ij)=1.
    U:S→S, locally s_i'=U_i(s_i,N(s_i)).
    U=(U_chi,U_rho,U_sigma,U_A).

The state flag A_i, boolean compatibility A(s_i,s_j,rho_ij), scalar weight A_ij and configuration kernel A_U are different typed objects. U_A is the named admissibility component of the geometric update, not the configuration kernel A_U. The source names the local component functions without supplying their evaluations.

Phase III.9, page 20, states P*=argmax Xi(P) for a declared restructuring-path family. Xi is not evaluated. This permits a source-defined extremal-path principle, but supplies neither a unique selector in a degenerate family nor normalized weights on the selected paths. Phase III.10, page 21, gives readable Helicon spectral superposition and interference; it supplies no additional configuration-weight law.

## Atlas specialization and the remaining interface

Atlas 64 interprets the recovered algebra as the scalarized transition family

    (T_A f)(i)=sum_j A_ij f(j),  T_A 1=1,
    (T_A²)_ik=sum_j A_ij A_jk,
    L_A=I−T_A.

Its two-step formula does not assert A²=A. Finite/countable scalar domains, nonnegative weights and convergence conditions must remain explicit rather than being inferred for every native realization.

Atlas 50 defines normalized configurations c in the S3 continuity domain, typed Bandwidth-generator actions g:c_i→c_j, and addressed-direction histories. Atlas 65 explicitly distinguishes A_U from A_ij and requires Bandwidth, chirality/orientation, topology, normalization and relevant persistence conditions.

The inspected sources do not supply:

1. A realization identifying a Unit-String configuration or each typed generator with primitive states or primitive paths.
2. An initial primitive state or source-defined distribution on a configuration's realizations.
3. The source-defined family of primitive histories constituting one configuration step, including its stopping/cut convention.
4. A rule for multiplicity, overlap and aggregation when different primitive histories represent the same configuration transition.
5. A proof that aggregation is independent of the chosen microscopic representative, or the intended retained memory if it is not.

A conditional finite-path pushforward or normalization theorem may be derived once these inputs are declared. It must remain a conditional construction until the intended native objects satisfy those hypotheses. An arbitrary uniform weighting, endpoint choice, independent-component product, selector, stopping rule or fiber measure would add unsupported native mathematics.

The legitimate source-defined family must not be rejected merely for lacking a unique numerical member. The missing issue is the correspondence and induced weights, not a demand for arbitrary parameter selection.

## Operative QMO and amplitude separation

The current canonical Native Interaction Factorization module, lines 54085–54178, separately uses

    A(P)=product A(e),
    K(b,a)=sum_(P:a→b) A(P) exp(i Omega(P)).

Its composition statement is already restricted to a once-crossed admissible cut, a bijection with composable matching subpaths, sufficient intermediate information, multiplicative amplitudes, additive phases and justified regrouping. The theorem does not establish these hypotheses for every native configuration.

This complex kernel cannot silently replace the scalar configuration admissibility kernel. Neither phase deletion, |K|², a Born-law assignment nor a subsequent arbitrary normalization has been recovered as the Atlas lift rule.

The maintained @unit_string source, RP-30.5, defines a geodesic-constrained admissible continuation interval normalized to invariant measure one. The preceding section defines admissible continuation by C(x)∈A(x), with segmentwise admissible finite histories. Atlas extends this subject through algebraic path/configuration geometry and retains smooth readouts as specializations. This establishes subject correspondence for a clearly scoped Unit-String construction; it does not establish equality of every Atlas configuration with a smooth geodesic.

## Evidence and preservation

PRIMITIVE_SOURCE_ASSESSMENT.json supplies seven source assessments, exact current canonical sections and copies of Atlas 50, 64 and 65. PHASE_MASTER_RECOVERY.json records the original source and targeted PDF/text verification. NATIVE_PRIMITIVE_RECORDS.json records the actual relevant native object rows.

All research and QMO sources were read only. No primitive weights, selectors, native dynamics, configuration maps, mathematical objects or graph relationships were invented or installed by this review.
