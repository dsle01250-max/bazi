#!/usr/bin/env python3
"""Read-only exact-blob redundancy and reference audit; never deletes files."""
import json
import re
import subprocess
import sys
import tempfile
import urllib.parse
from collections import defaultdict, Counter
from pathlib import Path, PurePosixPath

def git(*args):
    return subprocess.check_output(["git", *args])

def validate_intake(sha):
    """Run the KCI intake generator from Git objects in a temp tree and compare outputs."""
    base = "书籍/_道经北斗南斗+开普勒_intake"
    script_path = "工具/道经北斗南斗开普勒intake完整蒸馏_codex.py"
    outputs = [
        f"{base}/文件版本质量审计_20260829_道经北斗南斗开普勒_codex.tsv",
        f"{base}/单元索引_20260829_道经北斗南斗开普勒_codex.tsv",
        f"{base}/北斗九星南斗六司功能表_20260829_codex.tsv",
        f"{base}/蒸馏_20260829_道经北斗南斗开普勒专题intake_codex.md",
    ]
    with tempfile.TemporaryDirectory(prefix="kci-intake-") as tmp:
        root = Path(tmp)
        paths = [p.decode("utf-8") for p in git("ls-tree","-r","-z","--name-only",sha,"--",base).split(bytes([0])) if p]
        for path in paths:
            if not path.endswith(".txt"):
                continue
            dest = root / path
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes(git("show",f"{sha}:{path}"))
        script = root / script_path
        script.parent.mkdir(parents=True, exist_ok=True)
        script.write_bytes(git("show",f"{sha}:{script_path}"))
        run = subprocess.run([sys.executable,"-X","utf8",str(script)],cwd=root,
                             stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True)
        if run.returncode:
            raise RuntimeError("KCI intake smoke test failed: "+run.stdout[-2000:]+run.stderr[-2000:])
        for path in outputs:
            generated = (root / path).read_bytes()
            expected = git("show",f"{sha}:{path}")
            if generated != expected:
                raise RuntimeError("KCI intake generated output differs from committed blob: "+path)
    print("KCI_INTAKE_SMOKE_TEST success; all four generated outputs match committed blobs")


def validate_kaiyuan_alias_helper(sha):
    """Compile all four corpus readers and test the shared Kaiyuan alias map."""
    helper_path = "工具/七政四余复原引擎/kaiyuan_duplicate_aliases.py"
    test_path = "工具/七政四余复原引擎/test_kaiyuan_duplicate_aliases.py"
    scripts = [
        helper_path, test_path,
        "工具/七政四余复原引擎/dian_28xiu_sevenluminary_origin.py",
        "工具/七政四余复原引擎/dian_lower_bound_tang_chain.py",
        "工具/七政四余复原引擎/distill_coverage_dashboard.py",
        "工具/蒸馏覆盖矩阵_codex.py",
    ]
    with tempfile.TemporaryDirectory(prefix="kaiyuan-alias-test-") as tmp:
        root = Path(tmp)
        for path in scripts:
            dest = root / path
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes(git("show",f"{sha}:{path}"))
        py_files = [str(root / path) for path in scripts]
        compiled = subprocess.run([sys.executable,"-m","py_compile",*py_files],cwd=root,
                                   stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True)
        if compiled.returncode:
            raise RuntimeError("Kaiyuan reader py_compile failed: "+compiled.stdout[-2000:]+compiled.stderr[-2000:])
        tested = subprocess.run([sys.executable,str(root / test_path)],cwd=root,
                                stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True)
        if tested.returncode:
            raise RuntimeError("Kaiyuan alias mapping test failed: "+tested.stdout[-2000:]+tested.stderr[-2000:])
    print("KAIYUAN_ALIAS_DEDUP_TEST success")


def validate_memo_alias_map(sha, tree_rows, memo_groups):
    """Ensure the durable memo alias map matches the current 33 same-Blob groups."""
    mapping_path = "研究整理/备忘同Blob路径映射_20261215_chatgpt.tsv"
    text = git("show",f"{sha}:{mapping_path}").decode("utf-8")
    lines = [line for line in text.splitlines() if line]
    if not lines:
        raise RuntimeError("memo alias map is empty")
    header = lines[0].split(chr(9))
    expected_columns = ["group_id","shared_blob_sha","unique_blob_bytes","path","path_role",
                        "reference_count","reference_class","disposition"]
    if header != expected_columns:
        raise RuntimeError("memo alias map schema drift: " + repr(header))
    actual = {}
    group_paths = defaultdict(set)
    for line in lines[1:]:
        fields = line.split(chr(9))
        if len(fields) != len(header):
            raise RuntimeError("memo alias map malformed row")
        row = dict(zip(header,fields))
        path = row["path"]
        if path in actual:
            raise RuntimeError("memo alias map duplicate path: " + path)
        actual[path] = row["shared_blob_sha"]
        group_paths[row["group_id"]].add(path)
        if row["disposition"] != "RETAIN_PATH_ROLE_NO_STUB" or not row["path_role"]:
            raise RuntimeError("memo alias map disposition/role drift: " + path)
        if path not in tree_rows or tree_rows[path][1] != row["shared_blob_sha"]:
            raise RuntimeError("memo alias map blob mismatch: " + path)
    expected = {path: blob for blob, paths in memo_groups.items() for path in paths}
    if actual != expected or len(group_paths) != 33 or len(actual) != 71:
        raise RuntimeError("memo alias map closure drift: groups=%d paths=%d expected=%d" %
                           (len(group_paths),len(actual),len(expected)))
    print("MEMO_ALIAS_MAP_TEST success: 33 groups / 71 role paths; all blobs match")


def validate_cross_category_alias_map(sha, tree_rows, cross_specs):
    """Validate the intentional book-index / skill-reference same-Blob pair."""
    mapping_path = "研究整理/跨目录同Blob路径映射_20261215_chatgpt.tsv"
    text = git("show",f"{sha}:{mapping_path}").decode("utf-8")
    lines = [line for line in text.splitlines() if line]
    if not lines:
        raise RuntimeError("cross-category alias map is empty")
    header = lines[0].split(chr(9))
    expected_header = ["group_id","shared_blob_sha","bytes","path","path_role",
                       "reference_count","reference_paths","reference_scan_commit","disposition"]
    if header != expected_header:
        raise RuntimeError("cross-category map schema drift: " + repr(header))
    actual = {}
    for line in lines[1:]:
        fields = line.split(chr(9))
        if len(fields) != len(header):
            raise RuntimeError("cross-category map malformed row")
        row = dict(zip(header,fields))
        actual[row["path"]] = (row["shared_blob_sha"],row["path_role"])
        if row["disposition"] != "RETAIN_PATH_ROLE_NO_STUB":
            raise RuntimeError("cross-category path disposition drift: " + row["path"])
        if row["path"] not in tree_rows or tree_rows[row["path"]][1] != row["shared_blob_sha"]:
            raise RuntimeError("cross-category path Blob mismatch: " + row["path"])
    expected = {path:(tree_rows[path][1],role) for path,role in cross_specs}
    if actual != expected or len(actual) != 2:
        raise RuntimeError("cross-category alias map closure drift")
    print("CROSS_CATEGORY_ALIAS_MAP_TEST success: book index and skill-local reference remain same Blob")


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
    # Full-tree alias closure for the 33 memo duplicate-blob groups and KCI paper alias.
    memo_by_blob = defaultdict(list)
    for path, (mode, blob) in rows.items():
        if mode == "100644" and path.startswith("备忘/"):
            memo_by_blob[blob].append(path)
    memo_groups = {blob: sorted(paths) for blob, paths in memo_by_blob.items() if len(paths) > 1}
    memo_extra = sum(len(paths)-1 for paths in memo_groups.values())
    if len(memo_groups) != 33 or memo_extra != 38:
        raise RuntimeError("memo duplicate baseline drift: groups=%d extra=%d" % (len(memo_groups), memo_extra))
    validate_memo_alias_map(sha, rows, memo_groups)
    kci_canonical = "书籍/_道经北斗南斗+开普勒_intake/KCI_徐子平_命课学_论文.txt"
    kci_alias = "书籍/_道经北斗南斗+开普勒_intake/KCI_조선命課學徐子平_论文.txt"
    kci_paths = [kci_canonical, kci_alias]
    if any(path not in rows or rows[path][0] != "100644" for path in kci_paths):
        raise RuntimeError("KCI canonical/alias paths missing")
    kci_group_paths = sorted(kci_paths)
    canonical_blob = rows[kci_canonical][1]
    alias_blob = rows[kci_alias][1]
    if canonical_blob != "8405577fbfd509c1efbe51507dbe10da6741a4bb" or canonical_blob == alias_blob:
        raise RuntimeError("KCI canonical blob or alias stub state drift")
    alias_text = git("cat-file", "blob", alias_blob).decode("utf-8")
    if any(token not in alias_text for token in (
        "# 兼容别名：KCI《徐子平》论文",
        "KCI_徐子平_命课学_论文.txt",
        "8405577fbfd509c1efbe51507dbe10da6741a4bb",
        "678700f3f985a9121036191edfa97fcd98461e1f9d9086ae6d3f76e87647d787",
        "不含论文正文",
    )):
        raise RuntimeError("KCI compatibility stub contract drift")
    kci_group_count = 1
    alias_meta = {}
    for blob, paths in memo_groups.items():
        for path in paths:
            alias_meta[path] = {"kind":"memo_same_blob","blob":blob,"group_paths":paths}
    for path in kci_paths:
        alias_meta[path] = {"kind":"KCI_paper_compatibility_pair","blob":rows[path][1],"group_paths":kci_group_paths}

    chapter_pair_specs = [
        ("ch583","ch584","WYG_043-7a–043-7b"),
        ("ch1112","ch1113","WYG_069-8a"),
        ("ch1256","ch1257","WYG_072-2b"),
        ("ch1656","ch1666","WYG_090-1a–090-1b"),
        ("ch1657","ch1667","WYG_090-1b–090-2a"),
        ("ch1658","ch1668","WYG_090-2b"),
        ("ch1659","ch1669","WYG_090-2b–090-3a"),
        ("ch1660","ch1670","WYG_090-3a"),
        ("ch1661","ch1671","WYG_090-3a–090-3b"),
        ("ch1662","ch1672","WYG_090-3b"),
        ("ch1663","ch1673","WYG_090-3b–090-4a"),
        ("ch1664","ch1674","WYG_090-4a"),
        ("ch1665","ch1675","WYG_090-4a"),
        ("ch2043","ch2044","WYG_113-28b"),
        ("ch2201","ch2202","WYG_120-3b–120-4a"),
    ]
    chapter_blob_groups = defaultdict(list)
    for path, (mode, blob) in rows.items():
        if mode == "100644" and re.fullmatch(r"书籍/开元占经/ch\d+\.txt", path):
            chapter_blob_groups[blob].append(path)
    chapter_duplicate_groups = {blob: sorted(paths) for blob, paths in chapter_blob_groups.items() if len(paths) > 1}
    if len(chapter_duplicate_groups) != 15 or sum(len(paths)-1 for paths in chapter_duplicate_groups.values()) != 15:
        raise RuntimeError("Kaiyuan chapter duplicate baseline drift: groups=%d extra=%d" %
                           (len(chapter_duplicate_groups), sum(len(paths)-1 for paths in chapter_duplicate_groups.values())))
    chapter_meta = {}
    for canonical_id, alias_id, folio in chapter_pair_specs:
        canonical_path = "书籍/开元占经/" + canonical_id + ".txt"
        alias_path = "书籍/开元占经/" + alias_id + ".txt"
        if canonical_path not in rows or alias_path not in rows or rows[canonical_path][1] != rows[alias_path][1]:
            raise RuntimeError("Kaiyuan chapter pair blob drift: " + canonical_id + "/" + alias_id)
        pair_paths = sorted([canonical_path, alias_path])
        for path in pair_paths:
            meta = {"kind":"kaiyuan_exact_duplicate_pair","blob":rows[path][1],
                    "group_paths":pair_paths,"source_folio":folio}
            alias_meta[path] = meta
            chapter_meta[path] = meta
    if len(chapter_meta) != 30:
        raise RuntimeError("Kaiyuan chapter path count drift: " + str(len(chapter_meta)))

    cross_category_specs = [
        ("书籍/_蒸馏总索引_20260826_hermes.tsv","book_distillation_index"),
        ("工具/skills/mingli-paipan/references/技法蒸馏表.tsv","skill_local_reference"),
    ]
    cross_paths = [x[0] for x in cross_category_specs]
    if any(path not in rows for path in cross_paths) or rows[cross_paths[0]][1] != rows[cross_paths[1]][1]:
        raise RuntimeError("cross-category same-Blob pair drift")
    cross_blob = rows[cross_paths[0]][1]
    validate_cross_category_alias_map(sha, rows, cross_category_specs)
    for path, role in cross_category_specs:
        alias_meta[path] = {"kind":"cross_category_same_blob_pair","blob":cross_blob,
                            "group_paths":cross_paths,"path_role":role}

    all_blob_groups = defaultdict(list)
    for path, (mode, blob) in rows.items():
        if mode == "100644":
            all_blob_groups[blob].append(path)
    global_duplicate_groups = {blob: sorted(paths) for blob, paths in all_blob_groups.items() if len(paths) > 1}
    expected_duplicate_blobs = set(memo_groups) | set(chapter_duplicate_groups) | {cross_blob}
    expected_duplicate_paths = {p for paths in global_duplicate_groups.values() for p in paths}
    if set(global_duplicate_groups) != expected_duplicate_blobs or len(global_duplicate_groups) != 49:
        raise RuntimeError("global duplicate Blob group drift: groups=%d expected=49" % len(global_duplicate_groups))
    global_extra_paths = sum(len(paths)-1 for paths in global_duplicate_groups.values())
    if global_extra_paths != 54 or len(expected_duplicate_paths) != 103:
        raise RuntimeError("global duplicate Blob path drift: extra=%d paths=%d" % (global_extra_paths,len(expected_duplicate_paths)))
    print("GLOBAL_DUPLICATE_BLOB_SUMMARY " + json.dumps(dict(groups=len(global_duplicate_groups),
        paths=len(expected_duplicate_paths),extra_paths=global_extra_paths,memo_groups=len(memo_groups),
        memo_paths=sum(len(x) for x in memo_groups.values()),kaiyuan_groups=len(chapter_duplicate_groups),
        kaiyuan_paths=len(chapter_meta),cross_category_groups=1,cross_category_paths=2),ensure_ascii=False))

    alias_variants = defaultdict(set)
    for path in alias_meta:
        for val in (path, PurePosixPath(path).name, PurePosixPath(path).stem):
            encodings = {val, urllib.parse.quote(val,safe=""), urllib.parse.quote(val,safe="/"),
                         urllib.parse.quote(val,safe="").lower(), urllib.parse.quote(val,safe="/").lower(),
                         json.dumps(val,ensure_ascii=True)[1:-1]}
            for variant in encodings:
                alias_variants[variant.encode("utf-8")].add(path)
    alias_pattern = re.compile(b"|".join(re.escape(v) for v in sorted(alias_variants,key=len,reverse=True)))
    alias_refs = defaultdict(set)
    alias_path_refs = defaultdict(set)
    alias_dynamic = set()
    kaiyuan_dynamic = set()
    for target in alias_meta:
        vals = {target, PurePosixPath(target).name, PurePosixPath(target).stem}
        vals.update(urllib.parse.quote(v,safe="") for v in list(vals))
        vals.update(urllib.parse.quote(v,safe="/") for v in list(vals))
        vals.update(json.dumps(v,ensure_ascii=True)[1:-1] for v in list(vals))
        for other_path in rows:
            if other_path != target and any(v and v in other_path for v in vals):
                alias_path_refs[target].add(other_path)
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
        for hit in alias_pattern.finditer(data):
            for target in alias_variants[hit.group()]:
                alias_refs[target].update(paths)
        for p in paths:
            if p.endswith((".py",".mjs",".js",".ts",".sh",".yml",".yaml",".ps1")):
                if any(marker in data for marker in ("KCI_".encode(), "徐子平".encode(), "命課學".encode(), "命课学".encode())):
                    alias_dynamic.add(p)
                if "备忘".encode() in data and any(marker in data for marker in (b"glob",b"readdir",b"ls-tree",b"walk",b"rglob")):
                    alias_dynamic.add(p)
                if not p.endswith("audit_research_redundancy.py") and "开元占经".encode("utf-8") in data and any(
                    marker in data for marker in (b"glob",b"rglob",b"read_text",b"open(",b"iterdir",b"ls-tree")
                ):
                    kaiyuan_dynamic.add(p)
                if not p.endswith("audit_research_redundancy.py") and any(
                    marker in data for marker in (b"ch583.txt",b"ch584.txt",b"ch1112.txt",b"ch1113.txt",
                        b"ch1256.txt",b"ch1257.txt",b"ch1656.txt",b"ch1666.txt",b"ch2043.txt",b"ch2044.txt",
                        b"ch2201.txt",b"ch2202.txt")
                ):
                    kaiyuan_dynamic.add(p)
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
    alias_rows = []
    for path in sorted(alias_meta):
        meta = alias_meta[path]
        refs_for_path = (alias_refs[path] | alias_path_refs[path]) - {path}
        refs_for_path = {p for p in refs_for_path if rows[p][1] != meta["blob"]}
        row = dict(path=path, kind=meta["kind"], blob=meta["blob"], group_paths=meta["group_paths"],
                   source_folio=meta.get("source_folio"), path_role=meta.get("path_role"), reference_paths=sorted(refs_for_path), reference_count=len(refs_for_path))
        alias_rows.append(row)
    print("ALIAS_CLOSURE_SUMMARY " + json.dumps(dict(head=sha, memo_groups=len(memo_groups), memo_paths=sum(len(x) for x in memo_groups.values()),
        memo_extra_paths=memo_extra, kci_groups=kci_group_count, kci_paths=len(kci_paths), kci_status="COMPATIBILITY_STUB", kaiyuan_duplicate_pairs=len(chapter_pair_specs), kaiyuan_paths=len(chapter_meta), cross_category_groups=1, cross_category_paths=2, global_duplicate_groups=49, global_duplicate_extra_paths=54,
        alias_paths=len(alias_meta), paths_with_references=sum(bool(x["reference_count"]) for x in alias_rows),
        unique_reference_paths=len({p for x in alias_rows for p in x["reference_paths"]}), dynamic_code_review=sorted(alias_dynamic)),ensure_ascii=False))
    for row in alias_rows:
        print("ALIAS_CLOSURE " + json.dumps(row,ensure_ascii=False))
    print("ALIAS_DYNAMIC_REVIEW " + json.dumps(sorted(alias_dynamic),ensure_ascii=False))
    print("KAIYUAN_DYNAMIC_REVIEW " + json.dumps(sorted(kaiyuan_dynamic),ensure_ascii=False))
    for canonical_id, alias_id, folio in chapter_pair_specs:
        print("KAIYUAN_SOURCE_MAP " + json.dumps(dict(canonical=canonical_id,alias=alias_id,source_folio=folio),ensure_ascii=False))
    print("CROSS_CATEGORY_ALIAS_MAP " + json.dumps([dict(path=p,role=role,blob=cross_blob) for p,role in cross_category_specs],ensure_ascii=False))
    validate_intake(sha)
    validate_kaiyuan_alias_helper(sha)
    return result

if __name__=="__main__":
    audit(sys.argv[1] if len(sys.argv)>1 else "HEAD")
