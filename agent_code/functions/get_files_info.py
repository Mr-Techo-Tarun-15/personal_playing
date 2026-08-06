import os
from pathlib import Path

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
        absolute_path = os.path.normpath(os.path.abspath(working_directory))
        target_path = os.path.normpath(os.path.join(absolute_path, directory))
        
        valid_target_dir = os.path.commonpath([absolute_path, target_path]) == absolute_path
        is_dir = os.path.isdir(target_path)
    except Exception as e:
        return f"Error: {e}"
        
    if not valid_target_dir:
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        
    if not is_dir:
        return f'Error: "{directory}" is not a directory'
    
    try:
        target_dir = Path(target_path)
    except Exception as e:
        return f"Error: {e}"
    
    if not target_dir.exists():
        return f'Error: The directory "{directory}" does not exist'
    
    formatted_summary_string = f""
    
    for item in target_dir.iterdir():
        
        formatted_summary_string += f"- {item.name}: file_size={item.stat().st_size} bytes, is_dir={item.is_dir()}\n"
    
    return formatted_summary_string
