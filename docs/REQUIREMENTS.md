# Shell behavior

## Actions
Read one line at a time. Split POSIX-style quoted arguments. Run `cd`, `pwd`
and `exit` in the shell; look up other programs on the current PATH and wait
for them to finish. Children inherit the terminal. Recover from bad input and
launch errors. Test with a temporary executable, a directory containing spaces,
and a session that continues after an error. See `make check`.

## Data model & storage
A command is an argument vector. Session state consists of the process working
directory and last status. No persistent data or history. Changing back to the
starting path restores the directory; ending the process leaves its parent
unchanged. External programs control their own side effects.
