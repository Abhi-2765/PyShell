# main.py

import sys
import shutil

from .command_parser import parse_command
from .executor import run_executable
from .shell_builtins import (
    exit_command,
    echo_command,
    type_command,
    pwd_command,
    cd_command,
)

commands = {
    "exit": exit_command,
    "echo": echo_command,
    "type": type_command,
    "pwd": pwd_command,
    "cd": cd_command,
}

def main():
    while True:
        sys.stdout.write("$ ")
        line = input()

        command, args, redirect_file, error_redirect_file = parse_command(line)

        if not command:
            continue

        if command in commands:
            commands[command](*args, redirect_file=redirect_file, error_redirect_file=error_redirect_file)
        elif shutil.which(command) is not None:
            try:
                run_executable(command, args, redirect_file=redirect_file, error_redirect_file=error_redirect_file)
            except Exception as e:
                print(f"{command}: {e}")
        else:
            print(f"{command}: command not found")

if __name__ == "__main__":
    main()
