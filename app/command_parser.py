# command_parser.py

import shlex
from .commands import Command

def parse_redirection(line: str, symbol: str):
    parts = line.split(symbol, 1)
    line = parts[0].strip()
    redirect_file = parts[1].strip()
    return line, redirect_file

def parse_command(line: str):
    """
    Returns:
        command (str)
        args (list[str])
        redirect_file (str or None)
        error_redirect_file (str or None)
    """

    line = line.strip()
    if not line:
        return None

    stdout_file = None
    stdout_mode = "w"
    stderr_file = None
    stderr_mode = "w"

    if "2>>" in line:
        line, stderr_file = parse_redirection(line, "2>>")
        stderr_mode = "a" 
    elif "2>" in line:
        line, stderr_file = parse_redirection(line, "2>")

    if "1>>" in line:
        line, stdout_file = parse_redirection(line, "1>>")
        stdout_mode = "a"
    elif ">>" in line:
        line, stdout_file = parse_redirection(line, ">>")
        stdout_mode = "a"
    elif "1>" in line:
        line, stdout_file = parse_redirection(line, "1>")
    elif ">" in line:
        line, stdout_file = parse_redirection(line, ">")

    tokens = shlex.split(line)

    if not tokens:
        return None

    if stdout_file:
        with open(stdout_file, stdout_mode) as f:
            pass
    if stderr_file:
        with open(stderr_file, stderr_mode) as f:
            pass

    return Command(
        name=tokens[0],
        args=tokens[1:],
        stdout_file=stdout_file,
        stdout_mode=stdout_mode,
        stderr_file=stderr_file,
        stderr_mode=stderr_mode,
    )