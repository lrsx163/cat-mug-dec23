"""Clearly Not Me: write the entry picture to /output/entry.png.

Standard library only. The artwork (entry.png, 1024x1024) is drawn by
draw.py with Pillow and committed beside this file; the grader image is
not guaranteed to carry Pillow, so this entrypoint simply copies the
committed picture into place.
"""

import os
import shutil


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    os.makedirs("/output", exist_ok=True)
    target = "/output/entry.png"
    shutil.copyfile(source, target)
    try:
        os.chmod(target, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
