import html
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


### Below code is just for formatting where user input should be shown as right oriented
## and LLM response will be shown as left oriented
st.markdown(
    """
    <style>
    .chat-row-user {
        display: flex;
        justify-content: flex-end;
        margin: 0.5rem 0;
    }
    .chat-bubble-user {
        background-color: #0084ff;
        color: #ffffff;
        padding: 0.75rem 1rem;
        border-radius: 1rem 1rem 0.25rem 1rem;
        max-width: 100%;
        text-align: left;
        white-space: pre-wrap;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

def display_message(role: str, content: str) -> None:
    if role == "user":
        _, col = st.columns([0.25, 0.75])
        with col:
            st.markdown(
                f'<div class="chat-row-user"><div class="chat-bubble-user">'
                f"{html.escape(content)}</div></div>",
                unsafe_allow_html=True,
            )
    else:
        col, _ = st.columns([0.75, 0.25])
        with col:
            with st.container(border=True):
                st.markdown(content)

###########################  formatting code ends here  ####################################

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
    display_message(message["role"], message["content"])


## Take user query
user_prompt = st.chat_input("Enter your query")


if user_prompt:

    ## print user message
    display_message("user", user_prompt)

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
    display_message("assistant", assistant_response)
