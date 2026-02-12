# executor.py

import subprocess
from .utils import _write_err

def run_executable(command):
    try:
        stdout_target = None
        stderr_target = None

        if command.stdout_file:
            stdout_target = open(command.stdout_file, command.stdout_mode)
        if command.stderr_file:
            stderr_target = open(command.stderr_file, command.stderr_mode)

        subprocess.run(
            [command.name, *command.args], stdout=stdout_target, 
            stderr=stderr_target
        )

    except Exception as e:
        error_message = f"{command.name}: {e}\n"
        _write_err(error_message, command.stderr_file)
        
    finally:
        if stdout_target:
            stdout_target.close()
        if stderr_target:
            stderr_target.close()


