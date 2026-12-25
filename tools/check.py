#!/usr/bin/env python3
"""Compile the protocol descriptors without generating source code."""

import argparse
import os
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parents[1]


def check():
    os.chdir(ROOT)
    files = sorted(str(p) for p in ROOT.rglob("*.proto")
                   if not any(part.startswith(".") for part in p.relative_to(ROOT).parts))
    if not files:
        raise SystemExit("No .proto files found")
    args = ["protoc", "-I", str(ROOT)]
    subprocess.run([*args, "--descriptor_set_out=" + os.devnull, *files], check=True)
    print(f"Compiled {len(files)} protocols")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=["quick", "full"], nargs="?", default="full")
    parser.parse_args()
    try:
        check()
    except (OSError, subprocess.CalledProcessError) as error:
        raise SystemExit(f"Protocol check failed: {error}") from error
