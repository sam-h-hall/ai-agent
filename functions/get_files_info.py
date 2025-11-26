import os
from google.genai import types


def get_files_info(working_directory, directory="."):
    print("dir: ", directory)
    joined = os.path.join(working_directory, directory)
    print("joined: ", joined)
    full_path = os.path.abspath(joined)
    print("FP: ", full_path)
    if working_directory not in full_path and (
        os.path.isdir(full_path) or os.path.isfile(full_path)
    ):
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

    if not os.path.isdir(full_path):
        if os.path.isfile(full_path):
            return f'Error: "{full_path}" is not a directory'
    else:
        file_info = []
        for file in os.listdir(full_path):
            path_to_file = os.path.join(full_path, file)
            file_info.append(
                f"{file}: file_size={os.path.getsize(path_to_file)} bytes, is_dir={os.path.isdir(path_to_file)}"
            )
        return "\n".join(file_info)


schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
        },
    ),
)
