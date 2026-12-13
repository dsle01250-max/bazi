#!/usr/bin/env python3
"""Read-only exact-blob redundancy and reference audit; never deletes files."""
import json
import re
import subprocess
import sys
import urllib.parse
from collections import defaultdict
from pathlib import PurePosixPath

def git(*args):
    return subprocess.check_output(["git", *args])

def audit(ref):
    sha = git("rev-parse", "--verify", ref+"^{commit}").decode().strip()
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
    # Literal scans include plain basename/stem and common URL/JSON encodings.
    # Scan Git objects, not the working tree, so long/uncheckoutable paths remain covered.
    variants = defaultdict(set)
    for path in candidates:
        for val in (path,PurePosixPath(path).name,PurePosixPath(path).stem):
            for v in {val,urllib.parse.quote(val,safe=""),urllib.parse.quote(val,safe="/"),
                      urllib.parse.quote(val,safe="").lower(),urllib.parse.quote(val,safe="/").lower(),
                      json.dumps(val,ensure_ascii=True)[1:-1]}:
                variants[v.encode("utf-8")].add(path)
    pattern = re.compile(b"|".join(re.escape(v) for v in sorted(variants,key=len,reverse=True)))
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
        for hit in pattern.finditer(data):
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
        result.append(dict(path=path,**x,refs=sorted(refs[path]-{path})))
    print("AUDIT_SUMMARY "+json.dumps(dict(head=sha,tracked_blobs=len(rows),unique_blobs=len(by_blob),
        binary_blobs=binary,candidates=len(result),no_literal_ref=sum(not x["refs"] for x in result),
        dynamic_review=sorted(dynamic)),ensure_ascii=False))
    for x in result:
        print("AUDIT_CANDIDATE "+json.dumps(x,ensure_ascii=False))
    return result

if __name__=="__main__":
    audit(sys.argv[1] if len(sys.argv)>1 else "HEAD")
