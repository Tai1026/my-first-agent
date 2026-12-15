import os
import argparse
import json
import sys
from dotenv import load_dotenv
from openai import OpenAI
from prompts import system_prompt
from call_function import available_functions, call_function



def main():
    load_dotenv()
    api_key = os.environ.get("OPENROUTER_API_KEY")
    if api_key is None:
        raise RuntimeError("Environment variable wasn't found")

    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key,
    )

    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")

    args = parser.parse_args()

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
            raise RuntimeError("API erques likely failed. Check codebase, prompt or token usage before continuing")
        prompt_tokens_used = response.usage.prompt_tokens
        completion_tokens_used = response.usage.completion_tokens


        token_usage_msg = f"Prompt tokens: {prompt_tokens_used} \nResponse tokens: {completion_tokens_used}"

        if args.verbose:
            print(f"User prompt: {args.user_prompt}")
            print(token_usage_msg)

        message = response.choices[0].message
        messages.append(message)

        if message.tool_calls:    
            for tool_call in message.tool_calls:
                result_message = call_function(tool_call, args.verbose)
                messages.append(result_message)
                if not result_message["content"]:
                    raise Exception("No content found")
                if args.verbose:
                    print(f"-> {result_message['content']}")

        if not message.tool_calls:
            print(message.content)
            return

    sys.exit("Maximum iterations has been reached. Exiting program.")


if __name__ == "__main__":
    main()
