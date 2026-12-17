"""Execute one command without depending on a particular terminal or OS."""

import shlex
from dataclasses import dataclass
from typing import Protocol


class System(Protocol):
    def cwd(self) -> str: ...
    def change_directory(self, directory: str) -> None: ...
    def run(self, argv: list[str]) -> int: ...


@dataclass(frozen=True)
class Result:
    status: int = 0
    output: str = ""
    error: str = ""
    exiting: bool = False


def execute(line: str, system: System, last_status: int = 0) -> Result:
    try:
        argv = shlex.split(line)
    except ValueError as exc:
        return Result(2, error=f"syntax: {exc}")
    if not argv:
        return Result(last_status)

    name, *args = argv
    if not name or "\x00" in line:
        return Result(2, error="invalid command or argument")

    try:
        if name == "exit":
            if args:
                return Result(2, error="usage: exit")
            return Result(last_status, exiting=True)
        if name == "pwd":
            if args:
                return Result(2, error="usage: pwd")
            return Result(output=system.cwd())
        if name == "cd":
            if len(args) > 1:
                return Result(2, error="usage: cd [directory]")
            system.change_directory(args[0] if args else "~")
            return Result()
    except OSError as exc:
        return Result(1, error=f"{name}: {exc}")

    try:
        return Result(system.run(argv))
    except FileNotFoundError:
        return Result(127, error=f"{name}: command not found")
    except OSError as exc:
        return Result(126, error=f"{name}: {exc.strerror}")
