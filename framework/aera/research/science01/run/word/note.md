# Independent check of the switching obstruction

Science 01 • E2 • 26 December 2026 • New conditional result for review

The first proof in foam/results.md survives inspection. For a strict elliptic determinant-one transfer the finite-order and irrational-rotation cases both put its inverse in the closure of its positive powers. Strict trace excess is open. Reversing the written matrix product to obtain chronological order matters. This note supplies an independent proof that only uses forward products, plus a sharper bound for strict alternation. No computed outputs of the first implementation enter the checks.

## A finite forward construction

Consider an invariant real scalar harmonic with two-history transfer T(x) having rows (x,−1) and (1,0). Both choices A=T(a), B=T(b) must act on the same histories. Assume a≠b, every finite word is available, and the selected word may be repeated indefinitely. No random physical law is needed. A fair independent draw at each step below simply averages all possible words of a given length.

The three quadratic records (u²,uv,v²) of a history (u,v) transform by the matrix S(x) with rows (x²,−2x,1), (x,−1,0), (1,0,0). This is the symmetric square representation, so a product lifts by multiplying the corresponding S matrices. Let K be the average of S(a), S(b). Write c=(a+b)/2 and V=(a−b)²/4. Direct expansion gives

    det(tI−K) = (t−1)[t²+(2−c²)t+1] − Vt(t+1).

At t=1 this is −2V<0. Thus a real root r>1 exists. The product of the other two roots is 1/r since det K=1. For even n their nth powers either sum to a nonnegative number (real roots) or sum to at least −2r^(−n/2) (conjugates). Consequently tr(Kⁿ)>3 for any even n with rⁿ>5. This argument includes algebraic multiplicity and does not require a diagonalizable K.

For a word product F of determinant one the trace of its symmetric square equals (tr F)²−1, by expanding the two linear forms. Distributivity now gives

    tr(Kⁿ) = average over the 2ⁿ chronological words of [(tr F)²−1].

Some word therefore has |tr F|>2. A deterministic construction chooses the next letter to maximize tr(K^(n−j−1) S(letter) P), where P is the lifted product after j letters, initially I. The average of the two choices equals the previous conditional average. At the end the trace is still above 3. The two real reciprocal eigenvalues then give exponential growth on repetition except for data on the contracting line. This proves existence even without strict ellipticity, although elliptic snapshots are the interesting case. The proof does not show that a typical random path grows, that feedback permits these words or that there is a uniform growth rate as s tends to zero.

## Uniform bound for the alternating 18-neighbor example

Use the nearest-axis and face-diagonal weights 1/3 and 1/6 with internal pair weight 1/2 and s=1/2. For a cell eigenvalue λ in [0,16/3], a=2−(1+λ)/4 lies in [5/12,7/4], b=2−5/4=3/4. This λ range follows by evaluating 4Σyᵢ−(8/3)Σᵢ<ⱼ yᵢyⱼ at cube corners, since it is affine in each yᵢ=sin²(qᵢ/2). The variables are dimensionless.

Before A use the quadratic form H(a,b) with diagonal (a,b) and off-diagonal −ab/2. Before B interchange a,b. Direct multiplication gives

    T(a)ᵀ H(b,a) T(a) = H(a,b).

The interchanged identity also holds. Both forms have trace a+b and determinant D=ab(1−ab/4)>0. They therefore have the same positive eigenvalues. The norm of every alternating transfer, even at an odd stopping index or from the other phase, is bounded by the square root of their condition number. To maximize this bound, maximize (a+b)²/D. Its logarithmic derivative has the sign of 4a−4b+2ab², so the maximum occurs at an endpoint. Substitution gives 6400/903 at a=7/4 as the larger value. Solving the two-eigenvalue relation gives

    ‖product‖₂ ≤ (40+√697)/√903 < 2.210.

Orthogonality of the Fourier decomposition extends this to the entire hidden two-history Euclidean norm. With impulses add this bound times the sum of the impulse norms. It applies to every N and duration under strict alternation. It does not cover the affine visible zero mode or arbitrary switching. A fixed letter instead preserves the form with unit diagonal and off-diagonal −x/2, giving bound √((2+|x|)/(2−|x|)) for |x|<2.

At ab=0 the two-step trace is −2. If a=b=0 the product is −I. If exactly one vanishes the product has a nonzero Jordan part. At ab=4 the trace is +2 and the nonzero off-diagonal entries preclude I. If a=b the two labels have identical transfer for that harmonic and the variance proof no longer applies. For the example this holds at λ=4 or s=0. The spatially constant half-difference λ=0 has nonzero restoring stiffness. It is distinct from the common constant mode. A restriction excluding that hidden harmonic still leaves witnesses, for example λ=3 at axial index N/3 on N=9.

## Exact tests

From the kit root use the standard library with assertions enabled.

    python -B run/word/test.py run/word/recheck

[Certificates](results/exact.json) contain the literal chronological words, exact average traces and exact period traces. The code uses integer lifts with common denominators and independently recomputes each two-by-two product and determinant. For λ=0 at s=1/2, 1/4, 1/8 and 1/16 the greedy certificates have lengths 4, 14, 44 and 58. For λ=3 at s=1/2 and 1/4 the lengths are 14 and 76. Exhaustive enumeration at λ=0 and s=1/2 gives a shortest unstable word ABB with trace −145/64. No search claims minimality for the other certificates.

The original order and instability checks also admit interval verification without floating-point trigonometry. With q=2π/9 on one axis, z=2cos q lies in (1,2) and solves z³−3z+1=0 by the triple-angle identity. Monotonicity and rational endpoint signs bound z between 1.53 and 1.54. Thus λ=2−z is between .46 and .47. The code encloses a accordingly, checks 0<ab<2 for strict AB and ABAB, and verifies (ab)²−(a+b)²+2<−2 for AABB using the worst separate bounds. On the 33³ mode (16,16,0), y=cos²(π/66)>1−(4/66)². The increasing 8y−8y²/3 exceeds 41/9, so at s=.60 one has a<0 and b=.20. Then ab−2<−2, while λ≤16/3 makes both individual transfers strictly elliptic. The conclusions concern the paired control of CHALLENGES.md §§1–2 and the extra schedules. Equation (1.48) supplies no unrestricted switching law.
