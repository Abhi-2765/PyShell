# main.py

import sys
import shutil
import readline

from .auto_complete import completer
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

readline.set_completer(completer)
readline.parse_and_bind("tab: complete")

def main():
    while True:
        sys.stdout.write("$ ")
        line = input()

        command = parse_command(line)

        if not command:
            continue

        if command.name in commands:
            commands[command.name](command)
        elif shutil.which(command.name) is not None:
            try:
                run_executable(command)
            except Exception as e:
                print(f"{command.name}: {e}")
        else:
            print(f"{command.name}: command not found")

if __name__ == "__main__":
    main()
