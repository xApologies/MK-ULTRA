# aera · ER120 · Offline checks

Read aera_ER120_Sites_Organization_and_T4.pdf and ER120_decision.md. ER120_sources.tsv maps the twelve pages to the reviewed source paths and lines at MK-ULTRA commit 97b4b6cc9476ea427347312d66c4a4512e3d8772. Each digest covers a whole file. The historical work records are comparisons within the r19 audit.

## Reproduction

From this directory, run Python 3.10 or newer with assertions enabled. Only the standard library is needed. Verify the inventory before running the supplied code.

```sh
sha256sum -c SHA256SUMS.txt
python -B -X utf8 verify.py
```

Compare stdout with results.txt. The driver checks the two Fusion sources and the three archival registries against the page table. It executes the supplied R10 source. No network is needed. The original archive includes a separate inputs.sha256 receipt for earlier working inputs. Those external paths are unnecessary for replay.

| Program | Scope |
| --- | --- |
| incidence120.py | Exact gluing, external ordered roles, binary incidence graph and direct-image support |
| column120.py | Complementary partners and the minimum additional equivalence |
| assembly120.py | Lower host signs, conditional coverage of the P1 cubes and R10 square |
| address120.py | Archived address schema, readability masks and joint possibility tests |

Enumeration confirms the stated finite cases. The proofs in the report specify the hypotheses for general statements. No check assigns physical ER vertices, coupling strengths, order or lock outcomes to the registered contact.
