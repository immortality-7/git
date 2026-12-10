"""Command-line entry point for workspace-git."""

from __future__ import annotations

import argparse


def greet(name: str = "World") -> str:
    """Return a greeting message."""
    return f"Hello, {name}!"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="workspace-git")
    parser.add_argument("name", nargs="?", default="World", help="name to greet")
    args = parser.parse_args(argv)
    print(greet(args.name))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
