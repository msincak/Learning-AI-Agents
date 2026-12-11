import os

schema_get_files_info = {
    "type": "function",
    "function": {
        "name": "get_files_info",
        "description": "Lists files in a specified directory relative to the working directory, providing file size and directory status",
        "parameters": {
            "type": "object",
            "properties": {
                "directory": {
                    "type": "string",
                    "description": "Directory path to list files from, relative to the working directory (default is the working directory itself)",
                },
            },
        },
    },
}


def get_files_info(working_directory: str, directory: str = ".") -> str:
    try:
        full_path = os.path.abspath(working_directory)
        full_target_directory= os.path.normpath(os.path.join(full_path, directory))
        valid_path = os.path.commonpath([full_path, full_target_directory])==full_path
        if valid_path is False:
            return (f'Cannot list "{directory}"')
        if os.path.isdir(full_target_directory):
            files_list = os.listdir(full_target_directory)
            for item in files_list:
                name = item
                is_dir =os.path.isdir(os.path.join(full_target_directory,name)); 
                file_size = os.path.getsize(os.path.join( full_target_directory,name))                    
                print(f"Result for {directory} directory:\n\t-{name}: file_size={file_size}, is_dir={is_dir}")
            return "Success:"
        else:
            return f'is not a directory'

    except OSError as e:
        return f'Error: Failed to get correct directory: {e}'
