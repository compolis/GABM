"""Tests for release tagging and draft creation without network access."""

import os
from pathlib import Path
import shutil
import subprocess
import sys

import pytest


ROOT = Path(__file__).resolve().parents[2]
RELEASE = ROOT / "scripts" / "dev" / "release.py"
MAKEFILE = ROOT / "Makefile"


def run(cwd, *args, check=True, env=None):
    return subprocess.run(
        args, cwd=cwd, env=env, text=True, capture_output=True, check=check
    )


@pytest.fixture
def release_repo(tmp_path):
    repo = tmp_path / "repo"
    repo.mkdir()
    run(repo, "git", "init", "-b", "release/1.2.3")
    run(repo, "git", "config", "user.name", "Release Test")
    run(repo, "git", "config", "user.email", "release-test@example.invalid")
    (repo / "file").write_text("first\n")
    scripts = repo / "scripts" / "dev"
    scripts.mkdir(parents=True)
    shutil.copy2(RELEASE, scripts / "release.py")
    shutil.copy2(ROOT / "scripts" / "dev" / "git-sync-feature.py", scripts / "git-sync-feature.py")
    run(repo, "git", "add", ".")
    run(repo, "git", "commit", "-m", "Initial")
    for name in ("origin", "upstream"):
        remote = tmp_path / f"{name}.git"
        run(tmp_path, "git", "init", "--bare", str(remote))
        run(repo, "git", "remote", "add", name, str(remote))
    return repo


def release(repo):
    return run(
        repo, sys.executable, str(RELEASE), "--version", "1.2.3",
        "--branch", "release/1.2.3", check=False,
    )


def test_creates_tag_and_pushes_to_both_remotes(release_repo):
    result = release(release_repo)
    assert result.returncode == 0, result.stderr
    local_tag = run(release_repo, "git", "rev-parse", "refs/tags/v1.2.3").stdout.strip()
    for remote in ("origin", "upstream"):
        output = run(release_repo, "git", "ls-remote", "--refs", remote, "refs/tags/v1.2.3").stdout
        assert output.split()[0] == local_tag
    assert release(release_repo).returncode == 0


def test_reuses_existing_matching_tag(release_repo):
    run(release_repo, "git", "tag", "-a", "v1.2.3", "-m", "existing")
    result = release(release_repo)
    assert result.returncode == 0, result.stderr
    assert "Reusing" in result.stdout


def test_rejects_stale_tag_without_pushing(release_repo):
    run(release_repo, "git", "tag", "-a", "v1.2.3", "-m", "old")
    old_tag = run(release_repo, "git", "rev-parse", "refs/tags/v1.2.3").stdout
    (release_repo / "file").write_text("second\n")
    run(release_repo, "git", "commit", "-am", "Second")
    result = release(release_repo)
    assert result.returncode != 0
    assert "different commit" in result.stderr
    assert run(release_repo, "git", "rev-parse", "refs/tags/v1.2.3").stdout == old_tag
    assert not run(release_repo, "git", "ls-remote", "--tags", "origin").stdout


def test_rejects_dirty_worktree_without_creating_tag(release_repo):
    (release_repo / "file").write_text("uncommitted\n")
    result = release(release_repo)
    assert result.returncode != 0
    assert "not clean" in result.stderr
    assert not run(release_repo, "git", "tag", "--list").stdout


def test_remote_failure_is_reported_before_creating_tag(release_repo):
    run(release_repo, "git", "remote", "set-url", "upstream", "/nonexistent/release-test.git")
    result = release(release_repo)
    assert result.returncode != 0
    assert "Release failed" in result.stderr
    assert not run(release_repo, "git", "tag", "--list").stdout
    assert not run(release_repo, "git", "ls-remote", "--tags", "origin").stdout


def test_rejects_remote_tag_conflict_before_any_push(release_repo):
    run(release_repo, "git", "tag", "-a", "v1.2.3", "-m", "remote")
    run(release_repo, "git", "push", "upstream", "refs/tags/v1.2.3")
    run(release_repo, "git", "tag", "-d", "v1.2.3")
    run(release_repo, "git", "tag", "-a", "v1.2.3", "-m", "different")
    result = release(release_repo)
    assert result.returncode != 0
    assert "already exists on upstream" in result.stderr
    assert not run(release_repo, "git", "ls-remote", "--tags", "origin").stdout


def test_release_target_reports_missing_branch_before_sync(release_repo):
    result = run(
        release_repo, "make", "-f", str(MAKEFILE), "release", "VERSION=1.2.3",
        "BRANCH=release/missing", check=False,
    )
    assert result.returncode != 0
    assert "does not exist" in result.stdout
    assert "git-sync-feature.py" not in result.stdout
    assert run(release_repo, "git", "branch", "--show-current").stdout.strip() == "release/1.2.3"


def test_release_target_syncs_and_tags_existing_branch(release_repo):
    run(release_repo, "git", "branch", "main")
    run(release_repo, "git", "push", "upstream", "main")
    result = run(
        release_repo, "make", "-f", str(MAKEFILE), "release", "VERSION=1.2.3",
        "BRANCH=release/1.2.3", check=False,
    )
    assert result.returncode == 0, result.stdout + result.stderr
    for remote in ("origin", "upstream"):
        assert run(release_repo, "git", "ls-remote", "--refs", remote, "refs/tags/v1.2.3").stdout


def test_release_target_rejects_bad_version_before_sync(release_repo):
    result = run(
        release_repo, "make", "-f", str(MAKEFILE), "release", "VERSION=invalid",
        "BRANCH=release/1.2.3", check=False,
    )
    assert result.returncode != 0
    assert "VERSION must be" in result.stdout
    assert "git-sync-feature.py" not in result.stdout


def test_github_release_target_requires_args_and_creates_only_draft(release_repo, tmp_path):
    missing = run(release_repo, "make", "-f", str(MAKEFILE), "github-release-draft", check=False)
    assert missing.returncode != 0
    assert "VERSION" in missing.stdout and "REPO" in missing.stdout

    tools = tmp_path / "bin"
    tools.mkdir()
    gh = tools / "gh"
    gh.write_text("#!/bin/sh\nprintf '%s\\n' \"$@\" > \"$GH_ARGS_FILE\"\n")
    gh.chmod(0o755)
    args_file = tmp_path / "gh-args"
    env = os.environ.copy()
    env["PATH"] = str(tools) + os.pathsep + env["PATH"]
    env["GH_ARGS_FILE"] = str(args_file)
    run(
        release_repo, "make", "-f", str(MAKEFILE), "github-release-draft",
        "VERSION=1.2.3", "REPO=example/repo", env=env,
    )
    assert args_file.read_text().splitlines() == [
        "release", "create", "v1.2.3", "--repo", "example/repo",
        "--verify-tag", "--draft", "--generate-notes",
    ]
    gh.write_text("#!/bin/sh\nexit 42\n")
    failure = run(
        release_repo, "make", "-f", str(MAKEFILE), "github-release-draft",
        "VERSION=1.2.3", "REPO=example/repo", env=env, check=False,
    )
    assert failure.returncode != 0
