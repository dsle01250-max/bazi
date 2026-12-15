#!/usr/bin/env python3
"""Read-only audit of current-tree blobs and historical Git object growth."""
import json
import os
import subprocess
import sys
from collections import Counter, defaultdict
from datetime import datetime, timezone

ZERO = "0" * 40
MIB = 1024 * 1024


def git(*args, input_bytes=None):
    result = subprocess.run(
        ["git", *args],
        input=input_bytes,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )
    if result.returncode:
        raise RuntimeError(
            "git " + " ".join(args) + " failed: "
            + result.stderr.decode("utf-8", "replace")[-3000:]
        )
    return result.stdout


def cat_file_metadata(object_ids):
    metadata = {}
    unique = list(dict.fromkeys(object_ids))
    for start in range(0, len(unique), 4000):
        batch = unique[start:start + 4000]
        payload = ("\n".join(batch) + "\n").encode("ascii")
        output = git(
            "cat-file",
            "--batch-check=%(objectname) %(objecttype) %(objectsize)",
            input_bytes=payload,
        )
        for line in output.decode("ascii", "replace").splitlines():
            fields = line.split()
            if len(fields) == 3:
                metadata[fields[0]] = {
                    "type": fields[1],
                    "size": int(fields[2]),
                }
    return metadata


def current_tree(sha):
    raw = git("ls-tree", "-r", "-l", "-z", sha)
    rows = []
    for item in raw.split(bytes([0])):
        if not item:
            continue
        if b"\t" not in item:
            continue
        meta, path = item.split(b"\t", 1)
        fields = meta.decode("ascii", "replace").split()
        if len(fields) != 4 or fields[1] != "blob" or fields[3] == "-":
            continue
        rows.append({
            "sha": fields[2],
            "size": int(fields[3]),
            "path": path.decode("utf-8", "replace"),
        })
    return rows


def reachable_objects(sha):
    raw = git("rev-list", "--objects", sha)
    object_ids = []
    path_hints = {}
    for line in raw.splitlines():
        if not line:
            continue
        fields = line.decode("utf-8", "replace").split(" ", 1)
        oid = fields[0]
        object_ids.append(oid)
        if len(fields) == 2 and fields[1] and oid not in path_hints:
            path_hints[oid] = fields[1]
    return object_ids, path_hints


def first_parent_timeline(sha, metadata):
    raw = git(
        "log",
        "--first-parent",
        "--root",
        "--diff-merges=first-parent",
        "--raw",
        "--no-abbrev",
        "--format=COMMIT:%H %ct",
        sha,
    ).decode("utf-8", "replace")
    commits = []
    current = None
    for line in raw.splitlines():
        if line.startswith("COMMIT:"):
            if current is not None:
                commits.append(current)
            fields = line[len("COMMIT:"):].split()
            current = {
                "sha": fields[0],
                "timestamp": int(fields[1]) if len(fields) > 1 else 0,
                "changed_paths": 0,
                "tree_delta_bytes": 0,
                "new_unique_blob_count": 0,
                "new_unique_blob_bytes": 0,
            }
            continue
        if not line.startswith(":") or current is None:
            continue
        header = line.split("\t", 1)[0].split()
        if len(header) < 5:
            continue
        old_sha, new_sha = header[2], header[3]
        old_meta = metadata.get(old_sha, {})
        new_meta = metadata.get(new_sha, {})
        old_size = old_meta.get("size", 0) if old_meta.get("type") == "blob" else 0
        new_size = new_meta.get("size", 0) if new_meta.get("type") == "blob" else 0
        current["changed_paths"] += 1
        current["tree_delta_bytes"] += new_size - old_size
    if current is not None:
        commits.append(current)

    # The raw log is newest-first. Count first-parent introductions oldest-first.
    seen_blobs = set()
    for commit in reversed(commits):
        # Re-read the commit's first-parent diff so each new blob SHA is attributed
        # to the commit that first made it reachable on this linearized history.
        diff = git(
            "diff-tree",
            "--root",
            "--first-parent",
            "--raw",
            "--no-abbrev",
            "-r",
            commit["sha"],
        ).decode("utf-8", "replace")
        for line in diff.splitlines():
            if not line.startswith(":"):
                continue
            header = line.split("\t", 1)[0].split()
            if len(header) < 5:
                continue
            new_sha = header[3]
            info = metadata.get(new_sha, {})
            if info.get("type") == "blob" and new_sha not in seen_blobs:
                seen_blobs.add(new_sha)
                commit["new_unique_blob_count"] += 1
                commit["new_unique_blob_bytes"] += info["size"]

    # Reconstruct the first-parent working-tree byte total and check it against
    # the actual head tree. This catches missing merge or raw-diff records.
    running_tree_bytes = 0
    for commit in reversed(commits):
        running_tree_bytes += commit["tree_delta_bytes"]
        commit["tree_bytes_after_commit"] = running_tree_bytes
    return commits, seen_blobs, running_tree_bytes


def human_bytes(value):
    return f"{value / MIB:.2f} MiB"


def main():
    if len(sys.argv) < 2:
        raise SystemExit("usage: audit_git_history_growth.py <commit-sha>")
    sha = sys.argv[1]

    rows = current_tree(sha)
    current_by_sha = defaultdict(list)
    for row in rows:
        current_by_sha[row["sha"]].append(row["path"])
    current_sizes = {row["sha"]: row["size"] for row in rows}
    current_unique = set(current_by_sha)
    current_expanded_bytes = sum(row["size"] for row in rows)
    current_unique_blob_bytes = sum(current_sizes.values())

    object_ids, path_hints = reachable_objects(sha)
    metadata = cat_file_metadata(object_ids)
    type_counts = Counter(value["type"] for value in metadata.values())
    type_bytes = Counter()
    for value in metadata.values():
        type_bytes[value["type"]] += value["size"]

    history_blobs = {
        oid: value for oid, value in metadata.items()
        if value["type"] == "blob"
    }
    history_blob_bytes = sum(value["size"] for value in history_blobs.values())
    history_only = set(history_blobs) - current_unique
    history_only_bytes = sum(history_blobs[oid]["size"] for oid in history_only)
    history_only_by_hint = defaultdict(lambda: {"count": 0, "bytes": 0})
    for oid in history_only:
        hint = path_hints.get(oid, "(no path hint)")
        history_only_by_hint[hint]["count"] += 1
        history_only_by_hint[hint]["bytes"] += history_blobs[oid]["size"]
    top_history_only_path_hints = sorted(
        ({"path_hint": path, **value} for path, value in history_only_by_hint.items()),
        key=lambda item: item["bytes"], reverse=True
    )[:40]
    pack_stats = {}
    for line in git("count-objects", "-v").decode("utf-8", "replace").splitlines():
        if ": " in line:
            key, value = line.split(": ", 1)
            try:
                pack_stats[key] = int(value)
            except ValueError:
                pack_stats[key] = value

    commits, first_parent_seen, reconstructed_tree_bytes = first_parent_timeline(sha, metadata)
    first_parent_blob_bytes = sum(metadata[oid]["size"] for oid in first_parent_seen)
    history_not_first_parent = set(history_blobs) - first_parent_seen
    history_not_first_parent_bytes = sum(history_blobs[oid]["size"] for oid in history_not_first_parent)
    if reconstructed_tree_bytes != current_expanded_bytes:
        raise RuntimeError(
            "first-parent tree reconstruction mismatch: "
            + str(reconstructed_tree_bytes) + " != " + str(current_expanded_bytes)
        )

    largest_current = sorted(rows, key=lambda row: row["size"], reverse=True)[:30]
    largest_history = sorted(
        history_blobs.items(), key=lambda item: item[1]["size"], reverse=True
    )[:40]
    largest_history_only = sorted(
        ((oid, history_blobs[oid]) for oid in history_only),
        key=lambda item: item[1]["size"],
        reverse=True,
    )[:40]

    thresholds = {}
    for limit in (5, 10, 25, 50, 100):
        threshold = limit * MIB
        matches = [
            (oid, info) for oid, info in history_blobs.items()
            if info["size"] >= threshold
        ]
        thresholds[str(limit) + "_MiB"] = {
            "count": len(matches),
            "bytes": sum(info["size"] for _, info in matches),
        }

    top_new_blob_commits = sorted(
        commits, key=lambda item: item["new_unique_blob_bytes"], reverse=True
    )[:25]
    top_tree_growth_commits = sorted(
        commits, key=lambda item: item["tree_delta_bytes"], reverse=True
    )[:25]
    newest = commits[-1] if commits else {}

    report = {
        "schema": "git-history-growth-audit/v1",
        "branch_scope": "chatgpt/astrology-lineage only",
        "commit": sha,
        "current_tree": {
            "tracked_blob_paths": len(rows),
            "unique_blobs": len(current_unique),
            "duplicate_blob_groups": sum(1 for paths in current_by_sha.values() if len(paths) > 1),
            "duplicate_extra_paths": sum(len(paths) - 1 for paths in current_by_sha.values()),
            "expanded_path_bytes": current_expanded_bytes,
            "unique_blob_bytes": current_unique_blob_bytes,
            "largest_files": largest_current,
        },
        "reachable_history": {
            "object_count": len(metadata),
            "object_counts_by_type": dict(type_counts),
            "object_bytes_by_type": dict(type_bytes),
            "all_object_bytes_uncompressed": sum(type_bytes.values()),
            "unique_blob_count": len(history_blobs),
            "unique_blob_bytes_uncompressed": history_blob_bytes,
            "history_only_blob_count_not_in_head_tree": len(history_only),
            "history_only_blob_bytes_not_in_head_tree": history_only_bytes,
            "history_only_blob_path_hint_groups": top_history_only_path_hints,
            "git_count_objects": pack_stats,
            "current_tree_blob_bytes_share_of_history": (
                round(current_unique_blob_bytes / history_blob_bytes, 6)
                if history_blob_bytes else None
            ),
            "blob_thresholds": thresholds,
            "largest_reachable_blobs": [
                {"sha": oid, "size": info["size"], "path_hint": path_hints.get(oid, "")}
                for oid, info in largest_history
            ],
            "largest_history_only_blobs": [
                {"sha": oid, "size": info["size"], "path_hint": path_hints.get(oid, "")}
                for oid, info in largest_history_only
            ],
        },
        "first_parent_growth": {
            "commit_count": len(commits),
            "first_parent_tree_bytes_reconstructed": reconstructed_tree_bytes,
            "unique_blob_count_introduced_on_first_parent_diffs": len(first_parent_seen),
            "unique_blob_bytes_introduced_on_first_parent_diffs": first_parent_blob_bytes,
            "history_blob_count_not_attributed_to_first_parent_diff": len(history_not_first_parent),
            "history_blob_bytes_not_attributed_to_first_parent_diff": history_not_first_parent_bytes,
            "top_commits_by_new_unique_blob_bytes": top_new_blob_commits,
            "top_commits_by_net_tree_growth_bytes": top_tree_growth_commits,
            "latest_commit_timeline_row": newest,
        },
        "measurement_notes": [
            "Git object sizes are uncompressed logical object sizes, not GitHub's compressed pack size or billed storage.",
            "The history scope is the selected branch commit and all of its ancestors; other branches and tags are excluded.",
            "History-only blobs are reachable from this branch's history but absent from its current head tree.",
            "First-parent attribution is a timeline view; blobs reachable only through merged side-parent history are reported separately.",
            "Git LFS payload storage is external to ordinary Git blob objects and is not included unless represented by pointer files.",
        ],
    }

    print("GIT_HISTORY_GROWTH_AUDIT")
    print("Commit: " + sha)
    print("Current tree: " + str(len(rows)) + " paths / " + str(len(current_unique)) + " unique blobs")
    print("Current expanded paths: " + human_bytes(current_expanded_bytes))
    print("Current unique blobs: " + human_bytes(current_unique_blob_bytes))
    print("Reachable history: " + str(len(metadata)) + " objects; "
          + str(len(history_blobs)) + " blobs; " + human_bytes(history_blob_bytes)
          + " uncompressed blob bytes")
    print("All reachable object bytes: " + human_bytes(sum(type_bytes.values())))
    print("Git pack stats: " + json.dumps(pack_stats, ensure_ascii=False))
    print("History-only blobs: " + str(len(history_only)) + " / " + human_bytes(history_only_bytes))
    print("First-parent blob attribution: " + str(len(first_parent_seen)) + " / " + human_bytes(first_parent_blob_bytes)
          + "; not attributed to first-parent diffs: " + str(len(history_not_first_parent)) + " / " + human_bytes(history_not_first_parent_bytes))
    print("First-parent commits: " + str(len(commits)))
    print("First-parent tree reconstruction: PASS")
    print("Blob thresholds: " + json.dumps(thresholds, ensure_ascii=False))
    print("TOP_CURRENT_FILES")
    for row in largest_current[:20]:
        print(f'{row["size"]}\t{row["path"]}')
    print("TOP_HISTORY_ONLY_PATH_HINTS")
    for item in top_history_only_path_hints[:30]:
        print("{}\t{}\t{}".format(item["bytes"], item["count"], item["path_hint"]))
    print("TOP_HISTORY_ONLY_BLOBS")
    for oid, info in largest_history_only[:20]:
        print(f'{info["size"]}\t{oid}\t{path_hints.get(oid, "")}')
    print("TOP_COMMITS_BY_NEW_UNIQUE_BLOB_BYTES")
    for item in top_new_blob_commits[:20]:
        print(f'{item["new_unique_blob_bytes"]}\t{item["sha"]}\t{item["changed_paths"]}\t{item["timestamp"]}')
    print("TOP_COMMITS_BY_NET_TREE_GROWTH_BYTES")
    for item in top_tree_growth_commits[:20]:
        print(f'{item["tree_delta_bytes"]}\t{item["sha"]}\t{item["changed_paths"]}\t{item["timestamp"]}')

    summary_path = os.environ.get("GITHUB_STEP_SUMMARY")
    if summary_path:
        lines = [
            "# Git history and unique-blob audit",
            "",
            f"- Commit: {sha}",
            f"- Current tree: {len(rows):,} paths; {len(current_unique):,} unique blobs.",
            f"- Current expanded path bytes: {human_bytes(current_expanded_bytes)}.",
            f"- Current unique blob bytes: {human_bytes(current_unique_blob_bytes)}.",
            f"- Branch-history unique blobs: {len(history_blobs):,}; {human_bytes(history_blob_bytes)} uncompressed bytes.",
            f"- History-only blobs absent from HEAD tree: {len(history_only):,}; {human_bytes(history_only_bytes)}.",
            f"- Reachable Git objects: {len(metadata):,}; {human_bytes(sum(type_bytes.values()))} uncompressed object bytes.",
            f"- Git pack stats (runner clone): {pack_stats}.",
            f"- History-only blobs absent from HEAD: {len(history_only):,}; {human_bytes(history_only_bytes)}.",
            f"- First-parent blob attribution: {len(first_parent_seen):,}; {human_bytes(first_parent_blob_bytes)}; unattributed: {len(history_not_first_parent):,}; {human_bytes(history_not_first_parent_bytes)}.",
            f"- First-parent commits: {len(commits):,}; tree reconstruction PASS.",
            "",
            "## Largest current-tree files",
            "",
            "| Bytes | Path |",
            "|---:|---|",
        ]
        lines.extend(f'| {row["size"]:,} | {row["path"]} |' for row in largest_current[:20])
        lines.extend(["", "## Largest history-only blobs", "", "| Bytes | Blob SHA | Path hint |", "|---:|---|---|"])
        lines.extend(
            f'| {info["size"]:,} | {oid} | {path_hints.get(oid, "")} |'
            for oid, info in largest_history_only[:20]
        )
        with open(summary_path, "a", encoding="utf-8") as handle:
            handle.write("\n".join(lines) + "\n")

    output_path = os.environ.get("GIT_HISTORY_AUDIT_JSON")
    if output_path:
        with open(output_path, "w", encoding="utf-8") as handle:
            json.dump(report, handle, ensure_ascii=False, indent=2)
            handle.write("\n")


if __name__ == "__main__":
    main()
