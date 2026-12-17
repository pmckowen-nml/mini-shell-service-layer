# CLI reference

`mini-shell --help` prints startup help. `mini-shell` reads one line at a time.
The `mini> ` prompt appears only when standard input is a terminal.

| Input | Effect |
| --- | --- |
| `cd` | Go to the current user's home directory. |
| `cd [directory]` | Change directory for subsequent commands. Accepts relative paths and `~`. Quote paths containing spaces. |
| `pwd` | Print the physical working directory. |
| `exit` or Ctrl-D at an empty prompt | Leave with the previous status, initially zero. |
| Ctrl-C at the prompt | Cancel the line and return to the prompt. |
| `program [argument ...]` | Run one foreground executable, waiting for it to finish. |

Built-ins take precedence. To choose a specific external executable use a path,
such as `/bin/pwd`. Single quotes, double quotes and backslashes group or escape
arguments. `printf '%s\n' '$HOME'` prints the literal text `$HOME`. There is no
variable expansion, globbing, piping, redirection, command chaining or job control.

## Non-interactive input

From your regular shell, after `make install`:

```sh
printf 'cd /\npwd\nexit\n' | .venv/bin/mini-shell
```

Expect `/` on stdout. Programs inherit stdin, stdout and stderr. Use a terminal
for interactive children. Diagnostics go to stderr and the session continues.
Empty lines preserve the last status.

| Status | Meaning |
| --- | --- |
| 0 | Successful built-in |
| 1 | Directory operation failed |
| 2 | Invalid arguments or quoting |
| 126 / 127 | Could not launch / executable not found |
| 128 + signal | Child terminated by signal; Ctrl-C gives 130 |

Otherwise the shell uses the child's exit code.
