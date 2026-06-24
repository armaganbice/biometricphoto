"""Simple CLI entry point for biometricphoto."""

from __future__ import annotations

import argparse


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="biometricphoto", description="Process a biometric photo")
    parser.add_argument("image", nargs="?", help="Path to the image file")
    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()

    if not args.image:
        parser.print_help()
        return 0

    print(f"Processing image: {args.image}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
