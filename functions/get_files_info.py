import os
from google.genai import types

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)

def get_files_info(working_directory, directory="."):

    try:
        if directory is not None and not isinstance(directory, str):
            raise Exception(f"{directory} is not a directory")

        working_dir_abs = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_dir_abs, directory))

        valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs

        if not valid_target_dir:
            raise Exception(f"Cannot list {directory} as it is outside the permitted working directory")

        files = []

        for file in os.listdir(target_dir):
            file_path = os.path.join(target_dir, file)
            file_size = os.path.getsize(file_path)
            # print(f"- {file}: file_size={file_size} bytes, is_dir={os.path.isdir(file_path)}")
            files.append({
                "file_name": file,
                "file_size": file_size,
                "is_directory": os.path.isdir(file_path),
            })

        return files
    
    except Exception as e:
        print(f"Error: {str(e)}")