#!/usr/bin/env python3
"""Entry program for THE WORLD, Sunday 6 December 2026.

Copies the newspaper front page (entry.png, stored next to this file)
byte-for-byte to output/entry.png. Uses only the Python standard library
and never touches the network. Running it twice produces an identical file.
"""
import os
import shutil
import sys

SOURCE_NAME = "entry.png"
OUTPUT_NAME = "entry.png"


def resolve_output(argv):
    """Work out where the output file goes.

    The grader may pass an output directory (or a full file path) as the
    first argument; otherwise the default is output/entry.png next to the
    current working directory.
    """
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return os.path.join(env_dir, OUTPUT_NAME)
    if len(argv) > 1:
        target = argv[1]
        if target.endswith(".png"):
            return target
        return os.path.join(target, OUTPUT_NAME)
    return os.path.join(os.getcwd(), "output", OUTPUT_NAME)


def main(argv):
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, SOURCE_NAME)
    if not os.path.isfile(source):
        sys.stderr.write("missing source image: %s\n" % source)
        return 1

    output = resolve_output(argv)
    out_dir = os.path.dirname(os.path.abspath(output))
    os.makedirs(out_dir, exist_ok=True)

    # Byte-for-byte copy: the image is never opened, decoded or re-encoded,
    # so the output is identical to the source every single run.
    shutil.copyfile(source, output)
    print("wrote %s" % output)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
