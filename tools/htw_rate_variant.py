"""Prepare a separate Lean project for the 1/864 rate in the HTW estimate.

Usage: python3 tools/htw_rate_variant.py ORIGINAL NEW_DIRECTORY
Use the source snapshot cited in notes/codex-htw-validation.md. This script
does not install dependencies, build Lean or write to the original checkout.
"""
from hashlib import sha256
from pathlib import Path
import argparse
import re


MANIFEST = "fb2f72db6fb750d902b8041249fb2b1fa27ead9ed3e16fbb9bbb4d53115a47da"
NOTICE = "-- Modified by Codex for Lotfi Hermi, 29 December 2026. Test rate 1/864.\n"


def variant(name, text):
    if name.startswith("HighDimPolya/Quantitative/"):
        text = re.sub(r"\b512\b", "432", text)
        if name.endswith("/Scales.lean"):
            text = re.sub(r"\b33\b", "28", text)
        if name.endswith(("/Conditioning.lean", "/Window.lean", "/Reduction.lean")):
            # Only grid and mesh powers change. The dilation cost still uses 32.
            text = text.replace("⌈scale d ^ 32⌉", "⌈scale d ^ 27⌉")
            text = text.replace("2 ≤ 32", "2 ≤ 27")
            text = text.replace("≤ scale d ^ 32 := pow_le", "≤ scale d ^ 27 := pow_le")
            # Window.mesh_estimates is an auxiliary range, unused downstream.
            # 432/17 - 25 = 7/17 and 432*(1/2 - 3/16) - 32 = 103.
            text = text.replace("1/18 ≤ θ", "1/17 ≤ θ")
            text = text.replace("-(31 : ℝ)/9", "-(7 : ℝ)/17")
            text = text.replace("-(128 : ℝ)", "-(103 : ℝ)")
    # This leaves unrelated multiplicative factors of 1024 intact.
    return re.sub(r"/(\s*)1024\b", r"/\g<1>864", text)


def prepare(src, dest):
    manifest = (src / "verification/SHA256SUMS").read_bytes()
    if sha256(manifest).hexdigest() != MANIFEST:
        raise ValueError("Expected HTW commit 2857b039df94825cf760d3dccd3d2057c88242b9")
    if src == dest or src in dest.parents:
        raise ValueError("Choose a new directory outside the original tree")
    files = {}
    for entry in manifest.decode().splitlines():
        digest, name = entry.split(maxsplit=1)
        data = (src / name).read_bytes()
        if sha256(data).hexdigest() != digest:
            raise ValueError(f"Source checksum mismatch in {name}")
        if name.endswith(".lean"):
            old = data.decode()
            new = variant(name, old)
            if new != old:
                data = (NOTICE + new).encode()
                print(name)
        elif name not in {"lakefile.toml", "lake-manifest.json", "lean-toolchain", "LICENSE"}:
            continue
        files[name] = data
    dest.mkdir(parents=True, exist_ok=False)
    for name, data in files.items():
        path = dest / name
        path.parent.mkdir(exist_ok=True, parents=True)
        path.write_bytes(data)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("original", type=Path)
    parser.add_argument("destination", type=Path)
    args = parser.parse_args()
    prepare(args.original.resolve(), args.destination.resolve())
