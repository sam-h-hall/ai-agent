import os
import sys
import subprocess
from google.genai import types


def run_python_file(working_directory, file_path, args=[]):
    try:
        target_path = os.path.abspath(os.path.join(working_directory, file_path))
        working_directory = os.path.abspath(working_directory)

        if os.path.isfile(target_path) and os.path.isdir(working_directory):
            if not target_path.endswith(".py"):
                return f'Error: "{file_path}" is not a Python file.'

            if working_directory not in target_path:
                return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

            result = subprocess.run(
                args=[sys.executable, target_path, *args],
                capture_output=True,
                cwd=working_directory,
                timeout=30,
            )

            if not result.stderr and not result.stdout:
                return "No output produced"

            response = f"STDOUT: {result.stdout} STDERR: {result.stderr}"

            if result.returncode != 0:
                return response + f"Process exited with code {result.returncode}"

            return response

        else:
            return f'Error: File "{file_path}" not found.'

    except Exception as e:
        return f"Error: executing Python file: {e}"


schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes a file if it is in the working directory and it is a python file.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the file, relative to the working directory.",
            ),
            "args": types.Schema(
                type=types.Type.STRING,
                description="Any other arguments to pass to the program being executed.",
            ),
        },
    ),
)
