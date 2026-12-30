# aera · ER136 · Direction after closure at P1

Read [the 11-page report](aera_ER136_Direction_After_Closure_at_P1.pdf) and [the continuation record](ER136_decision.md). Pages 1–3 identify the inputs and the exact survival test. Pages 4–6 distinguish a recognizable arm from an oriented continuation. Pages 7–9 compare the native readouts and the QMO. Pages 10–11 give the admission test and the proposed ER137 question.

## Offline checks

Extract the package. From its ER136 folder run the commands below with Python 3.10 or later and assertions enabled. The scripts use the standard library.

```sh
sha256sum -c SHA256SUMS.txt
python -B -X utf8 verify.py
```

Compare the second output with [results.txt](results.txt). The two supplied R07 and R10 verifier texts execute unchanged. The offline replay checks the reference index, original digests, QMO receipts and the following finite comparisons.

- [contact127.py](contact127.py) reconstructs the complementary charts and registered tags.
- [chart136.py](chart136.py) checks each registration set containing P1. Its neighborhoods are induced graph balls with no external degrees supplied. It verifies the arm orbits by invariants and explicit automorphisms. The four-seam register has 49 distinct one-use words containing P1. Of those, 16 end at P1. The two counts of recognizable targets among those 16 are 11 in the full graph and 8 in the restriction. The same script compares all 36 pairs of directed arm bijections.
- [closure136.py](closure136.py) tests information loss on six distinguishable incoming arms. Among 203 partitions of the arms, 52 retain the question of arrival specifically from u. Such a partition has u alone and an arbitrary partition of the other five. A prescribed bijective exit matching requires all six labels to be distinguished. No bijective matching is imposed on the physical network.
- The script checks 1,057 idempotent endomaps of six symbols against every binary question. To count maps, choose the image of size k, fix it pointwise and send each of the other 6 − k symbols to any of the k images. Summing over k from 1 to 6 gives the stated count. These maps are mathematical examples.
- The sign tests use representatives of positive, zero and negative tangential components and both normal signs. The continuous proof is on page 5. The test of the Helicon load uses signed basis directions and small alternating integer test forms to check the identities. None of the test data enters a physical law.

## Original QMO diagnostics and new comparisons

Use a local checkout at [075e32a6f5307dc493aa98c09cd217384c6545f4](https://github.com/xApologies/MK-ULTRA/tree/075e32a6f5307dc493aa98c09cd217384c6545f4), preserving original Git line endings. From this ER136 folder supply the root path of that checkout.

```sh
python -B -X utf8 replay_qmo.py /path/to/MK-ULTRA
python -B -I -X utf8 compare_qmo.py /path/to/MK-ULTRA
```

The first command checks three original modules and three test programs by digest and reruns the original suites. Expected counts are 71 configuration lift, 231 correspondence and 144 corridor geometry. The normalized receipts in qmo_checks store the test names and pass flags. The second command verifies the three required digests, reuses the unmodified correspondence example, compares the matrix at each join and checks the next-event law after distinct retained prefixes. Its 231 diagnostics are part of the 446 above. Do not count them twice.

Compare with [qmo_replay.txt](qmo_replay.txt) and [qmo_comparison.txt](qmo_comparison.txt). The two different sets of 81 comparisons are described on report page 8. One pairs an arrival with each following event. The other pairs two arrivals sharing an endpoint and compares their nine outgoing events. The products are exact rational matrices. The example names and masses belong to the checked-in test data. They have no assigned interpretation as the physical P1 contact.

## Provenance

[ER136_sources.tsv](ER136_sources.tsv) maps 104 clickable page references to 39 original repository files. [github_blobs.json](github_blobs.json) records each checked Git object ID. Eight complete reference records are in the records folder. [ER136_passages.txt](ER136_passages.txt) supplies 1,725 distinct lines from the other 31 sources. Line numbers are original, with gaps for material outside the cited spans. All source bytes were checked against Git object IDs and full-file SHA-256 digests at build time. The offline replay checks excerpt coverage and the full digests of the bundled records.

The original companion ZIP retains the external input receipt. The local manifest covers this published copy.
