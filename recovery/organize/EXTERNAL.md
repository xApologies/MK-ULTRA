# Exact third-party recovery

Two upstream distributions supply four distinct byte streams. An internet connection to the official hosts or a previously verified offline cache is required. The project recovery data cannot replace a missing upstream file. Existing paths and repeated copies are restored by the calling recovery program. Nothing is installed or executed by this helper.

| Official source | Archive bytes | Additional recovered member | Member bytes |
|---|---:|---|---:|
| [NumPy 2.3.5, Windows x64 for CPython 3.12](https://pypi.org/project/numpy/2.3.5/#files) | 12,782,922 | MSVCP140 runtime from member 1001 | 575,056 |
| [Pandoc 3.14, Windows x86_64 ZIP](https://github.com/jgm/pandoc/releases/tag/3.14) | 43,614,099 | pandoc.exe from member 4 | 240,978,696 |

The NumPy runtime is the exact vendor-named wheel entry. A current Microsoft runtime with a different name or digest cannot be substituted. Archive member ordinals start at zero. The JSON map pins the archive and output SHA-256 values and lengths, along with entry paths, ordinals, compressed lengths and CRC values. A constant in the Python helper also pins the canonical JSON record.

## Operation

The recovery program calls `supply(digest, cache, online)`. The cache must be a dedicated operator-controlled directory on a trusted filesystem. Use a normalized absolute directory without symlinks or Windows reparse points. To prefill it offline, fetch the exact official archives specified by `external.json`, verify their digests and save each under its bare lower-case SHA-256 value. Keep each archive intact. Confirm these bytes after the copy. Retain that cache for future recovery.

* With network access enabled, a missing archive triggers an anonymous HTTPS download from the pinned URL. The permitted GitHub redirect is limited to the upstream release asset host. No local data, project paths, sign-in, proxy credentials or user files are used in the request.
* Offline mode requires known-good cache files. A missing archive or failed check stops the operation. The helper never overwrites an existing archive. For a corrupt or interrupted cache entry, preserve it separately and retry from a fresh cache.
* Every archive read is checked again, including cache hits. Member extraction reads only the expected member in memory. The largest returned object occupies 240,978,696 bytes, so allow memory for that object, its enclosing ZIP and decompression buffers. The cache needs 56,397,021 bytes plus filesystem overhead.

Availability and terms remain those of the upstream providers. [Microsoft's redistribution terms](https://learn.microsoft.com/en-us/visualstudio/releases/2022/redistribution#visual-c-runtime-files) govern eligible redistribution by licensees. Retrieval for recovery grants no new redistribution rights. See [Pandoc’s notices](https://github.com/jgm/pandoc/blob/3.14/COPYRIGHT) for its license and exceptions. If a publisher withdraws an asset, use an authorized copy with the exact digest. A working mirror with different contents is not an exact recovery.

