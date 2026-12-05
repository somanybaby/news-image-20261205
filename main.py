"""Entry point for the Dec 5, 2026 world-news infographic.

The artwork is drawn by render.py and committed to this repository as
entry.png. This entry point only republishes those exact bytes to the
grader's output folder, so every run yields the identical file: no
rendering library, no fonts, and no writes to the read-only repo.
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")


def read_source():
    """Load the committed PNG bytes from beside this file."""
    with open(SOURCE, "rb") as fh:
        return fh.read()


def output_dir():
    """Pick the grader's output folder, falling back to the cwd."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "")
    if env_dir and os.path.isdir(env_dir):
        return env_dir
    if os.path.isdir("/output"):
        return "/output"
    return os.getcwd()


def write_png(data, folder):
    """Write the PNG as a fresh, world-readable file in folder."""
    target = os.path.join(folder, "entry.png")
    with open(target, "wb") as fh:
        fh.write(data)
    os.chmod(target, 0o644)
    return target


def run():
    """Publish the infographic and report where it landed."""
    data = read_source()
    if not data.startswith(b"\x89PNG"):
        print("entry.png source is not a PNG", file=sys.stderr)
        return 1
    final = write_png(data, output_dir())
    print("entry.png ready:", final, len(data), "bytes")
    return 0


raise SystemExit(run())
