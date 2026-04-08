from langchain_ollama import ChatOllama
from langchain_classic.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from providers.envs import OLLAMA_MODEL


def qa_agent_run(question: str, doc_agent_response: dict):
    """
    Checks the response from the doc agent for relevance, hallucination, and readability.
    If issues are found, it can suggest a retry or fix.
    """
    print("--- Starting qa_agent_run ---")
    print(f"Question: {question}")
    print(f"doc_agent_response: {doc_agent_response}")

    llm = ChatOllama(model=OLLAMA_MODEL)

    template = """
    You are a QA agent. Your task is to evaluate the response from a document retrieval agent based on the following criteria:
    1.  **Relevance**: Does the response directly answer the user's question, and is it strictly based on the provided documents?
    2.  **Origin**: Does the information in the response come solely from the "USFQ" context (implicitly, the documents provided by the doc agent)? If the question is not about USFQ, you should clearly state that the prompt should be about USFQ.
    3.  **Hallucination**: Does the response contain any information not present in the provided documents?
    4.  **Readability**: Is the answer short, concise, and easy to understand for a general user?

    Based on your evaluation, provide a JSON object with the following structure:
    {{
        "evaluation": "string (Pass/Fail)",
        "feedback": "string (detailed feedback if Fail, or 'N/A' if Pass)",
        "action": "string (None/Retry/Refine)",
        "revised_question": "string (If action is Retry/Refine, provide a revised question for the doc agent, otherwise original question)"
        "answer": "string (The concise answer if evaluation is Pass, otherwise an apology or a statement about lack of information)"
    }}

    If the evaluation is 'Fail' due to hallucination or irrelevance to USFQ, set 'action' to 'Retry' and provide a revised question to guide the doc agent to a better response.
    If the evaluation is 'Fail' due to readability, set 'action' to 'Refine' and suggest how the doc agent should rephrase the answer.
    If the question is completely unrelated to USFQ, state that the prompt should be about USFQ and set action to 'None'.

    Question: {question}
    Document Agent Response: {doc_agent_response}
    """

    prompt = ChatPromptTemplate.from_template(template)
    chain = prompt | llm | StrOutputParser()  # We will parse this into JSON later

    evaluation_result_str = chain.invoke(
        {"question": question, "doc_agent_response": doc_agent_response}
    )

    print(f"evaluation_result_str: {evaluation_result_str}")
    print("--- Ending qa_agent_run ---")
    # In a real scenario, this would involve parsing evaluation_result_str into a JSON object
    # For now, we return the string and expect a supervisor agent to parse and act on it.
    return evaluation_result_str
