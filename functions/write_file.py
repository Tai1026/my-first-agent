import os


schema_write_file = {
    "type": "function",
    "function": {
        "name": "write_file",
        "description": "Overwrites or writes file content based on the provided content",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "File path to the file to overwrite, relative to the working directory. If no file exists with the file path name, write a new file instead",
                },
                "content": {
                    "type": "string",
                    "description": "Content to overwrite the file with",
                }
            },
            "required": ["file_path", "content"],
        },  
    },
}


def write_file(working_directory: str, file_path: str, content: str) -> str:

    try:
        work_dir_abs_path = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(work_dir_abs_path, file_path))

        # This will be True or False
        valid_target_dir = os.path.commonpath([work_dir_abs_path, target_dir]) == work_dir_abs_path

        if not valid_target_dir:
            return f'  Error: Cannot write to "{file_path}" as it is outside the permitted working directory\n'
        
        if os.path.isdir(target_dir):
            return f'  Error: Cannot writh to "{file_path}" as it is a directory\n'

        os.makedirs(os.path.dirname(target_dir), exist_ok=True)

        with open(target_dir, "w") as f:
            f.write(content)
            return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'


    except Exception as e:
        return f"Error: {e}"