## RP-30.3 Admissible Continuation

```text
HANDLE:
    @admissible_continuation

STATUS:
    recovered
    linked
```

Let:

```text
TimeMan = structured Time-Space manifold
C : TimeMan → TimeMan
A(x) = inherited admissible successor domain of x
```

A proposed continuation is:

```text
x' = C(x)
```

It is admissible when:

```text
C(x) ∈ A(x)
```

Equivalent predicate:

```text
Adm(x,C(x)) = 1
```

Inheritance compatibility:

```text
π_E ∘ I = C ∘ π_E
```

Pointwise:

```text
π_E(I(ξ)) = C(π_E(ξ))
```

Canonical trace:

```text
@time_space
↓
@ordering
↓
@continuation_operator
↓
@inheritance
↓
@admissibility
↓
@admissible_continuation
↓
@geodesic
↓
@unit_string
```

## RP-30.4 Geodesic

```text
HANDLE:
    @geodesic

STATUS:
    recovered
    linked
```

Carrier:

```text
γ : I → TimeMan
```

Geodesic equation:

```text
∇_{γ̇} γ̇ = 0
```

Local-coordinate form:

```text
d²γ^μ/ds²
+
Γ^μ_{αβ}
(dγ^α/ds)
(dγ^β/ds)
=
0
```

Canonical interpretation:

```text
Admissible Continuation
=
allowed successor relation

Geodesic
=
geometric path realizing that relation
```

Finite admissible history:

```text
H:
U₀ → U₁ → ... → Uₙ
```

with every segment satisfying inherited admissibility.

## RP-30.5 Unit String

```text
HANDLE:
    @unit_string

STATUS:
    recovered
    canonical
```

Intrinsic path measure:

```text
ℓ(γ)
=
∫_I sqrt(|g_τ(γ̇,γ̇)|) ds
```

Unit-normalized admissible geodesic:

```text
ℓ(γ_U) = 1
```

Canonical definition:

```text
Unit String
=
geodesic-constrained admissible continuation interval
normalized to invariant measure one
```

Trace:

```text
@S0
↓
@admissible_continuation
↓
@geodesic
↓
@intrinsic_path_measure
↓
@unit_string
↓
@invariant_interval
```

