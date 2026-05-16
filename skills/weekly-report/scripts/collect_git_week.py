#!/usr/bin/env python3
"""Collect recent Git activity as raw evidence for a business weekly report."""

from __future__ import annotations

import argparse
import collections
import datetime as dt
import subprocess
import sys
from pathlib import Path


def run_git(args: list[str]) -> str:
    try:
        return subprocess.check_output(["git", "-c", "core.quotePath=false", *args], text=True, stderr=subprocess.STDOUT)
    except subprocess.CalledProcessError as exc:
        print(exc.output.strip(), file=sys.stderr)
        raise SystemExit(exc.returncode)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--days", type=int, default=7, help="Relative lookback window in days")
    parser.add_argument("--since", help="Start date, for example 2026-05-09")
    parser.add_argument("--until", help="End date, for example 2026-05-16")
    parser.add_argument("--max-commits", type=int, default=80, help="Maximum commits to show")
    return parser.parse_args()


def build_range(args: argparse.Namespace) -> tuple[str, str]:
    today = dt.date.today()
    since = args.since or (today - dt.timedelta(days=args.days)).isoformat()
    until = args.until or (today + dt.timedelta(days=1)).isoformat()
    return since, until


def summarize_changed_areas(since: str, until: str) -> tuple[collections.Counter[str], int]:
    output = run_git(["log", f"--since={since}", f"--until={until}", "--name-only", "--format="])
    counter: collections.Counter[str] = collections.Counter()
    total = 0
    for raw in output.splitlines():
        path = raw.strip()
        if not path:
            continue
        total += 1
        parts = Path(path).parts
        area = parts[0] if parts else path
        counter[area] += 1
    return counter, total


def main() -> int:
    args = parse_args()
    since, until = build_range(args)

    commits = run_git([
        "log",
        f"--since={since}",
        f"--until={until}",
        f"--max-count={args.max_commits}",
        "--date=short",
        "--pretty=format:%ad%x09%an%x09%s",
    ]).strip()
    count = run_git(["rev-list", "--count", f"--since={since}", f"--until={until}", "HEAD"]).strip()
    areas, changed_file_mentions = summarize_changed_areas(since, until)

    print(f"Period: {since} to {until}")
    print(f"Commit count: {count}")
    print(f"Changed file mentions: {changed_file_mentions}")
    print("\nTop changed areas:")
    if areas:
        for area, area_count in areas.most_common(12):
            print(f"- {area}: {area_count}")
    else:
        print("- No changed files found")

    print("\nRecent commit subjects:")
    if commits:
        for line in commits.splitlines():
            print(f"- {line}")
    else:
        print("- No commits found in this period")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
