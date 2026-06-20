import os

import streamlit as st
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

st.set_page_config(
    page_title="Chatbot",
    page_icon=" ",
    layout="centered",
)

st.title("Generative Chatbot")

## Initialize LLM
llm = ChatGroq(
    api_key=os.getenv("GROQ_API_KEY"),
    model="llama-3.3-70b-versatile",
    temperature=0.0,
)

## One time initialize chat history and add to session
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

## Print all chat history
for message in st.session_state.chat_history:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])


## Take user query
user_prompt = st.chat_input("Enter your query")


if user_prompt:

    ## print user message
    st.chat_message("user").markdown(user_prompt)

    ## add user message to chat history
    st.session_state.chat_history.append({"role": "user", "content": user_prompt})

    ## call LLM by passing entire chat history which includes new user query and get LLM response
    response = llm.invoke(
        input=[
            {"role": "system", "content": "You are a helpful assistant"},
            *st.session_state.chat_history,
        ]
    )

    assistant_response = response.content

    ## Add LLM response to chat history
    st.session_state.chat_history.append({"role": "assistant", "content": assistant_response})

    ## Print LLM response
    with st.chat_message("assistant"):
        st.markdown(assistant_response)
