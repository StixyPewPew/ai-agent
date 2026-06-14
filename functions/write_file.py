import os
from google.genai import types

def write_file(working_directory: str, file_path: str, content: str) -> str:

    try:
        working_file_abs = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(working_file_abs, file_path))
        valid_target_file = os.path.commonpath([working_file_abs, target_file]) == working_file_abs

        if os.path.isdir(target_file):
            return f'Error: Cannot write to "{file_path}" as it is a directory'

        if valid_target_file:
            os.makedirs(os.path.dirname(target_file), exist_ok=True)
            with open(target_file, "w") as f:
                f.write(content)
            return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

        else:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
    
    except Exception as e:
        return f'Error: Exception raised: "{e}"'
    
    ########################################################################################

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Checks to make sure that the destination is not a directory and, if not, writes content to the file",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path to access the specified file"
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The string that is to be written to the file once the file is confirmd to not be a directory"
            )
        },
        required= ["file_path", "content"],
    )
)