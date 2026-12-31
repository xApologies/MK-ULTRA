# r19 production software evidence

The frozen reader and its preprint inputs retain their original authority. The records here preserve the outer assembly, figure companion, notation replay and comparison logic as historical evidence. They make no scientific revision and activate no build step.

## Read and check

Run `python -I -B verify.py PATH_TO_R19` with the path to `framework/aera/r19`. The verifier uses the standard library and never executes archived code. It reconstructs both original preprint manifests in memory from the public source map, the changed-file list and prior digests. It validates the recorded software bytes, including the three files that reuse published assets. The frozen export has its own `verify_export.py` for validating inputs and restoring the complete preprint with the hydrated reader.

In `production.json`, look up `members` by original relative file name. A `text` value is the UTF-8 source including any original BOM and line endings. A `same_as` value points to another member. An `r19` value points into the existing frozen export. Each record gives the original size and SHA-256. Adaptations give a separate recorded digest. The 64 records comprise

- 54 byte-exact recoveries including the two derived manifests.
- Five environment-path adaptations. Three browser tools take explicit module and browser paths through TOME_PLAYWRIGHT and TOME_BROWSER. Two figure helpers require the AERA_KIT and AERA_SCRATCH settings already supplied by the original launcher.
- The exact prefix of the comparison helpers through the digest functions. Earlier intake and staging functions are excluded.
- Four digest references to predecessor datasets. The registry and history archive members were checked at the source. Their bytes are absent here.

## Reproduction limits

The original comparison binds a separate r15 PDF by digest and size as recorded in `proof_control`. It also requires the r15 assembly, placements, chapter and reference records. The figure generator reads the r12h artwork and 27 prior QR bindings. The name replay additionally requires four predecessor datasets with 396 members and 1,931 shared assets in the prepared edition. Other prerequisites include the rendering runtime, fonts licensed separately and the documented browser environment.

The launchers describe the original sequence. Their integrity checks require the intact original package and will reject incomplete or adapted inputs. Do not bypass those controls or apply old staging instructions to r19. Verification of this software record does not constitute a fresh print, regeneration of the two companions, a new scientific review or recovery of the full production environment.
