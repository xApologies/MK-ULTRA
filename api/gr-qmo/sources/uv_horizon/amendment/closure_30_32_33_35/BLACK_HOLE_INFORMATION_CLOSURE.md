# MK43 Black-Hole Microstate and Information Closure

**Status:** New audit-closure realization, constructed 2026-11-01 from the recovered black-hole API + canonized U0-U3 finite-bandwidth quantum domain.

## B0 — Native horizon Hilbert space

At Planck-horizon Resolution, let the horizon intersect `n_H` independent native horizon cells. The source-supported minimal chirality degree is

`H_cell = span{|+>, |->}`,

so the minimal branch uses

`dim(H_cell)=2`.

The horizon Hilbert space is

`H_H = tensor_{a=1}^{n_H} H_cell`

before black-hole admissibility constraints. Let `P_BH(I_BH)` be the projector selecting microstates compatible with the black-hole information invariant and horizon constraints.

The exact microscopic state count is

`N_H = rank P_BH(I_BH) <= 2^{n_H}`.

It is finite by U1.

## B1 — Minimal area-law realization

For the unconstrained minimal cell branch, assign one independent horizon cell the area

`a_0 = 4 l_P^2 ln 2`.

Then

`A_H = n_H a_0`

and

`N_H = 2^{n_H}`.

Therefore

`S_micro = k_B ln N_H = k_B A_H/(4 l_P^2)`.

If horizon constraints reduce the allowed subspace, write

`S_BH = k_B A_H/(4 l_P^2) + k_B DeltaS_H`

with

`DeltaS_H = ln(rank P_BH) - n_H ln2 <= 0`

for the simple constraint-only realization. More general finite boundary correlations may alter the correction term but not the leading semiclassical branch once the correspondence condition is imposed.

Hawking temperature, first-law mechanics, greybody propagation, and the readable strong-field geometry are inherited unchanged.

## B2 — Unitary evaporation / information accounting

Use the canonized U2 native quantum evolution on the finite-bandwidth black-hole + radiation + ER correlation space:

`H_total = H_BH ⊗ H_rad ⊗ H_ER`.

At each evaporation stage the complete update is an isometry/unitary map. The reduced Hawking radiation may be approximately thermal after tracing over the remaining black-hole/ER degrees, while the complete state remains pure for pure initial data.

The API information invariant is implemented as

`I_initial = I_remaining ⊕ I_radiated ⊕ I_ER-correlation`.

Thus Hawking thermality of a subsystem does not imply loss of the complete information record.

For a complete-evaporation branch the final black-hole factor is the vacuum and the information resides in radiation + ER correlations. For a White-State-Core branch the residual core is included in the remaining/ER information factor and must remain in the same unitary accounting.

## B3 — Page-like consequence

For a global pure state,

`S(rad) = S(BH + ER)`.

As the radiated Hilbert space initially grows and the remaining black-hole Hilbert space eventually shrinks, the radiation entropy is bounded by the smaller effective subsystem capacity. Hence a Page-like turnover is available without abandoning the approximately thermal early Hawking spectrum.

This is an information-theoretic consequence of the finite unitary realization, not a claim that the exact astrophysical Page curve has been measured.

## Audit-30 mapping

- horizon geometry: inherited GR/Penrose branch;
- entropy scaling: exact in B1 minimal branch;
- temperature: inherited Hawking temperature;
- microscopic accounting: finite `rank P_BH`;
- semiclassical limit: B1 recovers Bekenstein-Hawking area entropy;
- evaporation: inherited Hawking branch plus B2 native unitary update;
- information preservation: B2 exact global unitary accounting;
- final-state behavior: vacuum or White-State-Core branch with information retained in radiation/ER/core factors;
- strong-field compatibility: unchanged GR branch.

**Audit Item 30 verdict after this module: PASS within the amended MK43 model.**
