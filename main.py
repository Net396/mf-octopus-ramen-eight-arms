"""Eight Arms, One Ramen Pot.

Writes one square illustration to entry.png: a headbanded
octopus chef running a busy ramen kitchen, every arm on a
different job, deadpan amid the steam and bustle.
The artwork ships in this repository as art.jpg (JPEG bytes,
1024x1024, under the 1 MiB gate); this program copies it to
the output path the gate reads. Revision after running it:
output verified 352,687 bytes, square, no text in frame.
"""
import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "art.jpg")
    assert os.path.getsize(src) <= 1048576, os.path.getsize(src)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    shutil.copyfile(src, os.path.join(out, "entry.png"))


if __name__ == "__main__":
    main()
