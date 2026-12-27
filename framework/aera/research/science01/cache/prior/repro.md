# P5 · Which edition can a reader reproduce?

**The archive distinction in the audit is correct.** The embedded material records an earlier r04 edition. The separate r19 editable package can recover the exact input bytes for the current edition. Full printing depends on additional local production resources. The checks below establish artifact identity and source recovery. They do not test the truth of the physics.

## What was checked independently

| Test | Result |
|---|---|
| Original r19 delivery | All six SHA-256 digests match the supplied `SHA256SUMS(5).txt` and the fixed comparison list in `repro.py`. |
| PDF attachments | The 3,516-page reader embeds three r04 files. The archive contains 46 bound payloads with matching lengths and hashes, plus the binding record itself. The internal and separately embedded binding records match byte for byte. The r04 record describes 3,337 pages. |
| Editable and evidence archives | All 194 editable payloads and 1,140 evidence payloads agree with their respective internal manifests. The manifest files themselves are excluded from those counts. |
| Source reconstruction | The verifier selected and hashed all 7,598 preprint inputs in memory. It obtained 670 from `current.zip`, five from `r15_source_delta.zip` and 6,923 via `retained_inputs.zip`, including the declared aliases. All match `source.json` and `source.sha256`. |
| Receipts | The selected and comparison restoration records identify the same preprint hash. The two assembly records agree with the PDF identities recorded in the evidence package. |

The earlier production comparison in `rebuild.json` reports 3,516 pages with no listed page or document differences. Its selected and comparison PDF digests **differ**. That is a reported content match under the production comparison, not byte identity. The confirmation PDF was not among the six delivered files. We did not reproduce either print, re-run the visual comparison, execute supplied scripts or test the scientific model in this check.

## Repeat the read-only check

Use Python 3.11 or later and PyMuPDF. With the six files in the original upload folder, run the following command from the directory containing the checker.

```text
python -B repro.py "/path/to/upload"
```

Alternatively pass the full path of the original checksum list as a second argument. The checker automatically recognizes `SHA256SUMS(5).txt` or `SHA256SUMS.txt` in the delivery folder. Without either it still tests all six against its fixed list. It reads the ZIPs and PDF, writes only JSON to standard output, and stops on a mismatch. It creates no source tree. Compare its output with `repro.json`. The input filenames must be retained. The separate three-page audit does not belong to the six-file r19 delivery.

## Full production replay remains a separate task

Consult `REBUILD.md` in the editable archive, followed by `REPLAY.md` in the editorial evidence. The editable archive has its own `REPLAY.md` specific to the variable companion. These procedures describe the authors’ local environment. Review the code and dependencies before running it in an isolated workspace.

1. **Source only.** From the authenticated editable extraction, the documented command is `python -B restore19.py . FULL_PATH_TO_NEW_r19-source`. Use an unused directory whose name begins with r19-. Compare the resulting receipt with `preprint/restore_receipt.json` in the evidence. E01–E50 are already present. Do not reapply those changes or compare mutable post-render placements to the preprint manifest.
2. **Two production prints.** The authorized local Windows setup needs the original r15 production reference, the read-only r15-final, r12h-working and r05-working/deps05 siblings, fonts, Node, Edge and the specified Python environment. The archived instructions budget 60 GiB free to begin and check 48 GiB before each volume. From the editable extraction with that environment configured, run `python -B -X utf8 reprint.py FULL_PATH_TO_NEW_r19-replayA` and repeat with a second clean sibling named r19-replayB. Both scratch locations must also be fresh.
3. **Compare.** Verify both companions in the local browser, then follow the evidence replay commands. The included `r13-tools/tools/rebuild.py` takes two full PDF paths and a new output JSON path. The evidence tool `replay-tools/compare.py` additionally accepts `--trees` with both print roots. Examine all differences, compare each result with the selected original, and preserve per-page evidence. Some historical continuity tests require the original r18 delivery and print records. Never substitute a new PDF for the frozen file solely because a comparison passes.

## Publication repair

Place one short availability notice near the front and an expanded version in Chapter 36. Suggested wording follows.

> The three embedded files preserve the historical r04 record. For the source of this r19 edition, use the separate editable rebuild archive and its checksum list. The editorial evidence archive documents the print environment and comparison. A source recovery verifies file identity. Testing a physical prediction requires the data, analysis and uncertainty model for that prediction.

Before public release, supply a durable versioned location for the r19 source package and checksums, a portable dependency list with lawful font access, and a fresh third-party or clean-environment replay record. Keep historical material and private local paths separate from public artifacts. If a current archive cannot be made available, disclose the access limitation. An observational result would additionally require its own versioned data and analysis pipeline.
