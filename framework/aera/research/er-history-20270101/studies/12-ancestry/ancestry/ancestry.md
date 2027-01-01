# Can the receiver follow three individual occurrences?

## The missing association

The original mathematics supplies a place to keep the evidence. A Genesis relation record has addressed endpoints, History and relation-specific provenance. An operator instance has a witness, and composition requires that witnesses match. The canonical GR QMO distinguishes structural identity from vertex equality. Even parallel dependency edges with the same endpoints retain distinct tokens. These are stronger data than the statement that three shares reached site 1. They permit a test of the actual crossing. They do not specify which token continues which earlier occurrence in the six-site comparison.

An identity-preserving receipt of three discrete occurrences requires a one-to-one association between their three incoming records and their three receiving slots. These slots must also be distinguished from the five residents. This is a conditional interpretation of the 36 shares as individually protected. The mathematical shares are not established microscopic particles. No new physical labels or coefficients enter the test.

## A cut test derived from the original composition rule

The QMO source on native interaction factorization requires an intermediate cut crossed once by each path and enough information there for valid concatenation. Apply that requirement to the comparison with one hop or wait per update. A layer immediately after receipt is crossed once by construction. We do not assume that the native ER transaction admits such a cut or that selecting a later action can identify an earlier arrival.

Give each incoming token and the beginning of its recorded continuation the same projected prefix. Suppose concatenation tests only equality of this projection. If its classes have sizes $m_i$, it allows $\sum_i m_i^2$ individual pairs and $\prod_i m_i!$ complete bijections. The former counts all incoming–outgoing pairs sharing a class. The latter counts permutations within each class.

| Information at site 1 after update 2 | Candidate pairs | Complete assignments |
|---|---:|---:|
| Recipient vertex, eight occurrences | 64 | 40,320 |
| Complete recorded motion and site prefixes, eight occurrences | 18 | 24 |
| Only the three new arrivals, with all resident matches protected | 9 | 6 |
| Separately matched evidence for each arrival, three occurrences | 3 | 1 |

The second row uses prefix class sizes 1, 2, 3 and 2. Shares 12, 22 and 32 have identical motions and readings up through the move. Even if the receiving slots were correctly identified as arrivals, the third row has six excess **pairs** and five excess **complete assignments**. The counts concern the indicated projection, not the number of physically admissible operations.

**Necessary information at a cut.** Even when occurrences can use several intermediate records, any single record permitting unrestricted concatenation covers a Cartesian product of incoming and outgoing possibilities. A product contained in a one-to-one match has at most one pair. Otherwise a crossed pair is also possible. Thus an exact join on the record alone requires at least three distinct nonempty intermediate alternatives for the three occurrences, or a separate matching constraint. This lower bound is sharp. With independently retained distinct records admitting precisely the three matched pairs, concatenation returns the required assignment. These alternatives can be internal to one physical site.

Allowing amplitudes does not remove this particular bound for a faithful linear correspondence. A three-by-three matrix with exactly one nonzero entry in each row and column has rank three. A factorization through $r$ scalar intermediate components has rank at most $r$, even with complex phases. This argument presupposes a linear response carrying all three independent channels. A single aggregate amplitude need not have rank three and cannot certify that stronger claim.

## Keeping the parallel edges does not settle how they join

Use the [strand record](../source/strand_history.csv) and [site record](../source/joint_history.csv). Give each row a distinct edge in a layered multigraph, from its starting address at one boundary to its arrival address at the next. There are 648 edge tokens and 114 vertices, six sites at each of 19 boundaries. Distinct tokens are retained throughout. The printed share names identify the reference paths. We withhold only their authority as a cross-step matching rule when testing whether the projected evidence implies that rule.

Keep all other 33 paths fixed. For the three arrivals allow joins only between tokens whose full kinematic prefixes agree. Those prefixes include the phase increments, cumulative phase and displacement, addresses, moves and waits, and the site readings. The incoming layers through update 2 stay fixed.

- Immediately after update 2 there are six assignments. All three arrivals have the same observed past.
- At each of the five boundaries after updates 3 through 7, only the two paths corresponding to 12 and 22 have equal prefixes. Each boundary allows two assignments.
- At and after the end of update 8 all three motion prefixes differ.

Consequently there are $6\cdot 2^5=192$ ways to connect these tokens, six assignments of the later motions and 32 ways to connect the tokens per assignment. Every case uses every edge exactly once, keeps the shared site data unchanged and returns every share with the recorded winding.

**Even fix every named motion and final token.** At receipt, the recorded move at update 3 now pins 32 retrospectively. At the six boundaries following updates 2 through 7, the other two paths can be exchanged an even number of times. The remaining 32 possibilities include 16 with the opposite association at receipt. For instance, exchange the two indistinguishable parallel waiting tokens for update 3, then return both to the original paths. Every named motion is as recorded. Only the incidence of a particular token with a particular origin changed. Five independent readings of these six pair assignments and the known terminal condition recover the sixth by parity. Any four leave two alternatives. This is an inverse test, not a source of information available before the crossing.

The distinction is precise. If the actual input already contains per-occurrence words with those joins, or an equivalent ancestry witness, these alternatives do **not** preserve that stronger History. If parallel tokens themselves are immaterial under the declared equivalence, the 32 connections need not represent distinct physical histories. The result rules out reconstructing the stronger association from the weaker projection alone.

## Source check and positive criterion

R0 protects inherited source identities. R1 reads compatibility, and R2 admits controlled exchange. R3 retains recurring interactions. In Pipeline 2 v0.4 the composite substructure identity map belongs to R5. R4–R7 have ancestry and persistence checks. The archived R0, R1 and R2 example records lineage layers, preserved ancestry and the same inventory retention of 113/113. They concern another example and do not identify the occurrences of this crossing. The component theorem T02 preserves registered atomic carriers under immutable inputs, undeleted ancestry and separately stored corridor data. It applies to individual shares only if they independently qualify under that contract.

E029 shows that contextual History can resolve a distinction when its fields actually differ. R68 allows projected profile equality with distinct histories. The recursive continuity inheritance writeup describes persistence through a change of embedding and explicitly leaves the operator to be refined. None of those properties by itself supplies a correspondence for the co-moving shares.

For a positive native result, inspect the actual **joint** relation records at the R1 surface, R2 exchange and the three stages of (8.5). Verify that each arriving occurrence retains an independently recognized origin, either directly or through an authorized record linking the adjacent witnesses. Ensure agreement of endpoint fibers, permitted compositions and closure of the identity-preserving witness class. Then the QMO identity-witness theorem composes the matches. If an R5 map is used retrospectively, it must refer to these same earlier occurrences. An ancestry score or a record naming only the parent manifold cannot establish that coverage. None of the examined records supplies these matched instances for the target. This leaves individual transport unverified and does not establish destruction of identity.

The [exact test](check_ancestry.py) enumerates all 4,140 partitions of eight slots, the five partitions of three slots, the restricted path covers, and all 64 subsets of the six pair readings.

## Source locations

Paths below use revision b64366b63976aba49dfb657ad3d87b3bd4ddfe14. Filenames in collections are keyed by the source ledger.

- api/gr-qmo/api/GR_QMO_API_FULL_CURRENT/GR_QMO_API_CURRENT_CANONICAL.md lines 64542–64668 and 65031–65113 for occurrence classes, parallel tokens and multigraph representation.
- api/gr-qmo/sources/configuration_lift_recovery/source/source_copies/NATIVE_INTERACTION_FACTORIZATION.md lines 26–57 for the once-crossed cut and matching requirement.
- api/gr-qmo/checkpoints/expanded/Genesis_GR_Native_Equivalence_Analysis/evidence/S09_02_IDENTITY_WITNESS_TRANSPORT.md lines 5–79 for witness composition and observational identity.
- Under framework/aera/r19/edition/chapters, 0016-C01.md lines 208–230, 551–616, 642–661 and 5320–5364, 0012-FormalFoundations.md lines 4237–4249 and 4398–4403, 0008-DarkEnergy.md lines 46–85, N-Nature.md lines 618–651 and 899–915.
- pipeline2_v0_4_phase4_completion.json lines 116–126, 159–194, 237–291 and 308–535. R0_history_manifold.json lines 70–88, R1_history_manifold.json lines 72–90 and R2_history_manifold.json lines 74–92.
- T02_IDENTITY_PRESERVATION_THEOREM.md lines 3–29, HYDROGEN_ANCESTRY_ACCESS_DERIVATION.md lines 27–105, R68_PROJECTION_IDENTITY_TRANSPORT_COMPATIBILITY.md lines 14–60 and MK43U_Recursive_Continuity_Inheritance_Writeup.txt lines 42–75.
