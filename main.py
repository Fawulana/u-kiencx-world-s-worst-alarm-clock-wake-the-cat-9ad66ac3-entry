"""Emit the bundled artwork as the competition entry image.

The picture is a hopeless twin-bell alarm clock straining, sweating and
shouting with bloodshot eyes while a blissfully asleep orange cat drapes
itself over the bells, muffling them with its paws. The program simply
copies the shipped JPEG asset to the output location, byte for byte, so
every run is deterministic and offline.
"""

import os
import shutil


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "asset.jpg")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    destination = os.path.join(output_dir, "entry.png")
    # copyfile (not copy) keeps the output bytes identical to the asset,
    # with no metadata carried over.
    shutil.copyfile(source, destination)


if __name__ == "__main__":
    main()
