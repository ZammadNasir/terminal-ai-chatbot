from chatbot import get_streaming_response
from history import load_history, save_history

SYSTEM_PROMPT = {
    "role": "system",
    "content": """
    You are a professional AI assistant.
    Be helpful, concise, and accurate.
    """
}


def main():

    print("=" * 50)
    print("Terminal AI Chatbot")
    print("Type 'exit' to quit.")
    print("=" * 50)

    history = load_history()

    while True:

        user_input = input("\nYou: ")

        if user_input.lower() == "exit":
            save_history(history)
            print("Goodbye!")
            break

        history.append(
            {
                "role": "user",
                "content": user_input
            }
        )

        messages = [SYSTEM_PROMPT] + history

        assistant_response = get_streaming_response(
            messages
        )

        history.append(
            {
                "role": "assistant",
                "content": assistant_response
            }
        )

        save_history(history)


if __name__ == "__main__":
    main()