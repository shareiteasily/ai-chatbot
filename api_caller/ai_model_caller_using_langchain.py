import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_ollama import ChatOllama
from langchain_groq import ChatGroq

load_dotenv()

# print(f"OLLAMA_API_KEY: {os.getenv('OLLAMA_API_KEY')}")
# print(f"GEMINI_API_KEY: {os.getenv('GEMINI_API_KEY')}")
# print(f"PINECONE_API_KEY: {os.getenv('PINECONE_API_KEY')}")
# print(f"PINECONE_INDEX: {os.getenv('PINECONE_INDEX')}")

def call_openai_chat_llm_using_langchain(messages):
    print("Calling OpenAi Chat LLM using langchain lib")  
    
    llm = ChatOpenAI(
        api_key=os.getenv("OPENAI_API_KEY"),
        model="gpt-3.5-turbo",
        temperature=0.0
    )

    response = llm.invoke(messages)

    return response.text

def call_gemini_chat_llm_using_langchain(messages):
    print("Calling Gemini Chat LLM using langchain lib")  
    
    llm = ChatGoogleGenerativeAI(
        api_key=os.getenv("GEMINI_API_KEY"),
        model="gemini-3-flash-preview",
        temperature=0.0
    )

    response = llm.invoke(messages)

    return response.text

def call_Ollama_llm_using_langchain_lib(messages):
    print("Calling Ollama LLM using langchain lib")  
    
    llm = ChatOllama(
        api_key="ollama",
        model="gemma4:e4b",
        temperature=0.0
    )

    response = llm.invoke(messages)

    return response.text


def call_Groq_llm_using_langchain_lib(messages):
    print("Calling Groq LLM using langchain lib")  
    
    llm = ChatGroq(
        api_key=os.getenv("GROQ_API_KEY"),
        model="llama-3.3-70b-versatile",
        # model="groq/compound",
        temperature=0.0
    )

    response = llm.invoke(messages)

    return response

def messages_for_website_summary_openai_format(user_prompt, system_prompt):
    return [
        {"role": "user", "content": user_prompt}, 
        {"role": "system", "content": system_prompt}
    ]

def messages_for_website_summary_google_format(user_prompt):
    return user_prompt

