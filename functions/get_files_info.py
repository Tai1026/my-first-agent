import os


def get_files_info(working_directory: str, directory: str = ".") -> str:
    try:
        work_dir_abs_path = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(work_dir_abs_path, directory))

        # This will be True or False
        valid_target_dir = os.path.commonpath([work_dir_abs_path, target_dir]) == work_dir_abs_path
        
        if not valid_target_dir:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

        if os.path.isdir(target_dir):
            return f'Success: "{directory}" is within the working directory'
        else:
            return f'Error: "{directory}" is not a directory'
    
    except Exception as e:
        return f"Error: {e}"
    