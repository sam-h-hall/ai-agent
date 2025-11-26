from google.genai import types
from functions.get_file_content import get_file_content
from functions.get_files_info import get_files_info
from functions.write_file import write_file
from functions.run_python_file import run_python_file

available_functions = {
    "get_file_content": get_file_content,
    "get_files_info": get_files_info,
    "write_file": write_file,
    "run_python_file": run_python_file,
}


def call_function(function, verbose=False):
    function_name = function.name
    if verbose:
        print(f"Calling function: {function.name}({function.args})")
    else:
        print(f" - Calling function: {function.name}")

    # function.args doesn't have working_dir
    if function.name in available_functions:
        # function.args["working_directory"] = "./calculator"
        print("ARGS: ", function.args)
        res = available_functions[function.name]("calculator", **function.args)

        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=function_name,
                    response={"result": res},
                )
            ],
        )
    else:
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=function_name,
                    response={"error": f"Unknown function: {function.name}"},
                )
            ],
        )
