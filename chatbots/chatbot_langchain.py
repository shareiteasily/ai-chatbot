import os
from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_groq import ChatGroq

load_dotenv()

llm = ChatGroq(
        api_key=os.getenv("GROQ_API_KEY"),
        model="llama-3.3-70b-versatile",
        temperature=0.0
    )

parser = StrOutputParser()

def chat():
    chat_history = [
        ("system", "You are a helpful chatbot. Be accurate and concise.")
    ]

    print("Langchain chatbot: type'exit' to quit.\n")
    

    while True:
        user_input = input("You: ").strip()

        if user_input.lower() == "exit":
            break

        # add user message
        chat_history.append(("user", user_input))

        # Build prompt dynamically
        prompt = ChatPromptTemplate.from_messages(chat_history)

        chain = prompt | llm | parser

        # get response from user query
        response = chain.invoke({})

        print(f"Bot: {response}\n")

        chat_history.append(("assistant",response))

        print("-"*80)




def main():
    chat()

if __name__ == "__main__":
    main()


