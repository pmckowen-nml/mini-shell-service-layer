# mini-shell (service-layer design)

[![Tests](https://github.com/pmckowen-nml/mini-shell-service-layer/actions/workflows/test.yml/badge.svg)](https://github.com/pmckowen-nml/mini-shell-service-layer/actions/workflows/test.yml)

This is an alternative design of [mini-shell](https://github.com/pmckowen-nml/mini-shell).
It separates command policy (a service layer) from operating-system effects (an
injected adapter), so the policy can be tested with a fake. The main version is in
that repository.

An interactive Python shell for macOS and Linux. Run a program by name on
`PATH`, or use the built-ins `cd`, `pwd` and `exit`.

## Try it

From the repository root, with [uv](https://docs.astral.sh/uv/) and Python 3.11+:

```sh
uv run --locked mini-shell
```

Alternatively, run `make run`, or `make docker-run` with Docker. The container
has its own filesystem and programs. To use the machine's existing PATH without
activating a virtual environment, run `make install` and then `.venv/bin/mini-shell`.

```text
mini> cd /
mini> pwd
/
mini> printf '<%s>\n' "two words" hello
<two words>
<hello>
mini> exit
```

`make check` runs type checking, packaging, pytest and lint checks.
`make docker-test` runs pytest in Linux. See `make help` for individual targets.

- [CLI reference](docs/cli.md)
- [Architecture and testing](docs/architecture.md)
- [Behavior contract](docs/REQUIREMENTS.md)
