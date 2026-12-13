#!/usr/bin/env python3
"""Read-only exact-blob redundancy and reference audit; never deletes files."""
import json
import re
import subprocess
import sys
import urllib.parse
from collections import defaultdict, Counter
from pathlib import PurePosixPath

def git(*args):
    return subprocess.check_output(["git", *args])

def audit(ref):
    sha = git("rev-parse", "--verify", ref+"^{commit}").decode().strip()
    mode_setting = git("show", f"{sha}:.ci/redundancy-audit.trigger").decode("utf-8").strip()
    semantic = mode_setting.startswith("semantic-all")
    rows = {}
    for row in git("ls-tree","-rz","--full-tree",sha).split(b"\0"):
        if not row:
            continue
        meta, path = row.split(b"\t",1)
        mode, kind, blob = meta.decode().split()
        if kind == "blob":
            rows[path.decode("utf-8")] = (mode,blob)
    states = {}
    for path, (mode, blob) in rows.items():
        m = re.fullmatch(r"研究整理/(GZ\d+)_状态(?:与)?日志增量_chatgpt\.md",path)
        if m and mode == "100644":
            states.setdefault((m[1],blob),[]).append(path)
    candidates = {}
    for path, (mode, blob) in rows.items():
        m = re.fullmatch(r"(?:凭证/(GZ\d+)转GZ\d+_.+|研究整理/(GZ\d+)_.+)_chatgpt\.md",path)
        if not m or mode != "100644" or path in [p for s in states.values() for p in s]:
            continue
        keep = states.get((m[1] or m[2],blob),[])
        if len(keep)==1:
            candidates[path] = {"keep":keep[0],"blob":blob}
    if semantic:
        candidates = {}
        by_round = defaultdict(list)
        for (n, _), ps in states.items():
            by_round[n].extend(ps)
        for path, (mode, blob) in rows.items():
            m = re.fullmatch(r"凭证/(GZ\d+)转GZ\d+_.+_chatgpt\.md", path)
            if m and mode == "100644":
                ks = by_round[m[1]]
                keep = ks[0] if len(ks) == 1 else None
                candidates[path] = {"keep":keep,"blob":blob,
                    "state_blob": rows[keep][1] if keep else None}
    if not candidates:
        raise RuntimeError("no candidates in selected audit mode")
    # Literal scans include plain basename/stem and common URL/JSON encodings.
    # Scan Git objects, not the working tree, so long/uncheckoutable paths remain covered.
    variants = defaultdict(set)
    for path in candidates:
        for val in (path,PurePosixPath(path).name,PurePosixPath(path).stem):
            for v in {val,urllib.parse.quote(val,safe=""),urllib.parse.quote(val,safe="/"),
                      urllib.parse.quote(val,safe="").lower(),urllib.parse.quote(val,safe="/").lower(),
                      json.dumps(val,ensure_ascii=True)[1:-1]}:
                variants[v.encode("utf-8")].add(path)
    if semantic:
        # Match the receipt-number prefix once, then test only variants for that prefix.
        # Basename and stem suffice for full-path links as well.
        pattern = re.compile(rb"gz\d+(?:\xe8\xbd\xac|%e8%bd%ac|\\u8f6c)gz\d+_",re.I)
        prefix_variants = defaultdict(list)
        for path in candidates:
            for val in (PurePosixPath(path).name,PurePosixPath(path).stem):
                for v in {val,urllib.parse.quote(val,safe=""),json.dumps(val,ensure_ascii=True)[1:-1]}:
                    raw=v.encode().lower()
                    m=pattern.match(raw)
                    if not m:
                        raise RuntimeError("invalid receipt variant "+val)
                    prefix_variants[m.group().lower()].append((raw,path))
    else:
        pattern = re.compile(b"|".join(re.escape(v) for v in sorted(variants,key=len,reverse=True)))
    content_needed = {x["blob"] for x in candidates.values()}
    content_needed.update(x["state_blob"] for x in candidates.values() if x.get("state_blob"))
    text_blobs = {}

    by_blob = defaultdict(list)
    for path,(mode,blob) in rows.items():
        by_blob[blob].append(path)
    refs = defaultdict(set)
    binary = 0
    dynamic = set()
    proc = subprocess.Popen(["git","cat-file","--batch"],stdin=subprocess.PIPE,stdout=subprocess.PIPE)
    for blob, paths in by_blob.items():
        proc.stdin.write((blob+"\n").encode());proc.stdin.flush()
        hdr = proc.stdout.readline().split()
        if len(hdr)!=3 or hdr[1]!=b"blob":
            raise RuntimeError("failed blob read "+blob)
        size=int(hdr[2]);data=proc.stdout.read(size)
        if len(data)!=size or proc.stdout.read(1)!=b"\n":
            raise RuntimeError("short blob read "+blob)
        if b"\0" in data:
            binary+=1
            # Also inspect UTF-16 text, where present.
            if data.startswith((b"\xff\xfe",b"\xfe\xff")):
                data += data.decode("utf-16",errors="replace").encode("utf-8")
        if semantic and blob in content_needed:
            text_blobs[blob] = data.decode("utf-8")
        for hit in pattern.finditer(data):
            if semantic:
                for v,target in prefix_variants.get(hit.group().lower(),()):
                    if data[hit.start():hit.start()+len(v)].lower()==v:
                        refs[target].update(paths)
            else:
                for target in variants[hit.group()]:
                    refs[target].update(paths)
        for p in paths:
            if p.endswith((".py",".mjs",".js",".ts",".sh",".yml",".yaml",".ps1")) and (
                ("转GZ".encode() in data or "接续凭证".encode() in data) or
                ("研究整理".encode() in data and any(x in data for x in (b"glob",b"readdir",b"ls-tree",b"walk")))):
                dynamic.add(p)
    proc.stdin.close()
    if proc.wait()!=0:
        raise RuntimeError("cat-file failed")
    result=[]
    for path,x in sorted(candidates.items()):
        row = dict(path=path,**x,refs=sorted(refs[path]-{path}))
        if semantic:
            if not x["keep"]:
                row["classification"]="NO_UNIQUE_STATE"
            else:
                r=[l for l in text_blobs[x["blob"]].splitlines() if l.strip()]
                s=[l for l in text_blobs[x["state_blob"]].splitlines() if l.strip()]
                extra=list((Counter(r)-Counter(s)).elements())
                missing=list((Counter(s)-Counter(r)).elements())
                # Only a mechanical triage, not permission to delete.
                row["receipt_only_lines"]=len(extra)
                row["state_only_lines"]=len(missing)
                other=[l for l in extra if not l.startswith("# GZ")]
                state_other=[l for l in missing if not l.startswith("# GZ")]
                if x["blob"]==x["state_blob"]:
                    row["classification"]="EXACT"
                elif not other:
                    row["classification"]="RECEIPT_LINES_SUBSET"
                elif len(other)==1 and not state_other and other[0].startswith("有限") and r[-1]==other[0]:
                    row["classification"]="HEADER_AND_SINGLE_PLAN_ONLY"
                else:
                    row["classification"]="SEMANTIC_REVIEW"
        result.append(row)
    print("AUDIT_SUMMARY "+json.dumps(dict(head=sha,tracked_blobs=len(rows),unique_blobs=len(by_blob),
        binary_blobs=binary,mode="semantic_all" if semantic else "exact",candidates=len(result),no_literal_ref=sum(not x["refs"] for x in result),
        classification_counts=dict(Counter(x.get("classification","EXACT") for x in result)),
        dynamic_review=sorted(dynamic)),ensure_ascii=False))
    for x in result:
        print("AUDIT_CANDIDATE "+json.dumps(x,ensure_ascii=False))
    return result

if __name__=="__main__":
    audit(sys.argv[1] if len(sys.argv)>1 else "HEAD")
