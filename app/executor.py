# executor.py

import subprocess
from .utils import _write_or_print

def run_executable(command, args, redirect_file=None, error_redirect_file=None):
    try:
        stdout_target = None
        stderr_target = None

        if redirect_file:
            stdout_target = open(redirect_file, "w")
        if error_redirect_file:
            stderr_target = open(error_redirect_file, "w")

        subprocess.run([command, *args], stdout=stdout_target, stderr=stderr_target)
    except Exception as e:
        error_message = f"{command}: {e}\n"
        _write_or_print(error_message, error_redirect_file)
    finally:
        if stdout_target:
            stdout_target.close()
        if stderr_target:
            stderr_target.close()

