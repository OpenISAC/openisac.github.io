#!/usr/bin/env python3
"""Stage public site files and stamp the page from their committed Git history."""

from datetime import datetime, timedelta, timezone
from pathlib import Path
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
PUBLIC_PATHS = ("index.html", "style.css", "assets")
HST = timezone(timedelta(hours=-10), "HST")


def git(*args):
    result = subprocess.run(
        ["git", "-C", str(ROOT), *args],
        check=True, capture_output=True, text=True,
    )
    return result.stdout.strip()


def build():
    if Path(git("rev-parse", "--show-toplevel")).resolve() != ROOT:
        raise ValueError("Run this build from the independent OpenISAC Git repository.")
    if git("rev-parse", "--is-shallow-repository") == "true":
        raise ValueError("Full Git history is required; use checkout fetch-depth: 0.")
    if git("status", "--porcelain", "--", *PUBLIC_PATHS):
        raise ValueError("Commit all public site changes before building.")
    stamp = git("log", "-1", "--format=%cI", "--", *PUBLIC_PATHS)
    if not stamp:
        raise ValueError("Commit the public site files before building.")
    updated = datetime.fromisoformat(stamp.replace("Z", "+00:00"))
    if updated.tzinfo is None:
        raise ValueError("The Git timestamp must include a timezone.")
    utc_stamp = updated.astimezone(timezone.utc).isoformat(timespec="seconds")
    utc_stamp = utc_stamp.replace("+00:00", "Z")
    local = updated.astimezone(HST)
    label = f"{local:%b} {local.day}, {local.year} at {local.hour % 12 or 12}:{local:%M %p} HST"
    html = (ROOT / "index.html").read_text(encoding="utf-8")
    if html.count("</head>") != 1 or html.count("</footer>") != 1:
        raise ValueError("The page must contain one head and one footer.")
    html = html.replace(
        "</head>",
        f'<meta property="article:modified_time" content="{utc_stamp}" />\n  </head>',
    )
    html = html.replace(
        "</footer>",
        '<p class="page-last-updated frame">Last updated: '
        f'<time datetime="{local.isoformat(timespec="seconds")}">{label}</time></p>\n'
        '    </footer>',
    )
    output = ROOT / "_site"
    if output.is_symlink():
        raise ValueError("The generated _site directory must not be a symlink.")
    if output.exists():
        shutil.rmtree(output)
    output.mkdir()
    (output / "index.html").write_text(html, encoding="utf-8")
    shutil.copy2(ROOT / "style.css", output / "style.css")
    shutil.copytree(ROOT / "assets", output / "assets")
    print(f"Built _site with Git update time {utc_stamp}.")


if __name__ == "__main__":
    try:
        build()
    except (OSError, ValueError, subprocess.CalledProcessError) as error:
        print(f"Build failed: {error}", file=sys.stderr)
        sys.exit(1)
