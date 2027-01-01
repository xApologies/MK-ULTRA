# aera · The returning Helicon

Research checkpoint · 1 January 2027 · [Six-page report](aera_ER_Return.pdf) · [Open questions](open_questions.csv)

## Decision

The exploratory D2 equations support a single circulating wave whose bridge strengths change on subsequent visits without a restart. A conditional forecast can use the two preceding strong observations and the local field. The exact repeating archive supplies no independent change, and its share ledger stops before any share crosses the same directed bond twice. The native ER conversion has **not** been established. P1 remains on hold, r19 stays frozen and the conditional ER200 metric reconstruction is unchanged.

## Evidence and limits

| Question | Result | Where to check |
|---|---|---|
| Who returns? | Every labeled share makes one circuit. A site return, a return of a field phase and a continuing link event are distinct. | [Visit ledger](trace/visits.csv) and [threshold audit](native/note.md) |
| Can the wave keep circulating? | For almost every parameter pair in the simple elliptic region of homogeneous six-site D2, nearby invariant tori support all-time winding and signed mean current. Every bridge varies at successive fixed-phase observations in the sense that the sequence is nonconstant. The exact periodic orbit stays periodic. | [Stability derivation](stability/stability.md) and [exact certificate](stability/check_twist.py) |
| Can one predict the change? | With the required independent observables, two preceding strong readings suffice under a known law. Three earlier windows generically determine the ratios by eliminating the unknown weak amplitude. | [Forecast derivation](cycle/forecast.md) and [calculator](cycle/forecast.py) |
| What must the activation read? | A fixed-base rule whose rates and forcing see only the preceding transfer fails the paired signal. Removing one bridge's earlier state and every equivalent memory defeats a locally Lipschitz predictor even on one dense orbit in the stated family. | [Activation tests](native/activation.md) |
| What does orientation supply? | A fixed common monotone response sampled at three directions fails the finite paired test. Previously identical bridge readings can be followed by different outcomes when the local squared field gap changes. | [Angular tests](orientation/orientation.md) |

**Boundary between models.** The expression for signed wave current uses the symmetric endpoint split of the fixed-graph invariant, extended with the explicit change-of-weight work term. It is not interchangeable with the unsigned H2 gross exchange or the native continuity transfer. The H2 and E050 R loops do not read an updated corridor into the subsequent inventory exchange inside the same call. E043 explicitly prepares new components. This study never invokes that preparation. Neither of the simulation-specific H2 memory fractions enters the physical equations.

## The next source test

1. Bind one directed pair and a corresponding physical occurrence across re-resolution. Check every boundary of its active runs. Preserve the inherited event list, its accessible ordering and the physical direction transport. Address equality alone is insufficient.
2. At the prior cut record the actual activation, opening and closing propensities, neighbor term, base and threshold, with the order in which each becomes available. Do this for both directions. Apply (32.191) and compute (32.184) without supplying a missing gain. Separately test the order comparison with matched independent inputs.
3. Establish a valid current correspondence, including the graph-work term. Use a common frame and units on the same History. For the D2 diagnostic use independent signed currents and fields or independent strengths. Reject any lost sign, singular denominator or rank deficiency that prevents the proposed inversion.
4. Withhold a later product. Compare the two predictions with that independent observation, the native threshold and the field update. A discrepancy challenges the correspondence. Do not repair it by choosing a coefficient or inserting an update.

## Reproduction

The [source index](sources.csv) gives ten verified paths at [MK-ULTRA b64366b63976](https://github.com/xApologies/MK-ULTRA/tree/b64366b63976aba49dfb657ad3d87b3bd4ddfe14), including GR QMO. The field and share ledgers in input/ are byte-identical to the corresponding files in aera_ER_Activation_History.zip with SHA-256 dcc5229a346ea72be03171ebfcd9bfa79c31340ae5278c70efdabb496330b9c6. The earlier frequency certificate is retained from aera_ER_Nonlinear_Stability.zip. The map theorem is cited in the stability note. Its use is a mathematical inference conditional on the model hypotheses.

Extract the archive. With Python 3.12.16 and SymPy 1.14.0 as tested, keep assertions enabled and run from the extracted root.

~~~sh
python -I -B verify.py
python -I -B audit_sources.py /path/to/MK-ULTRA
~~~

The first command checks the package hashes and runs seven offline checks. The [prepackaging log](verification.txt) omits the first digest line. The optional second command checks a local source tree. It does not change the checkout. Arithmetic identity checks deliberately include algebraic evaluation points outside the physical domain. The calculator also uses synthetic rows to check its interface. These tests supply no physical constants, no new observed trajectory and no proof of native activation. The analytic proofs require review beyond the programs.

To use the calculator, provide X as a dictionary keyed by time with exact pairs of scaled endpoint fields. J is a separate dictionary of exact signed currents in the same directed order, scaled as in the forecast derivation. The function infer(X,J,centers) takes three completed windows, each with distinct centers at the same bond's nominal weak phase. The function predict(X,J,n,coeff) reads fields only through n and currents only through n−1. It returns the predicted normalized strengths at n and n+1. The inputs must come from one law with a common sign branch. The caller must test the field recurrence, the independent physical status of the readings and any reference constraints separately.
