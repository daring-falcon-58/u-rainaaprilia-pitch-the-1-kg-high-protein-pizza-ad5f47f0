"""Pitch the 1 kg High-Protein Pizza — make.fun entry (program/v1).

Writes one short pitch (416 chars) to $MAKEFUN_OUTPUT_DIR/entry.txt
(fallback /output/entry.txt). Deterministic: the same bytes on every run.
`python3 main.py --selftest` proves that by writing the entry twice into
separate temp dirs and comparing bytes.

Method (see README for the full costing): the crust IS the protein — a
300 g chicken-breast crust (93 g protein) with egg white and oats, topped
with passata, 150 g mozzarella (36 g) and 150 g garlicky chicken (46 g).
Costed total ~198 g protein in a 1 kg pizza, so the pitch claims
"nearly 200 g". Judged pairwise on: on-subject, concrete protein,
crave-worthy eating, home-cook practicality, tight vivid voice.
"""

import hashlib
import os
import sys
import tempfile

ENTRY = (
    "A kilo of pizza that never skips leg day: the crust is 300g chicken "
    "breast (93g protein) with egg white and oats, baked crisp. Passata, "
    "150g mozzarella (36g), 150g garlicky chicken (46g), peppers, parmesan "
    "\u2014 nearly 200g of protein in the tray. Twenty minutes at 220\u00b0C "
    "in a home oven, supermarket ingredients only. Blistered edges, "
    "bubbling cheese, juicy middle: it eats like Friday night and counts "
    "like a meal plan."
)

# Pinned sha256 of ENTRY encoded as UTF-8 (no trailing newline).
EXPECTED_SHA256 = (
    "646401ebd4a095ad4b814214deb3369cf0fbd1af21ebeddacba63921f77c9753"
)


def _gate(text: str) -> None:
    """Import-time gate: mirrors the house gate (1-600 chars, not only
    whitespace) plus no control characters."""
    if not 1 <= len(text) <= 600:
        raise ValueError(f"entry length {len(text)} chars, outside 1-600")
    if not text.strip():
        raise ValueError("entry is only whitespace")
    bad = [c for c in text if ord(c) < 0x20 and c not in ("\n", "\t")]
    if bad:
        raise ValueError(f"entry contains control characters: {bad!r}")


_gate(ENTRY)

# The pinned hash must match the entry text, or the module refuses to load.
if hashlib.sha256(ENTRY.encode("utf-8")).hexdigest() != EXPECTED_SHA256:
    raise ValueError("ENTRY text does not match EXPECTED_SHA256 (tampered?)")


def _write_entry(out_dir: str) -> bytes:
    """Write ENTRY to <out_dir>/entry.txt and return the bytes written,
    after a read-back check that they are byte-identical."""
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = ENTRY.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    with open(path, "rb") as f:
        written = f.read()
    if written != data:
        raise ValueError(f"{path} on disk differs from ENTRY")
    if hashlib.sha256(written).hexdigest() != EXPECTED_SHA256:
        raise ValueError(f"{path} sha256 mismatch")
    # Character count (not just bytes): the house gate counts characters.
    if not 1 <= len(written.decode("utf-8")) <= 600:
        raise ValueError("entry.txt char count outside the 1-600 gate")
    return written


def _selftest() -> int:
    """Write the entry twice into separate temp dirs; the bytes must be
    identical, or the entry is not deterministic."""
    outs = []
    for _ in range(2):
        with tempfile.TemporaryDirectory() as tmp:
            outs.append(_write_entry(tmp))
    if outs[0] != outs[1]:
        print("ERROR: entry differs between runs", file=sys.stderr)
        return 1
    print(f"selftest ok: 2 runs, {len(outs[0])} bytes, identical")
    return 0


def main() -> int:
    if len(sys.argv) > 1 and sys.argv[1] == "--selftest":
        return _selftest()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        data = _write_entry(out_dir)
    except ValueError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    print(f"wrote {os.path.join(out_dir, 'entry.txt')} "
          f"({len(data)} bytes, {len(ENTRY)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
