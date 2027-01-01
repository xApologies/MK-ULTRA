# Distinguishing an occurrence and selecting its path

## Two different questions

Assume an inherited witness distinguishes three incoming occurrences. A gate still has to send the correct occurrences. Conversely, an exchange of the right three can leave their individual continuations at the other end unresolved. This note asks what an earlier independently witnessed movement would determine.

The unit labels 0–35 belong to the saved mathematical decomposition. All occurrences that begin a synchronized layer see that layer's incoming data. Transport changes their addresses. Rereading updates their histories once. When evaluating the earlier serial comparison, mark 3 before 2 so the amount at 2 has risen to eight. The synchronized comparison lets a share move at most once in a layer. Its five original residents supply the movers at site 2. This ordering cannot, on its own, turn a synchronized witness into a rule for arbitrary interleavings.

## An inverse result and a prospective test

The [inverse proof](../witnesses/witnesses.md) uses the recorded trajectory to find the smallest distinction in a stated family. Now **grant** the resulting class assignments at the opening of update 2. Keep the two known earlier actions, current site, site residue s and class r. Ignore the later recorded decisions until verification. This favors the proposed mechanism because even the input class is ordinarily unknown.

Write the internal record as K = (s, ab, r), with a the older of two motions. On each update choose u equal to M for a move or W for a wait. Write m for 1 on M and 0 on W. The new site is j − m modulo 6. Use the inherited class cycle, observed residue update and ordinary shift of the movement record.

$$
 K' = ((s-1-m)\bmod 3,\ bu,\ (r+1)\bmod 3).
$$

Test every common stationary choice of u depending only on K, with no motion at s = 2, no departure from the 18 observed keys and reversible continuation on those keys. The source of the restriction is the saved comparison and the compact representation being tested. No premise says all native gates must have this form.

The 18 keys consist of ten with only one possible successor and eight with two. The eight occur in four pairs sharing (s, b, r), differing in a. The two keys in such a pair must split the two outputs to avoid a collision. Distinct groups cannot compete for a target, since its last letter fixes m and it then determines the prior s, b and r. This leaves exactly 16 permutations. The [checker](check_routes.py) independently tries all 256 functions first. Inverting twice verifies the first two recorded moves for every occurrence, allowing unobserved memory before the seed to vary. The checks then use the exact site movements, held counts and angular increments for all 18 layers.

Seven permutations return all 36 addressed records with the required displacement and angle of −6 in their respective units. Five have a single internal 18-cycle. Two consist of two internal 9-cycles, each advancing by three sites in nine updates and therefore exchanging the opposite copies. The full records in both cases return in 18 updates.

| Case | Internal periods | Site 3 sends | Site 2 sends |
|---|---|---|---|
| 1 | 18 | 21, 31, 35 | 12, 17, 27 |
| 2 | 18 | 3, 31, 35 | 12, 22, 27 |
| 3 | 18 | 7, 21, 35 | 12, 17, 32 |
| 4 | 9 and 9 | 21, 31, 35 | 12, 17, 32 |
| **5** | **18** | **3, 7, 35** | **12, 22, 32** |
| 6 | 9 and 9 | 7, 21, 35 | 12, 22, 32 |
| 7 | 18 | 21, 31, 35 | 12, 22, 32 |

The [case list](routes.csv) and [complete rules](decisions.csv) use the same order. Case numbers are enumeration order. None is a ranking or probability.

**Consequences within this family**

- The 35 and 12 movements are forced. Every alternative sends three from each active site. In particular, the amount alone leaves all seven.
- Three alternatives send 12, 22 and 32. All three have only 32 continuing among these three at the next update. Even that next split leaves the routing rule ambiguous.
- The conjunction of the 3 and 7 movements at site 3 identifies case 5. A single yes/no motion observation for any one occupant there leaves a rival. A suitably informative joint witness could supply both facts at once. Only case 5 reproduces the saved 648 motions. This conditional implication survives restriction to a single internal 18-cycle.
- In the recovered naming, at site 3 the pair 3 and 7 has s = 1, past MW and r equal to 0 and 2. Occurrence 11 has the same site and past but r = 1. At the other split 35 has WM and r = 1, while 15 and 25 have WM and r = 0 and 2. Look for these distinctions in the independently inherited objects before the gate. Inserting the comparison's labels into the gate would decide its output in advance.

**A simpler test without individual names.** At site 3, the two residents that waited at both prior updates have the same history WW. Ask whether any of them crosses to site 2 at update 2. The seven cases send 2, 1, 1, 2, 0, 1 and 2 members of that group, respectively. One negative answer singles out case 5. Equivalently, exactly two of those who came from site 4 at update 0, then waited, cross at update 2. This is one Boolean observation about a previously defined group. It needs a record linking the past to the present exchange. Site totals alone never give that link. It is a diagnostic prediction, not a newly imposed prohibition on WW motion.

Route 5 identifies a motion function conditional on the representation. It cannot establish that the receiver keeps the supplied class or that the real ER event is in this family. For the latter one needs the source, transported image and independently specified recipient test of r19 (32.148). For the former the [collision control](../witnesses/witnesses.md) shows how early loss of the incoming residue can defeat the association.

## A forward check using earlier motions

The [forecast test](check_forecast.py) has two parts.

**1. The cyclic construction.** Take the earlier 18-step form with all offsets and their opposite copies. There are three starting residues and a choice of six moving positions among 18. Advance the residue by −1 on W and −2 on M, modulo three. The site table requires three moves and two waits at residue 0, three moves and five waits at 1, and five waits at 2 per copy. Identify cyclic rotations of the decorated word. The [70 remaining possibilities](cycles.csv) each match all 108 site records and the one-turn condition for every strand. Nine permit an injective representation by the three-part key. This family counts words before the extra witness input, unlike the seven cases in the first test.

For the next filter, compare only multisets of (starting site, past word). The [prefix counts](prefixes.csv) leave 36 cycles after two actions. At site 2 the number of movers from the three WW residents can be one, two or three across those cycles. The earlier conclusion that all three move if indistinguishable groups must stay together remains true. This filter allows hidden positions to split such groups. Three past actions fix the cycle but locate only six individual positions uniquely. The target triple still has identical prefixes at receipt. Paths 12 and 22 agree through update 7. All 36 positions are located after nine actions.

**Check against the broader family.** The same negative answer at site 3 leaves six of the 36 cyclic possibilities after two moves if the compact inherited structure is withheld. One of those cycles sends one WW resident from site 2, four send two, and one sends all three. Thus the source-side group test alone cannot select the target without the structural assumptions. Both group counts together determine the recorded cyclic pattern in this broader construction. They still leave the individual joins to be proved.

On the recovered cycle, if previous turns had actually been recorded, the three site-2 positions could be resolved by eight immediately preceding motions. Seven do not suffice. Nine suffice at every site and are necessary in the worst case for that local readout. There are only two past motions available at the first target crossing. Extending a periodic solution backward is a conditional construction, not evidence about its formation.

**2. Independent successor reconstruction.** Use the first nine linked motions for every strand. For this calculation no stored starting offset, chosen cycle, supplied class, numerical label or future decision enters the successor function. Prefix membership is already assumed known, which is the point at issue for native preservation. Read s and the last nine letters at layer 9. There are 18 contexts, each seen at opposite sites. Test a stationary permutation on that observed set by shifting the word, appending each permitted letter and updating s. Sixteen contexts have fixed successors. The other two yield four functions and two permutations.

One permutation splits into 5 and 13 and gives just eight of 36 strands the specified six moves across the full 18 updates. The other is a single 18-cycle and gives every strand six. The individual-turn condition is an explicit constraint inherited from the comparison. The surviving cycle has three classes given by the orbits of taking three successor steps at a time. Up to a common shift they agree with the inherited distinction. The classes, s and the last two letters recover all 18 contexts.

Recursing this map reproduces the [324 withheld decisions](forecast.csv) and their sites for updates 9–17. The later 2 to 1 crossing at update 14 sends 9, 24 and 34. Alternatively learn the moves at update 9, which cover all 18 contexts. That determines the same successor without imposing winding and predicts the final 288 motions. These are checks on a structured, constructed trajectory. They are not independent physical observations or a proof that an earlier record was actually available at update 2.
