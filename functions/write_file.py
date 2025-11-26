import os
from google.genai import types


def write_file(working_directory, file_path, content):
    try:
        write_path = os.path.abspath(os.path.join(working_directory, file_path))

        # check if working directory in path
        if working_directory not in write_path:
            return f'Error: Cannot write to "{write_path}" as it is outside the permitted working directory'

        # check parent dir exists
        # if it doesn't, it will make it
        parent_dir = os.path.dirname(write_path)
        if parent_dir and not os.path.exists(parent_dir):
            os.makedirs(parent_dir, exist_ok=True)

        with open(write_path, mode="w") as file:
            file.write(content)

        return (
            f'Successfully wrote to "{write_path}" ({len(content)} characters written)'
        )

    except Exception as e:
        return f'Error: "{e}"'


schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes content to a file if it is in working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the file, relative to the working directory.",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The content to write to the file.",
            ),
        },
    ),
)
