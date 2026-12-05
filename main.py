"""Entry point for the Dec 5, 2026 world-news infographic.

The drawing itself lives in render.py; this module only drives it and
places the finished PNG where the grader looks for it. Rendering is
fully deterministic: same input data, same bytes, every run.
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

import render


def produce():
    """Render the infographic and return the path of the PNG on disk."""
    os.chdir(HERE)
    render.main()
    return os.path.join(HERE, "entry.png")


def publish(png_path):
    """Mirror the PNG into /output when that directory is available."""
    out_dir = "/output"
    if os.path.isdir(out_dir):
        target = os.path.join(out_dir, "entry.png")
        if os.path.abspath(png_path) != target:
            shutil.copyfile(png_path, target)
        return target
    return png_path


def run():
    """Build the image, publish it, and report where it landed."""
    png = produce()
    final = publish(png)
    size = os.path.getsize(final)
    print("entry.png ready:", final, size, "bytes")
    return 0


raise SystemExit(run())
