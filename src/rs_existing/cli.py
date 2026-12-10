import argparse
import sys
from collections.abc import Sequence

from greeting_tools import normalize_name

__all__ = ['greet', 'main']


def greet(name: str) -> str:
    """Return the greeting for name."""
    return f'Hello, {normalize_name(name)}!'


def shout(name: str) -> str:  # noqa: V103  # rs-exception: EX-3
    """Return the greeting in capitals."""
    return greet(name).upper()


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog='rs-existing', description='Print a greeting.')
    parser.add_argument('name', nargs='?', default='world', help='who to greet; default: world')
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    sys.stdout.write(f'{greet(args.name)}\n')
    return 0
