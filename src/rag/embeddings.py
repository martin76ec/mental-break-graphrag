
from langchain_ollama import OllamaEmbeddings
from providers.envs import OLLAMA_EMBEDDINGS


def embeddings_get(md_chunk):
    """with a cached ollama embedding call return the embeddings of the chunk"""
    embeddings = OllamaEmbeddings(model=OLLAMA_EMBEDDINGS)
    return embeddings.embed_query(md_chunk.page_content)
