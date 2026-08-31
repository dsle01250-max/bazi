"""Validate that source discovery is not misreported as a full-text audit."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Source:
    volume: str
    name: str
    access: str
    full_text_obtained: bool
    original_pages_verified: bool

    @property
    def auditable(self) -> bool:
        return self.full_text_obtained and self.original_pages_verified


SOURCES = (
    Source("一集", "北京师范大学图书馆馆藏著录", "catalog_only", False, False),
    Source("一集", "心一堂原版复刻", "paid_print", False, False),
    Source("一集", "Google Play ElEtEAAAQBAJ", "paid_ebook", False, False),
    Source("二集", "北京师范大学图书馆馆藏著录", "catalog_only", False, False),
    Source("二集", "心一堂原版复刻", "paid_print", False, False),
    Source("二集", "Google Play LFEtEAAAQBAJ", "paid_ebook", False, False),
    Source("一二集合刊", "网络247页简体PDF商品页", "paywalled_rearrangement", False, False),
)


def judge(sources: tuple[Source, ...]) -> bool:
    """Pass only when no unavailable source is accidentally marked auditable."""
    return all(source.auditable == (source.full_text_obtained and source.original_pages_verified) for source in sources)


def main() -> None:
    assert judge(SOURCES)
    assert not any(source.auditable for source in SOURCES)

    positive = Source("一集", "canary_verified_scan", "local_scan", True, True)
    negative = Source("一集", "canary_catalog", "catalog_only", False, False)
    assert positive.auditable
    assert not negative.auditable

    volumes = {source.volume for source in SOURCES}
    assert {"一集", "二集"}.issubset(volumes)
    print(f"PASS sources={len(SOURCES)} auditable=0 status=1928-1935_UNTESTED")


if __name__ == "__main__":
    main()

