# parser.py

import shlex

def parse_command(line: str):
    """
    Returns:
        command (str)
        args (list[str])
        redirect_file (str or None)
    """

    line = line.strip()
    if not line:
        return None, None, None

    redirect_file = None

    if "1>" in line:
        parts = line.split("1>", 1)
        line = parts[0].strip()
        redirect_file = parts[1].strip()
    elif ">" in line:
        parts = line.split(">", 1)
        line = parts[0].strip()
        redirect_file = parts[1].strip()

    tokens = shlex.split(line)

    if not tokens:
        return None, None, None

    command = tokens[0]
    args = tokens[1:]

    return command, args, redirect_file
