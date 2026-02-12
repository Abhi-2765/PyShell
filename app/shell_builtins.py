# builtins.py

import os
import shutil
from .commands import BUILTINS
from .utils import _write_out, _write_err

def exit_command(command):
    """
    Exits the shell.
    """
    code = int(command.args[0]) if command.args else 0
    os._exit(code)

def echo_command(command):
    """
    Prints the arguments.
    """
    output = " ".join(command.args) + "\n"
    _write_out(output, command)

def type_command(command):
    """
    Prints the type of the command.
    """
    if command.args[0] in BUILTINS:
        response = f"{command.args[0]} is a shell builtin\n"
        _write_out(response, command)
    elif shutil.which(command.args[0]) is not None:
        response = f"{command.args[0]} is {shutil.which(command.args[0])}\n"
        _write_out(response, command)
    else:
        error_message = f"{command.args[0]}: not found\n"
        _write_err(error_message, command)
    

def pwd_command(command):
    """
    Prints the current working directory.
    """
    _write_out(os.getcwd()+"\n", command)

def cd_command(command):
    """
    Changes the current directory.
    """
    path = command.args[0]
    if path == "~":
        os.chdir(os.environ.get("HOME"))
    elif os.path.exists(path):
        os.chdir(path)
    else:
        error_message = f"{path}: No such file or directory\n"
        _write_err(error_message, command)