# Chapter 36 --- Complete QMO and reconstruction {#chapter-36}

## 36.1 Native mathematical object and reconstruction {#section-36-1}

The complete mathematical object accompanying this edition preserves the native registry, its relations, source occurrences and qualifications, together with the current gravity definitions. Its persistent identities remain unchanged. The represented graph and its mathematical sources form one recoverable record; reading a historical label in that record does not supersede the current definition or remove a theorem's hypotheses.

The native historical record is broader than this book's scientific scope. Its retained application identities are not reintroduced as reader-facing biological, cognitive or speculative device claims. The edition index describes the mathematical text actually printed here; it does not activate every historical native relation as an operative physical law.

The expanded manuscript also has an edition index. It binds the exact chapter text and equation locations to explicit definitions, axioms, propositions, lemmas, theorems and corollaries as they appear in the book. Each such entry preserves its complete quoted passage and access to the surrounding chapter. These are source-text additions to the publication record. They are not newly inferred physical relationships, and they do not silently identify a new definition with an older native object. Confirmed correspondences retain their source evidence; other passages remain separately identifiable.

The digital edition carries an attached payload and an identical companion archive. Together with the reconstruction implementation, these restore the native object and the bound edition index without asking a reader or an artificial intelligence to invent missing registry data. The ordered chapter manifest and cryptographic identities specify which manuscript edition the object accompanies. The final PDF's identity is recorded externally, avoiding a document that would need to contain its own hash.

Reconstruction checks the payload identity, restored file identities, database integrity, native relationship endpoints and the exact text of the bound manuscript passages. It preserves the native database rather than rebuilding it from prose. The edition index does not replace the native graph. Serialization fidelity is distinct from mathematical proof, physical realization and experimental confirmation; the qualifications established in the preceding chapters continue to apply.

The companion implementation provides the following minimal Python interface. It accepts either the original PDF bytes containing the attachment or the identical companion archive, and restores into a new directory without overwriting an existing object.

``` python
from reconstruct_qmo import reconstruct_qmo

def restore_publication(source_file, new_directory):
    return reconstruct_qmo(source_file, new_directory)
```

Python's standard library supplies archive and database access. Reading the attachment directly from the PDF additionally uses `pypdf`. A reader that exposes only extracted page text has not exposed the binary mathematical object; the companion archive supplies the same bytes in that case. Reconstruction executes no historical code from the payload. The complete implementation and edition-binding record accompany the digital document.
