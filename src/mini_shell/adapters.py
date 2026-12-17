import os
import subprocess


class LocalSystem:
    def cwd(self) -> str:
        return os.getcwd()

    def change_directory(self, directory: str) -> None:
        os.chdir(os.path.expanduser(directory))
        os.environ["PWD"] = os.getcwd()

    def run(self, argv: list[str]) -> int:
        # Inherit the terminal and let the OS resolve argv[0] on PATH.
        code = subprocess.run(argv, check=False).returncode
        return code if code >= 0 else 128 - code
