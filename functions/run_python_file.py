import os
import subprocess


schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Runs a python file",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "File path to the file to execute, relative to the working directory",
                },
                "args": {
                    "type": "array",
                    "items": {
                        "type": "string",
                    },
                    "description": "Any arguments required to run the python file. Can be None",
                }
            },
            "required": ["file_path",],
        },  
    },
}


def run_python_file( working_directory: str, file_path: str, args: list[str] | None = None) -> str:

    try:
        work_dir_abs_path = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(work_dir_abs_path, file_path))

        # This will be True or False
        valid_target_dir = os.path.commonpath([work_dir_abs_path, target_dir]) == work_dir_abs_path

        if not valid_target_dir:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(target_dir):
            return f'Error: "{file_path}" does not exist or is not a regular file'

        if not file_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'

        command = ["python", target_dir]
        
        if args is not None:
            command.extend(args)

        executed_file = subprocess.run(
            command, 
            capture_output=True, 
            text=True, 
            timeout=30
            )

        report = ""

        if executed_file.returncode != 0:
            report += f'Process exited with code {executed_file.returncode}\n'
        if executed_file.stdout is None and executed_file.stderr is None:
            report += f'No output produced\n'
        if executed_file.stderr:
            report += f'STDERR: {executed_file.stderr}\n'
        if executed_file.stdout:
            report += f'STDOUT: {executed_file.stdout}\n'
        return report        
        
    except Exception as e:
        return f'Error: execuitng Python file: {e}'

