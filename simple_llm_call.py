import api_caller.ai_model_caller_direct_lib
import api_caller.ai_model_caller_using_langchain as lang_api_call
import api_caller.ai_model_caller_using_llamaindex as llamai_api_call


def main():

    

    user_prompt = "Tell me about bangalore in 5 sentences"
    system_prompt = "You are a chat assistent"

    messages = [{"role": "user", "content": user_prompt}]

    # messages = ai_model_caller_using_llamaindex.get_chat_messages(user_prompt, system_prompt)
    # response = ai_model_caller.call_gemini_using_OpenAI_lib(messages)

    # response = ai_model_caller_using_langchain.call_gemini_chat_llm_using_langchain(messages)

    response = llamai_api_call.call_gemini_using_llama_index_lib(user_prompt)

    # response = ai_model_caller_using_llamaindex.call_gemini_chat_using_llama_index_lib(
    #     ai_model_caller_using_llamaindex.get_chat_messages(user_prompt, system_prompt)
    #     )

    print_output(response)


def print_output(output):
    print("\n============================== Output=============================================\n")
    print(output)
    print("\n==================================================================================\n")

if __name__ == "__main__":
    main()
