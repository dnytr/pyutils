#!/usr/bin/env python3
"""
python script that try to behave like `command -v` in bash or `which`. The behaivor is to check
how a command name would be resolved by the shell, for te case of command the limitation is that can't
detect shell builtins, functions or alias. It return the path of the command or nothing and non-zero exit code
"""

import os
import sys

def is_executable_file(path):
    return (
        os.path.isfile(path) and
        os.access(path, os.X_OK)
    )

def which(command):
    path_env = os.environ.get("PATH", "")
    paths = path_env.split(os.pathsep)

    # If command already contains a slash, check directly
    if os.sep in command:
        if is_executable_file(command):
            return os.path.abspath(command)
        return None

    for directory in paths:
        if not directory:
            directory = os.getcwd()

        candidate = os.path.join(directory, command)
        if is_executable_file(candidate):
            return candidate

    return None

def main():
    if len(sys.argv) != 2:
        print(f"Usage: {sys.argv[0]} <command>", file=sys.stderr)
        sys.exit(2)

    result = which(sys.argv[1])

    if result:
        print(result)
        sys.exit(0)
    else:
        sys.exit(1)

if __name__ == "__main__":
    main()
