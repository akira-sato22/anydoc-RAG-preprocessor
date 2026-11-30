"""メタデータに記録する anydoc_version とピン留めバージョンの一致テスト.

requirements.txt の firecrawl-anydoc を更新したのに ANYDOC_VERSION を
更新し忘れると、メタデータに誤ったバージョンが記録される。それを検出する。
"""

import re
from pathlib import Path

from src.convert_document.app import ANYDOC_VERSION, generate_metadata

REQUIREMENTS = (
    Path(__file__).resolve().parents[2] / "src" / "convert_document" / "requirements.txt"
)


def test_anydoc_version_matches_requirements_pin() -> None:
    """ANYDOC_VERSION は requirements.txt のピンと一致する."""
    match = re.search(
        r"^firecrawl-anydoc==(\S+)\s*$", REQUIREMENTS.read_text(), re.MULTILINE
    )
    assert match, "firecrawl-anydoc must be pinned with == in requirements.txt"
    assert ANYDOC_VERSION == match.group(1)


def test_metadata_records_anydoc_version() -> None:
    """メタデータの anydoc_version は ANYDOC_VERSION になる."""
    metadata = generate_metadata("bucket", "key.pdf", 1, 0)
    assert metadata["anydoc_version"] == ANYDOC_VERSION
