# Verification

The standalone construction checker uses only Python's standard library:

```sh
python3 construction/verify_rectangular24.py
```

Run without optimization flags, so assertions remain enabled. Its exact checks concern the witness and affine minimum, not the full graph search.

The Lean witness was compiled in the previous research checkpoint using Lean 4.19.0. From the lean directory, with the specified toolchain installed:

```sh
lean StrictRectangular24.lean
```

The retained compile output is in [lean-compile.log](lean-compile.log). It refers to the construction only. The SHA-256 of the original Lean source was 799ba9005257ddfc2905d582735313d8dc9e35811d516123c745e242c1536696.

The [original-artifacts.sha256](original-artifacts.sha256) file identifies the original report PDF, PNG drawing and full checkpoint ZIP. Those binaries are not included in this initial text-source import; a regenerated diagram is available as SVG and the report can be compiled from source. The original checkpoint includes the complete saved batch records, the exact replays and their audit driver, and pinned upstream/plantri source snapshots.
