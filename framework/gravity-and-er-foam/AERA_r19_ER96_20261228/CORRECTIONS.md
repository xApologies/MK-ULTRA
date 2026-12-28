# Corrections and scope for ER90–96

This note governs use of the preserved research PDFs. ER90 remains byte-identical. All six appended reports are research records. This update establishes no physical coefficient, channel selection, quantum gravity result, or amendment to r19.

## ER90 · Check both step values

The sufficient stability test on the squared step t is 0 < 8t < 2 − √2. A cone can imply an admissible normalization while an independently supplied step lies outside the test. ER90's original diagnostic can then return “neither” before checking the latter. Use [ER90_domain.py](checks/ER90_domain.py) with the same --case input. It reports both domains separately and gives domain failure priority over mismatch or mixed terms. Failure of a sufficient test leaves the case undecided.

## ER91–92 · A measured geometry is required

The squared return ratio screens candidates. A full comparison requires the other components, the clock and an independently justified mark map. The fixed-reading four-contact perturbation in ER92 is distinct from changing the partner of a bridge. Do not mix squared-length ratios and length ratios or transfer these tests between models without their hypotheses.

## ER93 · Correct the offset count on page 9

The two absolute ER blocks in (13) give a conditional recovery after consistency checks. An opening difference alone may leave a reflected pair. “Two” is not a general count. In the notation of ER94 let a=(65,53)ᵀ/66, b=(10,20)ᵀ/33, c=a+b/2, u=q−b/2 with the two-component offset q. Keep the non-ER block fixed. The opening difference is

    D = 2λ(uuᵀ − ccᵀ).

For det D < 0 the direction perpendicular to c and the determinant determine λ, leaving the two signs of u. Indeed for v = (−c₂,c₁)ᵀ one has vᵀDv = 2λ(vᵀu)² and det D = −4λ²(vᵀu)². For fixed nonzero λ the signs coalesce when u=0. If λ=0, the offsets are unobservable. For a nonzero rank-one example let u=kc and λ=1/(1−k²), with |k|<1. Then D=−2ccᵀ for every k, but h=1115/[1089(1−k)]. This proves a continuum of possible predictions even for positive gain. The [regression](checks/limits.py) checks four rational instances and recovers each with both absolute ER blocks.

## ER93–96 · The passive drive is a separate input

Assume the two specified 12-site beads, unit edges and site inertia, loop-free symmetric adjacency, the same signed marks and current controls, the specified stationary response, fixed site readout and common gain. O has three permanent bridges. X adds 15→1 and Y uses 13→1 in its place. Zero current at the extra contact may require a drive. Zero applied drive on the permanent reference bridge can carry current. Do not identify those conditions.

Use C for a separately recorded absolute ER block. Let Z=2X₁+X₂. Write A=C_O(Z,Z), L=(C_X−C_O)(Z,Z), and h=(C_Y−C_X)(X₁,X₂). Total changes can replace component changes only if the other terms cancel. Add any reference contribution exactly once. From the closed block A=4C₁₁+4C₁₂+C₂₂ by bilinearity. There is no such identification from a total alone if one can move a symmetric form between contributions.

In ER96 let q be the scalar mean on Z and t the shift between the two beads. These are distinct freedoms. The net response in the specified graph gives p₀=2t−3. Fixing q=0 does not fix p₀. ER94–95's identities

    h = −10 L / 263 = 1830 A / 1129483

require q=0 AND p₀=0 on the combined mark, together with the preceding model assumptions and the prescribed response contrast for the switch. Within the centered unit example, leaving bridge 1 or 2 passive instead gives h/A = −375/123613 or −218/49879, respectively. The three cases share transfers and relative drives. Their full driving records differ. This variation demonstrates insufficient information in the partial records. An already fixed complete forcing cannot be changed in this way. If drive shifts are gauge, the readout must descend to that quotient or carry an independently defined reference.

## ER96 · Guard the ring-only shortcut

With both orderings and the common gain included in F, U₁=(U₀+U₂)/2 and U₂−U₀=28/11 imply

    F₁₂ + F₀₁ = 4λU₁²
    F₁₂ − F₀₁ = 2λU₁(28/11)
    h = (5/84)(F₁₂ − F₀₁).

Both sum and difference vanish together. The publication checker rejects nonzero equal or opposite pairs before using the last identity. This is a necessary screen. Run the complete replay with the bridge terms whenever possible. A term is an actual metric contribution on Z. Currents alone are insufficient inputs.

## What the equations leave open

A balanced forcing eliminates a constant response only with the corresponding initial mode, evolution, constraint and normalization. Conserving a weighted content need not preserve an unweighted potential mean. Preserving a mean does not choose its value. Inherited orientation and a constitutive relation do not by themselves identify the covector a channel reads. Keep initial History fixed and compute subsequent History under its own update. Carry the same declared choices across comparisons. Do not select a branch from a desired value of h or a desired propagation speed.
