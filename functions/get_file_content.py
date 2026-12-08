import os


schema_get_file_content = {
    "type": "function",
    "function": {
        "name": "get_file_content",
        "description": "Opens and prints a documents contents",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Name of a file relative to the working directory",
                },
            },
        "required": ["file_path"],
        },
    },
}

def get_file_content(working_directory: str, file_path: str) -> str:
    try:
        work_dir_abs_path = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(work_dir_abs_path, file_path))
        valid_target_file = os.path.commonpath([work_dir_abs_path, target_file]) == work_dir_abs_path
        if valid_target_file != True:
            raise Exception(f'Cannot list "{file_path}" as it is outside the permitted working directory')
        if os.path.isfile(target_file) != True:
            raise Exception(f'File not found or is not a regular file: "{file_path}"')
        max_chars = 10000
        with open(target_file, "r") as f:
            content = f.read(max_chars)
            if f.read(1):
                content += f'[...File "{file_path}" truncated at {max_chars} characters]'
        return content
    except Exception as e:
        return f'    Error: {e}'
