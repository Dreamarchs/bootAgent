import os

def get_files_info(working_directory: str, directory: str = ".") -> str:
    try:
        abs_path = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(abs_path, directory))
        valid_target_dir = os.path.commonpath([abs_path, target_dir]) == abs_path
        # print(abs_path)
        # print(target_dir)
        # print(valid_target_dir)
        if not valid_target_dir:
            # print("not valid target dir")
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        if not os.path.isdir(abs_path):
            # print("not a dir")
            return f'Error: "{abs_path}" is not a directory'
        if valid_target_dir:
            # print("success")
            print(f'Success: "{directory}" is within the working directory')
        files_info: list[str] = []
        for filename in os.listdir(target_dir):
            filepath = os.path.join(target_dir, filename)
            is_dir = os.path.isdir(filepath)
            file_size = os.path.getsize(filepath)
            files_info.append(
                f"- {filename}: file_size={file_size} bytes, is_dir={is_dir}"
            )
        return "\n".join(files_info)  
    except Exception as e:
        return f'Error: {e}'