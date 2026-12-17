# Development

Run `make install`, then `make check`. Use `uv run --locked pytest -q -k quoting`
for a focused test. `make format` applies Ruff formatting. `make docker-test`
checks the installed package in Linux; `make docker-build` builds the non-root
runtime. With Colima, prefix Docker targets with `DOCKER_CONTEXT=colima`.

For a terminal smoke test, `make run`, type `cd /`, `pwd`, then `exit`. Expect
`/` followed by a return to the original terminal directory. The test process
must have the installed `mini-shell` script on PATH. If testing a new built-in,
cover incorrect argument counts as well as success and error recovery.
