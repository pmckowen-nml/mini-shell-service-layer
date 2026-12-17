import sys

import click

from .adapters import LocalSystem
from .services import System, execute


def session(system: System) -> int:
    prompt = "mini> " if sys.stdin.isatty() else ""
    status = 0
    while True:
        try:
            result = execute(input(prompt), system, status)
        except EOFError:
            return status
        except KeyboardInterrupt:
            click.echo(err=True)
            status = 130
            continue

        if result.output:
            click.echo(result.output)
        if result.error:
            click.echo(result.error, err=True)
        if result.exiting:
            return result.status
        status = result.status


@click.command()
def main() -> None:
    """Run programs on PATH or use cd [directory], pwd and exit.

    Enter one command per line. Quote arguments containing spaces.
    Press Ctrl-D to leave or Ctrl-C to cancel a line.
    """
    raise SystemExit(session(LocalSystem()))
