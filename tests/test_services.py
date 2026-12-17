import pytest

from mini_shell.services import Result, execute


class FakeSystem:
    def __init__(self):
        self.path = "/start"
        self.calls = []

    def cwd(self):
        return self.path

    def change_directory(self, directory):
        self.path = directory

    def run(self, argv):
        self.calls.append(argv)
        return 7


def test_builtins_take_precedence_over_path():
    system = FakeSystem()
    execute('cd "/two words"', system)
    assert execute("pwd", system).output == "/two words"
    assert execute("exit", system, 7) == Result(7, exiting=True)
    assert not system.calls


def test_quoting_preserves_argument_boundaries():
    system = FakeSystem()
    assert execute(r"""tool a\ b '' '$HOME' ';' --help""", system).status == 7
    assert system.calls == [["tool", "a b", "", "$HOME", ";", "--help"]]


@pytest.mark.parametrize("line", ["pwd x", "cd x y", "exit bad", "'", "''", "x\x00"])
def test_invalid_input_never_runs_or_exits(line):
    system = FakeSystem()
    result = execute(line, system)
    assert result.status == 2 and result.error and not result.exiting
    assert not system.calls and system.cwd() == "/start"


def test_blank_line_preserves_status():
    assert execute("   ", FakeSystem(), 7) == Result(7)
