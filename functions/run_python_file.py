import os
import subprocess

schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Runs specified file and print results",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Name of a file relative to the working directory",
                },
            "args":{
                "type": "array",
                    "items": {
                        "type": "string",
                },
                "description": "Provide an argument to run through the program"}},
        "required": ["file_path"],
        },
    },
}

def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:
    try:
        work_dir_abs_path = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(work_dir_abs_path, file_path))
        valid_target_file = os.path.commonpath([work_dir_abs_path, target_file]) == work_dir_abs_path
        if valid_target_file != True:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if os.path.isfile(target_file) != True:
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if target_file.endswith(".py") != True:
            return f'Error: "{file_path}" is not a Python file'
        command = ["python", target_file]
        if args != None:
            command.extend(args)
        result = subprocess.run(
            command,
            cwd = work_dir_abs_path,
            capture_output=True,
            text=True,
            timeout=30,
        )
        outfeed = ""
        if result.returncode != 0:
            outfeed += f'"Process exited with code{result.returncode}"'
        if result.stdout == None and result.stderr == None:
            outfeen += '"No output produced"'
        else:
            if result.stdout:
                outfeed += f'STDOUT: {result.stdout}'
            if result.stderr:
                outfeed += f'STDERR: {result.stderr}'
        return outfeed
    except Exception as e:
        return f'    Error: executing Python file: {e}'
