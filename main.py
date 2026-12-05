"""Entry: alarm-list phone screenshot (576x1024 PNG).

Anchor: drand quicknet round 34569247, randomness
5e181b6cc258e75fc1cbd73543fc758b388307623eb19bc45ddbce2c01497d08,
quoted before the first write of this entry.
"""
import os
import shutil


def _check_png(path):
    with open(path, "rb") as fh:
        head = fh.read(24)
    if head[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("entry.png is not a PNG")
    width = int.from_bytes(head[16:20], "big")
    height = int.from_bytes(head[20:24], "big")
    if width > 1024 or height > 1024:
        raise ValueError("entry.png exceeds 1024x1024")
    if os.path.getsize(path) > 1048576:
        raise ValueError("entry.png exceeds 1 MiB")
    return width, height


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    _check_png(src)
    out_dir = os.environ.get("OUTPUT_DIR") or os.environ.get(
        "MAKEFUN_OUTPUT_DIR", "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, os.path.join(out_dir, "entry.png"))


if __name__ == "__main__":
    main()
