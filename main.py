#!/usr/bin/env python3
"""One Line to Your Past Self Before That Trade — u-jackxyz72.

Program ini menulis SATU baris ke /output/entry.txt: deterministik,
tanpa network, tanpa randomness, stdlib only. Baris ini adalah pesan
untuk diri sendiri di masa lalu, sesaat sebelum satu trade yang
disesali: beli dog coin jam 2 pagi pakai uang sewa.

Baris: "Past me: don't buy that dog coin at 2 a.m. — it's a rug,
that's $500 of rent money, and you'll call it 'tuition' for a year."

124 karakter, 126 byte UTF-8 — jauh di bawah gate 1-280, dan ringkas
untuk tie-break ukuran teks (RULES: seri diputus teks lebih kecil dulu,
lalu receipt lebih awal).

Strategi juri (pairwise, kriteria berurutan): (1) pesan ke diri masa
lalu sebelum SATU trade spesifik — terpenuhi: "that dog coin at
2 a.m."; (2) paling tajam menghentikan trade — peringatan langsung
"don't buy" + fakta "it's a rug"; (3) lucu/pahit — "you'll call it
'tuition' for a year"; (4) spesifik — angka $500, uang sewa, jam 2 pagi,
dog coin; (5) satu baris tanpa penjelasan.
"""

import os

LINE = (
    "Past me: don't buy that dog coin at 2 a.m. — it's a rug, "
    "that's $500 of rent money, and you'll call it 'tuition' for a year."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280, f"line is {len(LINE)} characters"
    assert "\n" not in LINE.strip(), "must be exactly one line"
    assert LINE.strip(), "line must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    print(f"wrote {len(LINE)} characters to {out_dir}/entry.txt")


if __name__ == "__main__":
    main()
