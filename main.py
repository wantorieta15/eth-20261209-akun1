"""ETH Tomorrow: Sharpest Price Call Wins -- Akun 1 (@walta-exchange).

Builder sesi baru pasca-buka (9 Des 2026, ditulis setelah kompetisi buka
2026-12-09T00:00:00Z). Menulis satu call ETH paling tajam untuk hari
perdagangan berikutnya (10 Des 2026) ke /output/entry.txt.

Call: SHORT ETH besok.
Katalis: keputusan Fed 9 Des, diperkirakan hike 25bp, mendarat di pasar
yang sudah turun 32% dalam sebulan dengan 15 hari beruntun outflow ETF.
Invalidasi: call salah bila ETH tutup di atas $1,512.

Aturan kit: 1-2 kalimat, 1-240 karakter UTF-8, satu arah, satu katalis
spesifik yang bisa dicek, satu harga invalidasi yang eksak. Stdlib saja,
tanpa jaringan, tanpa kredensial.
"""

import os

CALL = (
    "Short ETH tomorrow: the Fed's expected 25bp hike on Dec 9 lands on "
    "a market down 32% in a month with 15 straight days of ETF outflows, "
    "so the oversold bounce runs out of fuel. "
    "Wrong if ETH closes above $1,512."
)


def write_entry() -> str:
    """Tulis call ke entry.txt dan kembalikan path-nya."""
    # Guard gate kit: entry harus 1-240 karakter UTF-8, bukan spasi saja.
    assert 1 <= len(CALL) <= 240, "entry di luar gate 1-240 karakter"
    assert CALL.strip(), "entry tidak boleh hanya spasi"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(CALL)
    os.chmod(path, 0o644)
    return path


if __name__ == "__main__":
    write_entry()
