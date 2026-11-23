#!/usr/bin/env python3
"""Extract the visible 'Thématiques' list from a ProGRES public page.

Usage:
    python scripts/scrape_progres_thematiques.py \
      --url https://www.progres.ujkz.gov.bf/ \
      --output data/discipline_mapping/progres_thematiques_live.csv

The page structure may change. Review the extracted list and compare it with
any official 45-discipline reference supplied by the course instructor.
"""

from __future__ import annotations

import argparse
import re
import sys
from datetime import date
from pathlib import Path
from urllib.parse import urlparse

import pandas as pd
import requests
from bs4 import BeautifulSoup

HEADERS = {
    "User-Agent": "Mozilla/5.0 (compatible; ELIORA-G4-course-project/1.0; research use)"
}


def extract_thematics(html: str) -> list[dict[str, object]]:
    soup = BeautifulSoup(html, "html.parser")

    # Find a heading exactly matching the visible site section name.
    heading = soup.find(
        lambda tag: tag.name in {"h1", "h2", "h3", "h4", "h5"}
        and " ".join(tag.stripped_strings).casefold() == "thématiques"
    )
    if heading is None:
        raise RuntimeError(
            "Heading 'Thématiques' not found. The page layout may have changed; "
            "inspect the HTML and update the scraper instead of accepting an empty result."
        )

    found: dict[str, int | None] = {}
    for node in heading.find_all_next():
        if node is not heading and node.name in {"h1", "h2", "h3", "h4", "h5"}:
            # Stop when another section heading is encountered.
            if " ".join(node.stripped_strings).casefold() != "thématiques":
                break
        if node.name not in {"a", "li", "span", "div"}:
            continue
        text = re.sub(r"\s+", " ", node.get_text(" ", strip=True)).strip()
        match = re.match(r"^(?P<label>.+?)\s*\((?P<count>[0-9][0-9\s]*)\)\s*$", text)
        if not match:
            continue
        label = match.group("label").strip()
        count_text = re.sub(r"\s+", "", match.group("count"))
        try:
            count = int(count_text)
        except ValueError:
            count = None
        # Keep the first occurrence of each displayed label.
        found.setdefault(label, count)

    if not found:
        raise RuntimeError(
            "The 'Thématiques' section was found, but no 'label (count)' entries were parsed. "
            "Inspect the page HTML; do not treat this as an empty discipline list."
        )

    return [
        {"ordre_affichage": i, "thematique_progres": label, "nombre_publications_affiche": count}
        for i, (label, count) in enumerate(found.items(), start=1)
    ]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--url", required=True, help="Public ProGRES page containing the Thématiques section")
    parser.add_argument("--output", default="data/discipline_mapping/progres_thematiques_live.csv")
    parser.add_argument("--timeout", type=int, default=30)
    args = parser.parse_args()

    parsed = urlparse(args.url)
    if parsed.scheme not in {"http", "https"} or not parsed.netloc:
        parser.error("--url must be a complete HTTP(S) URL")

    response = requests.get(args.url, headers=HEADERS, timeout=args.timeout)
    response.raise_for_status()
    items = extract_thematics(response.text)

    df = pd.DataFrame(items)
    df["source_url"] = args.url
    df["date_extraction"] = date.today().isoformat()

    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(output, index=False, encoding="utf-8-sig")

    print(f"Extracted {len(df)} visible thematic entries")
    print(f"Saved: {output.resolve()}")
    print(df.to_string(index=False))

    if len(df) != 45:
        print(
            f"WARNING: expected 45 according to the course brief, but this page exposes {len(df)}. "
            "Check the official discipline catalogue or ask for the instructor's reference list.",
            file=sys.stderr,
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
