# utils.py

def _write_out(text, cmd):
    if cmd.stdout_file:
        with open(cmd.stdout_file, cmd.stdout_mode) as f:
            f.write(text)
    else:
        print(text, end="")


def _write_err(text, cmd):
    if cmd.stderr_file:
        with open(cmd.stderr_file, cmd.stderr_mode) as f:
            f.write(text)
    else:
        print(text, end="")
