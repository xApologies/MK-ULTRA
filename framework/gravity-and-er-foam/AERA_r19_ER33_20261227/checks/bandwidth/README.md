# aera · ER bridge Bandwidth comparison

Private research calculation for Genesis, 26 December 2026. The frozen r19 manuscript is unchanged. These are controlled mathematical comparisons. No bead capacity was measured. No physical calibration or new canonical notation is implied.

## Reproduce the checks

Run `python check.py` in this folder with Python 3.9 or later. Only the standard library is used. The program computes the predictions, checks them against direct numerical integration and compares every recorded CSV row. Use `python check.py --write fresh` to generate the tables in a new directory. The test does not require the manuscript or a network connection. The manuscript references below make the inputs auditable.

All CSV shares are fractions on [0, 1]. Multiply by 100 for percentages. Points at zero and one include mathematical limits. The calculations compare one possible endpoint at a time, holding the eligible domain and total capacity fixed in each comparison. Record both endpoints separately if testing a bridge. Adding endpoint percentages has no general meaning. With multiple overlapping exclusive footprints, integrate their union. With shared resources or nonlocal modes, evaluate the admissible transformations directly.

## 1 · Surface and elasticity

**Historical input.** Recovered CHAT_00 assistant message 0142 §§5 and 8 describes a two-dimensional elastic shell. The internal deformation energy per reference area is (σ/2)|∇h|² + (κ/2)(h − h_pref)² for displacement h, surface coefficient σ and restoring coefficient κ. The field-only term W(μ) at fixed material density μ is excluded from excess deformation energy. Message 0197 §3 contains bridge–height coupling. Message 0201 §§2–3 instead uses bead scale. No identification of scale with lift or of attachment area with bridge amplitude follows. The historical shell model is illustrative.

**Extra assumptions for the comparison.** A locally flat disk has radius PatchRad, positive peak LiftPeak, zero preferred displacement and profile h(r) = LiftPeak [1 − (r/PatchRad)²] for distance r from the center. The rim is held at zero displacement. For constant coefficients this is an exact static solution with outward source 4σ LiftPeak/PatchRad² + κh(r). Thus the profile is a controlled loading choice, not a unique consequence of the elastic energy. The relevant elastic object may be an external attachment. Frozen constituent geometry must remain fixed wherever r19 requires it.

A reference point is committed when h exceeds a fixed positive LiftCut. This is a proposed rule to test. It counts area in the reference disk, not stretched area. Set x = (r/PatchRad)². The area element after integrating azimuth and dividing by the disk area is dx. The recruited disk spans 0 ≤ x ≤ f where f = max(0, 1 − LiftCut/LiftPeak). A circular boundary has zero area. The input f = 1 represents a limit, not finite lift in this model. No zero-gradient attachment size is fixed by these assumptions.

**Capacity assumptions.** Interpret the normalized integral of a nonnegative weight over recruited area as committed share only under exclusive local allocation in a fixed additive budget. Compare identical footprint fractions and normalize each profile by its own full integral. There is no inference about total Bandwidth from normalization. The direction of a causal relationship between local energy density and capacity is not assumed to be established.

| Column in disk.csv | Weight per unit reference area, mean 1 | Cumulative share inside f |
|---|---|---|
| uniform | 1 | f |
| rim | 2x | f² |
| restoring_only | 3(1−x)² | 1−(1−f)³ |
| equal_elastic_terms | equal mixture of rim and restoring | average of the previous two |
| matched_at_half | 3/5 rim plus 2/5 restoring | 3f²/5 + 2[1−(1−f)³]/5 |

The rim case recovers the prior radius-squared example. It is also proportional to the slope part of the elastic energy for this profile. Integration gives total slope energy πσ LiftPeak² and total restoring energy πκ PatchRad² LiftPeak²/6. Define the ratio q = κ PatchRad²/(6σ) for σ > 0. An additional capacity-proportional-to-elastic-energy hypothesis gives share [f² + q(1−(1−f)³)]/(1+q). The choices q = 1 and q = 2/3 are sensitivity checks. Neither is fitted to observations. The difference from f equals f(1−f)[q(2−f)−1]/(1+q). A match at half area therefore fails to identify uniformity. The stored elastic energy and the original material density μ are different quantities.

## 2 · Directional comparison

**Separate domain.** Frozen r19 pp. 2140–2142 and 2151–2156 describe a unit sphere of directions at a point. No identification with a material bead surface is implicit. Under the trial mapping that an attachment occupies a spherical cap and consumes weight in that cap, compare caps of the same area. This requires independent justification to predict actual Bandwidth. Disk and sphere comparisons are separate and their percentages must not be multiplied.

In directions.csv, f is the cap's fraction of the whole sphere. The unit vector v has orthonormal components v₁, v₂, v₃. All weights integrate to 4π. The unit vector n locates the cap center. Its angular radius has cosine 1−2f. Define T = f(1−f)(1−2f). Averaging v along the cap axis reduces the squared-component integrals to one variable. In the axial direction, integrating z² dz/2 from 1−2f to 1 gives f/3 + 2T/3. By symmetry each transverse integral is f/3 − T/3. Each integral is normalized by the entire sphere's area. Consequently the cap average in this convention for vᵢ² is f/3 + T(nᵢ²−1/3).

* Uniform, r19 Fig. 32.158. Unit weight gives share f.
* Figure 32.159. Weight 1 + 0.44(v₁²−v₂²) gives share f + 0.44 T(n₁²−n₂²). Coefficient 0.44 comes from the printed example. It is not an inferred constant of nature.
* Round connection control. In r19 §§32.300–301, the dual of the curvature has the form of a scalar times the identity plus a scaled cross product with the gradient of the connection coefficient k. Take the local case k = 0 and a nonzero differential. The bracket term vanishes. Align axis 1 with the gradient. With the scale absorbed into normalization, the dual has rows (0,0,0), (0,0,−1), (0,1,0). Summing the squared contraction norms in (32.338) gives (1−v₃²) + (1−v₂²) = 1+v₁². The mean-one weight is 3(1+v₁²)/4. Its cap share is f + 3T(n₁²−1/3)/4. This is a pointwise test. The gradient of k is not the gradient of bead energy density. This axial family alone cannot produce the three distinct principal values in Fig. 32.159.

A separate algebraic cross-check uses (32.342). If three orthogonal components may be summed independently, then 0.06(1−v₁²) + 0.94(1−v₂²) + 0.50(1−v₃²) gives the exact Fig. 32.159 profile. The identity follows from v₁²+v₂²+v₃²=1. It supplies one local decomposition, not evidence that this is the physical origin of the profile. Squared loads alone lose the sign of the direction.

## 3 · Controls for energy density, Resolution and chirality

* In the repository V17 additive-channel example, the resolved relational energy density is the sum of relationship weight times transition capacity over incident edges, divided by a positive containment volume. For two unit weights and unit volume, pairs (1,3), (2,2), (3,1) all give 4. If holding an attachment reserves the first channel exclusively, its share would be 25%, 50%, 75%. This is a many-to-one forward map. V17 does not equate its density to the membrane's μ, stored elastic energy or a calibrated physical energy density.
* A coarse readout of the total 4 cannot distinguish those cases. A finer readout that resolves the two channels can. This is a controlled example with physical state, environment, history, chirality and total Bandwidth fixed within each refinement. Changing the set of operative transformations is a different test.
* In (N.7b) the historical affinity at a fixed 60° mismatch is (1 + sign product × 1/2)/2. The two products give 0.75 and 0.25. This is a separate compatibility control. No present capacity multiplier is inferred. A hypothetical pair failing a required compatibility test is ineligible. Scoring such a pair as a low-cost successful attachment would mix the tests.
* All orientation weights in directions.csv are even. Every hemisphere therefore captures exactly half, whatever the axis. Uniform capacity, a directional field and some changes of eligibility can be observationally confounded. A positive stable link also needs a recovery process, admissible strain, ancestry, Occupancy and support at both endpoints.

## 4 · Independent discrimination

At fixed Resolution and context, first list independent supported transformations or another explicitly normalized additive capacity measure. Measure what is lost when a particular bridge has to remain viable. Do not calculate this independent result from the candidate surface weights. If enforcing the bridge also creates new options, record those separately. Compare equal-size, off-center footprints or equal solid-angle probes along different axes. Repeat with several sizes, each endpoint, and the same activation and strain limits. Use matched pairs of states for the candidate causes. Reversing one chirality sign is a controlled counterfactual only when permitted by the model. Test proper rotations separately from orientation reversal. A positional difference under matched eligibility challenges the uniform exclusive rule. An equal result at just one size or axis cannot certify it. If admissible movement data are missing the test is inconclusive.

## Source identification

* Frozen aera_r19_Private_Review.pdf, SHA-256 2cb4a6d4c407b452f095d5625b49c360b214df82837ccfa12e09bc07b3669c34. See pp. 20–21 (N.7b), 38–42 (N.22–26), 1757–1758 (28.35–38), 2140–2142 (32.338–346), 2147–2148 (32.351–356), 2151–2152 (32.361–365), 2155–2156 Figs. 32.158–159, 2671 and 2673 (34.544–551), 2693 (34.597–598), 3068–3070 (34.1510–1517), 3080 (34.1554–1555).
* CHAT_00_COMPLETE_RECOVERY(1).md, SHA-256 b2775fb009f9af99ce5217f82398d31242dceeeb80efb8fe319b490656140d31. Historical proposals in messages 0142, 0197 and 0201. The calculation uses the first and keeps the other two distinct.
* [V17 additive relational energy candidate](https://github.com/xApologies/MK-ULTRA/blob/d2f69832aaedb3de1d3698ae38165db8dc19af83/framework/astraeus-supporting-frameworks/collections/src-760c323ac5255e3889418a84b731f15d__2889b12aef90/HERE_BE_DARK_MATTER_LIBRARY_v1.0.0_20260822/07_LIVE_LANDSCAPE/live/checkpoints/E075/source_snapshots/133_RELATIONSHIP_ADJACENCY_ENERGY_REALIZATION.md#L94-L230)
* [R4–R6 reference pseudocode](https://github.com/xApologies/MK-ULTRA/blob/d2f69832aaedb3de1d3698ae38165db8dc19af83/framework/foundational-papers-and-support/collections/out-6dee45e20ade5db7829069bfc5580abf__f50b1f28f1a9/r4_r5_r6_reference_pseudocode.py#L6-L39)

## Verification

Exact rational values are cross-checked by integrating in radius with a five-point Gauss rule and separately on each direction cap using eight azimuths and a two-node Gauss rule in axial cosine. The integrated functions are polynomials in radius or are quadratic directional forms after azimuthal averaging. The numerical checks test the formulas, not their physical identification. The replay includes all inputs needed for this comparison and no private manuscript text.
