# Software source locations

These records preserve existing licenses. They confer no new license. Copyright, license and warranty notices in the original packages remain with those packages. The links identify the upstream software sources and model files for the specified versions.

## PyMuPDF 2.3

The package states [AGPLv3](https://opensource.org/license/agpl-3.0) or commercial terms. The public source route below uses the upstream AGPLv3 release. See [Artifex’s terms for Layout](https://pymupdf.io/blog/open-source-all-the-way-down-pymupdf4llm-goes-fully-agpl) and the [package’s own license](https://github.com/pymupdf/PyMuPDF/blob/09f4ff9e0666e071c71676780d444d9d0e55cbed/COPYING).

* [PyMuPDF 2.3 release and source distribution](https://pypi.org/project/pymupdf/2.3/#files), [source checkout at the packaged commit](https://github.com/pymupdf/PyMuPDF/tree/09f4ff9e0666e071c71676780d444d9d0e55cbed), [build script](https://github.com/pymupdf/PyMuPDF/blob/09f4ff9e0666e071c71676780d444d9d0e55cbed/setup.py)
* [MuPDF 1.28.7 upstream source archive](https://mupdf.com/downloads/archive/mupdf-1.28.7-source.tar.gz)
* [Layout component source, models and license](https://github.com/ArtifexSoftware/pymupdf_layout/tree/878e3b0fe60c2d90ebe61d527839b1d454af68be)
* [4LLM component source, OCR model and license](https://github.com/pymupdf/pymupdf4llm/tree/01135e2e50646d6e6f9b74770f0bd954d17756aa)

Use all three component trees with the MuPDF source when following the build instructions. The main PyPI source tarball by itself omits the separately bundled Layout and 4LLM sources. The package build metadata specifies SWIG 4.5.1 for the supplied wheel.

## Pandoc 3.14

[Release binaries and notes](https://github.com/jgm/pandoc/releases/tag/3.14), [source, build files and Windows packaging](https://github.com/jgm/pandoc/tree/3dde36a9ddd68b8677397d9c59c891d9b8763b89), [notices and exceptions](https://github.com/jgm/pandoc/blob/3dde36a9ddd68b8677397d9c59c891d9b8763b89/COPYRIGHT). The upstream CLI declares GPL-2.0-or-later. Retain the component-specific exceptions and notices. The publisher's [Windows candidate build](https://github.com/jgm/pandoc/actions/runs/43146007072/job/130943848438) used [GHC 9.10.3](https://www.haskell.org/ghc/download_ghc_9_10_3.html) and the Hackage index of 12 November 2026 at 02:13:17 UTC. See the version constraints in windows-release-candidate.freeze. The separately listed dependency leads are not a certification of completeness or future availability.

## Direct source downloads checked by SHA-256

These digests describe the retrieved archives. When a publisher regenerates Git archives, compare the source commit and files as well as the outer digest.


* [PyMuPDF-v2.3-source.tar.gz](https://codeload.github.com/pymupdf/PyMuPDF/tar.gz/09f4ff9e0666e071c71676780d444d9d0e55cbed) — `c2ff5183211fff4e8cec29f8215dc9e89289f95f17e7677ce12f9f3ff6e6f735`
* [mupdf-1.28.7-source.tar.gz](https://mupdf.com/downloads/archive/mupdf-1.28.7-source.tar.gz) — `4052527c5064dc15033f8c2d842665afd409be520c9f52945ef703e5dec9d3ea`
* [pandoc-3.14.tar.gz](https://codeload.github.com/jgm/pandoc/tar.gz/refs/tags/3.14) — `e4c4292642531b94793c2f5dea38f3b8d5424b2d048818a4d047f8b8320b999a`
* [pymupdf-2.3.tar.gz](https://files.pythonhosted.org/packages/55/d5/4e1626771ae35ac35e5b26672fbd1e599b7aac6d57697136bc0336bbd61d/pymupdf-2.3.tar.gz) — `607f9569ee023828625fe97fe3e2529a111a9e82841b33f3398acfa742cfca87`
* [pymupdf4llm-v2.3-source.tar.gz](https://codeload.github.com/pymupdf/pymupdf4llm/tar.gz/01135e2e50646d6e6f9b74770f0bd954d17756aa) — `921c21a33b82664124ab5619b413279e7d53b828ff3f2c9be969417b2f30a837`
* [pymupdf_layout-v2.3-source.tar.gz](https://codeload.github.com/ArtifexSoftware/pymupdf_layout/tar.gz/878e3b0fe60c2d90ebe61d527839b1d454af68be) — `ba921b58baf98bf1e0bbd8982290a1e23bbef585c2431cfedf5871c2e6d71224`
