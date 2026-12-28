# src/dworshak_config/__main__.py
"""Entry point for the dworshak-config Rich/Typer CLI."""

import sys

try:
    import typer  # noqa: F401
except ImportError:
    typer = None

if typer is not None:
    from .cli import app


def run() -> None:
    if typer is None:
        print(
            "Please install this package with the 'typer' extra to utilize the CLI.",
            file=sys.stderr,
        )
        sys.exit(1)

    app()


if __name__ == "__main__":
    run()
