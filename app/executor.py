# executor.py

import subprocess
from .utils import _write_or_print

def run_executable(command, args, redirect_file=None, error_redirect_file=None):
    try:
        if redirect_file:
            with open(redirect_file, "w") as f:
                subprocess.run([command, *args], stdout=f)
        else:
            subprocess.run([command, *args])
    except Exception as e:
        error_message = f"{command}: {e}\n"
        _write_or_print(error_message, error_redirect_file)

