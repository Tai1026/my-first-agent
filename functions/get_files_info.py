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
        work_dir_abs_path = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(work_dir_abs_path, directory))

        # This will be True or False
        valid_target_dir = os.path.commonpath([work_dir_abs_path, target_dir]) == work_dir_abs_path

        if directory == ".":
            print('Result for current directory:')
        else:
            print(f'Result for "{directory}" directory:')
        
        if not valid_target_dir:
            return f'  Error: Cannot list "{directory}" as it is outside the permitted working directory\n'
        
        if not os.path.isdir(target_dir):
            return f'  Error: "{directory}" is not a directory\n'
        
        msg_list = []
        
        for item in os.listdir(target_dir):
            file_name = item
            file_size = str(os.path.getsize(os.path.join(target_dir, item)))
            is_dir = os.path.isdir(os.path.join(target_dir, item))
            msg = f"  - {file_name}: file_size={file_size}, is_dir={is_dir}"
            msg_list.append(msg)

        return f'{'\n'.join(msg_list)}\n'
        

    except Exception as e:
        return f"Error: {e}"

