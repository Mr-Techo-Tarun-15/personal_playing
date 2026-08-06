import json
from .functions import executer, get_file_content, get_files_info
from collections.abc import Callable

available_functions = [
    executer.schema_excecuter,
    get_file_content.schema_get_file_content,
    get_files_info.schema_get_files_info,
]

def call_function(tool_call) -> dict:
    function_name = tool_call.function.name
    function_args = json.loads(tool_call.function.arguments or "{}")
    
    print(f" - Calling function: {function_name}")   
        
    function_map: dict[str, Callable[..., str]] = {
        "run_python_file": executer.run_python_file,
        "get_file_content": get_file_content.get_file_content,
        "get_files_info": get_files_info.get_files_info,
    }
    
    if function_name not in function_map:
        return {
            "role": "tool",
            "tool_call_id": tool_call.id,
            "content": f"Error: Unknown function: {function_name}",
        }
        
    function_args["working_directory"] = "./visuals"
    
    result = function_map[function_name](**function_args)
    
    return {
        "role": "tool",
        "tool_call_id": tool_call.id,
        "content": result,
    }