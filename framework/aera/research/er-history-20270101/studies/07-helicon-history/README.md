# aera • Helicon circulation on one ordered History

1 January 2027 • Astraeus and Vera • Mathematical continuation of the six-site study

Start with [the six-page research note](aera_Helicon_History.pdf). This is a standalone supplement. P1 remains paused, the r19 baseline is unchanged and the ER200 metric reconstruction retains its original conditions.

## Result in brief

The exploratory D2 solution has a joint realization of the four Helicon descriptor entries on its periodic readout. There is a closed loop family, an ordered orientation transport, an exactly balanced flow and a preserved phase class. An explicitly tracked realization makes all shares travel, return to the same site and wind once in phase after 18 updates. Different identity assignments can reproduce identical site records. This construction therefore demonstrates existence in the comparison model. The additional native conditions in r19 (32.406–410) have not been established.

The original simultaneous scalar gradient law cannot implement the very same signed flow on this six-ring. Identifying the phase-frame angle with the historical mismatch and making strength proportional to affinity also forces an unstable D2 orbit. Those failures concern the attempted identifications. They do not reject a gradient as an initial trigger, other native transport records or other Helicon sectors.

## Where to look

| Question | Reference |
|---|---|
| How does the strength history force the field? | [Inverse theorem and four local readings](reconstruction/strength.md) |
| Which spectral orientation is recovered? | [Projection, sign return, normalized defect and fixed-geometry test](spectral/mode.md) |
| What is the continuity class? | [Positive flow, directed returns and historical obstruction](continuity/flows.md) |
| What is the orientation return along those transfers? | [Phase, winding, frame transport and instability at the inferred contrast](transport/transport.md) |
| Can the result avoid a preferred path? | [Counting and product weights](history/paths.md) |
| What survives a nonlinear disturbance? | [Long-time bound on the mean-free six-cycle](stability/long_time.md) |
| What conditions remain before a native claim? | [Admission test](admission.md) |
| Which equations and versions were used? | [Source ledger](source/sources.csv), [previous orbit](source/orbit.md), [previous linear analysis](source/stability.md) |

## Replay a single realization

The two CSVs are outputs of the equations. They are not measurements of a native History. No macroscopic clock, energy unit or physical coupling was added.

- [joint_history.csv](history/joint_history.csv) contains all 108 site-update records. The first columns give update n, site j and residue s. Bond j goes from j to j+1 modulo six. Q is the contrast-normalized strength. The field and its forward gap are in units of h. Fractions in the last five columns are counted in units of 1/36 of the wave total. A negative F denotes backward flow. The phase column gives the angle in sixths of a turn modulo six.
- [strand_history.csv](history/strand_history.csv) contains 648 events for 36 tracked shares. Join on n and j. Each share has weight 1/36. M advances to the previous site and W waits. The lifted phase change and running total are in sixths of a turn. The last column is the signed site displacement since the start. Every row at n=17 ends at −6 in both accumulated columns. The projected record returns and the ordered history remains available.
- The [exhaustive count](history/check_paths.py) treats all rooted words independently of the displayed 36-share example. The physical meaning of a packet, the authorization of a wait and the admissible event algebra are outside this counting calculation.

## Reproducibility

The scripts use Python 3 with SymPy installed. Tested with Python 3.12.16 and SymPy 1.14.0. From the extracted folder run

```sh
python3 -I -B verify.py
```

The runner checks SHA256SUMS.txt and all eight programs locally. The stored [verification log](verification.txt) is the output before packaging. The programs check equations, identities, counts, ledgers, derivative rank and stability polynomials. The theorem arguments, including the finite nonlinear confinement estimate, are mathematical derivations requiring human review. No program establishes physical or native admission.

The pinned [MK-ULTRA revision](https://github.com/xApologies/MK-ULTRA/tree/b64366b63976aba49dfb657ad3d87b3bd4ddfe14) matched main at retrieval. The source ledger gives the fetched files and their verified SHA-256 values. The preceding archive aera_Persistent_Circulation.zip was recovered at SHA-256 d5387fa92b695b852a6086ad2a6753475cb3263ae93fbec82dea3d6efd1b167d. The earlier orbit, stability note and linear checker included under source are unchanged. No change was made to the repository.
