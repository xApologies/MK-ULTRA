# The phase information R1 would have to preserve

The question is about an ordered edge from $j$ to $j-1$ modulo six on one History. We examine a possible readout of the recorded inputs. We do not assign a numerical value to an undocumented native gate.

## Source chain

R19 Nature §§N.15–17 and Pipeline 2 v0.4 lines 28–55 and 171–266 distinguish five tasks. R0 registers inherited identities. R1 D1 and D2 find adjacency, facing and exposed shell support. R1 D3 compares inherited chirality. D4 identifies gates and R1 D5 records candidate surfaces. R2 uses D4 to regulate the exchange, tests the protected identity and closure, then records exchange and saturation at D5. Recording this event after its execution cannot select it beforehand. A prior event may have left readable context.

The 11 structural channels in Pipeline 2 v0.4 line 32 describe a general layer. In the H2 example, the H-v2 manifest lines 30–72 records 13 source channels. Lines 79–97 show 11 in the blank template. The runner reads the actual named channels through its manifest, lines 61–69 and 175–184. No index equality between the two descriptions is assumed. None of the named H-v2 inputs is a record of the six-site marked wave. The [implementation test](../surface/surface.md) demonstrates a different, indirect memory pathway.

The Watcher rule in Genesis formal item 56, lines 11–45, includes Bandwidth, Environment and History in operative admissibility after ancestry, chirality, residue and typing. It leaves local evaluation to the realization. The native multiscale law 13, lines 25–97, and r19 (8.3–5) require the actual History extension, a quotient by the protected equivalence and recomputation after transport, re-resolution and closure. Several surviving classes give potential. The existence of an information-bearing statistic below does not establish that a candidate passes these tests.

## The scope of the comparison

Take the [108 advances](../source/all_steps.csv) from aera_R2_History.zip. These describe the continuing projection of the earlier six-site wave. Its hypotheses are the prior traveling phase-to-stock table, local compatibility of advance counts, signed live angles and fixed signs, the isolated historical positive response with one common coupling, permission for phase changes without debit, and extendibility through arbitrarily many marks in the projected graph. Selection and indefinite nonlinear stability of a native wave remain separate questions.

Specifically the seed has stocks $(5,8,5,5,8,5)$ in units of $1/36$. Put $m_j$ equal to the number of earlier marked advances of site $j$ in the prefix, and $z_j=(j-m_j)\bmod 3$. The inherited table is
$$
 x_j=B[z_j,z_{j+1}],\qquad B=\begin{pmatrix}8&5&5\\5&8&8\\5&2&8\end{pmatrix}.
$$
A proposed advance increases only $m_j$. Adjacent counts differ by at most one in the continuing graph. The earlier pruning retained 63 profiles. The table already contains the wave transport constraint. We test how its choices can be recognized, without presenting the amount as an independent microscopic derivation. No external clock is used.

## Extracting equality from the ordered QMO record

In the supplied fixed-frame replay, the initial frame at $j$ is $R^{2j}$. Here $R=2\Pi-P$, where $\Pi$ projects on the constant triple and $P(x,y,z)=(z,x,y)$. On the constant line $R$ is the identity. On its orthogonal plane $R=-P$ and $R^3=-I$ there. Hence $R^6=I$. This is the earlier six-site rotation.

For a retained prefix take the ordered product $U_j$ of the **actual recorded rotation matrices** at $j$, with the latest on the left. The empty product is the identity. Each supplied elementary forward advance contributes $R$. Consequently

$$
 b_j=\operatorname{tr}(U_j^3)=
 \begin{cases}3&m_j\text{ even},\\-1&m_j\text{ odd}.\end{cases}
 \qquad
 e_j=\mathbf 1_{b_j=b_{j-1}}.
$$

Thus $e_j=1$ exactly when the neighboring advance counts agree, because their difference is at most one. This also defines a local recursion. All comparisons start true. A mark at $j$ toggles $e_j$ and $e_{j+1}$ and leaves every other comparison fixed. A silent mark toggles them too. No transfer amount enters this update. Only an equality test is used, so no numerical threshold is selected.

For each proposed site, the following rule reproduces the inherited comparison. A sender holding five waits. At eight, an equal comparison sends the current difference and advances, including a zero difference. An unequal comparison at eight with a recipient holding five advances phase only. Otherwise it waits. The exact indicator for **positive use** in this comparison is

$$
 Y_j=\mathbf 1_{x_j>x_{j-1}}e_j.
$$

This is a necessary output specification for a mechanism reproducing all the projected choices, not a prescription for R1. Candidate exposure can include unused edges. R1 can pass the pertinent distinction onward, or R2 can read it independently. It need not be stored twice. The rule neither picks one among two permitted marks nor assigns individual travelers.

The trace test is unchanged under independent changes of axes fixed in time at each site because $U_j$ changes by conjugation. A different frame convention at every update needs consistent identifications or a retained event word. The ordered site marks alone also compute the parity in the stated one-advance protocol. Neither calculation claims an invariant quantum phase under arbitrary changes of reference. With this flat connection, $G_{uv}\rho_u=\rho_v$ and every spatial loop product is the identity. An orientation mismatch measured **after this very parallel transport** vanishes. The live angle in the historical flux comparison assumes a common reference. It cannot be inferred from this flat spatial mismatch.

## Direct R1 and R2 control

[replay_frames.py](replay_frames.py) verifies three original QMO module digests. It replays each representative prefix and submits each proposed site from the same input separately with the corridor set to R1 or R2. The two calls are controls on a common input, never two consecutive frame advances. For each of two sign patterns, uniform and alternating, all 378 response objects agree exactly after the returned corridor label is removed. All 270 proposals excluded by the material comparison also passed the supplied frame check. The supplied single forward successor has total weight one. No matching data or flux is provided to the evaluator.

The external trace calculation recovers all 72 positive, 36 phase-only and 270 waiting decisions per pattern. It was evaluated before the mark. Each admitted comparison output agrees with the projected stock rule and the updated local comparisons. See [receipt.txt](receipt.txt). The source is explicit about the limit of this test. GR QMO lines 65794–65865, 65928–65975 and 66152–66229 separate the frame construction, adjacency check and historical flux. The implementation retains the history and validates the primitive words in native_configuration_correspondence.py lines 36–100 and 124–148. The wrapper in corridor_geometry.py lines 111–131 checks fixed geometry and leaves native authentication false.

## A memory requirement for future decisions

Consider two legal prefixes from the same seed. They are different Histories throughout.

| Earlier marks in order | Holdings before site 3 acts | Positive proposals | Prior advances at 2 and 1 | Next proposal at 2 after 3 acts |
|---|---|---|---|---|
| 1, 4 | 8 5 5 8 5 5 | 0 and 3 | 0 and 1 | Phase only |
| 1, 4, 0, 3, 2, 5, 2, 5, 1, 4, 3, 0 | 8 5 5 8 5 5 | 0 and 3 | 2 and 2 | Send three |

All six present action answers agree before the receipt. The same mark at 3 sends three in each case, producing $x=(8,5,8,5,5,5)$. The earlier branch now requires zero at 2 and the synchronized update-2 branch requires $(8-5)/36=1/12$. The primitive pair at 2 and 1 does not rotate during that receipt. The incoming stock at 2 does change. This example forbids determining future choices from present stocks, present action map and next mark alone. It does not give two answers for the same full History.

**Exact minimum for this projection.** Fix the current six holdings as known. A question about every address at this instant requires at most four additional codes, and sometimes four are necessary. A deterministic memory that must also update its own code after any enabled mark needs up to five. This is a count of states under a specified information restriction, not a physical carrier dimension.

1. The 63 profiles give 15 distinct holding patterns. Grouping by holdings and the positive-use map gives 42 classes. Grouping by holdings and all current actions gives 48 classes. In the latter partition, 12 holding patterns admit three different answers and three admit four.
2. The four positive masks can even occur at the same positive-transfer ledger. After $1,4,0,3$ the high sites are 2 and 5. Append no marks, just 2, just 5, or 2 then 5. These appended marks are silent. All four possible subsets of these high sites can now make a positive transfer.
3. Of 102 unordered pairs of different profiles with common holdings, 15 pairs also have identical current actions. Each of the 15 admits a common mark after which the positive maps differ. Hence all 63 profiles must be kept distinct for deterministic repeated use when the next mark is an input and the only other data are holdings and retained code.
4. Each holding pattern has four or five such profiles. Five is necessary when the high sites are opposite. It suffices to retain the index of the actual comparison pattern among those compatible with the holdings. This index is only an information bound. The physical encoding is unspecified. Alternatively four fixed edge comparisons suffice if the omitted edges are opposite. All subsets of the six comparisons were tested. No fixed set of three suffices.

The [offline checker](check_memory.py) verifies all claims, including the [decision table](decisions.csv). Codes in the table follow sites 0 through 5. A one in edge_same at position $j$ denotes $e_j=1$. A blank successor means no advance at this proposal. This state count concerns predictive equivalence and does not identify full Histories or their individual ancestry.

## What an activation record would have to show

Across 108 possible steps, compare all six $Y_j$ values at entry and exit. Of these 648 comparisons, 72 turn off at the sending site. There are 30 openings at the next downstream sender, 12 at the upstream sender and 30 at the site of a silent advance. The other 60 stay on and 444 stay off. No edge more than one position from a mark switches.

If an interpretation identifies positive use exactly with the thresholded LinkAct variable at each step, these are necessary transition tests for r19 (32.190–192). With old activation $L$, threshold $0<T\le1$ and increment $D=\Gamma^+(1-L)-\Gamma^-L+R_{\rm neighbor}$, the next enabled status is true exactly if $D\ge T-L$. The complementary strict inequality gives a disabled status. Clipping does not change either comparison. A law driven exclusively by nonzero transferred amounts and leaving its whole relevant state unchanged at zero cannot reproduce the 30 silent openings under that interpretation. If a contact stays active while use is controlled separately, apply the test to the combined use permission instead. The formula for the propensities is not instantiated here.
