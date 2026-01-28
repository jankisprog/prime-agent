import os
import subprocess as sp
from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes a Python file in a specified directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the Python file to execute, relative to the working directory",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(
                    type=types.Type.STRING,
                ),
                description="Optional list of arguments to pass to the Python file",
            ),
        },
    ),
)

def run_python_file(working_directory, file_path, args=None):

    try:

        if file_path is not None and not isinstance(file_path, str):
            raise Exception(f"{file_path} is not a directory")

        working_dir_abs = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_dir_abs, file_path))

        valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs

        if not valid_target_dir:
            raise Exception(f'Cannot execute "{file_path}" as it is outside the permitted working directory')

        if not os.path.isfile(target_dir):
            raise Exception(f'Error: "{file_path}" does not exist or is not a regular file')

        if ".py" not in target_dir:
            raise Exception(f'Error: "{file_path}" is not a Python file')

        command = ["python", target_dir]

        if args is not None:
            command.extend(args)

        process = sp.run(command, cwd=working_directory, capture_output=True, text=True, timeout=300)
        response = None

        if process.returncode != 0:
            raise Exception(f'STDERR: Process exited with code {process.stderr}')
        elif not process.stdout and not process.stderr:
            raise Exception('No output produced')
        elif process.stdout:
            print(f"STDOUT: {process.stdout}")
            response = process.stdout
        elif process.stderr:
            print(f"STDERR: {process.stderr}")
            response = process.stderr

        return response

    except Exception as e:
        print(f"Error: executing Python file: {str(e)}")