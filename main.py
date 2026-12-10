import os
import argparse
import json
from dotenv import load_dotenv
from openai import OpenAI
from prompts import system_prompt
from call_function import available_functions
from call_function import call_function



def main():
    print("Hello from MyAI!")
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("input_prompt", type=str, help="Input Prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    load_dotenv()
    api_key = os.environ.get("OPENROUTER_API_KEY")
    if not api_key:
        raise RuntimeError("You forgot to set up the .env")

    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key,
    )


    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": args.input_prompt},
    ]


    generate_content(client, messages, args.verbose)



def generate_content(client: OpenAI, messages: list, verbose: bool) -> None:

    response = client.chat.completions.create(
        model="openrouter/free",
        messages=messages,
        tools=available_functions,
        temperature=0,
    )
    if not response.usage:
        raise RuntimeError("API request failed.")

    if verbose:
        print("Prompt tokens:",response.usage.prompt_tokens)
        print("Response tokens:",response.usage.completion_tokens)

    message = response.choices[0].message
    if message.tool_calls:
        for tool_call in message.tool_calls:
            if tool_call.type != "function":
                continue
            function_args = json.loads(tool_call.function.arguments or "{}")
            result_message = call_function(tool_call, verbose)
            if result_message == None:
                raise Exception("Result message is empty")
            if verbose == True:
                print(f"-> {result_message['content']}")
    else:
        print(message.content)



if __name__ == "__main__":
    main()
