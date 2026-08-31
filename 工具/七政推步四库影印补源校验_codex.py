"""Verify the four public-domain Qizheng Tuibu facsimile volumes."""

from hashlib import sha256
from pathlib import Path

from pypdf import PdfReader


ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "书籍" / "七政推步" / "四库影印_20260831_codex"

EXPECTED = {
    "06054854.cn.pdf": (165, 6_913_065, "6038EAB5A9DAB1B790DAB47C7F90EC0A98AF4F1E760100FD8EAB2C6E339F63CE"),
    "06054855.cn.pdf": (122, 5_443_304, "A7675FF9B0F7B34627292D8EFAA8C10E8DE2D2D4862ECC9C3106DE0D4FA56B5D"),
    "06054856.cn.pdf": (73, 3_257_166, "93ABB948DF8F8F77C44BF04EA81187B66607440F3E6801BAA18DBF8C03F030CE"),
    "06054857.cn.pdf": (128, 8_289_520, "F687B2755FF90BA67322D305910248B294601BAF801DCE2D08ED2FD2F878CAA5"),
}


def digest(path: Path) -> str:
    h = sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest().upper()


def judge(path: Path, pages: int, size: int, expected_hash: str) -> bool:
    return (
        path.is_file()
        and path.stat().st_size == size
        and len(PdfReader(path).pages) == pages
        and digest(path) == expected_hash
    )


def main() -> None:
    results = []
    for name, (pages, size, expected_hash) in EXPECTED.items():
        results.append(judge(SOURCE / name, pages, size, expected_hash))
    assert all(results)

    # Canary uses the same predicate: the genuine metadata passes; a wrong size fails.
    first = SOURCE / "06054854.cn.pdf"
    pages, size, expected_hash = EXPECTED[first.name]
    assert judge(first, pages, size, expected_hash)
    assert not judge(first, pages, size + 1, expected_hash)
    print(f"PASS volumes={len(EXPECTED)} pages={sum(v[0] for v in EXPECTED.values())} bytes={sum(v[1] for v in EXPECTED.values())}")


if __name__ == "__main__":
    main()

