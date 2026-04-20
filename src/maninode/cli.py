"""Command-line interface for maninode.

Requires the optional ``cli`` extra::

    pip install "maninode[cli]"
"""

from __future__ import annotations

import sys

from maninode import __version__

try:
    import click
except ImportError:  # pragma: no cover
    sys.stderr.write(
        "The maninode CLI requires the 'cli' extra.\n"
        "Install it with:  pip install 'maninode[cli]'\n"
    )
    sys.exit(1)


@click.command()
@click.version_option(__version__, "-V", "--version", prog_name="maninode")
def main() -> int:
    """maninode — placeholder CLI. See https://maninode.ai"""
    click.echo(f"maninode {__version__} — placeholder. Visit https://maninode.ai")
    return 0


if __name__ == "__main__":
    main()
