import os
from google.genai import types


char_limit = 10000


def get_file_content(working_directory, file_path):
    try:
        full_path = os.path.abspath(os.path.join(working_directory, file_path))
        if os.path.isfile(full_path):
            if working_directory not in full_path:
                return f'Error: Cannot read "{full_path}" as it is outside the permitted working directory'

            # read file
            with open(full_path) as file:
                content = file.read()
                if len(content) > char_limit:
                    content = (
                        content[:char_limit]
                        + f'[...File "{full_path}" truncated at 10000 characters]'
                    )
                return content

        else:
            return f'Error: File not found or is not a regular file: "{full_path}"'

    except Exception as e:
        return f'Error: "{e}"'


schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Gets contents of a file, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the file, relative to the working directory.",
            ),
        },
    ),
)
