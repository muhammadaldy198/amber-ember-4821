"""Write the finished Christmas dinner picture to the output folder."""

import os
import shutil


def picture_source():
    """Return the picture file that ships beside this program."""
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "entry.jpg")


def main():
    """Copy the picture into /output under the required name."""
    os.makedirs("/output", exist_ok=True)
    destination = "/output/entry.png"
    shutil.copyfile(picture_source(), destination)
    return destination


if __name__ == "__main__":
    main()
