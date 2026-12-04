import os
from dotenv import load_dotenv
from openai import OpenAI



def main():
    load_dotenv()
    api_key = os.environ.get("OPENROUTER_API_KEY")
    if api_key is None:
        raise RuntimeError("Environment variable wasn't found")

    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key,
    )

    response = client.chat.completions.create(
        model="openrouter/free",
        messages=[
            {
                "role": "user",
                "content": "Why is Boot.dev such a great place to learn backend development? Use one paragraph maximum.",
            }
        ],
    )

    if response.usage is None:
        raise RuntimeError("API erques likely failed. Check codebase, prompt or token usage before continuing")
    promt_tokens_used = response.usage.prompt_tokens
    completion_tokens_used = response.usage.completion_tokens


    token_usage_msg = f"Prompt tokens: {promt_tokens_used} \nResponse tokens: {completion_tokens_used}"

    print(token_usage_msg)
    print(response.choices[0].message.content)


if __name__ == "__main__":
    main()
