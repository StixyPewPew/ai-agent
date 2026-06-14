import os
import subprocess
from google.genai import types

def run_python_file(working_directory: str, file_path: str, args: list[str] | None = None) -> str:

    try:
        working_file_abs = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(working_file_abs, file_path))
        valid_target_file = os.path.commonpath([working_file_abs, target_file]) == working_file_abs

        if not valid_target_file:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        
        if not os.path.isfile(target_file):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        
        if file_path.endswith('.py'):
            command = ["python", target_file]
            if args:
                command.extend(args)

            completed_process = subprocess.run(command, capture_output=True, text=True, cwd=working_file_abs, timeout=30)

            output_string = ""
            if completed_process.returncode != 0:
                output_string += f'Process exited with code {completed_process.returncode}\n'
            if not completed_process.stdout and not completed_process.stderr:
                output_string += "No output produced\n"
            else:
                if completed_process.stdout:
                    output_string += f'STDOUT: {completed_process.stdout}\n'
                if completed_process.stderr:
                    output_string += f'STDERR: {completed_process.stderr}\n'
            return output_string

        else:
            return f'Error "{file_path}" is not a Python file'
        
    except Exception as e:
        return f'Error: {e}'
    
    ######################################################################################

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description= "Verifies that the file is a python file and returns output",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path to access the specified file"
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(type=types.Type.STRING),
                description="List of args to extend the command variable"
            )
        },
        required= ["file_path"],
    )
)