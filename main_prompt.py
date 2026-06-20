import os
from dotenv import load_dotenv
from llama_index.core import PromptTemplate
import ai_model_caller_using_langchain

load_dotenv()

def get_prompt(sample_user_query):

    sample_context = (
        "Transformers use a self-attention mechanism that lets each token attend "
        "to every other token in the sequence. This enables modeling of long-range "
        "dependencies without recurrence. Positional encodings inject order "
        "information, and multi-head attention captures diverse relations.\n\n"
        "The encoder stacks layers of self-attention and feed-forward networks to "
        "build contextual representations. The decoder uses masked self-attention "
        "to maintain causality and cross-attention to consult encoder outputs."
    )    

    template_str = (
        "You are an expert AI assistant.\n"
        "Use ONLY the use provided context to answer the user's question. "
        "If the context is insufficient or does not mention the answer, reply exactly: "
        "'Not enough information.'\n\n"
        "Context:\n{context_str}\n\n"
        "User Question: {query_str}\n\n"
        "Answering Rules:\n"
        "1) Be concise and precise (3–6 sentences, unless the question requires more).\n"
        "2) Use bullet points for lists.\n"
        "3) At the end, include a 'Sources:' section with short snippets or filenames from the context you used.\n\n"
        "Final Answer:"
    )

    template = PromptTemplate(template_str)

    final_prompt = template.format(context_str=sample_context, query_str=sample_user_query)
    return final_prompt


def main():
    sample_user_query = "How do Transformers handle long-range dependencies?"
  
    final_prompt = get_prompt(sample_user_query)

    response = ai_model_caller_using_langchain.call_Groq_llm_using_langchain_lib(final_prompt)

    print_output(response.content)

def print_output(output):
    print("\n============================== Output=============================================\n")
    print(output)
    print("\n==================================================================================\n")

if __name__ == "__main__":
    main()
