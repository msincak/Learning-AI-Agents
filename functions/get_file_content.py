import os

MAX_CHARS = 10000

schema_get_file_content = {
    "type": "function",
    "function": {
        "name": "get_file_content",
        "description": "Gets the specific python file from the specified path",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "The path of the file which contents will be returned",
                },
            },
            "required": ["file_path"],
        },
    },
}

def get_file_content(working_directory: str, file_path: str) -> str:
    try:
        full_path = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(full_path, file_path))
        valid_path = os.path.commonpath([full_path, target_file])==full_path
        if valid_path is False:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        if os.path.isfile(target_file):
            with open(target_file, "r") as f:
                content = f.read(MAX_CHARS)
                if f.read(1):
                    content+= f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
                return content
        else:
            return f'Error: File not found or is not a regular file: "{file_path}"'
    except OSError as e:
        return f'Error: Caught an OS Exception: {e}'


