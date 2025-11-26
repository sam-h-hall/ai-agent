from functions.run_python_file import run_python_file
from functions.call_function import call_function
from functions.get_files_info import get_files_info
from google.genai import types

print("1: ", get_files_info("calculator", "."))
# print("2: ", get_files_info("calculator", "pkg"))
# print("3: ", get_files_info("calculator", "/bin"))
# print("4: ", get_files_info("calculator", "../"))
print(
    "5: ",
    call_function(types.FunctionCall(name="get_files_info", args={"directory": "."})),
)

# print("1: ", get_file_content("calculator", "main.py"))
# print("2: ", get_file_content("calculator", "pkg/calculator.py"))
# print("3: ", get_file_content("calculator", "/bin/cat"))
# print("4: ", get_file_content("calculator", "pkg/does_not_exist.py"))

# print(write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum"))
# print(write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet"))
# print(write_file("calculator", "/tmp/temp.txt", "this should not be allowed"))

# print(run_python_file("calculator", "main.py"))
# print(run_python_file("calculator", "main.py", ["3 + 5"]))
# print(run_python_file("calculator", "tests.py"))
# print(run_python_file("calculator", "../main.py"))
# print(run_python_file("calculator", "nonexistent.py"))
# print(run_python_file("calculator", "lorem.txt"))

# fuck = types.FunctionCall(name="get_files_info", args=["calculator", "lorem.txt"])
# print(call_function(fuck))
