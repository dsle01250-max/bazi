#!/usr/bin/env python3
"""P258: evidence-gated original-scan acquisition, no OCR or automatic plate claims.

Commands:
    python p258_original_plate_acquisition.py plan --dir OUT
    python p258_original_plate_acquisition.py fetch --dir OUT
    python p258_original_plate_acquisition.py review --dir OUT --scan 242

The machine cannot identify ancient writing, date, or gender from pixels. Downloading
and verifying a JPEG never grants the historical S1 identity gate. Review JSON is
manually authored by two independent readers, using sample_review.json schema.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
from datetime import datetime, timezone
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

SCANS = (242, 243, 244)
FIRST_BOOK_COUNT = 129
SOURCES = {
    "sndmp": "https://sndmp.com/classics/facsimile/quanshu/book-2/{bookpage:04d}.jpg",
    "changxianyi": "https://changxianyi.com/wp-content/uploads/cxy-guji-images/ziwei-nanyang-ming-20261112/nanyang-{scan}.jpg",
}
REVIEW_FIELDS = (
    "left_heading", "right_heading", "birth_year", "birth_month",
    "leap_month_mark", "birth_day", "birth_hour", "sex_bureau",
    "ming_palace", "shen_palace", "great_limit", "small_limit",
    "folio_number",
)

def image_metadata(data):
    """Prove image bytes, not historical words. Require plausible full-page pixels."""
    import io
    try:
        from PIL import Image, UnidentifiedImageError
    except ImportError as exc:
        raise RuntimeError("Pillow is required to verify full-resolution image bytes") from exc
    if not (data.startswith(b"\xff\xd8\xff") or data.startswith(b"\x89PNG\r\n\x1a\n")):
        raise ValueError("Not a JPEG/PNG image; likely an HTML error/interstitial")
    try:
        with Image.open(io.BytesIO(data)) as im:
            im.verify()
        with Image.open(io.BytesIO(data)) as im:
            w, h = im.size
            kind = im.format
    except (UnidentifiedImageError, OSError) as exc:
        raise ValueError("Corrupt or undecodable image") from exc
    if min(w, h) < 1000:
        raise ValueError("Preview too small for original-plate transcription")
    return {"format": kind, "width": w, "height": h, "size_bytes": len(data),
            "sha256": hashlib.sha256(data).hexdigest()}

def build_plan():
    return {
      "research_id": "P258", "edition": "子060-0001 七卷明刊二册",
      "historical_provenance": "日本国立公文书馆内阁文库",
      "scan_number_is_not_folio": True,
      "S1_target_status": "UNREAD",
      "required_workflow": ["download source bytes", "verify image format and pixel dimensions",
                            "visually check the title without hints", "independent double reading",
                            "record source line and original folio"],
      "targets": [
        {"global_scan": scan, "book": 2, "book_scan": scan-FIRST_BOOK_COUNT,
         "urls": {src:tmpl.format(scan=scan,bookpage=scan-FIRST_BOOK_COUNT)
                  for src,tmpl in SOURCES.items()},
         "image_sha256": None, "visual_review": "NOT_STARTED", "S1": "BLOCKED"}
         for scan in SCANS
      ],
    }

def atomic_save(path, data):
    tmp=path.with_suffix(path.suffix+".tmp")
    tmp.write_text(json.dumps(data,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    os.replace(tmp,path)

def plan_command(out):
    out.mkdir(parents=True,exist_ok=True)
    manifest=build_plan()
    atomic_save(out/"source_plan.json",manifest)
    print("P258 PLAN | target global scans 242-244, book-2 scans 113-115")
    print("SOURCE LAYER: original image is not yet acquired; S1=BLOCKED")
    for entry in manifest["targets"]:
        print("global",entry["global_scan"],"book",entry["book_scan"],"candidates:",entry["urls"])
    return manifest

def fetch_command(out):
    manifest=build_plan()
    out.mkdir(parents=True,exist_ok=True)
    raw=out/"raw"; raw.mkdir(exist_ok=True)
    for item in manifest["targets"]:
        logs=[]
        for key,url in item["urls"].items():
            log={"source":key,"url":url}
            try:
                # No fallback to generated/chart images; only the two known facsimile paths.
                req=Request(url,headers={"User-Agent":"Mozilla/5.0 (historical-source-verifier; no OCR)",
                                         "Accept":"image/jpeg,image/png"})
                with urlopen(req,timeout=12) as response:
                    body=response.read(32*1024*1024+1)
                    log["http_status"]=response.status
                    log["content_type"]=response.headers.get("Content-Type")
                if len(body)>32*1024*1024:
                    raise ValueError("image exceeds 32 MiB safety limit")
                details=image_metadata(body)
                path=raw/f"{item['global_scan']}-{key}.{details['format'].lower()}"
                path.write_bytes(body)
                log.update(details)
                log["captured_at_utc"]=datetime.now(timezone.utc).isoformat()
                log["local_file"]=str(path)
                log["verified_image"]=True
                item["image_sha256"]=details["sha256"]
                print("IMAGE_VERIFIED_NOT_S1",item["global_scan"],key,details["sha256"])
                break
            except (URLError,HTTPError,ValueError,RuntimeError,OSError) as exc:
                log["verified_image"]=False
                log["error"]=f"{type(exc).__name__}: {exc}"
                print("SOURCE_FAIL",item["global_scan"],key,log["error"])
            finally:
                logs.append(log)
        item["requests"]=logs
        # Regardless of downloaded image, no automatic original writing certification.
        item["S1"]="PENDING_HUMAN_DOUBLE_READING" if item["image_sha256"] else "BLOCKED"
    atomic_save(out/"source_manifest.json",manifest)
    print("No historical date or palace has been inferred by this script.")
    return manifest

def review_command(out,scan):
    manifest_path=out/"source_manifest.json"
    if not manifest_path.is_file():
        raise RuntimeError("No verified source manifest: run fetch first")
    manifest=json.loads(manifest_path.read_text(encoding="utf-8"))
    item=next((x for x in manifest["targets"] if x["global_scan"]==scan),None)
    if not item or not item["image_sha256"]:
        raise RuntimeError("S1 BLOCKED: original image bytes not verified")
    verified_logs=[x for x in item.get("requests",[]) if x.get("verified_image")]
    if len(verified_logs)!=1 or not verified_logs[0].get("local_file"):
        raise RuntimeError("S1 BLOCKED: verified image path absent from acquisition log")
    source_file=Path(verified_logs[0]["local_file"])
    if not source_file.is_file() or hashlib.sha256(source_file.read_bytes()).hexdigest()!=item["image_sha256"]:
        raise RuntimeError("S1 BLOCKED: source bytes missing or changed since acquisition")
    paths=[out/f"{scan}-reader{j}.json" for j in (1,2)]
    if not all(p.is_file() for p in paths):
        raise RuntimeError("S1 PENDING: two independently authored blind readings required")
    readers=[json.loads(p.read_text(encoding="utf-8")) for p in paths]
    if readers[0].get("reader_id")==readers[1].get("reader_id"):
        raise RuntimeError("S1 BLOCKED: reviewers must be distinct")
    if not all(r.get("verified_image_sha256")==item["image_sha256"] and r.get("seen_pixels") is True and r.get("independent_blind_review") is True for r in readers):
        raise RuntimeError("S1 BLOCKED: reviewers did not attest exact verified image")
    unknowns={None,"","UNKNOWN","UNREAD","unread","not legible","unreadable","不可辨","未见","未讀","不详","不詳","N/A"}
    agree={key:readers[0].get(key)==readers[1].get(key) and readers[0].get(key) not in unknowns for key in REVIEW_FIELDS}
    print("P258_DOUBLE_READING_CONCORDANCE",scan,json.dumps(agree,ensure_ascii=False))
    if not all(agree.values()):
        print("S1 PENDING: one or more fields lack independent agreement; no promotion")
    else:
        print("S1 CANDIDATE ONLY: two matching attestations; physical source and identity still need human sign-off")
    return agree

def main():
    p=argparse.ArgumentParser()
    p.add_argument("mode",choices=["plan","fetch","review"])
    p.add_argument("--dir",type=Path,required=True)
    p.add_argument("--scan",type=int,choices=SCANS)
    args=p.parse_args()
    if args.mode=="plan":plan_command(args.dir)
    elif args.mode=="fetch":fetch_command(args.dir)
    else:
        if args.scan is None: p.error("review mode requires --scan")
        review_command(args.dir,args.scan)
if __name__=="__main__":main()
