#!/usr/bin/env python3
"""Create or reuse a release tag and push it to the selected remotes."""

import argparse
import re
import subprocess
import sys


def git(*args: str, check: bool = True) -> subprocess.CompletedProcess[str]:
    """Run Git without invoking a shell."""
    return subprocess.run(
        ["git", *args], check=check, text=True, capture_output=True
    )


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--version", required=True, help="Release version, e.g. 0.1.1")
    parser.add_argument("--branch", required=True, help="Existing release branch")
    parser.add_argument("--remotes", nargs="+", default=["origin", "upstream"])
    args = parser.parse_args()

    if not re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+", args.version):
        parser.error("version must be a numeric X.Y.Z release version")

    try:
        branch = git("branch", "--show-current").stdout.strip()
        if branch != args.branch:
            raise ValueError(f"Expected checked-out branch {args.branch!r}, found {branch!r}")
        if git("status", "--porcelain").stdout:
            raise ValueError("Worktree is not clean; commit or stash changes before releasing")

        tag = f"v{args.version}"
        ref = f"refs/tags/{tag}"
        head = git("rev-parse", "HEAD").stdout.strip()
        local = git("rev-parse", "--verify", "--quiet", ref, check=False)
        if local.returncode not in (0, 1):
            raise ValueError(f"Cannot inspect local tag {tag}: {local.stderr.strip()}")
        local_tag = local.stdout.strip() if local.returncode == 0 else None
        if local_tag and git("rev-parse", f"{ref}^{{commit}}").stdout.strip() != head:
            raise ValueError(
                f"Local tag {tag} points to a different commit than {args.branch}; "
                "inspect the tag and release commit before proceeding. No tag was moved."
            )

        for remote in args.remotes:
            result = git("ls-remote", "--refs", "--tags", remote, ref)
            lines = result.stdout.splitlines()
            remote_tag = lines[0].split()[0] if lines else None
            if remote_tag and remote_tag != local_tag:
                raise ValueError(
                    f"Tag {tag} already exists on {remote} with a different tag object "
                    "or is absent locally; inspect it before proceeding."
                )

        if local_tag:
            print(f"Reusing {tag} at {head}.", flush=True)
        else:
            print(f"Creating {tag} at {head}.", flush=True)
            subprocess.run(["git", "tag", "-a", tag, "-m", f"Release {tag}"], check=True)
        for remote in args.remotes:
            print(f"Pushing {tag} to {remote}.", flush=True)
            subprocess.run(["git", "push", remote, ref], check=True)
    except (subprocess.CalledProcessError, ValueError) as error:
        detail = error.stderr.strip() if isinstance(error, subprocess.CalledProcessError) and error.stderr else str(error)
        print(f"Release failed: {detail}", file=sys.stderr)
        return 1

    print(f"Release tag {tag} pushed to: {', '.join(args.remotes)}.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
