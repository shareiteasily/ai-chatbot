import os

from dotenv import load_dotenv
from llama_index.core.prompts import ChatMessage, MessageRole
from llama_index.llms.openai import OpenAI

load_dotenv()

llm = OpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    model="llama-3.3-70b-versatile",
    temperature=0.0,
    api_base="https://api.groq.com/openai/v1"
)


def chat():
    chat_history = [
        ChatMessage(
            role=MessageRole.SYSTEM, content="You are a helpful chatbot. Be accurate and concise.",
        )
    ]

    print("LlamaIndex chatbot: type 'exit' to quit.\n")

    while True:
        user_input = input("You: ").strip()

        if user_input.lower() == "exit":
            break

        chat_history.append(ChatMessage(role=MessageRole.USER, content=user_input))
        response = llm.chat(chat_history)
        assistant_text = response.message.content

        print(f"Bot: {assistant_text}\n")
        chat_history.append(ChatMessage(role=MessageRole.ASSISTANT, content=assistant_text))
        print("-" * 80)


def main():
    chat()


if __name__ == "__main__":
    main()
