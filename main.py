import os
import argparse
from dotenv import load_dotenv
from openai import OpenAI





def main():
    print("Hello from myai!")
    load_dotenv()
    api_key = os.environ.get("OPENROUTER_API_KEY")
    if not api_key:
        raise RuntimeError("You forgot to set up the .env")
    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key,
    )
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("input_prompt", type=str, help="Input Prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    messages = [{"role": "user", "content": args.input_prompt},]
    response = client.chat.completions.create(
        model="openrouter/free",
        messages=messages)
    if not response.usage:
        raise RuntimeError("API request failed.")
    if args.verbose:
        print("User prompt:",args.input_prompt)
        print("Prompt tokens:",response.usage.prompt_tokens)
        print("Response tokens:",response.usage.completion_tokens)
        print("Response:")
    print(response.choices[0].message.content)

if __name__ == "__main__":
    main()
