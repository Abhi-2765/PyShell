# executor.py

import subprocess

def run_executable(command, args, redirect_file=None):
    try:
        if redirect_file:
            with open(redirect_file, "w") as f:
                subprocess.run([command, *args], stdout=f)
        else:
            subprocess.run([command, *args])
    except Exception as e:
        print(f"{command}: {e}")
