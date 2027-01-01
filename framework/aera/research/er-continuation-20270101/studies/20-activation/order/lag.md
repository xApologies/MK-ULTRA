# Ordering the two transfers forces the timing of a possible correspondence

## 1. A precise comparison

Use the historical equations N.7a–c and the six-site [record](../input/joint_history.csv). Denote the historical affinity by $K_j=(1+\chi_j\chi_{j+1}\cos\theta_j)/2$. Keep it separate from the r19 activation and the D2 squared bridge strength. Assume the four recorded nonzero transfers in each round are each realized once by an isolated symmetric historical pair update. No additional site flips or hidden exchanges occur. A zero-debit mark is a bookkeeping advance. Edges j join j and $j+1$ with all indices cyclic. Put $i=(j-n)\bmod3$ at the opening of round n.

The two chains of loads, in donor-to-recipient order, must each execute
$$
 (8,5,5)\ \longrightarrow\ (5,8,5)\ \longrightarrow\ (5,5,8).
$$
A relay trying to send first has zero gap. At both actual firings the gap is three recorded units, so $\kappa K_{\rm firing}=1$. Here $\kappa$ is the historical FluxPair. Put $h=1/\kappa,\ q=2h-1$, and let $e=(-1)^{\mathbf1_{\{3h/36>S_c\}}}$ for the archived unit convention. Both endpoints multiply their signs by the same e. These are tests on inherited inputs. No value is selected. Assume a mismatch is unchanged from the opening until its firing and throughout the round for the calculation below.

Consider a chain where the first transfer uses edge of residue 0 and the relay uses edge of residue 2. The first must have opening affinity h. At the second, the relay sign has already picked up the factor e, so $2K_2-1=e q$ at the opening. Edge of residue 1 is unused. When mismatches stay fixed through the next opening as well, both its endpoints change sign by e over the present round. It becomes the first firing edge on the next round, hence its opening value here is h. This gives the exact table for consecutive completed rounds.

| Edge residue i | 0 | 1 | 2 |
|---|---:|---:|---:|
| Use during the round | donor | unused | relay |
| Opening signed contrast $2K-1$ | $q$ | $q$ | $eq$ |
| Current bridge label | strong | weak | strong |
| Next bridge label | strong | strong | weak |

For $e=-1$ and $h>1/2$ the initially low relay contact is raised to h by the donor flip before it fires. No particular interleaving of the opposite chains is required. Source permissions, the absence of extra flips and the availability of the needed contacts have not been proved. Signed transfer of three scalar units does not establish delivery of three named shares.

## 2. What is forced and what remains a hypothesis

The equal first two opening affinities cannot explain unequal current labels through one common function of present affinity alone. The collision happens on every fixed edge as time advances. Test instead a positive, time-independent proportionality between strength and an earlier opening affinity on that edge. The table forces **lag one modulo three**, $e=-1$, $1<\kappa<2$ and
$$
  \frac{W_L}{W_H}=x^2=\frac{1-h}{h}=\kappa-1 .
$$
Indeed no contrast exists when $e=1$ or $q=0$. For negative q one high and two low values occur, opposite to the measured count. The orbit cannot distinguish lag one from four, seven or any longer delay in this congruence class. The displayed ratio is a conditional consequence. Neither the proportionality nor a memory delay is imposed as a physical law. In particular, (32.191) does not say that next LinkAct equals this affinity.

There is an algebraic orientation realization of the ordered sign table. Choose two alternating site frames with relative rotation angle $\arccos q$ and its inverse. All six mismatch cosines then equal q if they are the angles of those relative rotations. The ordered loop product is the identity. Start with chirality $(+,+,+,-,-,-)$. Two flips at each relay and one at each outer endpoint translate the required sign pattern by one edge. This example verifies compatibility of signs and rotations for the inherited q. The sign changes are outside the fixed-chirality frame implementation, and the mismatch convention needs independent support. This is not the recorded scalar wave angle.

**Stability filter.** In the previous comparison, the fixed-sign reference needs $x$ above the unique root of $x^3+2x^2-x-1=0$ in $(0,1)$. Thus the lag hypothesis requires $1.6431041321\ldots<\kappa<2$. The observed sixth-turn field angles have adjacent cosine $-1/2$. Using them directly forces $q=1/2$ on the only high-majority branch, hence $\kappa=4/3$ and $x^2=1/3$. It fails the necessary stability bound. Arbitrary rescaling of every strength together does not change this ratio.

## 3. Does variation of unused orientations help?

Allow the orientations to change between rounds, **retaining fixed mismatch within each round**, the same two isolated transfers, the same threshold decision and the proposed one-step proportionality. The unused opening affinity can now change. The donor and relay values remain forced. Consequently at any next cut the bridge at residue 2 is fixed strong, the one at residue 1 is fixed weak, and only the residue-0 strong position could vary. This is weaker than fixing all weights.

The [seven-cut proof](rigidity.md) shows that even this extra freedom gives no sufficiently small field or bridge variation in the unforced coupled model, apart from the uniform field. An observable violation would rule out at least one condition. Possible causes include a mismatch changing before the relay fires, a distinct evaluated activation law, a changing base or a different allowed event pattern. No such cause is inserted.

**Sources.** r19 Nature lines 251–290, C17 lines 2520–2622 and GR QMO canonical lines 66152–66276. The opening sign test is a reindexing of the earlier isolated pair derivation in the aera ER Event checkpoint. The comparison with the moving bridge, its delay class, and the partial-weight rigidity test are additional deductions. [Exact verification](check_order.py).
