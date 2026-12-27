# Author-proof publication QMO

This versioned, read-only publication layer contains all 36 current author-proof chapters, exact approved Foreword, exact author-supplied Abstract, and title source. The updated physical page map includes the Abstract immediately after the Foreword. All 19 inherited publication-amendment identities resolve to full current sections, with hypotheses and qualifications retained. The immutable native r04a and sealed historical Reader03 retain their original identities and query semantics. No native mappings or graph edges are inferred.

The supplied Python loader accepts this ZIP or the final PDF and a new destination. ZIP restoration uses the standard library; direct PDF restoration additionally requires pypdf. It verifies the complete distribution, safely restores to an isolated directory, enforces the 100 GiB reserve, and executes only the hash-pinned supplied r03 reconstruction loader. Native archive code does not execute.

Read-only front_matter(name), abstract(), and title_page() expose bound front-matter sources without interpreting their claims as new mathematical proofs.

Current resolve_publication and resolve_section require the exact edition_id and reject stale aliases. All 36 chapters use the current index; none fall back silently to r03, native r04a, or Reader03. Native record/connect and historical_edition/edition remain separate read-only routes. This verifies access fidelity, not new mathematics or empirical validation.
