from openai import OpenAI
from config import OPENAI_API_KEY, MODEL

client = OpenAI(api_key=OPENAI_API_KEY)

SYSTEM_PROMPT = """
You are a helpful AI assistant.
Provide concise and accurate answers.
"""


def get_streaming_response(messages):

    stream = client.chat.completions.create(
        model=MODEL,
        messages=messages,
        stream=True
    )

    full_response = ""

    print("\nAssistant: ", end="", flush=True)

    for chunk in stream:

        if (
            chunk.choices
            and chunk.choices[0].delta.content
        ):
            text = chunk.choices[0].delta.content

            full_response += text

            print(text, end="", flush=True)

    print()

    return full_response