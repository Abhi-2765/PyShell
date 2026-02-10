import sys
import os
import shutil
import subprocess
import shlex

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

def pwd_command():
    """Print the current working directory."""
    print(os.getcwd())

def cd_command(path):   
    """Change current working directory"""
    if os.path.exists(path):
        os.chdir(path)
    elif path == "~":
        os.chdir(os.environ.get("HOME"))
    else:
        print(f'{path}: No such file or directory')

def run_executable(command, args):
    try:
        result = subprocess.run([command, *args])
    except Exception as e:
        print(f'{command}: {e}')
        return 1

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
        if not line:
            continue

        command_with_args = shlex.split(line)

        if not command_with_args:
            continue
            
        command = command_with_args[0]

        if shutil.which(command) is not None:
            run_executable(command, command_with_args[1:])
        elif command not in commands:
            print(f'{command}: command not found')
        else:
            commands[command](*command_with_args[1:])

if __name__ == "__main__":
    main()
