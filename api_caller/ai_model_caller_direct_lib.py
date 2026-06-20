import os
from dotenv import load_dotenv
from openai import OpenAI
from google import genai
from groq import Groq

load_dotenv()

# print(f"OLLAMA_API_KEY: {os.getenv('OLLAMA_API_KEY')}")
# print(f"GEMINI_API_KEY: {os.getenv('GEMINI_API_KEY')}")
# print(f"PINECONE_API_KEY: {os.getenv('PINECONE_API_KEY')}")
# print(f"PINECONE_INDEX: {os.getenv('PINECONE_INDEX')}")

def call_llm_using_ollama(messages):
    print("Calling LLM using Ollama")  
    
    ollama_client = OpenAI(
        # api_key=os.getenv("OLLAMA_API_KEY"),
        api_key="ollama",
        base_url="http://localhost:11434/v1"
    )

    response = ollama_client.chat.completions.create(
        model="gemma4:e4b",
        #  model="llama3.1:8b",
        messages=messages,
        temperature=0.0
    )

    return response.choices[0].message.content

def call_gemini_using_OpenAI_lib(message):
    print("Calling Gemini LLM using OpenAI client Lib")  
    
    openai_client = OpenAI(
        api_key=os.getenv("GEMINI_API_KEY"),
        base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
    )

    response = openai_client.chat.completions.create(
        model="gemini-3-flash-preview",
        messages=message,
        temperature=0.0
    )

    return response.choices[0].message.content

def call_gemini_using_Google_api(message):
    print("Calling Gemini LLM using Google API") 
    
    # Convert OpenAI format message to simple text for Google API
    # content = "\n".join([f"{msg['role']}: {msg['content']}" for msg in message])
    
    client = genai.Client()
    response = client.models.generate_content(
        model="gemini-3-flash-preview",
        contents=message,
    )
    
    return response.text

def call_gemini_using_OpenAI_lib_return_json_object(messages):
    print("Calling Gemini LLM using Google API which returns Json Object") 
    
    openai_client = OpenAI(
        api_key=os.getenv("GEMINI_API_KEY"),
        base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
    )

    response = openai_client.chat.completions.create(
        model="gemini-3-flash-preview",
        messages=messages,
        response_format={"type": "json_object"}
    )
    
    return response.choices[0].message.content

def call_groq_api_using_OpenAI_lib(message):
    print("Calling GROQ LLM API using OpenAI lib") 
    
    # Convert OpenAI format message to simple text for Google API
    # content = "\n".join([f"{msg['role']}: {msg['content']}" for msg in message])
    
    openai_client = OpenAI(
        api_key=os.getenv("GROQ_API_KEY"),
        base_url="https://api.groq.com/openai/v1"
    )

    response = openai_client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=message,
        temperature=0.0,
    )
    
    return response.choices[0].message.content

def messages_for_openai_format(user_prompt, system_prompt):
    return [
        {"role": "user", "content": user_prompt}, 
        {"role": "system", "content": system_prompt}
    ]

def messages_for_website_summary_google_format(user_prompt):
    return user_prompt

