"""Command-line interface for the advanced Python library."""

import argparse
from collections.abc import Sequence

from . import __version__


def main(argv: Sequence[str] | None = None) -> None:
    """Run the command-line interface."""
    parser = argparse.ArgumentParser(prog="advanced-python-lib")
    parser.add_argument("--version", action="store_true")

    args = parser.parse_args(argv)

    if args.version:
        print(__version__)


if __name__ == "__main__":
    main()