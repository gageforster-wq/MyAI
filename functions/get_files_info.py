import os





def get_files_info(working_directory: str, directory: str = ".") -> str:
    try:
        work_dir_abs_path = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(work_dir_abs_path, directory))
        if os.path.isdir(target_dir) != True:
            raise Exception(f'"{directory}" is not a directory')
        valid_target_dir = os.path.commonpath([work_dir_abs_path, target_dir]) == work_dir_abs_path
        if valid_target_dir != True:
            raise Exception(f'Cannot list "{directory}" as it is outside the permitted working directory')
        return f'Success: "{directory}" is within the working directory'
    except Exception as e:
        return f'Error: {e}'
