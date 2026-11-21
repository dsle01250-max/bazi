#!/usr/bin/env python3
"""P194: strict, auditable metadata mapping for a two-volume IIIF facsimile.
This tool does NOT verify image pixels or transcribe any ancient characters.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from urllib.parse import urlsplit
from urllib.request import Request, urlopen


class EvidenceError(ValueError):
    pass


def absolute_https(value):
    return isinstance(value, str) and urlsplit(value).scheme == "https" and bool(urlsplit(value).netloc)


def identifier(x):
    return x.get("id") or x.get("@id") if isinstance(x, dict) else None


def canvases(manifest):
    if not isinstance(manifest, dict):
        raise EvidenceError("Manifest root is not an object")
    if manifest.get("type") == "Manifest":
        seq = manifest.get("items")
    elif manifest.get("@type") in ("sc:Manifest", "http://iiif.io/api/presentation/2#Manifest"):
        sequences = manifest.get("sequences")
        seq = sequences[0].get("canvases") if isinstance(sequences, list) and len(sequences) == 1 and isinstance(sequences[0], dict) else None
    else:
        raise EvidenceError("Unknown IIIF presentation version; no heuristic fallback")
    if not isinstance(seq, list) or not seq:
        raise EvidenceError("No unambiguous nonempty canvas sequence")
    if any(not isinstance(c, dict) for c in seq):
        raise EvidenceError("Malformed canvas list")
    return seq


def image_ids(canvas):
    """Return only explicit annotation-linked images, not guessed IIIF URL paths."""
    out = []
    if "images" in canvas:  # Presentation v2
        anns = canvas.get("images")
        if not isinstance(anns, list):
            raise EvidenceError("Invalid v2 image annotations")
        for ann in anns:
            if isinstance(ann, dict) and isinstance(ann.get("resource"), dict):
                out.append(identifier(ann["resource"]))
    elif "items" in canvas:  # Presentation v3
        pages = canvas.get("items")
        if not isinstance(pages, list):
            raise EvidenceError("Invalid v3 annotation pages")
        for page in pages:
            if not isinstance(page, dict) or not isinstance(page.get("items"), list):
                raise EvidenceError("Invalid v3 annotation page")
            for ann in page["items"]:
                if isinstance(ann, dict) and isinstance(ann.get("body"), dict):
                    out.append(identifier(ann["body"]))
    return out


def label_of(canvas):
    label = canvas.get("label")
    if isinstance(label, str):
        return label
    if isinstance(label, dict):
        vals = [x for v in label.values() if isinstance(v, list) for x in v if isinstance(x, str)]
        return " | ".join(vals)
    return None


def map_image(manifest, global_index=195, upper_count=129, total_count=266):
    for x in (global_index, upper_count, total_count):
        if type(x) is not int or x < 1:
            raise EvidenceError("Invalid index inputs")
    if not upper_count < global_index <= total_count:
        raise EvidenceError("Index not in lower volume")
    cs = canvases(manifest)
    expected = total_count - upper_count
    if len(cs) != expected:
        raise EvidenceError(f"Manifest canvas count mismatch: {len(cs)} != {expected}")
    lower_idx = global_index - upper_count
    item = cs[lower_idx - 1]
    cid = identifier(item)
    pics = image_ids(item)
    if not absolute_https(cid) or len(pics) != 1 or not absolute_https(pics[0]):
        raise EvidenceError("Missing/ambiguous HTTPS canvas or explicit single image link")
    return {
        "state": "CANVAS_LINKED_PIXELS_UNVERIFIED",
        "global_image_number": global_index,
        "lower_volume_number": lower_idx,
        "canvas_index_zero_based": lower_idx - 1,
        "canvas_count": len(cs),
        "canvas_id": cid,
        "canvas_label": label_of(item),
        "image_uri": pics[0],
        "pixel_verified": False,
        "historical_characters_verified": False,
        "independent_historical_birth_record": False,
        "note": "Image URI comes from manifest. Manual image authentication and blind transcription remain mandatory."
    }


def load_manifest(source):
    if source.startswith("https://"):
        req = Request(source, headers={"User-Agent": "P194-facsimile-research/1.0"})
        with urlopen(req, timeout=20) as resp:
            raw = resp.read(15_000_001)
            if len(raw) > 15_000_000:
                raise EvidenceError("Manifest too large")
            return json.loads(raw)
    return json.loads(Path(source).read_text(encoding="utf-8"))


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("manifest", help="Verified IIIF JSON local file or HTTPS URI")
    p.add_argument("--global-image", type=int, default=195)
    p.add_argument("--upper-count", type=int, default=129)
    p.add_argument("--total-count", type=int, default=266)
    a = p.parse_args()
    try:
        result = map_image(load_manifest(a.manifest), a.global_image, a.upper_count, a.total_count)
    except (EvidenceError, OSError, json.JSONDecodeError) as exc:
        result = {"state": "BLOCKED_NO_VERIFIED_CANVAS", "reason": str(exc), "pixel_verified": False,
                  "historical_characters_verified": False}
        print(json.dumps(result, ensure_ascii=False, indent=2))
        raise SystemExit(2)
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
