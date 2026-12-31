"""Build a private ER174-176 numerical environment. This script never edits a checkout."""
from pathlib import Path
import argparse
import hashlib
import os
import platform
import shutil
import subprocess
import sys
import venv

import numpy
import scipy
import sympy
import pymupdf
import mpmath

def require(ok, message):
    if not ok:
        raise SystemExit(str(message))

def digest(path):
    with path.open("rb") as fp:
        return hashlib.file_digest(fp, "sha256").hexdigest()


cli = argparse.ArgumentParser(description=__doc__)
cli.add_argument("--repo", type=Path, required=True)
cli.add_argument("--scratch", type=Path, required=True)
cli.add_argument("--zig", type=Path, required=True)
cli.add_argument("--full", action="store_true")
args = cli.parse_args()
home = Path(__file__).resolve().parent
repo = args.repo.resolve(strict=True)
scratch = args.scratch.resolve()
require(not scratch.exists() and not scratch.is_relative_to(repo),
        "Choose a new temporary folder outside the checkout.")
require(sys.platform == "win32" and platform.machine().lower() in ("amd64", "x86_64") and
        sys.maxsize > 2**32 and sys.version_info >= (3, 11), "Use x64 Windows and Python 3.11+.")
require(numpy.__version__ == "2.3.5" and scipy.__version__ == "1.17.0",
        "This example requires NumPy 2.3.5 and SciPy 1.17.0.")
require(type(numpy.exp).__name__ == "ufunc", "Use stock NumPy as the starting point.")
cpu = numpy._core._multiarray_umath.__cpu_features__
require(cpu["AVX2"] and cpu["FMA3"], "AVX2 and FMA3 required")
zig = args.zig.resolve(strict=True)
require(subprocess.check_output([zig, "version"]).strip() == b"0.14.1", "Use Zig 0.14.1.")
series = repo / "framework/gravity-and-er-foam"
SEALS = {
    "AERA_r19_ER120_20261229": "2ff2ef8f021062d97b23f65ebef2245dc33192c185134cf2b23ef5b13a845e9a",
    "AERA_r19_ER131_20261229": "0464e7190afd820cda7ff3619b0217a79aa2f65eab0dacfd7de86789061cbac9",
    "AERA_r19_ER170_20261230": "74bbf73b2f71bf21cb7bf25135c60fc39047b15e49c985239f3bb542b963ca02",
    "AERA_r19_ER187_20261230": "3a819313d1e6bd9d435491103396a11340e49b46126149719ee6b7b7ce0050c6",
    "AERA_r19_ER200_20261230": "9fe3bf825e6cd4d283d24335bdb48d62991bc25b6c368913975239885bbfa308",
    "AERA_r19_ER33_20261227": "5fda52de6e8b3759f40402ffcc4e18b57e7bd4811ea92ba9701794461d1ec67f",
    "AERA_r19_ER52_20261227": "d0a226685e8d9689b3679136a6cf4c63dd3c15caac01dc9fe0e2190d1119a1cd",
    "AERA_r19_ER53_20261227": "31cade6643f4012faf3b4608f60a94e07d6ff1e460835e62b7d8897e3dc9a1a4",
    "AERA_r19_ER60_20261227": "2f82d30957e8f2b31659a46574bc32256ca5e5a3e0886e3adf37e58b03624251",
    "AERA_r19_ER65_20261228": "d40aac6f6c11e2b0a67ed836084047648e79ac580df18a6353898ba12059dba5",
    "AERA_r19_ER70_20261228": "af381d6b302660b75e53c8768ca1d88e947311431fa994161b9fec595a377de1",
    "AERA_r19_ER75_20261228": "d4051a218309f13fa13ea4d1b2b54cc655cdfcb8c2903e85a2bfebc4e3409a5b",
    "AERA_r19_ER82_20261228": "ae6d85e32c373e2baa07a548a9520821d66cc8585ad5c1015af80d2ab35c5bc2",
    "AERA_r19_ER90_20261228": "3c855335211f66d287905361f98f708d5dd3c90838aeeceb12951a6bbbaee01e",
    "AERA_r19_ER96_20261228": "187c2bde3b09ab0b56baf73f03ff32236bb065e941ba17ffc187173be26c264e"
}
for snapshot, expected in SEALS.items():
    folder = series / snapshot
    seal = folder / "SHA256SUMS.txt"
    require(digest(seal) == expected, seal)
    registered = {}
    for line in seal.read_text("utf-8").splitlines():
        sha, name = line.split("  ", 1)
        p = (folder / name).resolve(strict=True)
        require(p.is_relative_to(folder) and name not in registered and digest(p) == sha, name)
        registered[name] = sha
    actual = {p.relative_to(folder).as_posix() for p in folder.rglob("*") if p.is_file() and p != seal}
    require(actual == set(registered), folder)
study = series / "AERA_r19_ER187_20261230"
scratch.mkdir(parents=True)
env = dict(os.environ, OMP_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1",
           PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1", PYTHONNOUSERSITE="1",
           ZIG_LOCAL_CACHE_DIR=str(scratch / "build-cache"),
           ZIG_GLOBAL_CACHE_DIR=str(scratch / "compiler-cache"))
for key in ("PYTHONPATH", "PYTHONHOME", "AERA_MATH_BACKEND"):
    env.pop(key, None)
venv.EnvBuilder(with_pip=False, system_site_packages=False).create(scratch / "profile")
python = scratch / "profile/Scripts/python.exe"
layer = scratch / "profile/Lib/site-packages"
libs = list(dict.fromkeys(str(Path(m.__file__).resolve().parents[1])
                         for m in (numpy, scipy, pymupdf, sympy, mpmath)))
require(all("_organize" not in item.lower() for item in libs),
        "Use independent third-party dependencies.")
(layer / "libraries.pth").write_text("\n".join(libs) + "\n", encoding="utf8")
for name in ("portable.py", "LICENSE.txt"):
    shutil.copyfile(home / name, layer / name)
shutil.copyfile(home / "profile-startup.txt", layer / "sitecustomize.py")
subprocess.run([zig, "cc", "-O2", "-march=x86_64_v3", "-ffp-contract=off",
                "-ffreestanding", "-shared", "-nostdlib", home / "dll.c",
                "-fno-builtin", home / "vectors.c", "-o", layer / "vectors.dll"],
               check=True, env=env, cwd=scratch)
env["AERA_MATH_BACKEND"] = "scalar-vector-ha"

def run(log_name, *items):
    with (scratch / log_name).open("xb") as fp:
        subprocess.run([python, "-I", "-B", "-X", "utf8", *items],
                       check=True, env=env, cwd=scratch, stdout=fp)
    return (scratch / log_name).read_bytes().replace(b"\r\n", b"\n")

print(run("precision.txt", home / "precision.py", study, scratch / "arithmetic.json").decode())
for i, driver in [(174, "replay174.py"), (175, "swap175.py"), (176, "replay176.py")]:
    src = study / "studies" / f"ER{i}"
    actual = run(f"ER{i}.txt", src / driver)
    require(actual == (src / "replay_results.txt").read_bytes().replace(b"\r\n", b"\n"), i)
    print("Exact auxiliary output", i, flush=True)
if args.full:
    reader = repo / "framework/aera/reader/aera_r19_Private_Review.pdf"
    require(digest(reader) == "2cb4a6d4c407b452f095d5625b49c360b214df82837ccfa12e09bc07b3669c34",
            "Frozen reader mismatch")
    source_dir = scratch / "pins"
    run("sources.json", home.parent / "prepare_er200_sources.py",
        "--repo", repo, "--out", source_dir)
    output = run("full.txt", series / "AERA_r19_ER200_20261230/verify.py",
                 "--sources", "\\\\?\\" + str(source_dir), "--replay", "--reader", reader)
    print(output.decode())
