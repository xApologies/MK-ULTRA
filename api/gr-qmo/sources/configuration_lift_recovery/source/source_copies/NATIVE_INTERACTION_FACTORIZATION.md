# 7. Native Interaction Factorization and Soft-Graviton Target

## Handle

```text
@native_interaction_factorization
```

## Type

```text
Type: AdmissiblePathCompositionLaw
Domain: admissible interaction paths
Codomain: composable native transition kernels
DependsOn:
    @admissibility
    @orientation
    @gravitational_helicon_mode
    @universal_coupling
UsedBy:
    @soft_graviton_limit
    @scattering_audit
    @multiparticle_gravity
```

For an admissible path

\[
P=(e_1,\ldots,e_n),
\]

define the path weight

\[
\mathcal{A}(P)
=
\prod_{k=1}^{n}\mathcal{A}(e_k).
\]

With accumulated orientation phase \(\Omega(P)\), define

\[
K(b,a)
=
\sum_{P:a\to b}
\mathcal{A}(P)e^{i\Omega(P)}.
\]

Choose an admissible intermediate cut C such that every admissible path from a to c crosses C exactly once. Require a bijection between these paths and composable pairs of the matching a-to-m and m-to-c subpaths, for m in C. In particular, the intermediate state must retain any data needed for admissible concatenation. Require multiplicative path amplitudes and additive orientation phases under that concatenation, and finite sums or an explicit convergence prescription that justifies their regrouping. The kernels on the right below are the matching subpath kernels for this same cut. Then

\[
K(c,a)
=
\sum_{m\in C} K(c,m)K(m,a).
\]

This is a conditional native path-composition identity. A complete state space alone does not supply the once-crossed cut or the decomposition/convergence hypotheses; an arbitrary sum over all intermediate vertices can count the same path more than once. A fixed-time intermediate slice is an admissible special case when these hypotheses hold. The native-to-soft derivation and pole/residue calculation remain the separate obligations recorded below.

Let \(\mathcal{V}_g(p_i,q)\) insert a low-amplitude gravitational helicon mode.
The readable soft target is

\[
\mathcal{M}_{n+1}(p_1,\ldots,p_n;q)
\longrightarrow
S_g(q)\mathcal{M}_n(p_1,\ldots,p_n)
\]

as \(q\to0\), with

\[
S_g(q)
=
\frac{\kappa}{2}
\sum_i
\eta_i
\frac{
p_i^\mu p_i^\nu\epsilon_{\mu\nu}
}{
p_i\cdot q
}.
\]

The native origin of universality is shared continuity inheritance rather than
a selective gravitational charge.

## Formal Status

```text
native factorization: conditional on the stated path-cut, composition and convergence hypotheses
projected soft target: generated
explicit native-to-soft derivation: open proof obligation
pole/residue calculation: open proof obligation
```

