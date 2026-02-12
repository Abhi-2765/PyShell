# commands.py

from dataclasses import dataclass 
from typing import Optional, List

BUILTINS = ["exit", "echo", "type", "pwd", "cd"]

@dataclass
class Command:
    name: str 
    args: List[str] 

    stdout_file: Optional[str] = None 
    stdout_mode: str = "w"

    stderr_file: Optional[str] = None 
    stderr_mode: str = "w"