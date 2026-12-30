# aera · ER146

Read aera_ER146_P1_Stress_Bandwidth_and_Closure.pdf, then ER146_decision.md for the proofs, scope and proposed next question. The conditional results keep the historical stress model, the CRD binary model and physical ER passage separate. The original sources remain unchanged.

## Replay

Unpack the archive. From the ER146 directory use standard Python 3.11 or later without optimization. No external numerical package or network connection is required.

    python -I -B -X utf8 verify.py

Compare with results.txt. To check every included byte on a system with sha256sum, run

    sha256sum -c SHA256SUMS.txt

For a full line comparison, supply the path to the corresponding materialized repository checkout as the verifier’s only argument. The two levels of verification were both performed at build time. The read-only source snapshot is xApologies/MK-ULTRA at 075e32a6f5307dc493aa98c09cd217384c6545f4.

## Evidence

- ER146_sources.tsv links each page to pinned repository lines. ER146_passages.txt includes those lines for excerpted texts. The line index is checked offline. Verifying excerpts against full original bytes also needs the optional checkout.
- bundled.json maps the byte-identical files in records and qmo. github_blobs.json lists Git identities. The tensor has a separate receipt in tensor.json. It is the same stored byte sequence as the ER117 comparator. The original QMO cube test uses its own two diagnostic cost profiles. The square calculation assigns neither profile.
The original companion ZIP retains the external input receipt. The local manifest covers this published copy.
- compare146.py and contact127.py reconstruct the actual formal registration and the limited complementary chart. tile117.py checks the 224 field entries. stress_modes.py checks the polynomial identities coefficient by coefficient.
- pulse.tsv tests support in a separate localized-pulse specialization. The column flippers is the set above threshold. A dash means empty. Letters B and D in the last column indicate nonzero second contributions, without a claim of signed direction or protected origin. pulse.py and threshold.py replay the order and support checks.
- closure146.py checks every weak cost order and every constant permission subset. In orders.tsv and roads.tsv lower digits represent cheaper ranks in seam order 1 through 4. A digit is an ordinal label. Repeated digits indicate ties. The string 0000 means all positive costs equal. It assigns no zero cost.
- In roads.tsv the initial column is a residual set. The code 14 means failures at seams 1 and 4 at once. It is different from the registration word 14 on page 5, which means P1 followed by P4. Slashes separate successive clusters. The net_hosts column takes their symmetric difference. From the singleton failure 1 the rows stop on arrival of the failure at 4, whether or not that state is minimal. From 14 the rows run to zero failures. The set of allowed physical words is not supplied by this enumeration.

The package contains ER146 only. It does not include unrelated earlier archives. This research note neither changes the frozen text nor pushes to the repository.
