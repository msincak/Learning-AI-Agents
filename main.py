import os
import argparse
from dotenv import load_dotenv
from openai import OpenAI
from prompts import system_prompt
from call_function import available_functions
import json
from call_function import call_function


def main():
    load_dotenv()
    api_key = os.environ.get("OPENROUTER_API_KEY")
    if api_key is None:
        raise RuntimeError ("Environment variable has not been foun")
    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key,
        )
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()
    # Now we can access `args.user_prompt`
    messages = [
    {"role": "system", "content": system_prompt},
    {"role": "user", "content": args.user_prompt},
    ]
    for _ in range(20):
        response = client.chat.completions.create(
        model="openrouter/free",
        messages=messages,
        tools=available_functions,
        )
        if response.usage is None:
            raise RunTimeError("Invalid/Failed API request")
        if args.verbose:
            print(f"User prompt: {args.user_prompt}")
            print(f"Prompt tokens: { response.usage.prompt_tokens}")
            print(f"Response tokens: {response.usage.completion_tokens}")
        message = response.choices[0].message
        messages.append(message)
        if (message.tool_calls is None):
            print(message.content)
            break
        else:
            for tool_call in message.tool_calls:
                function_args= json.loads(tool_call.function.arguments or "{}")
                result_message=call_function(tool_call)
                messages.append(result_message)
                if(result_message['content'] is None):
                    raise Exception("Content is empty/null")
                if(args.verbose):
                    print(f"-> {result_message['content']}")
                else:
                    print(f"Calling function: {tool_call.function.name}({function_args})")
                    


if __name__ == "__main__":
    main()
