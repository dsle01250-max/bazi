#!/usr/bin/env python3
"""Read-only reference and dynamic-reader audit for high-churn continuity files."""
import json
import re
import subprocess
import sys
from collections import defaultdict

TARGETS = {
    "research-log.md": r"research-log\.md",
    "状态.md": r"状态\.md",
    "凭证/研究资产迁移接续_chatgpt.md": r"研究资产迁移接续_chatgpt\.md",
    "协作看板_多智能体.md": r"协作看板_多智能体\.md",
    "AGENTS.md": r"AGENTS\.md",
}
TARGET_SELF_PATHS = {
    "research-log.md": {"research-log.md", "工具/维护/audit_high_churn_consumers.py", "工具/维护/test_audit_high_churn_consumers.py"},
    "状态.md": {"状态.md", "工具/维护/audit_high_churn_consumers.py", "工具/维护/test_audit_high_churn_consumers.py"},
    "凭证/研究资产迁移接续_chatgpt.md": {"凭证/研究资产迁移接续_chatgpt.md", "工具/维护/audit_high_churn_consumers.py", "工具/维护/test_audit_high_churn_consumers.py"},
    "协作看板_多智能体.md": {"协作看板_多智能体.md", "工具/维护/audit_high_churn_consumers.py", "工具/维护/test_audit_high_churn_consumers.py"},
    "AGENTS.md": {"AGENTS.md", "工具/维护/audit_high_churn_consumers.py", "工具/维护/test_audit_high_churn_consumers.py"},
}
CODE_GLOBS = [
    "*.py", "*.js", "*.mjs", "*.ts", "*.sh", "*.yml", "*.yaml", "*.ps1",
]
DYNAMIC_PATTERN = r"(glob\(|rglob\(|os\.walk|Path\.walk|iterdir\(|readdir\(|ls-tree|git show|git grep)"
ROOT_PATTERN = r"(research-log\.md|状态\.md|研究资产迁移接续|协作看板|AGENTS\.md|研究整理|凭证|备忘|实验)"


def git(*args):
    result = subprocess.run(
        ["git", *args], stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False
    )
    if result.returncode not in (0, 1):
        raise RuntimeError(
            "git " + " ".join(args) + " failed: "
            + result.stderr.decode("utf-8", "replace")[-2000:]
        )
    return result.stdout


def grep_lines(pattern, sha, globs=None):
    command = ["-c", "core.quotePath=false", "grep", "-n", "-I", "-E", pattern, sha, "--"]
    if globs:
        command.extend(globs)
    raw = git(*command)
    rows = []
    for line in raw.decode("utf-8", "replace").splitlines():
        parts = line.split(":", 3)
        if len(parts) == 4:
            rows.append({
                "path": parts[1],
                "line": int(parts[2]) if parts[2].isdigit() else None,
                "text": parts[3].strip()[:240],
            })
    return rows


def grep_files(pattern, sha, globs=None):
    command = ["-c", "core.quotePath=false", "grep", "-l", "-I", "-E", pattern, sha, "--"]
    if globs:
        command.extend(globs)
    raw = git(*command)
    result = set()
    for line in raw.decode("utf-8", "replace").splitlines():
        if ":" in line:
            result.add(line.split(":", 1)[1])
    return result


def classify(path):
    name = path.rsplit("/", 1)[-1]
    if name.startswith("test_") or name.endswith(("_test.py", ".test.js", ".spec.js")) or "/tests/" in path:
        return "test"
    if path.startswith(".github/workflows/") or path.startswith(".ci/"):
        return "workflow"
    if path in {"AGENTS.md", "CLAUDE.md", "GEMINI.md"} or path.startswith((".claude/", ".codex/")):
        return "agent_contract"
    if path.endswith((".py", ".js", ".mjs", ".ts", ".sh", ".yml", ".yaml", ".ps1")):
        return "code"
    return "documentation_or_data"


def main():
    if len(sys.argv) < 2:
        raise SystemExit("usage: audit_high_churn_consumers.py <commit-sha>")
    sha = sys.argv[1]
    tree_paths = git("ls-tree", "-r", "--name-only", "-z", sha).decode(
        "utf-8", "replace"
    ).split("\0")
    tree_paths = [path for path in tree_paths if path]

    direct = {}
    for label, pattern in TARGETS.items():
        rows = [
            row for row in grep_lines(pattern, sha)
            if row["path"] not in TARGET_SELF_PATHS[label]
        ]
        files = sorted({row["path"] for row in rows})
        counts = defaultdict(int)
        for row in rows:
            counts[row["path"]] += 1
        direct[label] = {
            "match_count": len(rows),
            "referencing_file_count": len(files),
            "files_by_class": {
                kind: sum(classify(path) == kind for path in files)
                for kind in ("code", "workflow", "agent_contract", "test", "documentation_or_data")
            },
            "files": [
                {"path": path, "matches": counts[path]}
                for path in sorted(files, key=lambda p: (-counts[p], p))
            ],
            "examples": rows[:30],
        }

    dynamic_files = grep_files(DYNAMIC_PATTERN, sha, CODE_GLOBS)
    root_files = grep_files(ROOT_PATTERN, sha, CODE_GLOBS)
    # Keep candidates focused on shared tools/workflows; one-off experiment
    # scripts often read their own experiment directories.
    dynamic_candidates = sorted(
        path for path in dynamic_files & root_files
        if path.startswith(("工具/", ".github/", ".ci/"))
        and path not in {"工具/维护/audit_high_churn_consumers.py", "工具/维护/test_audit_high_churn_consumers.py"}
    )

    workflow_paths = [
        path for path in tree_paths
        if path.startswith((".github/workflows/", ".ci/"))
    ]
    agent_contract_paths = [
        path for path in tree_paths
        if path in {"AGENTS.md", "CLAUDE.md", "GEMINI.md"}
        or path.startswith((".claude/", ".codex/"))
    ]

    report = {
        "schema": "high-churn-consumer-audit/v1",
        "snapshot": sha,
        "tree_path_count": len(tree_paths),
        "targets": direct,
        "dynamic_reader_candidates": dynamic_candidates,
        "workflow_files": workflow_paths,
        "agent_contract_files": agent_contract_paths,
        "limitations": [
            "Literal reference search is over the current snapshot's text blobs, not every historical commit.",
            "Dynamic-reader candidates are restricted to shared tools/workflows; they are file-level intersections of filesystem/Git enumeration APIs and repository-root/path markers, so each still requires code review before being treated as a confirmed consumer.",
            "References in external tools, private branches not reachable from this snapshot, or connected services are outside this scan.",
        ],
    }

    print("HIGH_CHURN_CONSUMER_AUDIT")
    print("Snapshot: " + sha)
    print("Tree paths: " + str(len(tree_paths)))
    for label, item in direct.items():
        print("TARGET " + label + " " + json.dumps({
            "match_count": item["match_count"],
            "referencing_file_count": item["referencing_file_count"],
            "files_by_class": item["files_by_class"],
        }, ensure_ascii=False))
        for row in item["files"][:50]:
            print("REF " + label + " " + str(row["matches"]) + "\t" + row["path"])
        for row in item["files"]:
            path = row["path"]
            kind = classify(path)
            if kind in ("code", "workflow", "agent_contract", "test"):
                print("CONSUMER " + label + " " + kind + " " + path)
    print("DYNAMIC_READER_CANDIDATES " + json.dumps(dynamic_candidates, ensure_ascii=False))
    print("WORKFLOW_FILES " + json.dumps(workflow_paths, ensure_ascii=False))
    print("AGENT_CONTRACT_FILES " + json.dumps(agent_contract_paths, ensure_ascii=False))
    print("LIMITATIONS " + json.dumps(report["limitations"], ensure_ascii=False))


if __name__ == "__main__":
    main()
