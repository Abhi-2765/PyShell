# parser.py

import shlex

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
        return None, None, None, None

    redirect_file = None
    error_redirect_file = None

    if "1>" in line:
        line, redirect_file = parse_redirection(line, "1>")
    elif "2>" in line:
        line, error_redirect_file = parse_redirection(line, "2>")
    elif ">" in line:
        line, redirect_file = parse_redirection(line, ">")

    tokens = shlex.split(line)

    if not tokens:
        return None, None, None

    if redirect_file:
        with open(redirect_file, "w") as f:
            pass
    if error_redirect_file:
        with open(error_redirect_file, "w") as f:
            pass

    command = tokens[0]
    args = tokens[1:]

    return command, args, redirect_file, error_redirect_file
