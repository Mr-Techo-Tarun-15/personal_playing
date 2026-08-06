import os, subprocess

schema_excecuter = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Executes a function in a file at a given filepath (relative or absolute) relative to a given working directory with provided set of arguments, returning nonzero status codes and the standard outputs and errors",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "The filepath (absolute or relative) leading to the file whose content is to be rewritten",
                },
                "args": {
                    "type": "array",
                    "items": {
                        "type": "string",
                    },
                    "description": "The arguements which are to be inputted into the function in the order provided"
                },
            },
            "required": [
                "file_path",
                "args",
            ],
        },
    },
}

def run_python_file(
    working_directory: str, file_path: str, 
    args: list[str] | None = None
) -> str:
    try:
        absolute_working_dir = os.path.realpath(working_directory)
        if file_path.startswith("/"):
            absolute_file_path = os.path.realpath(file_path)
        else:
            absolute_file_path = os.path.realpath(os.path.join(working_directory, file_path))
        
        valid_target_dir = os.path.commonpath([absolute_working_dir, absolute_file_path]) == absolute_working_dir
        is_dir = os.path.isfile(absolute_file_path)
    except Exception as e:
        return f"Error: {e}"
    
    if not valid_target_dir:
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    
    if not is_dir:
        return f'Error: "{file_path}" does not exist or is not a regular file'
    
    if not file_path.endswith(".py"):
        return f'Error: "{file_path}" is not a Python file'
    
    try:
        command = ["python", absolute_file_path]        
    except Exception as e:
        return f"Error: {e}"

    if args:
        command.extend(args)
        
    try:
        completed_process = subprocess.run(
            args=command,
            capture_output=True,
            text=True,
            timeout=30
        )
    except Exception as e:
        return f"Error: {e}"
    
    output_string = ""
    
    stdout_content = completed_process.stdout
    stderr_content = completed_process.stderr

    
    if completed_process.returncode != 0:
        output_string += f"Process exited with code {completed_process.returncode}\n"
    if stdout_content == "" and stderr_content == "":
        output_string += f"No output produced\n"
    else:
        output_string += f"STDOUT: {stdout_content}\nSTDERR: {stderr_content}\n"
    
    return output_string