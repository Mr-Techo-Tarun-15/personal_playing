import os

MAX_CHARACTER_LIMIT: int = 10000

schema_get_file_content = {
    "type": "function",
    "function": {
        "name": "get_file_content",
        "description": "Provides the content of a file relative to a speicifc working directory; the content is limited to 10,000 characters; and the working directory and filepath (absolute or relative) are provided",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "The filepath (absolute or relative) leading to the file whose content is to be retrieved",
                },
            },
            "required": [
                "file_path",
            ],
        },
    },
}

def get_file_content(working_directory: str, file_path: str) -> str:    
    try:
        absolute_working_dir = os.path.realpath(working_directory)
        if file_path.startswith("/"):
            absolute_file_path = os.path.realpath(file_path)
        else:
            absolute_file_path = os.path.realpath(os.path.join(working_directory, file_path))
        
        valid_target_dir = os.path.commonpath([absolute_working_dir, absolute_file_path]) == absolute_working_dir
        is_file = os.path.isfile(absolute_file_path)
    except Exception as e:
        return f"Error: {e}"
        
    if not valid_target_dir:
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        
    if not is_file:
        return f'Error: File not found or is not a regular file: "{file_path}"'
        
    try:
        with open(absolute_file_path, 'r', encoding='utf-8') as file:
            content = file.read(MAX_CHARACTER_LIMIT)
            if MAX_CHARACTER_LIMIT and file.read(1):
                content += f'\n[...File "{file_path}" truncated at {MAX_CHARACTER_LIMIT} characters]'
            return content
    except Exception as e:
        return f"Error: {e}"
