import os
from dotenv import load_dotenv
from llama_index.core.prompts import ChatMessage
from llama_index.llms.openai import OpenAI
from llama_index.llms.google_genai import GoogleGenAI
from llama_index.llms.ollama import Ollama
# from langchain_groq import ChatGroq

load_dotenv()

# print(f"OLLAMA_API_KEY: {os.getenv('OLLAMA_API_KEY')}")
# print(f"GEMINI_API_KEY: {os.getenv('GEMINI_API_KEY')}")
# print(f"PINECONE_API_KEY: {os.getenv('PINECONE_API_KEY')}")
# print(f"PINECONE_INDEX: {os.getenv('PINECONE_INDEX')}")

def call_ollama_llm_using_llama_index_lib(messages): # message here is plain text
    print("Calling Ollama LLM using llama index lib")  
    
    llm = Ollama(
        api_key="ollama",
        model="gemma4:e4b",
        temperature=0.0
    )

    response = llm.complete(messages)
    return response


# messages in below API is dectionary of Chatmessages like below
# messages = [
#         ChatMessage(role="system", content=system_prompt),
#         ChatMessage(role="user", content=user_prompt),
#     ]
def call_ollama_chat_llm_using_llama_index_lib(messages):
    print("Calling Ollama LLM using llama index lib")  
    
    llm = Ollama(
        api_key="ollama",
        model="gemma4:e4b",
        temperature=0.0
    )

    response = llm.chat(messages)
    return response.message.content

def call_gemini_using_llama_index_lib(message):  # message here is plain text
    print("Calling Gemini LLM using llama index lib")  
    
    llm = GoogleGenAI(
        model="gemini-3-flash-preview",
        temperature=0.0,
        api_key=os.getenv("GEMINI_API_KEY")
    )

    response = llm.complete(message)
    return response

# messages in below API is dectionary of Chatmessages like below
# messages = [
#         ChatMessage(role="system", content=system_prompt),
#         ChatMessage(role="user", content=user_prompt),
#     ]
def call_gemini_chat_using_llama_index_lib(messages):
    print("Calling Gemini Chat LLM using llama index lib API") 
    
    llm = GoogleGenAI(
        model="gemini-3-flash-preview",
        temperature=0.0,
        api_key=os.getenv("GEMINI_API_KEY"),
    )    
    
    response = llm.chat(messages)
    return response.message.content

def call_openai_using_llama_index_lib(message):  # message here is plain text
    print("Calling Gemini LLM using Google API") 
    
    llm = OpenAI(
        model="gpt-3.5-turbo",
        temperature=0.1
    )
    
    response = llm.complete(message)
    return response

# messages in below API is dectionary of Chatmessages like below
# messages = [
#         ChatMessage(role="system", content=system_prompt),
#         ChatMessage(role="user", content=user_prompt),
#     ]
def call_openai_chat_using_llama_index_lib(message):
    print("Calling Gemini LLM using Google API") 
    
    # Convert OpenAI format message to simple text for Google API
    # content = "\n".join([f"{msg['role']}: {msg['content']}" for msg in message])
    
    llm = OpenAI(
        model="gpt-3.5-turbo",
        temperature=0.1
    )    
    
    response = llm.chat(message)
    return response



def messages_for_website_summary_openai_format(user_prompt, system_prompt):
    return [
        {"role": "user", "content": user_prompt}, 
        {"role": "system", "content": system_prompt}
    ]

def messages_for_website_summary_google_format(user_prompt):
    return user_prompt

def get_chat_messages(user_prompt, system_prompt):
    messages = [
        ChatMessage(role="system", content=system_prompt),
        ChatMessage(role="user", content=user_prompt),
    ]
    
    return messages

