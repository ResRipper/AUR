#!/usr/bin/python3
# Copyright 2025 resripper.
# SPDX-License-Identifier: Apache-2.0

# Push changes to AUR
#
# Prerequisites:
#   - Set a remote to AUR with the same name as the package:
#       git remote add -f <package name> <remote URL>

from argparse import ArgumentParser
from pathlib import Path
from subprocess import run

if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("path", help="Package folder path", type=Path)
    args = parser.parse_args()

    # Check if target exist
    if not args.path.is_dir():
        raise FileNotFoundError(args.path)

    # Push
    run(
        [
            "git",
            "subtree",
            "push",
            "--prefix=" + str(args.path),
            args.path.name,
            "master",
        ],
        check=True,
    )
