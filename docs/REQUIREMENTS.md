# Requirements

## Scope

An interactive shell that runs any program on the current `PATH` and provides
three built-ins: `cd`, `pwd` and `exit`.

## Behavior

- Read one command per line. Show the `mini> ` prompt only on a terminal.
- Split each line into POSIX-style words once, honouring quotes and backslashes.
- Run `cd`, `pwd` and `exit` inside the shell; look up anything else on `PATH`
  and wait for it to finish. Programs inherit the terminal.
- Report errors on stderr and accept the next line, including after a failed
  launch or a failed `cd`.
- Leave with the last command's status on `exit` or end of input.

## State

The session state is the process working directory and the last status. The
shell keeps no history and writes no files. Because `cd` changes the process
directory, one process runs one session.

## Platforms

Python 3.11 or later on macOS and Linux, plus a Linux container.

## Out of scope

Pipelines, redirection, globbing, variable expansion, command substitution and
background jobs.
