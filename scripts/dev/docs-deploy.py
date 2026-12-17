"""
Script to build and deploy documentation to GitHub Pages.
"""

# Standard library imports
import os
import shutil
import subprocess
import tempfile
import uuid
import logging
import argparse
from logging.handlers import RotatingFileHandler

# Logging setup
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
LOG_DIR = os.path.join(ROOT, 'data', 'logs', 'docs')
os.makedirs(LOG_DIR, exist_ok=True)
LOG_FILE = os.path.join(LOG_DIR, 'gh-pages-deploy.log')
logger = logging.getLogger("gh-pages-deploy")
logger.setLevel(logging.INFO)
handler = RotatingFileHandler(LOG_FILE, maxBytes=512*1024, backupCount=3)
formatter = logging.Formatter('%(asctime)s %(levelname)s %(message)s')
handler.setFormatter(formatter)
if not logger.hasHandlers():
    logger.addHandler(handler)


import glob

def copy_contents(src, dst):
    """
    Recursively copy contents from src to dst, creating dst if it doesn't exist.
    """
    os.makedirs(dst, exist_ok=True)
    for item in os.listdir(src):
        s = os.path.join(src, item)
        d = os.path.join(dst, item)
        if os.path.isdir(s):
            logger.info(f"Copying directory: {s} -> {d}")
            copy_contents(s, d)
        else:
            logger.info(f"Copying file: {s} -> {d}")
            shutil.copy2(s, d)

def cleanup_existing_gh_pages_worktrees():
    """
    Check for existing gh-pages worktrees in /tmp and remove them if found.
    """
    tmp_dir = tempfile.gettempdir()
    existing_worktrees = glob.glob(os.path.join(tmp_dir, "gh-pages-*"))
    for wt in existing_worktrees:
        try:
            with open(os.path.join(wt, ".git"), "r", encoding="utf-8") as f:
                if "gh-pages" in f.read():
                    logger.info(f"Removing existing gh-pages worktree: {wt}")
                    subprocess.run(["git", "worktree", "remove", wt], check=False)
        except OSError:
            continue


def deploy(remote: str, force: bool):
    """
    Deploy built docs to gh-pages on the specified remote.
    """
    cleanup_existing_gh_pages_worktrees()
    tmp_dir = tempfile.gettempdir()
    gh_pages_dir = os.path.join(tmp_dir, f"gh-pages-{uuid.uuid4().hex}")
    logger.info(f"Preparing gh-pages worktree at {gh_pages_dir}")
    logger.info("Adding gh-pages worktree...")
    subprocess.run(["git", "worktree", "add", gh_pages_dir, "gh-pages"], check=True)
    try:
        src_dir = os.path.join("docs", "_build", "html")
        for item in os.listdir(src_dir):
            s = os.path.join(src_dir, item)
            d = os.path.join(gh_pages_dir, item)
            if os.path.isdir(s):
                copy_contents(s, d)
            else:
                logger.info(f"Copying file: {s} -> {d}")
                shutil.copy2(s, d)

        logger.info("Adding files to git...")
        subprocess.run(["git", "-C", gh_pages_dir, "add", "."], check=True)
        logger.info("Committing changes...")
        subprocess.run(["git", "-C", gh_pages_dir, "commit", "-m", "Update docs"], check=True)

        push_cmd = ["git", "-C", gh_pages_dir, "push"]
        if force:
            push_cmd.append("--force")
        push_cmd.extend([remote, "gh-pages"])
        logger.info(f"Pushing to {remote} gh-pages (force={force})...")
        subprocess.run(push_cmd, check=True)
    finally:
        logger.info("Removing worktree...")
        subprocess.run(["git", "worktree", "remove", gh_pages_dir], check=True)

    logger.info("docs-deploy.py completed successfully.")


def parse_args():
    parser = argparse.ArgumentParser(description="Deploy built docs to gh-pages.")
    parser.add_argument(
        "--remote",
        default="origin",
        help="Git remote to push gh-pages to (default: origin).",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Force push gh-pages to the target remote.",
    )
    return parser.parse_args()


if __name__ == "__main__":
    args = parse_args()
    deploy(args.remote, args.force)