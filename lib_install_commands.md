## install UV


## initialize UV project
uv init

## Install .env file lib
uv add python-dotenv

## install llama index libs
uv add llama-index
uv add llama-index-llms-openai
uv add llama-index-llms-google-genai
uv add llama-index-llms-ollama


## install langchain libs
uv add langchain-community
uv add langchain-openai
uv add langchain-google-genai
uv add langchain-groq
uv add langchain-ollama

## install streamlit for gui
uv add streamlit

## sync all libs
uv sync

## Run any python file
uv run file.py

## Run streamlit 
uv run streamlit run chatbot_streamlit.py