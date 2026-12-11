"""
Downloads card icon images from Supercell's own asset CDN
(api-assets.clashroyale.com) - the iconUrls.medium/evolutionMedium/
heroMedium fields already present in raw/clashroyale_cards_raw.json for
every card. Build-time only, same as every other ingestion script: run
this once (or after fetch_clash_royale.py picks up new cards), commit the
resulting files, never fetched at app runtime.

Saved under output/icons/, filed by normalize.py's slug + form suffix
({slug}.png / {slug}-evo.png / {slug}-hero.png) - so a downloaded file's
name already matches what get_image_url() references, no separate
id-mapping step.
"""
import json
import time
from pathlib import Path

import requests

from normalize import slugify

RAW_PATH = Path(__file__).parent / "raw" / "clashroyale_cards_raw.json"
OUTPUT_DIR = Path(__file__).parent / "output" / "icons"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Polite pacing against Supercell's asset CDN - no published rate limit for
# this static-asset host, but no reason to hammer it just because downloads
# are sequential.
REQUEST_DELAY_SECONDS = 0.2

# New cards' icons can 404 on Supercell's CDN for a while after the API
# already lists the card (happened with Minion Giant and Hero Ice Wizard in
# 2026-09). Any stand-in icon added by hand in the meantime will NOT be
# replaced by a re-run, since download_icon() below skips files that already
# exist - once the CDN URL in raw/clashroyale_cards_raw.json returns 200,
# delete the stand-in from output/icons/, re-run this script, and copy the
# result to frontend/public/clashroyale/icons/.
#
# Current stand-ins: archer-queen-evo.png (Evo Archer Queen, since
# 2026-12-11). The first evolved Champion, so no official icon shares her
# frame: it's the wiki's ArcherQueenCardEvolution.png (Champion frame
# shape, evo tint, pink glow) fitted to the official Champion silhouette
# and cut to it, with the outer 7px border repainted from Archer Queen's
# own icon, where the glow had bled over the gray-blue edge.
#
# Barbarian King had a stand-in from 2026-12-07 to 12-11: his wiki card on
# the frame every official Champion icon shares, glow cut away (the same
# recipe rebuilt Archer Queen from her wiki card almost exactly).
#
# Earlier stand-ins were the card's in-game art (the wiki's
# <Card>CardEvolution.png, identical to the fan kit's copy) placed in a
# real same-rarity frame: the banner, border and gem are the pixels shared
# by that rarity's official icons of the same form, the art's scale and
# offset fitted against existing cards' own wiki art, then overscanned 10%
# to hide the in-game card's pink glow. Used for Evo Electro Giant and Hero
# Electro Wizard (2026-10-06 to 10-27) and Evo Giant and Evo Mirror
# (2026-11-07/10 to 11-26).

# (icon_urls key, filename suffix) - mirrors normalize.py's map_card() form
# detection exactly (evolutionMedium -> Evolution entity, heroMedium -> Hero
# entity), so every entity normalize.py produces has a matching icon target
# here.
FORM_ICON_KEYS = [
    ("medium", ""),
    ("evolutionMedium", "-evo"),
    ("heroMedium", "-hero"),
]


def targets() -> list[tuple[str, str]]:
    """(output filename stem, CDN URL) for every icon variant any card has."""
    raw_records = json.loads(RAW_PATH.read_text(encoding="utf-8"))
    items = []
    for raw in raw_records:
        slug = slugify(raw["name"])
        icon_urls = raw["iconUrls"]
        for key, suffix in FORM_ICON_KEYS:
            if key in icon_urls:
                items.append((f"{slug}{suffix}", icon_urls[key]))
    return items


def download_icon(slug: str, url: str) -> str:
    dest = OUTPUT_DIR / f"{slug}.png"
    if dest.exists():
        return "skipped (already downloaded)"

    resp = requests.get(url, timeout=15)
    if resp.status_code == 404:
        return f"MISSING on CDN: {url}"
    resp.raise_for_status()
    dest.write_bytes(resp.content)
    return "downloaded"


if __name__ == "__main__":
    results = {"downloaded": 0, "skipped": 0, "missing": []}

    for slug, url in targets():
        outcome = download_icon(slug, url)
        print(f"{slug:25s} {outcome}")
        if outcome == "downloaded":
            results["downloaded"] += 1
            time.sleep(REQUEST_DELAY_SECONDS)
        elif outcome.startswith("skipped"):
            results["skipped"] += 1
        else:
            results["missing"].append(slug)

    print(
        f"\n{results['downloaded']} downloaded, {results['skipped']} already present, "
        f"{len(results['missing'])} missing."
    )
    if results["missing"]:
        print("Missing (check this card's iconUrls in the raw fetch):")
        for slug in results["missing"]:
            print(f"  - {slug}")
