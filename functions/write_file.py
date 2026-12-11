import os

schema_write_file = {
    "type": "function",
    "function": {
        "name": "write_file",
        "description": "Write specified content to a new or existing location specified in the parameters",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Full path that specifies where the content will be written to (or overwritten in case of existing files)",
                },
                 "content":{
                     "type": "string",
                    "description": "The content stored as a string that will be written to specified file",
                },
                 "required":["file_path", "content"],
            },
        },
    },
}


def write_file(working_directory: str, file_path: str, content: str) -> str:
    try:
        full_path = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(full_path, file_path))
        valid_path= os.path.commonpath([full_path, target_file])==full_path
        print(target_file)
        if valid_path is False:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
        if os.path.isdir(target_file):
            return f'Error: Cannot write to "{file_path}" as it is a directory'
        with open(target_file, "w") as f:
            f.write(content)
            return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except OSError as e:
            return f'Caught an OS Exception: {e}'



