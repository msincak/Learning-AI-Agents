import os
import subprocess
import sys

schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Run specified python file with give arguments, if any.",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Specified the full path where the python file that is to be run is located",
                    },
                "required":["file_path"],
            },
        },
    },
}

def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:
    try:
        full_path = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(full_path, file_path))
        valid_path = os.path.commonpath([full_path, target_file])==full_path
        if valid_path is False:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        print(target_file)
        if os.path.isfile(target_file)==False:
            return f'Error:  STDOUT: "{file_path}" does not exist'
        if (target_file.endswith('.py')== False):
            return f'Error: STDOUT: "{file_path}" is not a Python file'
        command = ["python", target_file]
        if not (args is None):
            command.extend(args)
        completed_obj =subprocess.run(command, capture_output=True, text=True, timeout=30)
        if((completed_obj.returncode ==0)== False):
            if(len(completed_obj.stdout) ==0 and len(completed_obj.stderr)==0):
                return "Process exited with code {completed_obj.returncode} and No output produced"
            return f"Process exited with code {completed_obj.returncode} with stdout: {completed_obj.stdout} and stderr: {completed_obj.stderr}"
        else:
            return f"Process exited with code {completed_obj.returncode} with STDOUT: {completed_obj.stdout} and STDERR: {completed_obj.stderr}"
    except OSError as e:
        return f"Error: executing Python file: {e}"

