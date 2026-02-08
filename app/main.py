import sys
import os
import shutil

def exit_command(code=0):
    """Exit the shell with the given code."""
    os._exit(int(code))

def echo_command(*args):
    """Echo the arguments to stdout."""
    print(' '.join(args))

def type_command(command):
    """Check if the command is a shell builtin or executable program."""
    if command in commands:
        print(f'{command} is a shell builtin')
    elif shutil.which(command) is not None:
        print(f'{command} is {shutil.which(command)}')
    else:
        print(f'{command}: not found')

commands = {
    "exit": exit_command,
    "echo": echo_command,
    "type": type_command,
}

def main():
    while True:
        sys.stdout.write("$ ")

        line = input()
        if not line:
            continue
            
        command_with_args = line.split()
        if not command_with_args:
            continue
            
        command = command_with_args[0]

        if command not in commands:
            print(f'{command}: command not found')
            continue
            
        commands[command](*command_with_args[1:])

if __name__ == "__main__":
    main()
