#!/usr/bin/env python3
import argparse
import os
import pathlib
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve()


def main() -> int:
    parser = argparse.ArgumentParser(allow_abbrev=False)
    parser.add_argument(
        "--skip",
        default="",
        help="Comma-separated hook ids to skip, passed to prek via SKIP",
    )
    args, files = parser.parse_known_args()

    env = os.environ.copy()
    if args.skip:
        env["SKIP"] = ",".join(filter(None, [env.get("SKIP"), args.skip]))

    cfg = HERE.parent / "environments-hooks.yaml"
    result = subprocess.run(
        [
            "prek",
            "run",
            "--config",
            f"{cfg}",
            "--files",
        ]
        + files,
        check=False,
        env=env,
    )
    return result.returncode


if __name__ == "__main__":
    sys.exit(main())
