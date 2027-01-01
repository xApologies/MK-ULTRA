# What a record of site overlaps can recover

The saved circulation has 36 mathematical strands and 18 sampled updates. At the opening of update $n$, put a one in entry $(j,i)$ of $B_n$ if strand $i$ occupies site $j$, and zero elsewhere. Each column has one entry equal to one. Stack these matrices by time to form $B$. Define the integer overlap matrix

$$
K=BB^T,\qquad K_{mn}[j,k]=\#\{i:j_i(m)=j,\ j_i(n)=k\}.
$$

An overlap counts how many of the same occurrences were in two specified places at two specified times. Computing it from the saved paths tests an inverse problem. Using it to infer the actual paths would require independently accessible overlap data. Neither one-time totals nor the amount $1/12$ supply such data. This $K$ is an observation matrix. Its identification with a metric, field correlator or physical detector response remains unproved.

## The seven routes

Grant the earlier three-way distinction at update 2 and replay the seven saved reversible rules. All give the same single-site counts and the same counts for every adjacent pair of sampled times. The numbers present at site 3 at both openings 0 and 3, in route order, are

$$
K_{30}[3,3]=(0,1,1,0,2,1,0).
$$

Only the saved route 5 has value two. A strand moves at most one step backward per update on a six-site circle, so returning after three updates here requires waiting throughout. The full block $K_{40}$ distinguishes all seven. These conclusions refer to the tested family.

## Conditional reconstruction theorem

For the recorded route, stacking the first one through ten cuts gives respective ranks

$$
6,10,14,18,22,26,30,32,34,36.
$$

For a known route this means ten consecutive site-sum readings recover any fixed scalar carried unchanged on each strand. The first nine leave a two-dimensional kernel. A stronger statement applies when the route itself is unknown.

**Claim.** The full overlap data of the recorded circulation determine its sampled site paths among binary 36-column realizations, up to one common permutation of the columns.

**Proof.** The checker supplies 36 rows $I$ from the first ten cuts such that $M=B_I$ has determinant $-1$. Thus its inverse has integer entries. Suppose $CC^T=K$ for another binary realization. Then $O=M^{-1}C_I$ is an integer matrix with $OO^T=I_{36}$ by the principal block of the Gram equality. Each row must be a signed coordinate vector. Orthogonality makes their occupied coordinates distinct. Since $C_I=MO$ is nonnegative and no column of $M$ vanishes, all signs are positive. The cross block gives $C C_I^T=B M^T$, hence $C=BO$. This leaves just one global renaming. The proof also works given only the principal block at $I$ and the cross blocks against $I$.

The checker verifies a determinant of absolute value one in every consecutive ten-cut window. Thus even overlaps at lags up to ten suffice on this finite record. Recover the first ten cuts and append one cut at a time using its cross block against the preceding ten. No minimality claim for this lag is needed. This theorem concerns sites at the sampled cuts. It cannot resolve a swap that is undone inside an unsampled stage, prove protected identities beyond the observed data, or supply an external naming convention.

## Loss under a single site reading

Test the counting inner product on the 36 occurrences and transport by a permutation. Give every strand at site $j$ the same amplitude $a_j$. If the receiver keeps $h$ residents and accepts $m$ arrivals from $j+1$, orthogonal projection onto equal amplitudes at that receiver discards squared norm

$$
h|a_j|^2 + m|a_{j+1}|^2 -
\frac{|h a_j+m a_{j+1}|^2}{h+m}
=\frac{hm}{h+m}|a_j-a_{j+1}|^2 .
$$

The factor at site 1 during update 2 is $15/8$, from five residents and three arrivals. Zero loss requires equality on every active pair. Every site keeps residents, so a lossless step leaves each site's amplitude unchanged. Every pair of consecutive layers covers all six links. Only a spatially constant amplitude survives both projections losslessly. The full permutation preserves norm. These claims test this particular representation and give no obstruction to a richer gravitational isometry using memory.

## Evidence and scope

- [Exact checker](checks/check_history.py) uses the archived D4 [site counts](input/joint_history.csv), [strands](input/strand_history.csv) and [seven decision tables](input/decisions.csv). The rule replay grants the earlier cyclic class assignment. It does not infer that assignment from the first two motions.
- Frozen r19, under `framework/aera/r19/edition/chapters/`, `0033-AtlasBecoming.md` §§33.42–43, lines 602–631, supplies the recovery criterion for a declared equivalence. `0001-Graviton.md` §§1.14 and 1.31, lines 513–544 and 1415–1470, distinguishes native propagation and an isometry on its admitted image. `0002-Gravity.md` §2.4, lines 114–151, retains interior information in the shell law.
- GR QMO `api/gr-qmo/api/GR_QMO_API_FULL_CURRENT/GR_QMO_API_CURRENT_CANONICAL.md`, lines 65679–65723, gives conditions for representative independence, quotient dynamics and composition. Lines 3645–3683 specify separate metric inputs. The overlap calculation above is a derived finite test of information retention.
