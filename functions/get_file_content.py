import os
from google.genai import types
MAX_CHARS = 10000

def get_file_content(working_directory: str, file_path: str) -> str:
    try:
        working_file_abs = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(working_file_abs, file_path))
        valid_target_file = os.path.commonpath([working_file_abs, target_file]) == working_file_abs

        if not valid_target_file:
            return f'Error: Cannot read file {file_path} as it is outside the permitted path'

        if os.path.isfile(target_file):
            #HERE IS WHERE WE NEED TO READ THE FILE CONTENTS AND RETURN IT AS A STRING
            with open(target_file, "r") as f:
                content = f.read(MAX_CHARS)
                if f.read(1):
                    content += f'[...File "{target_file}" truncated at {MAX_CHARS} characters]'
                    return content
                return content

        else:
            return f'Error: File not found or is not a regular file: "{target_file}"'

    except Exception as e:
        return f'Error: Exception raised: "{e}"'
    
    ###################################################################################33

schema_get_file_content = types.FunctionDeclaration(
    name= "get_file_content",
    description= "Reads the content of a specified file relative to the working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path to get to access the specified file"
            )
        },
        required= ["file_path"],
    )
)