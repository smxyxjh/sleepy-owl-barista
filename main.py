"""Copy the sleepy owl barista picture to /output/entry.png."""

import os
import shutil

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.jpg")


def main() -> None:
    data = open(SRC, "rb").read()
    assert data[:2] == b"\xff\xd8" and data[-2:] == b"\xff\xd9", "entry.jpg is not a complete JPEG"
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(SRC, "/output/entry.png")
    print(f"wrote /output/entry.png ({len(data)} bytes)")


if __name__ == "__main__":
    main()
