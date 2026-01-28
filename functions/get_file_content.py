import os
from google.genai import types

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Retrieves the content of a specified file relative to the working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the file to retrieve content from, relative to the working directory",
            ),
        },
    ),
)

def get_file_content(working_directory, file_path):

    try:
        if file_path is not None and not isinstance(file_path, str):
            raise Exception(f"{file_path} is not a directory")

        working_dir_abs = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_dir_abs, file_path))

        valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs

        if not valid_target_dir:
            raise Exception(f'Cannot read "{target_dir}" as it is outside the permitted working directory')

        if not os.path.isfile(target_dir):
            raise Exception(f'File not found or is not a regular file: "{target_dir}"')

        MAX_CHARS = 10000

        with open(target_dir, "r") as file:
            file_content_string = file.read(MAX_CHARS)

            if file.read(1):
                file_content_string += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'

            # print(file_content_string)
            return file_content_string

    except Exception as e:
        print(f"Error: {str(e)}")