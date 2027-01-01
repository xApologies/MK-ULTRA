# A conditional three-way witness for the saved circulation

**What closes.** For one specific family of rules, the earlier 36 paths force a three-way distinction, unique up to renaming. Its update has to be a three-cycle. Together with the current site residue and the preceding two motions, it reconstructs the entire recorded motion from update 2 onward, including both transfers in question. The construction admits exact recovery at the intermediate stages of a proposed reading of transport and re-resolution. No transport coefficient is required.

**What remains open.** This is an inverse result on the recorded example. The inference uses the paths already linked by the comparison. It supplies no evidence that the actual ER event initialized those three classes, carried the links, or admitted these stage maps. The order of three in this result is forced under the assumptions below. The size of the artifact-channel array plays no role.

## 1. What the native witnesses have to do

The Genesis record in formal item 45 contains carrier, ordered History, recovery witness and invariant contract. The occurrence list of r19 (12.195) preserves the individual references within a class. Even retaining a set of references such as $\{12,22,32\}$ leaves it unchanged under every permutation of the three. The association between each reference and each new occurrence has to be recoverable as well.

In r19 (32.93–94) and (32.148), the transported witness must agree with the independently specified receiver, and the protected tests must jointly distinguish the relevant classes if used to infer identity. Preserving values along a path without the receiver comparison is insufficient. The three objects compared in (32.148) are source, transported image and receiver. Apply that test separately to each of our three shares. Equation (30.15) imposes the stronger requirement of a witness at every prefix. The QMO witness-chain theorem and (30.8–10) additionally require matched fibers and closure of the witness class under composition.

For any proposed cut, let $J$ be all evidence actually readable there, including any linked occurrence records. Choose the recovery target before the test. The criterion in r19 §33.43 is
$$
 J(p)=J(q)\quad\Longrightarrow\quad p\sim q .
$$
Here we want the same origin at that stage on the same ordered History. Comparing two different origins on the same prefix is enough to falsify a proposed decoder on this example. An actual native proof would need the condition on the whole admitted family. A lookup from already assigned labels would only certify the lookup.

## 2. Deriving a minimal distinction from conflicting choices

Use the [recorded 36 paths](../source/strand_history.csv) and [site readings](../source/joint_history.csv). Each synchronized update sends an occurrence one site backwards (M) or keeps it at its site (W). At the opening of update $n\ge2$ let $s=(j-n)\bmod 3$ be the existing site residue. Let $h$ be that occurrence's last two motions, oldest first. This is the two-motion view in the previous analysis, not a restriction imposed by the native theory.

Test the following precise hypothesis. Each occurrence has one inherited value in a common finite alphabet, with one common deterministic unary update $F$ per synchronized layer. The choice is a common function solely of $s,h$ and the current value $r$. No name, address-specific lookup, other state or future action enters that choice. The inherited value can equivalently be carried in a fixed convention and transformed for reading. The minimality and uniqueness results do not cover arbitrary context-dependent updates or additional observations.

Form a graph on the 36 recorded paths. Connect two when, at some update, they occupy the same site, have the same preceding two motions and take different next actions. They must have had different initial values. Equal initial values remain equal under any common unary map.

- Using only updates 7 through 17 gives 88 distinct conflicting pairs. Paths 0 and 11 conflict at 14. Each conflicts with 21 at 9. This triangle rules out a two-valued distinction.
- Exhaustive assignment of three values to this graph gives exactly six colorings. They consist of one partition and its six renamings. Each class contains twelve paths. The search visits each unused path in order of most already conflicting colors, tries every allowed color and backtracks. The search order cannot remove a valid assignment.
- Using all updates 2 through 17 gives 128 conflicts and the same six solutions. There is a short second proof of uniqueness here. Of the 80 triangles, color the first in lexicographic order. Whenever two members of a triangle have been colored, the third must take the remaining color. Iterating this implication reaches all 36 paths, and direct substitution verifies existence.

The constraints were solved without using the numbers of the paths as colors. We can now compare the result to their creation. In the earlier example each path began at one of 18 cyclic positions $k$ of the word
$$
 \mathrm{MMWMWMWWMWWWWMWWWW},
$$
with one copy at each of two opposite starting sites. The earlier storage index was $2k+b$, where $b$ denotes the copy. Direct verification of the starting sites and all rotations shows that the recovered partition is exactly the cyclic starting position modulo three, independently of the copy. The index is used to audit the old construction. Assigning index numbers to real shares cannot establish any physical distinction. The residue of the individual cyclic position differs from the instantaneous site residue common to everyone present.

## 3. Recovering the rule and testing omitted updates

Name the three classes by $k\bmod 3$. For each of the $3^3=27$ possible functions $F$ on those classes, compute its iterates at every path using the recovered assignment. Reject a candidate if one observed $(s,h,r)$ would require different motions. Even on updates 7 through 17 exactly one survives,
$$
 F(r)=r+1\bmod 3,\qquad r=(k+n)\bmod 3 .
$$
The same test for every renaming gives the conjugate cycle. Thus the directed cycle is determined relative to the class names. A fixed class can be read as $r-(j-s)\bmod 3$ because $j-s\equiv n\bmod3$. This presents the distinction without an outside clock. It still requires an actual occurrence-bound variable and a known common update boundary.

The 18 attained input triples give this rule, restricted to those inputs.

| Site residue | Move precisely in these cases |
|---|---|
| 0 | $h=\mathrm{WW}$ |
| 1 | $h=\mathrm{MW}$ and $r\ne 1$, or $h=\mathrm{WM}$ and $r=1$ |
| 2 | Never |

Every other attained case waits. The numeral one denotes the class in the chosen naming. It is not a physical threshold. The rule inferred using updates 7–17 reproduces all 180 omitted choices at updates 2–6. This is a consistency check on the same linked paths. The later choices were used for inverse inference, so this test cannot initialize the original event causally. Nothing here selects the first two layers or licenses using a prior period that was never recorded.

At the opening of update 2 the upstream site 3 has $s=1$. Within the MW group, the respective values for 3, 7 and 11 are 0, 2 and 1. Only 3 and 7 move. Within the WM group, the values for 15, 25 and 35 are 0, 2 and 1. Only 35 moves. Both WW residents wait. This reproduces the upstream selection that the previous two motions alone could not explain.

At site 2 the original five residents have $s=0$. The two MW members wait. The three WW members move. In order of shares 12, 22 and 32 their $r$ values are 2, 1 and 0. Their respective receiving values are 0, 2 and 1. All now have $s=1$ and WM. Exactly 32 moves on at update 3. No knowledge of this next move is needed once the entry signature and rule are supplied.

## 4. Explicit recovery through a proposed reading of (8.5)

Work on the addressed record $(j,K)$ with $K=(s,h,r)$. Write $h=ab$ and let $m$ equal one on a move and zero on a wait. Let $u$ be the motion letter. Define a comparison at the three existing stages as follows.

1. Transport changes the site to $j'=j-m\bmod6$ and retains $K$ as an incoming witness.
2. Re-resolution updates that retained tuple to
$$
 f(K)=((s-1-m)\bmod3,\ bu,\ F(r)).
$$
3. Closure preserves the resulting record or an injective, compatible reading of it with its origin association. Closure can reorganize unobserved components. This third requirement is a premise to check on a native closure.

The first map is invertible on the records since $m$ is determined by the retained $K$. The second might appear to forget $a$. Direct enumeration shows that $f$ permutes the 18 attained keys in one 18-cycle, so $a$ is recoverable there. Equivalently, for the recorded cyclic construction, the 18 different keys represent its 18 positions and this update takes each position to its successor. The combined update permutes all 108 site-decorated keys. For a receiving key, recover the previous internal key by the inverse permutation and recover the source site by adding its move indicator. With the starting boundary and ordered History retained, successive inversions recover the incoming occurrence. The repeated key after a whole circuit cannot recover the number of circuits by itself.

The test verifies 576 individual steps over updates 2–17. At each layer take the three possible views of each occurrence, namely its original, transported and reread records. The sets belonging to different occurrences are disjoint. This verifies absence of collisions even when part of a layer is in transit. In particular an arrival already processed in that layer remains distinct from a resident waiting to be processed. This comparison does not assert that arbitrary mixed stages are physically admitted or that stages in unrelated layers can be interleaved without checking them.

**An explicit failure if the origin is overwritten.** Take the cut where 12, 22 and 32 have been transported to site 1 and its five residents still have their incoming records. If only the common destination and $(h,r)$ are retained, 12 and resident 18 both show WW and 2. Share 22 and resident 28 both show WW and 1. The two independent swaps leave four compatible assignments. Retaining the incoming residue $s$ resolves all eight. A verified arrival flag or equivalent linked evidence could also disambiguate those pairs. The fourfold ambiguity assumes such additional data are absent.

This is a certificate of reversibility on the **comparison record**, conditional on its input and on the closure premise. It does not assert a physical reverse step. Actual certification would require a source-defined inherited distinction, its permitted update, an independently checked match at the receiver, a common link through the stages and admissible composition. The examined QMO frame record keeps site, primitive path, frame word and protocol. These fields do not by themselves carry the per-share three-way distinction. A common ER edge update cannot supply missing occurrence information solely by being included alongside all three records.

## 5. Reproduction and sources

Run [check_witnesses.py](check_witnesses.py) with Python and assertions enabled. It computes all counts above and checks all three stages on the indicated projection. The ordinary strand data are the only source of the linked choices in this inverse test.

Pinned MK-ULTRA revision b64366b63976aba49dfb657ad3d87b3bd4ddfe14 uses the following source locations.

- Under framework/aera/r19/edition/chapters, 0008-DarkEnergy.md lines 46–85 for (8.3–5), 0010-Transduction.md lines 838–867 for ordered witnessing, 0012-FormalFoundations.md lines 2646–2664 for (12.195) and 0030-C15.md lines 94–132 and 180–206 for composition and prefix persistence.
- Under the same directory, 0032-C17.md lines 1261–1275 and 2127–2141 for (32.93–94) and (32.148), and 0033-AtlasBecoming.md lines 602–656 and 1316–1324 for exact recoverability and supplied matching.
- Genesis formal record 45_HISTORY_PROVENANCE_WITNESSED_IDENTITY.md, and api/gr-qmo/checkpoints/expanded/Genesis_GR_Native_Equivalence_Analysis/evidence/S09_02_IDENTITY_WITNESS_TRANSPORT.md lines 5–83.
- Canonical GR QMO lines 64542–64668 and 65794–65831. In api/gr-qmo/mk43_integration/native_configuration_correspondence.py see ReplayRecord and its validation, lines 36–100.
- The cyclic construction belongs to the previous **comparison**, aera_Helicon_History.zip, history/check_history.py, SHA-256 4ed322be59ac656b15103b1ba23f2166786468ae5691d55f0d6c953c30d672b1. Its input word and choice of antipodal copies are verified against the current table. It carries no assertion that native ER has adopted these individual labels.
