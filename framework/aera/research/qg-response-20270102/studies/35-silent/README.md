# aera • Study 35 • The silent bridge before re-resolution

**2 January 2027.** [Six-page report](aera_ER_Silent_Bridge.pdf) · [Study 34](../34-stress/README.md) · [Source ledger](sources.csv)

**Decision.** On the equal-length phase comparison the earlier momentum responses contain exactly the vector needed to equalize the two gains with both sides held fixed. The signed D2 update fails to put that vector into the weight in time. The r19 activation template and this unforced History do not determine a unique signed response. The full metric also requires the correct orientation on a common physical screen. A silent-link adjustment by itself fails that stronger requirement.

| Calculation | Finding | Evidence |
|---|---|---|
| Earlier address | The two strict minima in each earlier slice predict all 34 silent contacts. | [History](history.md) and [checker](history_check.py) |
| Direction and units | Three adjacent signed kick rows sum to the deficit. A momentum copy leaves a squared deficit. | [Identity and failed shortcuts](history.md) |
| Historical orientation | A discrete neighbor read is possible. Two affinity values cannot supply the three slopes required under the restricted winding test. | [Orientation](vera.md) and [checker](vera_check.py) |
| Causal response | The first neighboring change arrives at lag three. At the next silent return the absolute mismatch grows on the remaining stability region. | [Dynamics](delay.md) and [checker](delay_check.py) |
| Full two-component response | A directed shift is required on the projected plane in the fixed screen. An immediate nonnegative signed displacement response has a sign obstruction. | [Full inverse](route.md) and [checker](route_check.py) |
| Native activation | The product, clipping and pre-gate timing constrain the calculation. Two bounded local updates agree on the reference and differ on variations. | [Decision and limits](activation.md) and [checker](route_check.py) |

**Notation.** In the aligned source coordinates of Study 34, the first residual points opposite $b_R$. In the original source screen it points opposite the earlier $b_O$. These are the same linear functional under the stated turn. The symbol $K$ in route.md acts on scalar source projections. In delay.md it denotes the edge Laplacian. In vera.md it denotes historical affinity. The signed amplitude ratio $x$ is symbolic throughout. No slope, clock, gain or threshold is fitted. The controls in activation.md test underdetermination and are not new physical updates.

**Limits.** The projected ledger of [108 site values](input/joint_history.csv) and [648 strand actions](input/strand_history.csv) is unforced. None of the calculated impulse responses is a measured quantum fluctuation. The physical source, detector, clock and gate assignment remain open. Keep the conditional reconstruction at ER200, P1 on hold, r19 frozen and D2 exploratory. No claim of indefinite nonlinear stability or quantum gravity closure follows.

Run the four calculation programs from this folder with Python 3.12 and SymPy 1.14 using the command below. The included [run record](verification.txt) precedes the [digest list](SHA256SUMS.txt). The general arguments are in the notes. Symbolic tests check identities and finite data.

~~~sh
python -I -B -X utf8 verify.py
~~~

Use the supplement verifier two folders above for optional checks against the pinned source objects. In the individual local recovery ZIP the links to the sibling Study 34 resolve after both studies are restored.
