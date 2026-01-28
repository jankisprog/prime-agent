from google.genai import types
from functions.get_file_content import get_file_content
from functions.get_files_info import get_files_info
from functions.run_python_file import run_python_file
from functions.write_file import write_file

FUNCTION_MAP = {
    'get_files_info': get_files_info,
    'get_file_content': get_file_content,
    'run_python_file': run_python_file,
    'write_file': write_file,
}

def call_function(function_call, verbose=False):

    if verbose:
        print(f"\nCalling function: {function_call.name} with arguments {function_call.args}")

    function_name = function_call.name or ""

    if function_name not in FUNCTION_MAP:
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=function_name,
                    response=f"error: Unknown function: {function_name}"
                )
            ]
        )
    
    args = dict(function_call.args) if function_call.args else {}
    args['working_directory'] = "./calculator"

    function_result = FUNCTION_MAP[function_name](**args)

    return types.Content(
        role="tool",
        parts=[
            types.Part.from_function_response(
                name=function_name,
                response={"result": function_result}
            )
        ]
    )