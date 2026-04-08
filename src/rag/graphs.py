from langchain_experimental.graph_transformers import LLMGraphTransformer
from langchain_ollama import ChatOllama
from providers.envs import OLLAMA_MODEL


def graph_get(md_chunks):
    """send md chunks to ollama with langchain LLMGraphTransformer"""
    llm = ChatOllama(model=OLLAMA_MODEL)
    llm_transformer = LLMGraphTransformer(llm=llm)
    return llm_transformer.convert_to_graph_documents(md_chunks)
