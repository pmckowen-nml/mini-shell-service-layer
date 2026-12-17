import os
import subprocess
from pathlib import Path

from click.testing import CliRunner

from mini_shell.cli import main


def test_recovery_and_exit():
    result = CliRunner().invoke(main, input="'\npwd\nexit\npwd\n")
    assert result.exit_code == 0
    assert "syntax:" in result.stderr
    assert result.stdout.splitlines() == [os.getcwd()]


def shell(root, commands):
    return subprocess.run(
        ["mini-shell"],
        check=False,
        cwd=root,
        env={**os.environ, "HOME": str(root), "PATH": f"{root}:{os.environ['PATH']}"},
        input=commands,
        text=True,
        capture_output=True,
        timeout=5,
    )


def test_path_lookup_and_directory_round_trip(tmp_path):
    root = tmp_path.resolve()
    child = root / "two words"
    child.mkdir()
    probe = root / "show-args"
    probe.write_text('#!/bin/sh\npwd\nprintf "<%s>\\n" "$@"\n')
    probe.chmod(0o755)
    before = Path.cwd()
    result = shell(root, 'cd "two words"\npwd\nshow-args "a b" ""\ncd\npwd\nexit\n')
    assert result.returncode == 0, result.stderr
    assert result.stdout.splitlines() == [str(child), str(child), "<a b>", "<>", str(root)]
    assert Path.cwd() == before


def test_missing_program_and_failed_cd_are_recoverable(tmp_path):
    result = shell(tmp_path, "missing-xyz-123\ncd nowhere\npwd\n")
    assert "command not found" in result.stderr and "cd:" in result.stderr
    assert result.stdout.strip() == str(tmp_path.resolve())
    assert result.returncode == 0


def test_non_executable(tmp_path):
    (tmp_path / "blocked-tool").touch(mode=0o600)
    assert shell(tmp_path, "blocked-tool\nexit\n").returncode == 126


def test_child_exit_code_at_eof(tmp_path):
    assert shell(tmp_path, "sh -c 'exit 23'\n").returncode == 23
