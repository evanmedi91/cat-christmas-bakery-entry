"""Flour on Her Whiskers -- writes the entry picture to /output/entry.png.

The picture ships in this repository as entry.jpg (1024x1024 JPEG);
the program copies its bytes to the output path unchanged.
"""
import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    shutil.copyfile(os.path.join(here, "entry.jpg"),
                    os.path.join(out, "entry.png"))


if __name__ == "__main__":
    main()
