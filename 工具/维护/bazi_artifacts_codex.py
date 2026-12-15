"""Read-only by default. Audit one fixed bazi Actions batch; never prune by prefix alone."""
import argparse
import collections
import datetime as dt
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import time
import zipfile

REPO = "dsle01250-max/bazi"
REPO_ID = 1386171990
BRANCH = "chatgpt/astrology-lineage"
WORKFLOW = ".github/workflows/research-assets-acceptance.yml"
STANDARD = "d963fd53f6aaa8c460f55491b9e96859a0d3400d"
LAST = "556a2a30a2ba20d94f8659977722cea6b089d6f8"
CUTOFF = "2026-12-13T04:34:08Z"
BATCH = "f76aafc3d799145309c956dae5c4e980b6f466bcf1d3cdc602a99a2283b9d666"
LATEST = {16656765866, 16654746454}
# Positive references in the 13 remote branch tips audited on 2026-12-15.
REFERENCED = {15713132874, 15713347617, 15714163758, 15714191351, 15737867409, 15831966062, 16654746454, 16656765866}
RUN_REFS = {
    47096793690, 47097220481, 47098058963, 47098540825, 47099546182, 47120600886,
    47133221100, 47134266392, 47135237862, 47136513859, 47141085299, 47142846364,
    47143587364, 47144379998, 47145278457, 47146175595, 47147041835, 47149345123,
    47150498075, 47151419177, 47152343441, 47153572362, 47154498532, 47155404176,
    47156312361, 47156899311, 47157706614, 47158380694, 47158999721, 47159810762,
    47160510883, 47161165432, 47161822154, 47162878160, 47163537152, 47164327108,
    47168097008, 47168883699, 47169661729, 47170385732, 47171481903, 47172361002,
    47201913094, 47317058407, 47317619218, 47318210366, 47320150411, 47323510147,
    47324691652, 47329203095, 47336604745, 47337923842, 47341287449, 47420694975,
    47423478766, 47428457124, 47429915847, 47431524116, 47633747454, 47667917532,
    47675136551, 47695382471, 47961209858, 48133728939, 48142563108, 48293218137,
    48413904612, 48417220020, 48419266865, 48453990460, 48454957950, 48598791777,
    48601685317, 48604977780, 48648528878, 48649122188, 48662709776, 48676206912,
    48702757671, 48714997237, 49067155033,
}
ART = ("id", "name", "size_in_bytes", "digest", "expired", "created_at", "expires_at")
RUN = ("id", "workflow_id", "run_number", "run_attempt", "path", "head_branch", "head_sha",
       "event", "status", "conclusion")
MAX_BATCH = 10


def require(ok, message):
    if not ok:
        raise ValueError(message)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def gh(endpoint, *, delete=False):
    # No configurable repository, host, arbitrary delete route, token logging or retries.
    if delete:
        require(re.fullmatch(r"/actions/artifacts/[1-9]\d*", endpoint), "Invalid delete route")
    args = ["gh", "api", "--hostname", "github.com", "--method", "DELETE" if delete else "GET"]
    if delete:
        args.append("--include")
    proc = subprocess.run([*args, "repos/" + REPO + endpoint], capture_output=True,
                          timeout=120, env={**os.environ, "GH_PROMPT_DISABLED": "1"})
    require(proc.returncode == 0, f"gh failed: {REPO}{endpoint}; check auth, permissions and rate limits")
    if delete:
        require(re.match(rb"HTTP/\S+ 204\b", proc.stdout), "Missing HTTP 204; stop and verify manually")
    return proc.stdout


def get(endpoint):
    return json.loads(gh(endpoint))


def repo_check():
    r = get("")
    require((r["id"], r["full_name"], r["archived"]) == (REPO_ID, REPO, False), "Wrong repository")


def pages(kind, folder):
    key = "artifacts" if kind == "a" else "workflow_runs"
    result = {}
    total = None
    page = 1
    while total is None or len(result) < total:
        if folder:
            doc = json.loads((folder / f"{kind}{page}.json").read_bytes())
        else:
            path = "artifacts" if kind == "a" else "runs"
            doc = get(f"/actions/{path}?per_page=100&page={page}")
        if total is None:
            total = doc["total_count"]
        require(total == doc["total_count"] and len(doc[key]) == min(100, total - len(result)),
                f"Incomplete or changing {key} page {page}")
        for obj in doc[key]:
            require(type(obj["id"]) is int and obj["id"] not in result, "Duplicate or invalid ID")
            result[obj["id"]] = obj
        page += 1
    return result


def row(a, run):
    link = a["workflow_run"]
    require(link["id"] == run["id"] and link["head_sha"] == run["head_sha"]
            and link["head_branch"] == run["head_branch"], "Artifact/run mismatch")
    require(link["repository_id"] == run["repository"]["id"] == REPO_ID
            and link["head_repository_id"] == run["head_repository"]["id"] == REPO_ID,
            "Repository identity mismatch")
    return {**{k: a[k] for k in ART}, "run": {k: run[k] for k in RUN}}


def fingerprint(rows):
    lines = [":".join(map(str, (a["id"], a["digest"], a["size_in_bytes"], a["run"]["id"],
                              a["run"]["head_sha"], a["created_at"])))
             for a in sorted(rows, key=lambda x: x["id"])]
    return sha("\n".join(lines).encode())


def workflow_blobs(rows):
    # One local Git request. Missing history never counts as a reviewed workflow.
    names = "".join(f"{a['run']['head_sha']}:{WORKFLOW}\n" for a in rows)
    result = subprocess.run(["git", "cat-file", "--batch-check=%(objectname) %(objecttype)"],
                            input=names, capture_output=True, text=True, check=True,
                            env={**os.environ, "GIT_NO_REPLACE_OBJECTS": "1", "GIT_NO_LAZY_FETCH": "1"})
    lines = result.stdout.splitlines()
    require(len(lines) == len(rows) and all(line.endswith(" blob") for line in lines),
            f"Fetch full {BRANCH} history first, including {LAST}")
    return [line.split()[0] for line in lines]


def reasons(a, blob):
    r = a["run"]
    flags = []
    if a["id"] in LATEST:
        flags.append("latest-two")
    if a["id"] in REFERENCED or r["id"] in RUN_REFS:
        flags.append("cited")
    if blob != STANDARD:
        flags.append("nonstandard-workflow")
    if r["status"] != "completed" or r["conclusion"] != "success":
        flags.append("not-success")
    if not (r["workflow_id"] == 439533417 and r["path"] == WORKFLOW and r["event"] == "push"
            and r["head_branch"] == BRANCH and r["run_attempt"] == 1 and 2 <= r["run_number"] <= 1079
            and a["name"] == "research-acceptance-" + r["head_sha"] and a["expired"] is False
            and re.fullmatch(r"sha256:[0-9a-f]{64}", a["digest"] or "")):
        flags.append("unverified")
    return flags


def classify(rows):
    require(len(rows) == 1078 and fingerprint(rows) == BATCH, "Batch differs from audited 1,078; stop")
    require(len({r["id"] for r in rows}) == len(rows), "Duplicate artifact ID")
    return [{**a, "workflow_blob": blob, "keep": reasons(a, blob)}
            for a, blob in zip(rows, workflow_blobs(rows))]


def audit(folder=None):
    if not folder:
        repo_check()
    artifacts = pages("a", folder)
    runs = pages("r", folder)
    rows, excluded = [], []
    for a in artifacts.values():
        link = a.get("workflow_run") or {}
        if link.get("head_branch") != BRANCH or a["created_at"] > CUTOFF:
            excluded.append(a["id"])
            continue
        rows.append(row(a, runs[link["id"]]))
    checked = classify(sorted(rows, key=lambda a: (a["created_at"], a["id"])))
    return {"repository": REPO, "repository_id": REPO_ID, "batch": BATCH,
            "source": "offline-read-only" if folder else "live-gh", "runs": len(runs),
            "out_of_scope_ids": sorted(excluded), "items": checked}


def encode(plan):
    return (json.dumps(plan, ensure_ascii=False, sort_keys=True, separators=(",", ":")) + "\n").encode()


def report(plan, out):
    items = plan["items"]
    candidates = [a for a in items if not a["keep"]]
    data = encode(plan)
    print("DRY-RUN, no deletes.", plan["source"], "Runs:", plan["runs"])
    print("Excluded:", len(plan["out_of_scope_ids"]), "Old:", len(items),
          "Protected:", len(items) - len(candidates), "Candidates:", len(candidates))
    print("Overlapping protections:", dict(collections.Counter(x for a in items for x in a["keep"])))
    print("Candidate bytes:", sum(a["size_in_bytes"] for a in candidates))
    print("Plan SHA-256:", sha(data))
    if out:
        out.mkdir(parents=True, exist_ok=False)
        (out / "plan.json").write_bytes(data)
        with (out / "review.tsv").open("x", encoding="utf-8", newline="\n") as f:
            print("id\trun_id\trun_number\tbytes\tcreated_at\tcommit\tkeep_or_review", file=f)
            for a in items:
                r = a["run"]
                print(a["id"], r["id"], r["run_number"], a["size_in_bytes"], a["created_at"],
                      r["head_sha"], ",".join(a["keep"]) or "REVIEW", sep="\t", file=f)

def select(data, digest, ids):
    require(sha(data) == digest, "Plan SHA-256 mismatch")
    plan = json.loads(data)
    require(plan["source"] == "live-gh" and plan["repository"] == REPO
            and plan["repository_id"] == REPO_ID and plan["batch"] == BATCH,
            "Only a live bazi plan can be used")
    require(1 <= len(ids) <= MAX_BATCH and len(set(ids)) == len(ids), "Specify 1-10 unique IDs")
    items = plan["items"]
    require(classify(items) == items, "Workflow or retention decision changed")
    allowed = {a["id"]: a for a in items if not a["keep"]}
    require(all(i in allowed for i in ids), "Protected or unknown ID")
    return [allowed[i] for i in ids]


def recheck(item):
    a = get(f"/actions/artifacts/{item['id']}")
    run = get(f"/actions/runs/{item['run']['id']}")
    current = row(a, run)
    require({**current, "keep": [], "workflow_blob": STANDARD} == item
            and not reasons(current, STANDARD), "Live metadata changed")
    expiry = dt.datetime.fromisoformat(a["expires_at"].replace("Z", "+00:00"))
    require(expiry > dt.datetime.now(dt.timezone.utc), "Artifact expired")


def check_zip(file, item):
    require(file.is_file() and not file.is_symlink() and file.stat().st_size == item["size_in_bytes"]
            and "sha256:" + sha(file.read_bytes()) == item["digest"], "Missing or mismatched backup")
    with zipfile.ZipFile(file) as z:
        require(0 < sum(i.file_size for i in z.infolist()) < 512 * 1024**2
                and z.testzip() is None, "ZIP integrity failed")
        require(z.namelist().count("acceptance-report.json") == 1, "Missing or duplicate report")
        report = json.loads(z.read("acceptance-report.json"))
        require(report["head"] == item["run"]["head_sha"] and report["status"] == "PASS"
                and report["failed"] == 0, "Wrong commit or unsuccessful acceptance report")


def confirm(ids):
    phrase = f"DELETE {REPO} " + ",".join(map(str, ids))
    require(sys.stdin.isatty() and input(f"Irreversible. Type exactly: {phrase}\n> ") == phrase,
            "Confirmation refused")


def record(log, digest, key, state):
    log.write(json.dumps({"time": dt.datetime.now(dt.timezone.utc).isoformat(),
                          "id": key, "plan": digest, "state": state}) + "\n")
    log.flush()
    os.fsync(log.fileno())


def batch(items, store, digest, delete=False):
    repo_check()
    store.mkdir(parents=True, exist_ok=True)
    # Preflight every selected ID before the first irreversible request.
    for item in items:
        recheck(item)
        file = store / f"{item['id']}.zip"
        if not delete and not file.exists():
            data = gh(f"/actions/artifacts/{item['id']}/zip")
            require("sha256:" + sha(data) == item["digest"], "Downloaded archive digest mismatch")
            with file.open("xb") as f:
                f.write(data)
        check_zip(file, item)
        print("Verified ZIP:", file)
    if not delete:
        return
    confirm([a["id"] for a in items])
    with (store / "deletions.jsonl").open("a", encoding="utf-8") as log:
        for item in items:
            key = item["id"]
            check_zip(store / f"{key}.zip", item)
            recheck(item)
            record(log, digest, key, "request")
            gh(f"/actions/artifacts/{key}", delete=True)
            record(log, digest, key, "http-204")
            print("HTTP 204:", key)
            time.sleep(1)


def main():
    p = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    mode = p.add_mutually_exclusive_group()
    mode.add_argument("--dry-run", action="store_true", help="default: read only")
    mode.add_argument("--backup", action="store_true", help="download selected archives, no deletion")
    mode.add_argument("--delete", action="store_true", help="requires verified ZIPs and typed confirmation")
    p.add_argument("--snapshot", type=Path, help="audit saved GitHub pages offline; cannot authorize deletion")
    p.add_argument("--out", type=Path, help="new local audit directory outside the repository")
    p.add_argument("--plan", type=Path)
    p.add_argument("--plan-sha256")
    p.add_argument("--ids", type=int, nargs="+")
    p.add_argument("--store", type=Path, help="local backup directory outside the repository")
    args = p.parse_args()
    root = Path(subprocess.check_output(["git", "rev-parse", "--show-toplevel"], text=True).strip()).resolve()
    for folder in (args.out, args.store):
        require(not folder or not folder.resolve().is_relative_to(root), "Keep audit files outside Git")
    requested = [args.plan, args.plan_sha256, args.ids, args.store]
    if args.backup or args.delete:
        require(all(requested) and not args.snapshot and not args.out,
                "Need --plan, --plan-sha256, --ids and --store; no --snapshot or --out")
        items = select(args.plan.read_bytes(), args.plan_sha256, args.ids)
        batch(items, args.store, args.plan_sha256, args.delete)
    else:
        require(not any(requested), "Audit accepts only --snapshot and --out")
        report(audit(args.snapshot), args.out)


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError, TypeError, RuntimeError,
            subprocess.SubprocessError, zipfile.BadZipFile) as error:
        sys.exit(f"STOP: {error}")
