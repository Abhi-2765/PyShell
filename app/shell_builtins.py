# builtins.py

import os
import shutil
from .commands import BUILTINS
from .utils import _write_or_print

def exit_command(code=0, redirect_file=None, error_redirect_file=None):
    """
    Exits the shell.
    """
    os._exit(int(code))

def echo_command(*args, redirect_file=None, error_redirect_file=None):
    """
    Prints the arguments.
    """
    output = " ".join(args)
    _write_or_print(output + "\n", redirect_file)

def type_command(command, redirect_file=None, error_redirect_file=None):
    """
    Prints the type of the command.
    """
    if command in BUILTINS:
        response = f"{command} is a shell builtin"
        _write_or_print(response, redirect_file)
    elif shutil.which(command) is not None:
        response = f"{command} is {shutil.which(command)}"
        _write_or_print(response, redirect_file)
    else:
        error_message = f"{command}: not found\n"
        _write_or_print(error_message, error_redirect_file)
    

def pwd_command(redirect_file=None, error_redirect_file=None):
    """
    Prints the current working directory.
    """
    _write_or_print(os.getcwd(), redirect_file)

def cd_command(path, redirect_file=None, error_redirect_file=None):
    """
    Changes the current directory.
    """
    if path == "~":
        os.chdir(os.environ.get("HOME"))
    elif os.path.exists(path):
        os.chdir(path)
    else:
        error_message = f"{path}: No such file or directory\n"
        _write_or_print(error_message, error_redirect_file)