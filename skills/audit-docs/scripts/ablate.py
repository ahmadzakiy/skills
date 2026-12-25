#!/usr/bin/env python3
"""Run the same agent task with and without a piece of text and compare pass rates.

Every run gets its own temporary copy of the repo (tracked and untracked files,
never git-ignored ones), so the working tree is not touched.
"""
import argparse
import json
import os
import shlex
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

GIT = ["git", "-c", "user.name=ablate", "-c", "user.email=ablate@localhost", "-c", "core.hooksPath=/dev/null", "-c", "commit.gpgsign=false"]


def git(cwd, *args):
    return subprocess.run([*GIT, *args], cwd=cwd, check=True, capture_output=True, text=True).stdout


def remove_text(root, removals):
    for item in removals:
        path = root / item["file"]
        if "text" not in item:
            path.unlink()
            continue
        content = path.read_text()
        if content.count(item["text"]) != 1:
            raise ValueError(f"{item['file']}: text must occur exactly once, found {content.count(item['text'])}")
        path.write_text(content.replace(item["text"], ""))


def make_copy(repo, root, case, arm, links):
    for name in git(repo, "ls-files", "-coz", "--exclude-standard").split("\0"):
        source = repo / name
        if name and (source.is_file() or source.is_symlink()):
            target = root / name
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(source, target, follow_symlinks=False)
    if arm == "without":
        remove_text(root, case["remove"])
    git(root, "init", "-q")
    with open(root / ".git/info/exclude", "a") as exclude:
        for link in links:
            (root / link).parent.mkdir(parents=True, exist_ok=True)
            (root / link).symlink_to(repo / link)
            exclude.write(f"/{link}\n")
    git(root, "add", "-A")
    git(root, "commit", "-qm", "start")


def run(repo, case, arm, args):
    root = Path(tempfile.mkdtemp(prefix="ablate-")).resolve()
    try:
        make_copy(repo, root, case, arm, args.link)
        env = {key: value for key, value in os.environ.items() if key != "CLAUDECODE"}
        agent = subprocess.run(shlex.split(args.agent), cwd=root, env=env, input=case["prompt"], capture_output=True, text=True, timeout=args.timeout)
        if agent.returncode != 0:
            return "error", (agent.stderr or agent.stdout)[-400:]
        if not case.get("allow_no_change") and not git(root, "status", "--porcelain"):
            return "error", "agent changed no files: " + agent.stdout[-300:]
        check = subprocess.run(case["check"], shell=True, cwd=root, capture_output=True, text=True, timeout=args.timeout)
        return ("pass" if check.returncode == 0 else "fail"), (check.stdout + check.stderr)[-400:]
    except subprocess.TimeoutExpired:
        return "error", f"timed out after {args.timeout}s"
    except (OSError, ValueError, subprocess.CalledProcessError) as error:
        # One broken run must not discard the results that were already paid for.
        return "error", f"{error} {getattr(error, 'stderr', None) or ''}"[-400:]
    finally:
        if args.keep:
            print(f"kept {case['id']} {arm}: {root}", file=sys.stderr)
        else:
            shutil.rmtree(root, ignore_errors=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("cases", type=Path)
    parser.add_argument("--repo", type=Path, default=Path("."))
    parser.add_argument("--runs", type=int, default=3, help="runs per case and arm")
    parser.add_argument("--jobs", type=int, default=2, help="agents at the same time")
    parser.add_argument("--timeout", type=int, default=600, help="seconds per agent or check")
    parser.add_argument("--agent", default="claude -p --permission-mode acceptEdits", help="command that reads the prompt from stdin")
    parser.add_argument("--link", action="append", default=[], help="ignored folder to symlink into each copy, such as node_modules")
    parser.add_argument("--out", type=Path, help="write every run to this JSON file")
    parser.add_argument("--keep", action="store_true", help="keep the copies for inspection")
    args = parser.parse_args()

    repo = args.repo.resolve()
    cases = json.loads(args.cases.read_text())
    # Fail on a bad case before any agent time is spent.
    for link in args.link:
        if not (repo / link).exists():
            sys.exit(f"--link {link}: not found in {repo}")
    for case in cases:
        for item in case["remove"]:
            content = (repo / item["file"]).read_text()
            if "text" in item and content.count(item["text"]) != 1:
                sys.exit(f"{case['id']}: text must occur exactly once in {item['file']}, found {content.count(item['text'])}")

    plan = [(case, arm) for case in cases for _ in range(args.runs) for arm in ("with", "without")]
    print(f"{len(plan)} agent runs", file=sys.stderr)
    with ThreadPoolExecutor(args.jobs) as pool:
        outcomes = list(pool.map(lambda item: run(repo, *item, args), plan))

    rows = [{"case": case["id"], "arm": arm, "result": result, "detail": detail} for (case, arm), (result, detail) in zip(plan, outcomes)]
    print("| Case | With text | Without text | Errors |\n| --- | --- | --- | --- |")
    for case in cases:
        cells = []
        for arm in ("with", "without"):
            valid = [row["result"] for row in rows if row["case"] == case["id"] and row["arm"] == arm and row["result"] != "error"]
            cells.append(f"{valid.count('pass')}/{len(valid)}")
        errors = [row["detail"].strip() for row in rows if row["case"] == case["id"] and row["result"] == "error"]
        print(f"| {case['id']} | {cells[0]} | {cells[1]} | {len(errors)} |")
        for detail in errors[:2]:
            print(f"{case['id']}: {detail}", file=sys.stderr)
    if args.out:
        args.out.write_text(json.dumps(rows, indent=2))


if __name__ == "__main__":
    main()
