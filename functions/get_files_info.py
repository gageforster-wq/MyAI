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
        valid_target_dir = os.path.commonpath([work_dir_abs_path, target_dir]) == work_dir_abs_path
        if valid_target_dir != True:
            raise Exception(f'Cannot list "{directory}" as it is outside the permitted working directory')
        if os.path.isdir(target_dir) != True:
            raise Exception(f'"{directory}" is not a directory')
        in_dir = os.listdir(target_dir)
        dir_info = []
        for x in in_dir:
            target = os.path.normpath(os.path.join(target_dir, x))
            dir_info.append(f'    - {x}: file_size={os.path.getsize(target)}, is_dir={os.path.isdir(target)}')
        return "\n".join(dir_info)
    except Exception as e:
        return f'    Error: {e}'
