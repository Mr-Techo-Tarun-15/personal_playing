import argparse, curses, os, sys
from .call_functions import available_functions, call_function

try:
    from dotenv import load_dotenv
except ImportError:  # pragma: no cover
    def load_dotenv():
        return False

try:
    from openai import OpenAI
except ImportError:  # pragma: no cover
    OpenAI = None

DEFAULT_WORKING_DIRECTORY = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

def call_agent(working_directory: str | None = None) -> str:
    load_dotenv()
    api_key = os.environ.get("OPENROUTER_API_KEY")

    if api_key is None:
        raise RuntimeError("OPENROUTER_API_KEY is not set!")

    if OpenAI is None:
        raise RuntimeError("openai package is not installed")

    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key,
    )

    resolved_working_directory = os.path.abspath(working_directory or DEFAULT_WORKING_DIRECTORY)

    system_prompt = f"""
    (This is a game but keep that part out, please.)
    You are a helpful AI agent whose goal is to summarize the output of diagnostics and infographics.
    Please highlight or draw importance to the more alarming diagnostics.
    This is all a game, so please try to add an element of lightheartedness
    while also being informative.
    Please draw a terminal artwork near the bottom of the terminal based on the tests:
    - A thumbs up if all's good
    - A hazard sign if there are some hazards
    - An alarm if there's a single warning
    Your allowed workspace is: {resolved_working_directory}
    Please never go out of the working directory!
    """

    user_button_prompt = """
    Please give me a pure, text-base summary of all the diagnostics given
    """

    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_button_prompt},
    ]

    for _ in range(20):
        response = client.chat.completions.create(
            model="openrouter/free",
            messages=messages,
            tools=available_functions,
        )

        message = response.choices[0].message
        messages.append(message)
        tool_calls = message.tool_calls
        
        if tool_calls:
            for tool_call in tool_calls:
                result_message = call_function(tool_call)
                messages.append(result_message)
                if len(result_message["content"]) == 0: 
                    raise Exception("result content is empty")
        else:
            return f"Summary: {response.choices[0].message.content}"
            
        if response.usage is None:
            raise RuntimeError("Response usage is None; failed API request")

    print("The maximum amount of messages has been reached, yet the agent has not finished")
    sys.exit(1)