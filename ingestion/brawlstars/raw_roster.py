"""
The raw brawler roster every later step reads: BrawlAPI's
raw/brawlstars_brawlers_raw.json plus any brawler it hasn't listed yet.
Kept in its own module (no imports from the rest of the pipeline) so
fetch_brawler_classes.py can use it without importing normalize.py, which
itself needs the class data that script produces.
"""
import json
from pathlib import Path

RAW_PATH = Path(__file__).parent / "raw" / "brawlstars_brawlers_raw.json"

# Brawlers that are in the game but missing from BrawlAPI's /v1/brawlers,
# in the same shape as a raw record (only the fields this pipeline reads).
# BrawlAPI hadn't added Thunder Frogs by 2026-12-01, twelve days after their
# early access began, while Brawlify's icon CDN already served their
# bordered icon (16000111, checked against the wiki's own copy). An entry is
# ignored as soon as BrawlAPI lists that name, so it's safe to leave in
# place - delete it once BrawlAPI catches up.
#
# Being listed here doesn't make a brawler playable in GachaGrid:
# normalize.py's ANNOUNCED_NOT_YET_PLAYABLE still gates them until they're
# free to unlock.
API_LAGGING_BRAWLERS: list[dict] = [
    {
        "id": 16000111,
        "name": "Thunder Frogs",
        "released": True,
        "rarity": {"name": "Legendary"},
        "imageUrl": "https://cdn.brawlify.com/brawlers/borders/16000111.png",
    },
]


def load_raw_records() -> list[dict]:
    """BrawlAPI's raw roster plus any API_LAGGING_BRAWLERS it doesn't list yet,
    in BrawlAPI's own order: brawler id descending, so the newest brawlers
    (hand-written ones included) come first in every output built from it."""
    raw_records = json.loads(RAW_PATH.read_text(encoding="utf-8"))
    known = {r["name"] for r in raw_records}
    extra = [r for r in API_LAGGING_BRAWLERS if r["name"] not in known]
    return sorted(raw_records + extra, key=lambda r: r["id"], reverse=True)
