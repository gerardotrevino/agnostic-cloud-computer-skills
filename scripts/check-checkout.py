#!/usr/bin/env python3
"""Read-only declared-checkout gate; no fetch, credentials, hooks or worktree writes."""
import argparse
import json
import os
import subprocess
from pathlib import Path


def git(path, *args):
    return subprocess.run(['git', '-c', 'core.fsmonitor=false', '-c', 'core.hooksPath=/dev/null',
                           '-c', 'status.submoduleSummary=false', '-C', str(path), *args],
                          capture_output=True, text=True, check=False, env={**os.environ, "GIT_OPTIONAL_LOCKS": "0"})


def inspect(path, expected_url, branch='main'):
    path = Path(path)
    if not path.exists():
        return 'missing'
    if not path.is_dir() or not (path / '.git').exists():
        return 'foreign'
    root = git(path, 'rev-parse', '--show-toplevel')
    if root.returncode or Path(root.stdout.strip()).resolve() != path.resolve():
        return 'foreign'
    gitdir = git(path, 'rev-parse', '--absolute-git-dir')
    if gitdir.returncode:
        return 'foreign'
    gd = Path(gitdir.stdout.strip())
    for marker in ('index.lock', 'HEAD.lock', 'MERGE_HEAD', 'CHERRY_PICK_HEAD', 'REVERT_HEAD',
                   'rebase-merge', 'rebase-apply', 'BISECT_LOG'):
        if (gd / marker).exists():
            return 'busy'
    # Values are compared in memory only; never expose a secret-bearing origin.
    origin = git(path, 'remote', 'get-url', 'origin')
    if origin.returncode or origin.stdout.strip() != expected_url:
        return 'origin-mismatch'
    head = git(path, 'symbolic-ref', '--quiet', '--short', 'HEAD')
    if head.returncode or head.stdout.strip() != branch:
        return 'wrong-branch'
    status = git(path, 'status', '--porcelain', '--untracked-files=normal', '--ignore-submodules=all')
    if status.returncode:
        return 'unknown'
    if status.stdout.strip():
        return 'dirty'
    upstream = git(path, 'rev-parse', '--abbrev-ref', branch+'@{upstream}')
    if upstream.returncode or upstream.stdout.strip() != 'origin/'+branch:
        return 'tracking-mismatch'
    counts = git(path, 'rev-list', '--left-right', '--count', 'HEAD...origin/'+branch)
    if counts.returncode:
        return 'unknown'
    try:
        ahead, behind = (int(x) for x in counts.stdout.split())
    except (ValueError, TypeError):
        return 'unknown'
    if ahead and behind:
        return 'diverged'
    if ahead:
        return 'ahead'
    return 'clean-behind' if behind else 'clean'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('path', type=Path)
    parser.add_argument('expected_url')
    parser.add_argument('--branch', default='main')
    args = parser.parse_args()
    # The caller must pass only a credential-free canonical URL.
    if '@' in args.expected_url or '?' in args.expected_url or '#' in args.expected_url:
        parser.error('Expected URL must be credential-free; value not displayed')
    state = inspect(args.path, args.expected_url, args.branch)
    print(json.dumps({'state': state, 'read_only': True, 'network_checked': False}))
    return 0 if state in ('clean', 'clean-behind') else 2


if __name__ == '__main__':
    raise SystemExit(main())
