import os
from config import MAX_CHARS


schema_get_file_content = {
    "type": "function",
    "function": {
        "name": "get_file_content",
        "description": "Lists file content in a specified file path relative to the working directory, providing file contents",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "File path to list the file content from, relative to the working directory",
                },
            },
            "required": ["file_path"],
        },  
    },
}

def get_file_content(working_directory: str, file_path: str) -> str:

    try:
        work_dir_abs_path = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(work_dir_abs_path, file_path))

        # This will be True or False
        valid_target_dir = os.path.commonpath([work_dir_abs_path, target_dir]) == work_dir_abs_path

        if not valid_target_dir:
            return f'  Error: Cannot list "{file_path}" as it is outside the permitted working directory\n'

        if not os.path.isfile(target_dir):
            return f'  Error: File not found or is not a regular file: "{file_path}"\n'

        with open(target_dir, "r") as f:
            file_content_string = f.read(MAX_CHARS)
            # After reading the first MAX_CHARS...
            if f.read(1):
                file_content_string += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
            return file_content_string


    except Exception as e:
        return f'Error: {e}'