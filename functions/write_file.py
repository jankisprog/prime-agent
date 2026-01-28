import os
from google.genai import types

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes content to a specified file relative to the working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the file to write content to, relative to the working directory",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="Content to write to the file",
            ),
        },
    ),
)

def write_file(working_directory, file_path, content):

    try:

        if file_path is not None and not isinstance(file_path, str):
            raise Exception(f"{file_path} is not a directory")

        working_dir_abs = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_dir_abs, file_path))

        valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs

        if not valid_target_dir:
            raise Exception(f'Cannot write to "{file_path}" as it is outside the permitted working directory')

        if os.path.isdir(target_dir):
            raise Exception(f'Cannot write to "{file_path}" as it is a directory')

        os.makedirs(os.path.dirname(target_dir), exist_ok=True)

        with open(target_dir, "w") as file:
            file.write(content)
            print(f'Successfully wrote to "{file_path}" ({len(content)} characters written)')
        
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

    except Exception as e:
        print(f"Error: {str(e)}")