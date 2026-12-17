# From a line to a process

For `cd "two words"`, `cli.session` reads a line and passes it with the last
status to `services.execute`. `shlex.split` produces `['cd', 'two words']`.
The service checks arity and calls `system.change_directory`. `LocalSystem`
calls `os.chdir` in the shell process. A child could change only its own
directory, so delegating `cd` to a subprocess would lose the change on return.

For `ls -l`, the service passes the argument list intact to `system.run`.
`subprocess.run` searches PATH and connects the child to the existing streams.
There is no second parsing pass through a system shell. The service returns a
`Result` containing the status, any built-in output or diagnostic, and whether
to leave. Only the CLI ends the session.

## Design choices

The design draws on the companion code for *Architecture Patterns with Python*:

- [Chapter 3](https://github.com/cosmicpython/code/blob/chapter_03_abstractions/sync.py): separate decisions from filesystem effects.
- [Chapter 4](https://github.com/cosmicpython/code/blob/chapter_04_service_layer/services.py): expose a use case that tests can invoke with a fake.
- [Chapter 13](https://github.com/cosmicpython/code/blob/chapter_13_dependency_injection/src/allocation/bootstrap.py): wire dependencies at the boundary. Here `main` constructs the only adapter.

`System` is a structural protocol. Adding an alias or a built-in that returns
text needs only a service change and a test. A new OS capability belongs in the
protocol, real adapter and test double. The shell runs one session per process
because the working directory is process-wide. There is no persistent domain
state requiring a repository or unit of work.

## Test strategy

`tests/test_services.py` exercises decisions without subprocesses. `tests/test_cli.py`
uses Click's runner and real child processes with a temporary PATH, HOME and
working directory. `make coverage` shows uncovered lines. `make build` produces
a source archive and wheel in `dist/`.
